# Συνεδρία 6: Foundry Local – Μοντέλα ως εργαλεία

## Περίληψη

Αντιμετωπίστε τα μοντέλα ως συνθέσιμα εργαλεία μέσα σε ένα τοπικό επίπεδο λειτουργίας AI. Σε αυτήν τη συνεδρία θα δείτε πώς να συνδέετε πολλαπλές εξειδικευμένες κλήσεις SLM/και LLM, να δρομολογείτε επιλεκτικά εργασίες και να εκθέτετε μια ενοποιημένη επιφάνεια SDK στις εφαρμογές. Θα δημιουργήσετε έναν ελαφρύ δρομολογητή μοντέλων και σχεδιαστή εργασιών, θα τον ενσωματώσετε σε ένα σενάριο εφαρμογής και θα περιγράψετε τη διαδρομή κλιμάκωσης προς το Azure AI Foundry για φόρτους εργασίας παραγωγής.

## Μαθησιακοί στόχοι

- **Να αντιλαμβάνεστε** τα μοντέλα ως ατομικά εργαλεία με δηλωμένες δυνατότητες
- **Δρομολογήστε** τα αιτήματα βάσει πρόθεσης / και ευρετικής βαθμολόγησης
- **Συνδέστε** εξόδους σε εργασίες πολλαπλών βημάτων (αποσύνθεση → επίλυση → βελτίωση)
- **Ενσωματώστε** ένα ενοποιημένο API πελάτη για εφαρμογές επόμενου σταδίου
- **Κλιμακώστε** τη σχεδίαση στο cloud (με το ίδιο συμβόλαιο συμβατό με το OpenAI)

## Προαπαιτούμενα

