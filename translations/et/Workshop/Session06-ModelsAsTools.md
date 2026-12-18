# Sessioon 6: Foundry Local – mudelid tööriistadena

## Kokkuvõte

Käsitle mudeleid kombineeritavate tööriistadena kohalikus tehisintellekti töötluskihis. Selles sessioonis näidatakse, kuidas aheldada mitu spetsialiseeritud SLM-i/ja LLM-i kutset, suunata ülesandeid valikuliselt ning pakkuda rakendustele ühtset SDK-liidest. Koostad kerge mudelisuunaja ja ülesannete plaanuri, integreerid need rakenduse skripti ning kirjeldad Azure AI Foundry abil tootmiskoormusele skaleerimise teed.

## Õpieesmärgid

- **Mõtestada** mudeleid deklareeritud võimekustega atomaarsete tööriistadena
- **Suunata** päringuid kavatsuse / heuristilise hindamise põhjal
- **Aheldada** väljundeid mitmeetapiliste ülesannete puhul (tükelda → lahenda → viimistle)
- **Integreerida** ühtne kliendi API järgnevate rakenduste jaoks
- **Skaleerida** lahendus pilve (sama OpenAI-ga ühilduv leping)

## Eeltingimused

- Sessioonid 1–5 läbitud
- Mitu kohalikku mudelit vahemällu salvestatud (nt `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Platvormideülene keskkonna näidis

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

Kaugühendus/VM-teenuse kasutamine macOS-ist:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demokäik (30 min)

### 1. Tööriista võimekuse deklareerimine (5 min)

Loo `samples/06-tools/models_catalog.py`:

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

### 2. Kavatsuse tuvastamine ja suunamine (8 min)

Loo `samples/06-tools/router.py`:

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

### 3. Mitmeetapiline ülesannete aheldamine (7 min)

Loo `samples/06-tools/pipeline.py`:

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

### 4. Alusprojekti kohandamine `06-models-as-tools` (5 min)

Täiustused:
- Lisa voogedastusega tokenite tugi (kasutajaliidese järkjärguline värskendamine)
- Lisa usaldusskoori arvutamine: sõnade kattuvus või viipade hindamiskriteeriumid
- Ekspordi jälje JSON (kavatsus → mudel → latentsus → tokenite kasutus)
- Rakenda korduvate alamülesannete jaoks vahemälu taaskasutamine

### 5. Skaleerimise tee Azure'i (5 min)

| Kiht | Kohalik (Foundry) | Pilv (Azure AI Foundry) | Üleminekustrateegia |
|-------|-----------------|--------------------------|---------------------|
| Suunamine | Heuristiline Python | Püsiv mikroteenus | Paki konteinerisse ja juuruta API |
| Mudelid | Vahemällu salvestatud SLM-id | Hallatud juurutused | Vasta kohalike nimede põhjal juurutuste ID-dele |
| Vaadeldavus | CLI statistika/käsitsi | Tsentraliseeritud logimine ja mõõdikud | Lisa struktureeritud jäljesündmused |
| Turvalisus | Ainult kohalik host | Azure'i autentimine / võrgundus | Kasuta saladuste jaoks võtmehoidlat |
| Kulu | Seadme ressursid | Tarbimispõhine arveldus | Lisa eelarvepiirangud |

## Valideerimise kontroll-loend

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Eelda kavatsusepõhist mudelivalikut ja lõplikku viimistletud väljundit.

## Tõrkeotsing

| Probleem | Põhjus | Lahendus |
|---------|-------|-----|
| Kõik ülesanded suunatakse samale mudelile | Nõrgad reeglid | Täienda INTENT_RULES regex-komplekti |
| Töötlusahel katkeb poole sammu pealt | Mudel pole laaditud | Käivita `foundry run <model>` |
| Väljund ei ole piisavalt sidus | Viimistlusetapp puudub | Lisa kokkuvõtte tegemine/valideerimisetapp |

## Viited

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Azure AI Foundry dokumentatsioon: https://learn.microsoft.com/azure/ai-foundry
- Viipade kvaliteedimustrid: vaata sessiooni 2

---

**Sessiooni kestus**: 30 min  
**Raskusaste**: Ekspert

## Näidisstsenaarium ja töötoa vastendus

| Töötoa skriptid / Märkmikud | Stsenaarium | Eesmärk | Andmestik / Kataloogi allikas |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Arendajaassistent, mis käsitleb eri tüüpi kavatsustega viipasid (ümberkujundamine, kokkuvõtte tegemine, liigitamine) | Heuristiline kavatsusepõhine suunamine mudelialiastele koos tokenite kasutuse jälgimisega | Tekstisisene `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Mitmeetapiline plaanimine ja viimistlemine keeruka kodeerimisabiülesande jaoks | Tükeldamine → spetsialiseeritud täitmine → kokkuvõtte tegemise ja viimistlemise etapp | Sama `CATALOG`; etapid tuletatakse plaani väljundist |

### Stsenaariumi kirjeldus
Inseneritöö tootlikkuse tööriist saab mitmesuguseid ülesandeid: koodi ümberkujundamine, arhitektuurimärkmete kokkuvõtte tegemine ja tagasiside liigitamine. Latentsuse ja ressursikasutuse minimeerimiseks koostab ning võtab väike üldotstarbeline mudel ülesanded kokku, koodi jaoks spetsialiseeritud mudel tegeleb ümberkujundamisega ja kerge liigitamisvõimega mudel märgendab tagasisidet. Töötlusahela skript näitab aheldamist ja viimistlemist; suunaja skript eraldab adaptiivse, ühe viibaga suunamise.

### Kataloogi ülevaade
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Testviipade näited
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Jälje laiendus (Valikuline)
Lisa iga etapi kohta jälje JSON-read `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Ümbersuunamise heuristik (Idee)
Kui plaan sisaldab märksõnu nagu „optimize”, „security” või sammu pikkus > 280 märki → suuna suuremale mudelile (nt `gpt-oss-20b`) ainult selle sammu jaoks.

### Valikulised täiustused

| Valdkond | Täiustus | Väärtus | Vihje |
|------|-------------|-------|------|
| Vahemällu salvestamine | Kasuta halduri ja kliendiobjekte uuesti | Väiksem latentsus, vähem lisakulu | Kasuta `workshop_utils.get_client` |
| Kasutusmõõdikud | Jäädvusta tokenid ja iga etapi latentsus | Profileerimine ja optimeerimine | Mõõda iga suunatud kutse kestus; salvesta see jälgede loendisse |
| Adaptiivne suunamine | Usaldus / kuluteadlik | Parem kvaliteedi ja kulu tasakaal | Lisa hindamine: kui viip > on N märki pikk või regex vastab valdkonnale → suuna suuremale mudelile |
| Dünaamiline võimekuste register | Laadi kataloog käigu pealt uuesti | Taaskäivitamist ega uuesti juurutamist pole vaja | Laadi `catalog.json` käitusajal; jälgi faili ajatemplit |
| Varustrateegia | Töökindlus tõrgete korral | Suurem käideldavus | Proovi esmast mudelit → erindi korral kasuta varualiast |
| Voogedastusega töötlusahel | Varajane tagasiside | Parem kasutajakogemus | Voogedasta iga etapp ja puhverda lõpliku viimistlemise sisend |
| Kavatsuse vektor-esitused | Täpsem suunamine | Kavatsuse täpsem tuvastamine | Loo viibast vektor-esitus, klasterda see ja seo tsentroid võimekusega |
| Jälje eksport | Auditeeritav ahel | Vastavus/aruandlus | Väljasta JSON-read: samm, kavatsus, mudel, latency_ms, tokenid |
| Kulude simulatsioon | Pilve-eelne hinnang | Eelarve planeerimine | Määra arvestuslik kulu/mudeli tokeni kohta ja summeeri ülesande lõikes |
| Deterministlik režiim | Tulemuste reprodutseeritavus | Stabiilne võrdlustestimine | Keskkond: `temperature=0`, fikseeritud sammude arv |

#### Jälje struktuuri näide

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Adaptiivse ümbersuunamise visand

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Mudelitelogi käigu pealt uuesti laadimine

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
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->