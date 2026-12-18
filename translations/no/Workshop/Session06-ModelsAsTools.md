# Økt 6: Foundry Local – modeller som verktøy

## Sammendrag

Behandle modeller som sammensettbare verktøy i et lokalt AI-driftlag. Denne økten viser hvordan du kan koble sammen flere spesialiserte SLM-/LLM-kall, rute oppgaver selektivt og gjøre et enhetlig SDK-grensesnitt tilgjengelig for applikasjoner. Du skal bygge en lettvekts modellruter og oppgaveplanlegger, integrere den i et appskript og skissere skaleringsløpet til Azure AI Foundry for produksjonsarbeidsbelastninger.

## Læringsmål

- **Forstå** modeller som atomære verktøy med erklærte funksjoner
- **Rute** forespørsler basert på intensjon / heuristisk poengsetting
- **Koble sammen** utdata på tvers av oppgaver med flere trinn (bryt ned → løs → finjuster)
- **Integrere** et enhetlig klient-API for nedstrømsapplikasjoner
- **Skalere** designen til skyen (samme OpenAI-kompatible kontrakt)

## Forutsetninger

- Økt 1–5 er fullført
- Flere lokale modeller er bufret (f.eks. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Plattformuavhengig miljøutdrag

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

Ekstern/tilgang til VM-tjeneste fra macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoforløp (30 min)

### 1. Deklarering av verktøyfunksjoner (5 min)

Opprett `samples/06-tools/models_catalog.py`:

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

### 2. Intensjonsgjenkjenning og ruting (8 min)

Opprett `samples/06-tools/router.py`:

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

### 3. Oppgavekjeding med flere trinn (7 min)

Opprett `samples/06-tools/pipeline.py`:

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

### 4. Startprosjekt: Tilpass `06-models-as-tools` (5 min)

Forbedringer:
- Legg til støtte for tokenstrømming (progressiv oppdatering av brukergrensesnittet)
- Legg til konfidenspoeng: leksikalsk overlapp eller spørsmålsrubrikk
- Eksporter sporingsdata som JSON (intensjon → modell → ventetid → tokenbruk)
- Implementer gjenbruk av hurtigbuffer for gjentatte deltrinn

### 5. Skaleringsløp til Azure (5 min)

| Lag | Lokalt (Foundry) | Sky (Azure AI Foundry) | Overgangsstrategi |
|-------|-----------------|--------------------------|---------------------|
| Ruting | Heuristisk Python | Robust mikrotjeneste | Pakk som container og distribuer API-et |
| Modeller | Bufrede SLM-er | Administrerte distribusjoner | Tilordne lokale navn til distribusjons-ID-er |
| Observerbarhet | CLI-statistikk/manuell | Sentralisert logging og måledata | Legg til strukturerte sporingshendelser |
| Sikkerhet | Kun lokal vert | Azure-autentisering / nettverk | Innfør et nøkkelhvelv for hemmeligheter |
| Kostnad | Enhetsressurser | Forbruksbasert fakturering | Legg til budsjettrestriksjoner |

## Valideringssjekkliste

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Forvent modellvalg basert på intensjon og et endelig, finpusset resultat.

## Feilsøking

| Problem | Årsak | Løsning |
|---------|-------|-----|
| Alle oppgaver rutes til samme modell | Svake regler | Utvid INTENT_RULES regex-settet |
| Pipelinen feiler midt i et trinn | Modellen er ikke lastet inn | Kjør `foundry run <model>` |
| Lav sammenheng i utdataene | Ingen finpussingsfase | Legg til oppsummering/valideringsrunde |

## Referanser

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentasjon for Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Mønstre for god promptkvalitet: Se økt 2

---

**Øktens varighet**: 30 min  
**Vanskelighetsgrad**: Ekspert

## Eksempelscenario og kobling til verksted

| Verkstedskript / Notatbøker | Scenario | Mål | Datasett / Katalogkilde |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Utviklerassistent som håndterer forespørsler med blandede intensjoner (refaktorering, oppsummering, klassifisering) | Heuristisk ruting fra intensjon til modellalias med tokenbruk | Innebygd `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planlegging med flere trinn og finpussing for en kompleks oppgave innen kodeassistanse | Nedbryting → spesialisert utførelse → finpussende oppsummeringstrinn | Samme `CATALOG`; trinnene utledes fra planutdataene |

### Scenariefortelling
Et verktøy for utviklerproduktivitet mottar ulike oppgaver: refaktorere kode, oppsummere arkitekturnotater og klassifisere tilbakemeldinger. For å minimere ventetid og ressursbruk planlegger og oppsummerer en liten generell modell, en kode-spesialisert modell håndterer refaktorering, og en lettvektsmodell med klassifiseringsfunksjoner kategoriserer tilbakemeldinger. Pipelinskriptet viser kjeding og finpussing; rutingskriptet isolerer adaptiv ruting av enkeltstående forespørsler.

### Katalogoversikt
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Eksempel på testforespørsler
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Sporingsutvidelse (Valgfritt)
Legg til JSON-linjer med sporingsdata per trinn for `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristikk for eskalering (Idé)
Hvis planen inneholder nøkkelord som «optimize», «security» eller en trinnlengde på > 280 tegn → eskaler til en større modell (f.eks. `gpt-oss-20b`) bare for det trinnet.

### Valgfrie forbedringer

| Område | Forbedring | Verdi | Tips |
|------|-------------|-------|------|
| Bufring | Gjenbruk behandler- og klientobjekter | Lavere ventetid, mindre overbelastning | Bruk `workshop_utils.get_client` |
| Bruksstatistikk | Registrer tokenbruk og ventetid per trinn | Profilering og optimalisering | Ta tiden på hvert rutede kall; lagre i sporingslisten |
| Adaptiv ruting | Konfidens / kostnadsbevisst | Bedre avveining mellom kvalitet og kostnad | Legg til poengsetting: hvis prompten > er N tegn lang eller regex samsvarer med domenet → eskaler til en større modell |
| Dynamisk funksjonsregister | Last katalogen inn på nytt direkte | Ingen omstart eller ny distribusjon | Last `catalog.json` inn ved kjøretid; følg med på filens tidsstempel |
| Reserveplan | Robusthet ved feil | Høyere tilgjengelighet | Prøv primærmodellen → bruk reservealias ved unntak |
| Strømmepipeline | Tidlig tilbakemelding | Forbedret brukeropplevelse | Strøm hvert trinn og mellomlagre inndataene til den endelige finpussingen |
| Vektorbaserte intensjonsinnbygginger | Mer nyansert ruting | Høyere intensjonsnøyaktighet | Bygg inn prompten, klyng den og tilordne tyngdepunktet → funksjon |
| Eksport av sporingsdata | Reviderbar kjede | Etterlevelse/rapportering | Send ut JSON-linjer: trinn, intensjon, modell, latency_ms, tokener |
| Kostnadssimulering | Estimering før skybruk | Budsjettplanlegging | Tilordne en beregnet kostnad/per token for hver modell og summer per oppgave |
| Deterministisk modus | Reproduserbarhet | Stabil referansemåling | Miljøvariabel: `temperature=0`, fast antall trinn |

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

#### Skisse av adaptiv eskalering

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Direkte innlasting av modellkatalogen på nytt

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
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->