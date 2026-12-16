# Session 6: Foundry Local – modeller som verktyg

## Sammanfattning

Behandla modeller som komponerbara verktyg i ett lokalt AI-driftlager. Den här sessionen visar hur du kedjar flera specialiserade SLM- och/LLM-anrop, dirigerar uppgifter selektivt och tillhandahåller ett enhetligt SDK-gränssnitt för applikationer. Du bygger en lättviktig modellrouter + uppgiftsplanerare, integrerar den i ett appskript och beskriver vägen till skalning med Azure AI Foundry för produktionsarbetsbelastningar.

## Lärandemål

- **Föreställ dig** modeller som atomära verktyg med deklarerade funktioner
- **Dirigera** förfrågningar utifrån avsikt / heuristisk poängsättning
- **Kedja** utdata genom uppgifter i flera steg (bryt ned → lös → förfina)
- **Integrera** ett enhetligt klient-API för nedströmsapplikationer
- **Skala** designen till molnet (samma OpenAI-kompatibla kontrakt)

## Förkunskaper

- Sessionerna 1–5 slutförda
- Flera lokala modeller cachade (t.ex. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Plattformsoberoende miljöutdrag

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

Fjärråtkomst/till VM-tjänst från macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoflöde (30 min)

### 1. Deklarera verktygsfunktioner (5 min)

Skapa `samples/06-tools/models_catalog.py`:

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

### 2. Avsiktsidentifiering och dirigering (8 min)

Skapa `samples/06-tools/router.py`:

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

### 3. Kedja uppgifter i flera steg (7 min)

Skapa `samples/06-tools/pipeline.py`:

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

### 4. Startprojekt: anpassa `06-models-as-tools` (5 min)

Förbättringar:
- Lägg till stöd för tokenströmning (stegvis uppdatering av användargränssnittet)
- Lägg till konfidenspoäng: lexikal överlappning eller promptbedömningsmall
- Exportera spårningsdata som JSON (avsikt → modell → latens → tokenanvändning)
- Implementera återanvändning av cache för upprepade delsteg

### 5. Skalningsväg till Azure (5 min)

| Lager | Lokalt (Foundry) | Moln (Azure AI Foundry) | Övergångsstrategi |
|-------|-----------------|--------------------------|---------------------|
| Dirigering | Heuristisk Python | Beständig mikrotjänst | Paketera i en container och distribuera API:et |
| Modeller | SLM:er cachade | Hanterade distributioner | Koppla lokala namn till distributions-ID:n |
| Observerbarhet | CLI-statistik/manuell | Central loggning och mätvärden | Lägg till strukturerade spårningshändelser |
| Säkerhet | Endast lokal värd | Azure-autentisering / nätverk | Inför ett nyckelvalv för hemligheter |
| Kostnad | Enhetsresurser | Förbrukningsbaserad debitering | Lägg till budgetskydd |

## Valideringschecklista

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Förvänta dig modellval baserat på avsikt och en slutlig, förfinad utdata.

## Felsökning

| Problem | Orsak | Åtgärd |
|---------|-------|-----|
| Alla uppgifter dirigeras till samma modell | Svaga regler | Utöka INTENT_RULES uppsättningen reguljära uttryck |
| Pipelinen misslyckas mitt i ett steg | Modellen har inte lästs in | Kör `foundry run <model>` |
| Låg sammanhållning i utdata | Förfiningsfas saknas | Lägg till sammanfattning/valideringssteg |

## Referenser

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Dokumentation för Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Mönster för promptkvalitet: se session 2

---

**Sessionens längd**: 30 min  
**Svårighetsgrad**: Avancerad

## Exempelscenario och koppling till workshop

| Workshopskript / Anteckningsböcker | Scenario | Mål | Datamängd / Katalogkälla |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Utvecklarassistent som hanterar prompter med blandad avsikt (omstrukturera, sammanfatta, klassificera) | Heuristisk dirigering från avsikt till modellalias med tokenanvändning | Infogat `CATALOG` + reguljära uttryck `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planering i flera steg och förfining för en komplex kodningshjälpuppgift | Dela upp → specialiserad körning → förfiningssteg med sammanfattning | Samma `CATALOG`; stegen hämtas från planutdata |

### Scenariobeskrivning
Ett verktyg för teknisk produktivitet får uppgifter av olika slag: omstrukturera kod, sammanfatta arkitekturnoteringar och klassificera feedback. För att minimera latens och resursanvändning planerar och sammanfattar en liten generell modell, en kodspecialiserad modell hanterar omstruktureringen och en lättviktsmodell med klassificeringsfunktion märker upp feedbacken. Pipelinskriptet demonstrerar kedjning + förfining; routerskriptet isolerar adaptiv dirigering av enskilda prompter.

### Katalogöversikt
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Exempel på testprompter
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Spårningstillägg (Valfritt)
Lägg till JSON-spårningsrader per steg för `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heuristik för eskalering (Idé)
Om planen innehåller nyckelord som ”optimera”, ”säkerhet” eller om steglängden > överstiger 280 tecken → eskalera till en större modell (t.ex. `gpt-oss-20b`) endast för det steget.

### Valfria förbättringar

| Område | Förbättring | Värde | Tips |
|------|-------------|-------|------|
| Cachning | Återanvänd hanterar- och klientobjekt | Lägre latens, mindre overhead | Använd `workshop_utils.get_client` |
| Användningsmått | Samla in token och latens per steg | Profilering och optimering | Ta tiden för varje dirigerat anrop; lagra i spårningslistan |
| Adaptiv dirigering | Konfidens / kostnadsmedveten | Bättre avvägning mellan kvalitet och kostnad | Lägg till poängsättning: om prompten > är N tecken lång eller reguljärt uttryck matchar en domän → eskalera till en större modell |
| Dynamiskt funktionsregister | Läs in katalogen på nytt direkt | Ingen omstart eller omdistribution | Läs in `catalog.json` vid körning; övervaka filens tidsstämpel |
| Reservstrategi | Robusthet vid fel | Högre tillgänglighet | Försök med primär modell → använd reservalias vid undantag |
| Strömningspipeline | Tidig återkoppling | Förbättrad användarupplevelse | Strömma varje steg och buffra indata till den slutliga förfiningen |
| Vektorinbäddningar för avsikt | Mer nyanserad dirigering | Högre träffsäkerhet för avsikt | Bädda in prompten, gruppera och koppla centroiden → funktion |
| Spårningsexport | Granskningsbar kedja | Efterlevnads/rapportering | Skicka ut JSON-rader: steg, avsikt, modell, latency_ms, token |
| Kostnadssimulering | Uppskattning före molndistribution | Budgetplanering | Tilldela en uppskattad kostnad/per token för varje modell och summera per uppgift |
| Deterministiskt läge | Reproducerbar reproducerbarhet | Stabil prestandamätning | Miljö: `temperature=0`, fast antal steg |

#### Exempel på spårningsstruktur

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Skiss av adaptiv eskalering

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Omladdning av modellkatalog utan omstart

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
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->