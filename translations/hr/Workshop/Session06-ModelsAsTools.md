# Sesija 6: Foundry Local – modeli kao alati

## Sažetak

Tretirajte modele kao sastavljive alate unutar lokalnog operativnog sloja za AI. Ova sesija pokazuje kako povezati više specijaliziranih poziva modela SLM/i LLM, selektivno usmjeravati zadatke i aplikacijama izložiti objedinjeno sučelje SDK-a. Izradit ćete lagani usmjerivač modela i planer zadataka, integrirati ga u skriptu aplikacije te prikazati put skaliranja na Azure AI Foundry za produkcijska radna opterećenja.

## Ciljevi učenja

- **Pojmovno definirati** modele kao atomske alate s deklariranim mogućnostima
- **Usmjeravati** zahtjeve na temelju namjere / heurističkog bodovanja
- **Povezivati** izlaze u višekoračnim zadacima (rastaviti → riješiti → doraditi)
- **Integrirati** objedinjeni API klijenta za aplikacije nizvodno
- **Skalirati** dizajn u oblak (isti ugovor kompatibilan s OpenAI-jem)

## Preduvjeti

- Dovršene sesije 1–5
- Predmemorirano više lokalnih modela (npr. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Isječak za višeplatformsko okruženje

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

Udaljeni/pristup usluzi VM-a iz sustava macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Tijek demonstracije (30 min)

### 1. Deklariranje mogućnosti alata (5 min)

Izradite `samples/06-tools/models_catalog.py`:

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

### 2. Otkrivanje namjere i usmjeravanje (8 min)

Izradite `samples/06-tools/router.py`:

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

### 3. Povezivanje višekoračnih zadataka (7 min)

Izradite `samples/06-tools/pipeline.py`:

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

### 4. Početni projekt: prilagodite `06-models-as-tools` (5 min)

Poboljšanja:
- Dodajte podršku za strujanje tokena (postupno ažuriranje sučelja)
- Dodajte bodovanje pouzdanosti: leksičko preklapanje ili kriteriji prompta
- Izvezite JSON praćenja (namjera → model → latencija → upotreba tokena)
- Implementirajte ponovnu upotrebu predmemorije za ponovljene potkorake

### 5. Put skaliranja na Azure (5 min)

| Sloj | Lokalno (Foundry) | Oblak (Azure AI Foundry) | Strategija prijelaza |
|-------|-----------------|--------------------------|---------------------|
| Usmjeravanje | Heuristički Python | Trajna mikrousluga | Pakirajte u spremnik i implementirajte API |
| Modeli | Predmemorirani SLM-ovi | Upravljane implementacije | Mapirajte lokalne nazive na ID-jeve implementacija |
| Promatranje | Statistika CLI-ja/ručno | Centralizirano bilježenje i metrike | Dodajte strukturirane događaje praćenja |
| Sigurnost | Samo lokalno računalo | Azure autentifikacija / umrežavanje | Uvedite trezor ključeva za tajne |
| Trošak | Resursi uređaja | Obračun prema potrošnji | Dodajte zaštitne mjere proračuna |

## Kontrolni popis za provjeru valjanosti

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Očekuje se odabir modela na temelju namjere i konačni dorađeni izlaz.

## Rješavanje problema

| Problem | Uzrok | Rješenje |
|---------|-------|-----|
| Svi zadaci usmjereni su na isti model | Slaba pravila | Obogatite INTENT_RULES skup regex izraza |
| Cjevovod ne uspijeva usred koraka | Nedostaje učitani model | Pokrenite `foundry run <model>` |
| Slaba povezanost izlaza | Nema faze dorade | Dodajte sažimanje/prolaz provjere valjanosti |

## Reference

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentacija za Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Obrasci kvalitete prompta: pogledajte Sesiju 2

---

**Trajanje sesije**: 30 min  
**Težina**: Stručno

## Primjer scenarija i povezivanje s radionicom

| Skripte radionice / Bilježnice | Scenarij | Cilj | Skup podataka / Izvor kataloga |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Pomoćnik za razvojne programere koji obrađuje promptove s miješanim namjerama (refaktoriranje, sažimanje, klasifikacija) | Heurističko usmjeravanje namjere → pseudonim modela uz upotrebu tokena | Ugrađeno `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Višekoračno planiranje i dorada za složeni zadatak pomoći pri programiranju | Razlaganje → specijalizirano izvršavanje → korak dorade sažetka | Isto `CATALOG`; koraci izvedeni iz izlaza plana |

### Opis scenarija
Alat za povećanje inženjerske produktivnosti prima raznorodne zadatke: refaktorirati kod, sažeti arhitekturne bilješke, klasificirati povratne informacije. Da bi se smanjila latencija i potrošnja resursa, mali opći model planira i sažima, model specijaliziran za kod obrađuje refaktoriranje, a lagani model s mogućnošću klasifikacije označava povratne informacije. Skripta cjevovoda demonstrira povezivanje i doradu; skripta usmjerivača izdvaja prilagodljivo usmjeravanje pojedinačnih promptova.

### Pregled kataloga
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Primjeri testnih promptova
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Proširenje praćenja (Neobavezno)
Dodajte JSON retke praćenja po koracima za `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristika eskalacije (Ideja)
Ako plan sadrži ključne riječi kao što su „optimize”, „security” ili ako je duljina koraka > 280 znakova → eskalirajte na veći model (npr. `gpt-oss-20b`) samo za taj korak.

### Neobavezna poboljšanja

| Područje | Poboljšanje | Vrijednost | Napomena |
|------|-------------|-------|------|
| Predmemoriranje | Ponovno upotrijebite upravitelj i objekte klijenta | Manja latencija, manje opterećenje | Upotrijebite `workshop_utils.get_client` |
| Mjerne vrijednosti upotrebe | Zabilježite tokene i latenciju po koraku | Profiliranje i optimizacija | Mjerite vrijeme svakog usmjerenog poziva; pohranite ga na popis praćenja |
| Prilagodljivo usmjeravanje | Pouzdanost / uzimanje troška u obzir | Bolji kompromis između kvalitete i troška | Dodajte bodovanje: ako prompt sadrži > N znakova ili regex odgovara domeni → eskalirajte na veći model |
| Dinamički registar mogućnosti | Ponovno učitajte katalog bez prekida rada | Nema ponovnog pokretanja ni ponovne implementacije | Učitajte `catalog.json` tijekom izvođenja; pratite vremensku oznaku datoteke |
| Strategija zamjene | Otpornost na pogreške | Veća dostupnost | Pokušajte s primarnim modelom → u slučaju iznimke prijeđite na zamjenski pseudonim |
| Cjevovod za strujanje | Rana povratna informacija | Poboljšanje UX-a | Strujite svaki korak i spremite ulaz za završnu doradu u međuspremnik |
| Vektorska ugradnja namjere | Suptilnije usmjeravanje | Veća točnost namjere | Ugradite prompt, grupirajte i mapirajte centroid → mogućnost |
| Izvoz praćenja | Lanac koji se može revidirati | Usklađenost/izvješćivanje | Ispisujte JSON retke: korak, namjera, model, latency_ms, tokeni |
| Simulacija troškova | Procjena prije prelaska u oblak | Planiranje proračuna | Dodijelite nominalni trošak/po tokenu za svaki model i zbrojite po zadatku |
| Deterministički način | Ponovljivost reprodukcije | Stabilno uspoređivanje rezultata | Okruženje: `temperature=0`, fiksni broj koraka |

#### Primjer strukture praćenja

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Skica prilagodljive eskalacije

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Ponovno učitavanje kataloga modela tijekom rada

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
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->