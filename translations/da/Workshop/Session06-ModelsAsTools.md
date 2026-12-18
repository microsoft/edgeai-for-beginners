# Session 6: Foundry Local – modeller som værktøjer

## Resumé

Behandl modeller som sammensættelige værktøjer i et lokalt AI-driftslag. Denne session viser, hvordan man kæder flere specialiserede SLM/LLM-kald sammen, dirigerer opgaver selektivt og stiller en samlet SDK-grænseflade til rådighed for applikationer. Du bygger en letvægtsmodelrouter og opgaveplanlægger, integrerer den i et appscript og skitserer vejen til skalering med Azure AI Foundry til produktionsbelastninger.

## Læringsmål

- **Begrebsliggør** modeller som atomare værktøjer med erklærede funktioner
- **Dirigér** anmodninger baseret på hensigt / heuristisk scoring
- **Kæd** output sammen på tværs af flertrinsopgaver (opdel → løs → forbedr)
- **Integrér** en samlet klient-API til downstream-applikationer
- **Skalér** designet til skyen (samme OpenAI-kompatible kontrakt)

## Forudsætninger

- Session 1–5 gennemført
- Flere lokale modeller cachelagret (f.eks. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Miljøkode på tværs af platforme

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

Fjernadgang/adgang til VM-tjenesten fra macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoforløb (30 min.)

### 1. Erklæring af værktøjsfunktioner (5 min.)

Opret `samples/06-tools/models_catalog.py`:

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

### 2. Hensigtsregistrering og dirigering (8 min.)

Opret `samples/06-tools/router.py`:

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

### 3. Kædning af flertrinsopgaver (7 min.)

Opret `samples/06-tools/pipeline.py`:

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

### 4. Startprojekt: Tilpas `06-models-as-tools` (5 min.)

Forbedringer:
- Tilføj understøttelse af streamingtokens (gradvis opdatering af brugergrænsefladen)
- Tilføj konfidensscoring: leksikalsk overlap eller promptvurderingskriterier
- Eksportér sporingsdata som JSON (hensigt → model → latenstid → tokenforbrug)
- Implementér genbrug af cache til gentagne deltrin

### 5. Skaleringsvej til Azure (5 min.)

| Lag | Lokalt (Foundry) | Sky (Azure AI Foundry) | Overgangsstrategi |
|-------|-----------------|--------------------------|---------------------|
| Dirigering | Heuristisk Python | Robust mikrotjeneste | Pak som container, og udrul API'et |
| Modeller | SLM'er i cache | Administrerede udrulninger | Tilknyt lokale navne til udrulnings-id'er |
| Observerbarhed | CLI-statistikker/manuelt | Centraliseret logning og målinger | Tilføj strukturerede sporingshændelser |
| Sikkerhed | Kun lokal vært | Azure-godkendelse / netværk | Indfør et nøglehvælv til hemmeligheder |
| Omkostninger | Enhedsressourcer | Forbrugsbaseret fakturering | Tilføj budgetbegrænsninger |

## Valideringstjekliste

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Forvent modelvalg baseret på hensigt og et endeligt, forbedret output.

## Fejlfinding

| Problem | Årsag | Løsning |
|---------|-------|-----|
| Alle opgaver sendes til den samme model | Svage regler | Udvid INTENT_RULES sættet af regex-udtryk |
| Pipeline fejler midt i et trin | Model ikke indlæst | Kør `foundry run <model>` |
| Lav sammenhæng i output | Ingen forbedringsfase | Tilføj opsummering/valideringsrunde |

## Referencer

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry-dokumentation: https://learn.microsoft.com/azure/ai-foundry
- Mønstre for promptkvalitet: Se session 2

---

**Sessionsvarighed**: 30 min.  
**Sværhedsgrad**: Ekspert

## Eksempelscenarie og workshoptilknytning

| Workshopscripts / Notebooks | Scenarie | Formål | Datasæt / Katalogkilde |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Udviklerassistent, der håndterer prompts med blandet hensigt (refaktorering, opsummering, klassificering) | Heuristisk hensigt → dirigering til modelalias med tokenforbrug | Indbygget `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Flertrinsplanlægning og forbedring til en kompleks opgave med kodeassistance | Opdeling → specialiseret udførelse → forbedringstrin med opsummering | Samme `CATALOG`; trin udledt af planoutput |

### Scenariebeskrivelse
Et værktøj til at øge ingeniørers produktivitet modtager forskellige opgaver: refaktorér kode, opsummér arkitekturnotater, og klassificér feedback. For at minimere latenstid og ressourceforbrug planlægger og opsummerer en lille generel model, en kodespecialiseret model håndterer refaktorering, og en letvægtsmodel med klassificeringsfunktioner mærker feedback. Pipelinescriptet demonstrerer kædning og forbedring; routerscriptet isolerer adaptiv dirigering af enkeltprompts.

### Katalogoversigt
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Eksempel på testprompts
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Udvidelse af sporing (Valgfrit)
Tilføj sporingslinjer i JSON-format for hvert trin for `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristik for eskalering (Idé)
Hvis planen indeholder nøgleord som "optimize", "security" eller en trinklængde på > 280 tegn → eskalér til en større model (f.eks. `gpt-oss-20b`) kun for det pågældende trin.

### Valgfrie forbedringer

| Område | Forbedring | Værdi | Tip |
|------|-------------|-------|------|
| Cachelagring | Genbrug manager- og klientobjekter | Lavere latenstid, mindre overhead | Brug `workshop_utils.get_client` |
| Forbrugsmålinger | Registrér tokens og latenstid pr. trin | Profilering og optimering | Mål tiden for hvert dirigeret kald; gem den på sporingslisten |
| Adaptiv dirigering | Konfidens / omkostningsbevidst | Bedre afvejning mellem kvalitet og omkostninger | Tilføj scoring: Hvis prompten > er på N tegn, eller et regex-udtryk matcher domænet → eskalér til en større model |
| Dynamisk funktionsregister | Genindlæs kataloget dynamisk | Ingen genstart eller genudrulning | Indlæs `catalog.json` ved kørsel; overvåg filens tidsstempel |
| Fallbackstrategi | Robusthed ved fejl | Højere tilgængelighed | Prøv den primære → brug et fallback-alias ved undtagelse |
| Streamingpipeline | Tidlig feedback | Forbedret brugeroplevelse | Stream hvert trin, og buffer det endelige input til forbedring |
| Vektorembeddinger til hensigt | Mere nuanceret dirigering | Større nøjagtighed i hensigtsregistrering | Indlejr prompten, klynge den, og tilknyt tyngdepunktet → funktion |
| Eksport af sporing | Sporbar kæde | Overholdelse/rapportering | Udsend JSON-linjer: trin, hensigt, model, latency_ms, tokens |
| Omkostningssimulering | Estimering før overgang til skyen | Budgetplanlægning | Tildel en beregnet omkostning/pr. token for hver model, og beregn summen pr. opgave |
| Deterministisk tilstand | Genskab reproducerbarheden | Stabil benchmarking | Miljøvariabel: `temperature=0`, fast antal trin |

#### Eksempel på sporingsstruktur

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Skitse af adaptiv eskalering

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Genindlæsning af modelkatalog under kørsel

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
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->