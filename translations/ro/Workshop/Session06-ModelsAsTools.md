# Sesiunea 6: Foundry Local – Modelele ca instrumente

## Rezumat

Tratați modelele ca instrumente compozabile într-un strat local de operare AI. Această sesiune arată cum să conectați mai multe SLM-uri specializate/apeluri LLM, să direcționați selectiv sarcini și să expuneți aplicațiilor o interfață SDK unificată. Veți crea un router de modele și un planificator de sarcini ușor, le veți integra într-un script de aplicație și veți schița calea de scalare către Azure AI Foundry pentru sarcini de producție.

## Obiective de învățare

- **Conceptualizați** modelele ca instrumente atomice cu capabilități declarate
- **Direcționați** cererile pe baza intenției / evaluării euristice
- **Conectați** rezultatele de-a lungul sarcinilor în mai mulți pași (descompunere → rezolvare → rafinare)
- **Integrați** un API client unificat pentru aplicațiile din aval
- **Scalați** designul către cloud (același contract compatibil cu OpenAI)

## Cerințe preliminare

- Sesiunile 1–5 finalizate
- Mai multe modele locale în cache (de exemplu, `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Fragment de configurare multiplatformă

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

Acces la serviciul VM la distanță din/macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Fluxul demonstrației (30 min)

### 1. Declararea capabilităților instrumentelor (5 min)

Creați `samples/06-tools/models_catalog.py`:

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

### 2. Detectarea și direcționarea intenției (8 min)

Creați `samples/06-tools/router.py`:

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

### 3. Conectarea sarcinilor în mai mulți pași (7 min)

Creați `samples/06-tools/pipeline.py`:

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

### 4. Proiect inițial: adaptați `06-models-as-tools` (5 min)

Îmbunătățiri:
- Adăugați suport pentru transmiterea în flux a tokenurilor (actualizare progresivă a interfeței)
- Adăugați evaluarea nivelului de încredere: suprapunere lexicală sau rubrică pentru prompt
- Exportați JSON-ul de urmărire (intenție → model → latență → utilizarea tokenurilor)
- Implementați reutilizarea cache-ului pentru subpașii repetați

### 5. Calea de scalare către Azure (5 min)

| Nivel | Local (Foundry) | Cloud (Azure AI Foundry) | Strategia de tranziție |
|-------|-----------------|--------------------------|---------------------|
| Direcționare | Python euristic | Microserviciu durabil | Containerizați și implementați API-ul |
| Modele | SLM-uri în cache | Implementări gestionate | Asociați numele locale cu ID-urile implementărilor |
| Observabilitate | Statistici CLI/manuală | Jurnalizare și metrici centralizate | Adăugați evenimente de urmărire structurate |
| Securitate | Doar gazdă locală | Autentificare Azure / rețelistică | Introduceți un seif de chei pentru secrete |
| Cost | Resursele dispozitivului | Facturare în funcție de consum | Adăugați limite de buget |

## Listă de verificare pentru validare

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Așteptați-vă la selectarea modelului pe baza intenției și la un rezultat final rafinat.

## Depanare

| Problemă | Cauză | Remediere |
|---------|-------|-----|
| Toate sarcinile sunt direcționate către același model | Reguli slabe | Îmbogățiți INTENT_RULES setul de expresii regex |
| Pipeline-ul eșuează la mijlocul unui pas | Modelul nu este încărcat | Rulați `foundry run <model>` |
| Coerență redusă a rezultatelor | Lipsește etapa de rafinare | Adăugați o etapă de rezumare/de validare |

## Referințe

- SDK-ul Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Documentația Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Tipare pentru calitatea prompturilor: consultați Sesiunea 2

---

**Durata sesiunii**: 30 min  
**Dificultate**: Avansat

## Scenariu exemplu și corespondența cu atelierul

| Scripturi de atelier / Notebooks | Scenariu | Obiectiv | Set de date / Sursa catalogului |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Asistent pentru dezvoltatori care gestionează prompturi cu intenții mixte (refactorizare, rezumare, clasificare) | Direcționarea euristică de la intenție la aliasul modelului, cu utilizarea tokenurilor | Încorporat `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planificare și rafinare în mai mulți pași pentru o sarcină complexă de asistență la programare | Descompunere → execuție specializată → etapă de rafinare prin rezumare | Același `CATALOG`; pași derivați din rezultatul planificării |

### Descrierea scenariului
Un instrument pentru creșterea productivității în inginerie primește sarcini diverse: refactorizarea codului, rezumarea notelor de arhitectură, clasificarea feedbackului. Pentru a minimiza latența și utilizarea resurselor, un model general de dimensiuni mici planifică și rezumă, un model specializat în cod gestionează refactorizarea, iar un model ușor, capabil de clasificare, etichetează feedbackul. Scriptul pipeline-ului demonstrează conectarea și rafinarea; scriptul routerului izolează direcționarea adaptivă a unui singur prompt.

### Instantaneu al catalogului
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Prompturi de testare exemplificative
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Extensia urmăririi (Opțional)
Adăugați linii JSON de urmărire pentru fiecare pas, pentru `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Euristică de escaladare (Idee)
Dacă planul conține cuvinte-cheie precum „optimizează”, „securitate” sau dacă lungimea pasului > depășește 280 de caractere → escaladați la un model mai mare (de exemplu, `gpt-oss-20b`) doar pentru acel pas.

### Îmbunătățiri opționale

| Domeniu | Îmbunătățire | Valoare | Indicație |
|------|-------------|-------|------|
| Memorare în cache | Reutilizați managerul și obiectele client | Latență mai mică, cheltuieli suplimentare reduse | Folosiți `workshop_utils.get_client` |
| Metrici de utilizare | Capturați tokenurile și latența fiecărui pas | Profilare și optimizare | Cronometrați fiecare apel direcționat; stocați-l în lista de urmărire |
| Direcționare adaptivă | Nivel de încredere / sensibilă la costuri | Compromis mai bun între calitate și cost | Adăugați evaluarea: dacă promptul > are N caractere sau se potrivește cu un domeniu prin regex → escaladați la un model mai mare |
| Registru dinamic de capabilități | Reîncărcați catalogul fără repornire | Fără repornire sau redeploy | Încărcați `catalog.json` în timpul execuției; monitorizați marcajul temporal al fișierului |
| Strategie de rezervă | Robustețe în caz de defecțiuni | Disponibilitate mai mare | Încercați principalul → la excepție, folosiți aliasul de rezervă |
| Pipeline de transmitere în flux | Feedback timpuriu | Îmbunătățirea experienței utilizatorului | Transmiteți în flux fiecare pas și stocați temporar intrarea finală pentru rafinare |
| Încorporări vectoriale pentru intenție | Direcționare mai nuanțată | Precizie mai mare a intenției | Încorporați promptul, grupați și asociați centrul → capabilitatea |
| Exportul urmăririi | Lanț verificabil | Raportare/de conformitate | Emiteți linii JSON: pas, intenție, model, latency_ms, tokenuri |
| Simularea costurilor | Estimare înainte de trecerea în cloud | Planificarea bugetului | Atribuiți un cost ipotetic/per token pentru fiecare model și agregați-l pentru fiecare sarcină |
| Mod determinist | Reproductibilitatea rezultatelor | Evaluare comparativă stabilă | Mediu: `temperature=0`, număr fix de pași |

#### Exemplu de structură a urmăririi

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Schiță de escaladare adaptivă

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Reîncărcarea la cald a catalogului de modele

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
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->