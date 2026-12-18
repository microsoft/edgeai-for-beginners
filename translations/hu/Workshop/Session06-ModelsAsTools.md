# 6. alkalom: Foundry Local – modellek eszközként

## Összefoglaló

A modelleket összeállítható eszközökként kezeljük egy helyi AI-működési rétegen belül. Ez az alkalom bemutatja, hogyan fűzhetők össze különféle specializált SLM-ek/és LLM-hívások, hogyan irányíthatók célzottan a feladatok, és hogyan tehető elérhetővé egy egységes SDK-felület az alkalmazások számára. Létrehozol egy egyszerű modellirányítót és feladattervezőt, integrálod egy alkalmazás parancsfájljába, és felvázolod az Azure AI Foundryre történő skálázás útját az éles környezetű munkaterhelésekhez.

## Tanulási célok

- **Modellek koncepcionális kezelése** deklarált képességekkel rendelkező atomi eszközökként
- **Kérések irányítása** a szándék alapján / heurisztikus pontozással
- **Kimenetek láncolása** többlépéses feladatokon keresztül (felbontás → megoldás → finomítás)
- **Integrálás** egységes kliens-API az alkalmazások számára
- **A felhőbe skálázás** megtervezése (ugyanazzal az OpenAI-kompatibilis szerződéssel)

## Előfeltételek

