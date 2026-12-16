# Relácia 6: Foundry Local – modely ako nástroje

## Abstrakt

Považujte modely za skladateľné nástroje v rámci lokálnej prevádzkovej vrstvy AI. Táto relácia ukazuje, ako prepájať viacero špecializovaných modelov SLM/a LLM, selektívne smerovať úlohy a sprístupniť aplikáciám jednotné rozhranie SDK. Vytvoríte ľahký smerovač modelov a plánovač úloh, integrujete ich do skriptu aplikácie a načrtnete cestu škálovania na Azure AI Foundry pre produkčné úlohy.

## Ciele vzdelávania

- **Pochopiť** modely ako atomické nástroje s deklarovanými schopnosťami
- **Smerovať** požiadavky na základe zámeru / heuristického skórovania
- **Prepájať** výstupy vo viacstupňových úlohách (rozložiť → vyriešiť → spresniť)
- **Integrovať** jednotné klientske API pre nadväzujúce aplikácie
- **Škálovať** návrh do cloudu (rovnaká zmluva kompatibilná s OpenAI)

## Predpoklady

- Dokončené relácie 1 – 5
- Viacero lokálnych modelov uložených vo vyrovnávacej pamäti (napr. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Ukážka prostredia pre rôzne platformy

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

Vzdialený/prístup k službe VM z macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Priebeh ukážky (30 min)

### 1. Deklarovanie schopností nástrojov (5 min)

Vytvorte `samples/06-tools/models_catalog.py`:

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

### 2. Rozpoznávanie zámeru a smerovanie (8 min)

Vytvorte `samples/06-tools/router.py`:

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

### 3. Prepájanie viacstupňových úloh (7 min)

Vytvorte `samples/06-tools/pipeline.py`:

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

### 4. Úvodný projekt: prispôsobenie `06-models-as-tools` (5 min)

Vylepšenia:
- Pridajte podporu streamovania tokenov (postupná aktualizácia používateľského rozhrania)
- Pridajte skórovanie miery istoty: lexikálny prekryv alebo hodnotiace kritériá promptu
- Exportujte trasovanie vo formáte JSON (zámer → model → latencia → využitie tokenov)
- Implementujte opätovné použitie vyrovnávacej pamäte pri opakovaných čiastkových krokoch

### 5. Cesta škálovania na Azure (5 min)

| Vrstva | Lokálne (Foundry) | Cloud (Azure AI Foundry) | Stratégia prechodu |
|-------|-----------------|--------------------------|---------------------|
| Smerovanie | Heuristika v Pythone | Odolná mikroslužba | Zabaliť do kontajnera a nasadiť API |
| Modely | Modely SLM uložené vo vyrovnávacej pamäti | Spravované nasadenia | Mapovať lokálne názvy na ID nasadení |
| Pozorovateľnosť | Štatistiky CLI/manuálne | Centralizované zaznamenávanie a metriky | Pridať štruktúrované udalosti trasovania |
| Zabezpečenie | Iba lokálny hostiteľ | Autentifikácia Azure / sieťovanie | Zaviesť trezor kľúčov na ukladanie tajných údajov |
| Náklady | Prostriedky zariadenia | Fakturácia podľa spotreby | Pridať ochranné limity rozpočtu |

## Kontrolný zoznam overenia

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Očakáva sa výber modelu na základe zámeru a výsledný spresnený výstup.

## Riešenie problémov

| Problém | Príčina | Riešenie |
|---------|-------|-----|
| Všetky úlohy sa smerujú na rovnaký model | Slabé pravidlá | Rozšírte INTENT_RULES súbor regulárnych výrazov |
| Kanál zlyhá uprostred kroku | Chýba načítaný model | Spustite `foundry run <model>` |
| Slabá súdržnosť výstupu | Chýba fáza spresnenia | Pridajte sumarizáciu/a krok validácie |

## Referencie

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentácia Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Vzory kvality promptov: pozrite si reláciu 2

---

**Trvanie relácie**: 30 min  
**Náročnosť**: Expert

## Vzorový scenár a mapovanie workshopu

| Skripty workshopu / Poznámkové bloky | Scenár | Cieľ | Súbor údajov / Zdroj katalógu |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Asistent pre vývojárov spracúvajúci prompty so zmiešanými zámermi (refaktoring, sumarizácia, klasifikácia) | Heuristické smerovanie zámeru → aliasu modelu so zaznamenaním využitia tokenov | Vložené `CATALOG` + regulárny výraz `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Viackrokové plánovanie a spresňovanie pre komplexnú úlohu s pomocou pri programovaní | Rozloženie → špecializované vykonanie → krok spresnenia sumarizáciou | Rovnaký `CATALOG`; kroky odvodené z výstupu plánu |

### Opis scenára
Nástroj na zvýšenie produktivity inžinierov prijíma rôznorodé úlohy: refaktorovanie kódu, sumarizáciu architektonických poznámok a klasifikáciu spätnej väzby. Na minimalizáciu latencie a využitia prostriedkov plánuje a sumarizuje malý univerzálny model, refaktorovanie spracúva model špecializovaný na kód a spätnú väzbu označuje odľahčený model schopný klasifikácie. Skript kanála ukazuje prepájanie krokov a spresňovanie; skript smerovača oddeľuje adaptívne smerovanie jednotlivých promptov.

### Prehľad katalógu
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Príklady testovacích promptov
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Rozšírenie trasovania (Voliteľné)
Pridajte riadky trasovania JSON pre jednotlivé kroky `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristika eskalácie (Nápad)
Ak plán obsahuje kľúčové slová ako „optimalizovať“, „zabezpečenie“ alebo dĺžka kroku > 280 znakov → eskalovať na väčší model (napr. `gpt-oss-20b`) iba pre daný krok.

### Voliteľné vylepšenia

| Oblasť | Vylepšenie | Prínos | Tip |
|------|-------------|-------|------|
| Ukladanie do vyrovnávacej pamäte | Opätovne použiť objekty správcu a klienta | Nižšia latencia, menšia réžia | Použiť `workshop_utils.get_client` |
| Metriky využitia | Zaznamenávať tokeny a latenciu jednotlivých krokov | Profilovanie a optimalizácia | Zmerať čas každého smerovaného volania; uložiť do zoznamu trasovania |
| Adaptívne smerovanie | Miera istoty / so zohľadnením nákladov | Lepší kompromis medzi kvalitou a nákladmi | Pridať skórovanie: ak prompt > má N znakov alebo sa zhoduje s doménou podľa regulárneho výrazu → eskalovať na väčší model |
| Dynamický register schopností | Opätovne načítať katalóg za behu | Bez reštartu a opätovného nasadenia | Načítať `catalog.json` za behu; sledovať časovú pečiatku súboru |
| Stratégia náhradného riešenia | Odolnosť pri zlyhaniach | Vyššia dostupnosť | Skúsiť primárny model → pri výnimke použiť náhradný alias |
| Streamovací kanál | Včasná spätná väzba | Zlepšenie používateľského zážitku | Streamovať každý krok a ukladať do vyrovnávacej pamäte vstup pre záverečné spresnenie |
| Vektorové vloženia zámeru | Jemnejšie smerovanie | Vyššia presnosť rozpoznania zámeru | Vložiť prompt, zoskupiť a namapovať centroid → schopnosť |
| Export trasovania | Auditovateľný reťazec krokov | Súlad s predpismi/vykazovanie | Vydávať riadky JSON: krok, zámer, model, latency_ms, tokeny |
| Simulácia nákladov | Odhad pred prechodom do cloudu | Plánovanie rozpočtu | Priradiť pomyselné náklady/za token pre každý model a súhrnne za úlohu |
| Deterministický režim | Opakovateľnosť výsledkov | Stabilné porovnávanie výkonu | Premenná prostredia: `temperature=0`, pevný počet krokov |

#### Príklad štruktúry trasovania

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Náčrt adaptívnej eskalácie

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Opätovné načítanie katalógu modelov za behu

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
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->