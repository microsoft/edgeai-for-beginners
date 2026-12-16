# Sessie 6: Foundry Local – modellen als tools

## Samenvatting

Behandel modellen als combineerbare tools binnen een lokale AI-werkingslaag. In deze sessie zie je hoe je meerdere gespecialiseerde SLM's aan elkaar koppelt/en LLM-aanroepen doet, taken selectief routeert en applicaties één uniforme SDK-interface biedt. Je bouwt een lichtgewicht modelrouter en taakplanner, integreert deze in een appscript en schetst het schaalpad naar Azure AI Foundry voor productieworkloads.

## Leerdoelen

- **Conceptualiseer** modellen als atomaire tools met gedeclareerde mogelijkheden
- **Routeer** aanvragen op basis van intentie / heuristische scoring
- **Koppel** uitvoer aan elkaar voor taken met meerdere stappen (opsplitsen → oplossen → verfijnen)
- **Integreer** een uniforme client-API voor downstreamapplicaties
- **Schaal** het ontwerp op naar de cloud (hetzelfde OpenAI-compatibele contract)

## Vereisten

- Sessies 1–5 afgerond
- Meerdere lokale modellen in de cache (bijv. `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Omgevingsfragment voor meerdere platforms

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

Externe/toegang tot de VM-service vanaf macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demoverloop (30 min)

### 1. Declaratie van toolmogelijkheden (5 min)

Maak `samples/06-tools/models_catalog.py`:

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

### 2. Intentiedetectie en routering (8 min)

Maak `samples/06-tools/router.py`:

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

### 3. Taken met meerdere stappen aan elkaar koppelen (7 min)

Maak `samples/06-tools/pipeline.py`:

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

### 4. Startproject: pas aan `06-models-as-tools` (5 min)

Verbeteringen:
- Voeg ondersteuning voor gestreamde tokens toe (progressieve update van de gebruikersinterface)
- Voeg betrouwbaarheidsscores toe: lexicale overlap of prompt-rubriek
- Exporteer trace als JSON (intentie → model → latentie → tokengebruik)
- Implementeer hergebruik van cache voor herhaalde deelstappen

### 5. Schaalpad naar Azure (5 min)

| Laag | Lokaal (Foundry) | Cloud (Azure AI Foundry) | Migratiestrategie |
|-------|-----------------|--------------------------|---------------------|
| Routering | Heuristiek in Python | Duurzame microservice | Containeriseer en implementeer de API |
| Modellen | SLM's in de cache | Beheerde implementaties | Koppel lokale namen aan implementatie-ID's |
| Observeerbaarheid | CLI-statistieken/handmatig | Centrale logging en metrieken | Voeg gestructureerde tracegebeurtenissen toe |
| Beveiliging | Alleen lokale host | Azure-verificatie / netwerken | Introduceer een sleutelkluis voor geheimen |
| Kosten | Apparaatresources | Verbruiksfacturering | Voeg budgetlimieten toe |

## Validatiechecklist

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Verwacht modelselectie op basis van intentie en een uiteindelijk verfijnde uitvoer.

## Probleemoplossing

| Probleem | Oorzaak | Oplossing |
|---------|-------|-----|
| Alle taken worden naar hetzelfde model gerouteerd | Zwakke regels | Breid de INTENT_RULES regex-set uit |
| Pipeline mislukt halverwege een stap | Model niet geladen | Voer `foundry run <model>` |
| Weinig samenhang in de uitvoer | Geen verfijningsfase | Voeg een samenvattings- en/validatieronde toe |

## Referenties

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry-documentatie: https://learn.microsoft.com/azure/ai-foundry
- Patronen voor promptkwaliteit: zie sessie 2

---

**Sessieduur**: 30 min  
**Moeilijkheidsgraad**: Expert

## Voorbeeldscenario en workshopkoppeling

| Workshopscripts / Notebooks | Scenario | Doelstelling | Dataset / Catalogusbron |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Ontwikkelaarsassistent die prompts met gemengde intenties afhandelt (refactoren, samenvatten, classificeren) | Heuristische routering van intentie naar modelalias, met tokengebruik | Inline `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planning in meerdere stappen en verfijning voor een complexe taak voor programmeerondersteuning | Opsplitsen → gespecialiseerde uitvoering → verfijningsstap voor samenvatting | Zelfde `CATALOG`; stappen afgeleid van de uitvoer van het plan |

### Scenariobeschrijving
Een tool voor technische productiviteit ontvangt uiteenlopende taken: code refactoren, architectuurnotities samenvatten en feedback classificeren. Om latentie en resourcegebruik te beperken, maakt een klein algemeen model het plan en de samenvatting, verwerkt een gespecialiseerd codemodel de refactorings en labelt een lichtgewicht model met classificatiemogelijkheden de feedback. Het pipelinescript demonstreert het koppelen en verfijnen; het routerscript maakt adaptieve routering van afzonderlijke prompts mogelijk.

### Catalogusoverzicht
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Voorbeeldtestprompts
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Trace-uitbreiding (Optioneel)
Voeg JSON-traceregels per stap toe voor `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Escalatieheuristiek (Idee)
Als het plan trefwoorden bevat zoals "optimaliseren", "beveiliging" of als de stap langer is dan > 280 tekens → schaal op naar een groter model (bijv. `gpt-oss-20b`) uitsluitend voor die stap.

### Optionele verbeteringen

| Onderdeel | Verbetering | Waarde | Aanwijzing |
|------|-------------|-------|------|
| Caching | Hergebruik manager- en clientobjecten | Lagere latentie, minder overhead | Gebruik `workshop_utils.get_client` |
| Gebruiksmetrieken | Leg tokens en latentie per stap vast | Profilering en optimalisatie | Meet de tijd van elke gerouteerde aanroep; sla deze op in de tracelijst |
| Adaptieve routering | Betrouwbaarheid / kostenbewust | Betere afweging tussen kwaliteit en kosten | Voeg scoring toe: als de prompt > N tekens bevat of een regex overeenkomt met het domein → schaal op naar een groter model |
| Dynamisch mogelijkhedenregister | Catalogus live herladen | Geen herstart of nieuwe implementatie | Laad `catalog.json` tijdens runtime; controleer de tijdstempel van het bestand |
| Terugvalstrategie | Robuustheid bij fouten | Hogere beschikbaarheid | Probeer primair model → gebruik bij uitzondering een terugvalalias |
| Streamingpipeline | Vroege feedback | Verbeterde UX | Stream elke stap en buffer de invoer voor de uiteindelijke verfijning |
| Vectorrepresentaties van intenties | Genuanceerdere routering | Hogere intentienauwkeurigheid | Maak een embedding van de prompt, cluster en koppel het zwaartepunt → mogelijkheid |
| Trace-export | Controleerbare keten | Compliance/rapportage | Genereer JSON-regels: stap, intentie, model, latency_ms, tokens |
| Kostensimulatie | Schatting vóór de cloud | Budgetplanning | Wijs fictieve kosten toe/token per model en tel deze op per taak |
| Deterministische modus | Reproduceerbaarheid | Stabiele benchmarking | Omgevingsvariabele: `temperature=0`, vast aantal stappen |

#### Voorbeeld van tracestructuur

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Schets van adaptieve escalatie

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Catalogus met modellen live herladen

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
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->