- Az 1–5. alkalom elvégzése
- Több helyi modell gyorsítótárazva (például `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Többplatformos környezetkódrészlet

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Távoli/VM-szolgáltatás elérése macOS-ről:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Bemutató menete (30 perc)

### 1. Eszközképességek deklarálása (5 perc)

Létrehozás `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Szándékfelismerés és útválasztás (8 perc)

Létrehozás `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Többlépéses feladatok láncolása (7 perc)

Létrehozás `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Kezdőprojekt: átalakítás `06-models-as-tools` (5 perc)

Bővítések:
- Folyamatos tokenfeldolgozás támogatásának hozzáadása (fokozatos felhasználói felületi frissítés)
- Bizalmi pontszám hozzáadása: lexikai átfedés vagy promptértékelési szempontrendszer
- Trace-JSON exportálása (szándék → modell → késleltetés → tokenhasználat)
- Gyorsítótár-újrahasználat megvalósítása az ismétlődő részfeladatokhoz

### 5. Skálázási út az Azure-ig (5 perc)

| Réteg | Helyi (Foundry) | Felhő (Azure AI Foundry) | Átállási stratégia |
|-------|-----------------|--------------------------|---------------------|
| Útválasztás | Heurisztikus Python | Tartós mikroszolgáltatás | Konténerizálás és API üzembe helyezése |
| Modellek | Gyorsítótárazott SLM-ek | Felügyelt üzembe helyezések | Helyi nevek hozzárendelése az üzembehelyezési azonosítókhoz |
| Megfigyelhetőség | CLI-statisztikák/kézi | Központi naplózás és metrikák | Strukturált trace-események hozzáadása |
| Biztonság | Csak helyi gazdagép | Azure-hitelesítés / hálózatkezelés | Titkos adatokhoz való hozzáférés biztosítása kulcstárral |
| Költség | Eszközerőforrás | Fogyasztásalapú számlázás | Költségkeret-védőkorlátok hozzáadása |

## Ellenőrzőlista

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Szándékalapú modellválasztásra és végső, finomított kimenetre számíts.

## Hibaelhárítás

| Probléma | Ok | Javítás |
|---------|-------|-----|
| Minden feladat ugyanahhoz a modellhez van irányítva | Gyenge szabályok | Bővítsd a INTENT_RULES regex-készletet |
| A folyamat félúton meghiúsul | Nincs betöltve a modell | Futtasd `foundry run <model>` |
| Gyenge összhang a kimenetben | Nincs finomítási fázis | Adj hozzá összefoglalási/és ellenőrzési lépést |

## Hivatkozások

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry dokumentáció: https://learn.microsoft.com/azure/ai-foundry
- Promptminőségi minták: lásd a 2. alkalmat

---

**Az alkalom időtartama**: 30 perc  
**Nehézség**: Haladó

## Mintaforgatókönyv és műhelymunka-hozzárendelés

| Műhelymunka-parancsfájlok / Jegyzetfüzetek | Forgatókönyv | Cél | Adatkészlet / Katalógus forrása |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Vegyes szándékú promptokat kezelő fejlesztői asszisztens (refaktorálás, összefoglalás, osztályozás) | Heurisztikus szándék → modellalias útválasztás tokenhasználattal | Beágyazott `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Többlépéses tervezés és finomítás összetett kódolási feladatokhoz | Felbontás → specializált végrehajtás → összefoglaló finomítási lépés | Ugyanaz `CATALOG`; a lépések a terv kimenetéből származnak |

### A forgatókönyv leírása
Egy mérnöki produktivitást növelő eszköz sokféle feladatot kap: kód refaktorálását, architekturális jegyzetek összefoglalását és visszajelzések osztályozását. A késleltetés és az erőforrás-felhasználás minimalizálásához egy kis, általános célú modell készíti el a tervet és az összefoglalókat, egy kódolásra specializált modell végzi a refaktorálást, egy könnyű, osztályozásra képes modell pedig címkézi a visszajelzéseket. A folyamat parancsfájlja bemutatja a láncolást és a finomítást; az útválasztó parancsfájlja pedig elkülöníti az adaptív, egyetlen prompton alapuló útválasztást.

### Katalógus-pillanatkép
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Példateszt-promptok
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Trace-bővítmény (Opcionális)
Lépésenkénti trace-JSON-sorok hozzáadása ehhez: `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Eszkalációs heurisztika (Ötlet)
Ha a terv olyan kulcsszavakat tartalmaz, mint az „optimalizálás”, „biztonság”, vagy a lépés hossza > 280 karakter → válts nagyobb modellre (például `gpt-oss-20b`) csak az adott lépésnél.

### Opcionális bővítések

| Terület | Bővítés | Érték | Tipp |
|------|-------------|-------|------|
| Gyorsítótárazás | A kezelő- és kliensobjektumok újrafelhasználása | Kisebb késleltetés, kevesebb többletterhelés | Használd a `workshop_utils.get_client` |
| Használati metrikák | Tokenek és lépésenkénti késleltetés rögzítése | Profilozás és optimalizálás | Mérd az egyes irányított hívások idejét; tárold őket a trace-listában |
| Adaptív útválasztás | Bizalmi szint / költségtudatos | Jobb minőség–költség arány | Pontozás hozzáadása: ha a prompt > N karakteres, vagy a regex tartományspecifikus egyezést talál → irányítás nagyobb modellhez |
| Dinamikus képességjegyzék | A katalógus újratöltése futás közben | Nincs szükség újraindításra vagy ismételt üzembe helyezésre | Betöltés `catalog.json` futás közben; a fájl időbélyegének figyelése |
| Tartalék stratégia | Megbízhatóság meghibásodások esetén | Nagyobb rendelkezésre állás | Elsődleges próbálkozás → kivétel esetén tartalék alias |
| Folyamatos adatfolyamú folyamat | Korai visszajelzés | Jobb felhasználói élmény | Minden lépés adatfolyamként továbbítása, a végső finomítás bemenetének pufferelése |
| Vektoralapú szándékbeágyazások | Árnyaltabb útválasztás | Pontosabb szándékfelismerés | Prompt beágyazása, klaszterezése és a centroid képességhez rendelése |
| Trace exportálása | Ellenőrizhető lánc | Megfelelőségi/jelentéskészítés | JSON-sorok kibocsátása: lépés, szándék, modell, latency_ms, tokenek |
| Költségszimuláció | Felhőbe költözés előtti becslés | Költségvetés-tervezés | Elméleti költség hozzárendelése/tokenenként és modellenként, valamint összesítés feladatonként |
| Determinisztikus mód | Reprodukálhatóság | Stabil teljesítménymérés | Környezeti változó: `temperature=0`, rögzített lépésszám |

#### Trace-struktúra – példa

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Adaptív eszkaláció – vázlat

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Modellkatalógus újratöltése futás közben

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->