- Ολοκλήρωση των συνεδριών 1–5
- Πολλαπλά τοπικά μοντέλα αποθηκευμένα στην cache (π.χ., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Απόσπασμα περιβάλλοντος πολλαπλών πλατφορμών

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

Απομακρυσμένη/πρόσβαση στην υπηρεσία VM από macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Ροή επίδειξης (30 λεπτά)

### 1. Δήλωση δυνατοτήτων εργαλείων (5 λεπτά)

Δημιουργία `samples/06-tools/models_catalog.py`:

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

### 2. Ανίχνευση πρόθεσης και δρομολόγηση (8 λεπτά)

Δημιουργία `samples/06-tools/router.py`:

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

### 3. Σύνδεση εργασιών πολλαπλών βημάτων (7 λεπτά)

Δημιουργία `samples/06-tools/pipeline.py`:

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

### 4. Αρχικό έργο: Προσαρμογή `06-models-as-tools` (5 λεπτά)

Βελτιώσεις:
- Προσθέστε υποστήριξη ροής token (προοδευτική ενημέρωση διεπαφής χρήστη)
- Προσθέστε βαθμολόγηση εμπιστοσύνης: λεξιλογική επικάλυψη ή κριτήρια αξιολόγησης prompt
- Εξαγωγή JSON ιχνηλάτησης (πρόθεση → μοντέλο → καθυστέρηση → χρήση token)
- Υλοποιήστε επαναχρησιμοποίηση της cache για επαναλαμβανόμενα υποβήματα

### 5. Διαδρομή κλιμάκωσης προς το Azure (5 λεπτά)

| Επίπεδο | Τοπικό (Foundry) | Cloud (Azure AI Foundry) | Στρατηγική μετάβασης |
|-------|-----------------|--------------------------|---------------------|
| Δρομολόγηση | Ευρετική Python | Ανθεκτική μικροϋπηρεσία | Μετατροπή σε κοντέινερ και ανάπτυξη API |
| Μοντέλα | Αποθηκευμένα στην cache SLM | Διαχειριζόμενες αναπτύξεις | Αντιστοίχιση τοπικών ονομάτων με αναγνωριστικά ανάπτυξης |
| Παρατηρησιμότητα | Στατιστικά CLI/χειροκίνητα | Κεντρική καταγραφή και μετρήσεις | Προσθέστε δομημένα συμβάντα ιχνηλάτησης |
| Ασφάλεια | Μόνο τοπικός κεντρικός υπολογιστής | Έλεγχος ταυτότητας Azure / δικτύωση | Εισαγωγή θησαυροφυλακίου κλειδιών για μυστικά |
| Κόστος | Πόροι συσκευής | Χρέωση βάσει κατανάλωσης | Προσθέστε δικλίδες προϋπολογισμού |

## Λίστα ελέγχου επικύρωσης

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Αναμένεται επιλογή μοντέλου βάσει πρόθεσης και τελική, βελτιωμένη έξοδος.

## Αντιμετώπιση προβλημάτων

| Πρόβλημα | Αιτία | Λύση |
|---------|-------|-----|
| Όλες οι εργασίες δρομολογούνται στο ίδιο μοντέλο | Ανεπαρκείς κανόνες | Εμπλουτίστε INTENT_RULES το σύνολο regex |
| Η διοχέτευση αποτυγχάνει στη μέση ενός βήματος | Δεν έχει φορτωθεί το μοντέλο | Εκτελέστε `foundry run <model>` |
| Χαμηλή συνοχή εξόδου | Δεν υπάρχει φάση βελτίωσης | Προσθέστε σύνοψη/και φάση επικύρωσης |

## Αναφορές

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Τεκμηρίωση Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Μοτίβα ποιότητας prompt: Δείτε τη συνεδρία 2

---

**Διάρκεια συνεδρίας**: 30 λεπτά  
**Δυσκολία**: Προχωρημένο

## Παράδειγμα σεναρίου και αντιστοίχιση εργαστηρίου

| Σενάρια εργαστηρίου / Σημειωματάρια | Σενάριο | Στόχος | Σύνολο δεδομένων / Πηγή καταλόγου |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Βοηθός προγραμματιστών που διαχειρίζεται prompt με μικτές προθέσεις (αναδιαμόρφωση, σύνοψη, ταξινόμηση) | Ευρετική δρομολόγηση πρόθεσης → ψευδώνυμο μοντέλου με χρήση token | Ενσωματωμένο `CATALOG` + regex `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Σχεδιασμός και βελτίωση πολλαπλών βημάτων για σύνθετη εργασία υποβοήθησης κώδικα | Αποσύνθεση → εξειδικευμένη εκτέλεση → βήμα σύνοψης και βελτίωσης | Ίδια `CATALOG`· τα βήματα προκύπτουν από την έξοδο του σχεδίου |

### Αφήγηση σεναρίου
Ένα εργαλείο παραγωγικότητας μηχανικών λαμβάνει ετερογενείς εργασίες: αναδιαμόρφωση κώδικα, σύνοψη αρχιτεκτονικών σημειώσεων, ταξινόμηση σχολίων. Για να ελαχιστοποιηθούν η καθυστέρηση και η χρήση πόρων, ένα μικρό μοντέλο γενικής χρήσης σχεδιάζει και συνοψίζει, ένα μοντέλο εξειδικευμένο στον κώδικα αναλαμβάνει την αναδιαμόρφωση και ένα ελαφρύ μοντέλο με δυνατότητα ταξινόμησης επισημαίνει τα σχόλια. Το σενάριο διοχέτευσης επιδεικνύει τη σύνδεση και τη βελτίωση, ενώ το σενάριο δρομολόγησης απομονώνει την προσαρμοστική δρομολόγηση μεμονωμένων prompt.

### Στιγμιότυπο καταλόγου
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Ενδεικτικά prompt δοκιμής
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Επέκταση ιχνηλάτησης (Προαιρετικό)
Προσθέστε γραμμές JSON ιχνηλάτησης ανά βήμα για `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Ευρετική κλιμάκωσης (Ιδέα)
Αν το σχέδιο περιέχει λέξεις-κλειδιά όπως «βελτιστοποίηση», «ασφάλεια» ή αν το μήκος του βήματος > υπερβαίνει τους 280 χαρακτήρες → κλιμάκωση σε μεγαλύτερο μοντέλο (π.χ., `gpt-oss-20b`) μόνο για αυτό το βήμα.

### Προαιρετικές βελτιώσεις

| Τομέας | Βελτίωση | Αξία | Υπόδειξη |
|------|-------------|-------|------|
| Προσωρινή αποθήκευση | Επαναχρησιμοποίηση αντικειμένων διαχειριστή και πελάτη | Μικρότερη καθυστέρηση, λιγότερη επιβάρυνση | Χρησιμοποιήστε `workshop_utils.get_client` |
| Μετρήσεις χρήσης | Καταγραφή token και καθυστέρησης ανά βήμα | Δημιουργία προφίλ και βελτιστοποίηση | Χρονομετρήστε κάθε δρομολογημένη κλήση· αποθηκεύστε την στη λίστα ιχνηλάτησης |
| Προσαρμοστική δρομολόγηση | Εμπιστοσύνη / συνυπολογισμός κόστους | Καλύτερη ισορροπία ποιότητας-κόστους | Προσθέστε βαθμολόγηση: αν το prompt > έχει N χαρακτήρες ή αντιστοιχεί σε regex τομέα → κλιμάκωση σε μεγαλύτερο μοντέλο |
| Δυναμικό μητρώο δυνατοτήτων | Επαναφόρτωση καταλόγου χωρίς διακοπή | Χωρίς επανεκκίνηση ή νέα ανάπτυξη | Φορτώστε `catalog.json` κατά τον χρόνο εκτέλεσης· παρακολουθήστε τη χρονική σήμανση του αρχείου |
| Στρατηγική εναλλακτικής λύσης | Ανθεκτικότητα σε αστοχίες | Υψηλότερη διαθεσιμότητα | Δοκιμάστε το κύριο → σε εξαίρεση, εναλλακτικό ψευδώνυμο |
| Διοχέτευση ροής | Έγκαιρη ανατροφοδότηση | Βελτίωση UX | Μεταδώστε σε ροή κάθε βήμα και αποθηκεύστε προσωρινά την είσοδο της τελικής βελτίωσης |
| Ενσωματώσεις διανυσμάτων πρόθεσης | Πιο λεπτομερής δρομολόγηση | Μεγαλύτερη ακρίβεια πρόθεσης | Ενσωματώστε το prompt, ομαδοποιήστε το και αντιστοιχίστε το κεντροειδές → δυνατότητα |
| Εξαγωγή ιχνηλάτησης | Ελέγξιμη αλυσίδα | Συμμόρφωση/αναφορές | Εκδώστε γραμμές JSON: βήμα, πρόθεση, μοντέλο, latency_ms, token |
| Προσομοίωση κόστους | Εκτίμηση πριν από το cloud | Σχεδιασμός προϋπολογισμού | Αντιστοιχίστε ενδεικτικό κόστος/ανά token για κάθε μοντέλο και συγκεντρωτικά ανά εργασία |
| Ντετερμινιστική λειτουργία | Αναπαραγωγιμότητα | Σταθερή συγκριτική αξιολόγηση | Περιβάλλον: `temperature=0`, σταθερός αριθμός βημάτων |

#### Παράδειγμα δομής ιχνηλάτησης

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Σχεδιάγραμμα προσαρμοστικής κλιμάκωσης

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Επαναφόρτωση καταλόγου μοντέλων χωρίς διακοπή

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
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->