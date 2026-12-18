# 6 sesija: Foundry Local – modeliai kaip įrankiai

## Santrauka

Traktuokite modelius kaip komponuojamus įrankius vietiniame DI veikimo sluoksnyje. Šioje sesijoje parodoma, kaip sujungti kelis specializuotus SLM/ir LLM iškvietimus, pasirinktinai nukreipti užduotis ir pateikti programoms vieningą SDK sąsają. Sukursite lengvą modelių maršrutizatorių ir užduočių planuoklį, integruosite juos į programos scenarijų ir apžvelgsite, kaip išplėsti sprendimą iki Azure AI Foundry gamybinėms apkrovoms.

## Mokymosi tikslai

- **Suvokti** modelius kaip atominius įrankius su deklaruotomis galimybėmis
- **Nukreipti** užklausas pagal ketinimą / euristinis vertinimas
- **Sujungti** rezultatus atliekant kelių žingsnių užduotis (išskaidyti → išspręsti → patobulinti)
- **Integruoti** vieningą kliento API tolesnėms programoms
- **Išplėsti** projektą į debesį (ta pati su OpenAI suderinama sutartis)

## Būtinosios sąlygos

- Užbaigtos 1–5 sesijos
- Talpykloje išsaugoti keli vietiniai modeliai (pvz., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Kelių platformų aplinkos fragmentas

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

Nuotolinė prieiga/prie VM paslaugos iš macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demonstracijos eiga (30 min.)

### 1. Įrankių galimybių deklaravimas (5 min.)

Sukurti `samples/06-tools/models_catalog.py`:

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

### 2. Ketinimo aptikimas ir maršrutizavimas (8 min.)

Sukurti `samples/06-tools/router.py`:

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

### 3. Kelių žingsnių užduočių grandinė (7 min.)

Sukurti `samples/06-tools/pipeline.py`:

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

### 4. Pradinio projekto pritaikymas `06-models-as-tools` (5 min.)

Patobulinimai:
- Pridėti srautinį žetonų palaikymą (laipsniškas sąsajos atnaujinimas)
- Pridėti patikimumo įvertinimą: leksinė aprėptis arba užklausos vertinimo kriterijai
- Eksportuoti pėdsaką JSON formatu (ketinimas → modelis → delsa → žetonų naudojimas)
- Įgyvendinti talpyklos pakartotinį naudojimą pasikartojantiems papunkčiams

### 5. Plėtros į Azure kelias (5 min.)

| Sluoksnis | Vietinis (Foundry) | Debesis (Azure AI Foundry) | Perėjimo strategija |
|-------|-----------------|--------------------------|---------------------|
| Maršrutizavimas | Python euristika | Patvari mikropaslauga | Supakuoti į konteinerį ir įdiegti API |
| Modeliai | Talpykloje saugomi SLM | Valdomi diegimai | Susieti vietinius pavadinimus su diegimų ID |
| Stebimumas | CLI statistika/rankiniu būdu | Centralizuotas žurnalų registravimas ir metrikos | Pridėti struktūrizuotus pėdsako įvykius |
| Sauga | Tik vietiniame pagrindiniame kompiuteryje | Azure autentifikavimas / tinklo konfigūracija | Paslaptims įdiegti raktų saugyklą |
| Kaina | Įrenginio ištekliai | Mokėjimas pagal naudojimą | Pridėti biudžeto apsaugos priemones |

## Patvirtinimo kontrolinis sąrašas

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Tikimasi, kad modelis bus parinktas pagal ketinimą ir pateiks galutinį patikslintą rezultatą.

## Trikčių šalinimas

| Problema | Priežastis | Sprendimas |
|---------|-------|-----|
| Visos užduotys nukreipiamos į tą patį modelį | Silpnos taisyklės | Išplėskite INTENT_RULES regex rinkinį |
| Apdorojimo grandinė sugenda viduryje veiksmo | Neįkeltas modelis | Paleiskite `foundry run <model>` |
| Mažas rezultatų nuoseklumas | Nėra tobulinimo etapo | Pridėkite apibendrinimo/ir patvirtinimo etapą |

## Nuorodos

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry dokumentacija: https://learn.microsoft.com/azure/ai-foundry
- Užklausų kokybės šablonai: žr. 2 sesiją

---

**Sesijos trukmė**: 30 min.  
**Sudėtingumas**: Ekspertams

## Pavyzdinis scenarijus ir seminaro atitiktis

| Seminaro scenarijai / Užrašinės | Scenarijus | Tikslas | Duomenų rinkinys / Katalogo šaltinis |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Kūrėjo asistentas, apdorojantis mišraus ketinimo užklausas (refaktorizavimas, apibendrinimas, klasifikavimas) | Euristinis ketinimo → modelio pseudonimo maršrutizavimas su žetonų naudojimo apskaita | Įterptasis `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Kelių žingsnių planavimas ir sudėtingos kodavimo pagalbos užduoties tobulinimas | Išskaidymas → specializuotas vykdymas → apibendrinimo tobulinimo etapas | Tas pats `CATALOG`; žingsniai išvedami iš plano rezultato |

### Scenarijaus aprašymas
Inžinerinio produktyvumo įrankis gauna įvairias užduotis: refaktorizuoti kodą, apibendrinti architektūrines pastabas, klasifikuoti atsiliepimus. Siekiant sumažinti delsą ir išteklių naudojimą, mažas bendrosios paskirties modelis planuoja ir apibendrina, kodui specializuotas modelis atlieka refaktorizavimą, o lengvas klasifikavimo galimybes turintis modelis žymi atsiliepimus. Apdorojimo grandinės scenarijus demonstruoja sujungimą ir tobulinimą, o maršrutizatoriaus scenarijus atskiria adaptyvų vienos užklausos maršrutizavimą.

### Katalogo momentinė kopija
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Pavyzdinės bandomosios užklausos
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Pėdsako plėtinys (Pasirinktinai)
Pridėkite kiekvieno veiksmo pėdsako JSON eilutes, skirtas `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Eskalavimo euristika (Idėja)
Jei plane yra tokių raktažodžių kaip „optimize“, „security“ arba veiksmo ilgis > didesnis nei 280 simbolių → eskaluoti į didesnį modelį (pvz., `gpt-oss-20b`) tik tam veiksmui.

### Pasirinktiniai patobulinimai

| Sritis | Patobulinimas | Vertė | Patarimas |
|------|-------------|-------|------|
| Talpyklos kaupimas | Pakartotinai naudoti tvarkytuvės ir kliento objektus | Mažesnė delsa, mažiau papildomų sąnaudų | Naudoti `workshop_utils.get_client` |
| Naudojimo metrikos | Fiksuoti žetonus ir kiekvieno veiksmo delsą | Profiliavimas ir optimizavimas | Matuoti kiekvieno nukreipto iškvietimo trukmę; saugoti pėdsako sąraše |
| Adaptyvusis maršrutizavimas | Patikimumas / atsižvelgiant į kainą | Geresnis kokybės ir kainos kompromisas | Pridėti vertinimą: jei užklausos > N simbolių arba regex atitinka sritį → eskaluoti į didesnį modelį |
| Dinaminis galimybių registras | Iš naujo įkelti katalogą vykdymo metu | Nereikia paleisti iš naujo ir iš naujo diegti | Įkelti `catalog.json` vykdymo metu; stebėti failo laiko žymą |
| Atsarginė strategija | Patikimumas gedimų atveju | Didesnis pasiekiamumas | Pabandyti pagrindinį → išimties atveju naudoti atsarginį pseudonimą |
| Srautinė apdorojimo grandinė | Ankstyvas grįžtamasis ryšys | Geresnė naudotojo patirtis | Srautu perduoti kiekvieną veiksmą ir buferizuoti galutinio tobulinimo įvestį |
| Vektorinės ketinimų įterptys | Subtilesnis maršrutizavimas | Didesnis ketinimo nustatymo tikslumas | Įterpti užklausą, klasterizuoti ir susieti centroidą su galimybe |
| Pėdsako eksportavimas | Audituojama grandinė | Atitikties/ataskaitų teikimas | Generuoti JSON eilutes: veiksmas, ketinimas, modelis, latency_ms, žetonai |
| Kainos modeliavimas | Išankstinis įvertinimas prieš perkėlimą į debesį | Biudžeto planavimas | Priskirti sąlyginę kainą/žetonui kiekviename modelyje ir apskaičiuoti bendrą užduoties kainą |
| Deterministinis režimas | Atkuriamumas | Stabilus lyginamasis testavimas | Aplinka: `temperature=0`, fiksuotas žingsnių skaičius |

#### Pėdsako struktūros pavyzdys

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Adaptyvaus eskalavimo schema

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Modelių katalogo įkėlimas vykdymo metu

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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->