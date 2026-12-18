# Δείγματα εργαστηρίου - Κάρτα γρήγορης αναφοράς

**Τελευταία ενημέρωση**: 8 Οκτωβρίου 2025

---

## 🚀 Γρήγορη εκκίνηση

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Επισκόπηση δειγμάτων

| Συνεδρία | Δείγμα | Σκοπός | Χρόνος |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Βασική συνομιλία + ροή δεδομένων | ~30 δευτ. |
| 02 | `rag_pipeline.py` | RAG με ενσωματώσεις | ~45 δευτ. |
| 02 | `rag_eval_ragas.py` | Αξιολόγηση RAG | ~60 δευτ. |
| 03 | `benchmark_oss_models.py` | Συγκριτική αξιολόγηση μοντέλων | ~2 λεπτά |
| 04 | `model_compare.py` | SLM έναντι LLM | ~45 δευτ. |
| 05 | `agents_orchestrator.py` | Σύστημα πολλών πρακτόρων | ~60 δευτ. |
| 06 | `models_router.py` | Δρομολόγηση πρόθεσης | ~45 δευτ. |
| 06 | `models_pipeline.py` | Αγωγός πολλών βημάτων | ~60 δευτ. |

---

## 🛠️ Μεταβλητές περιβάλλοντος

### Απαραίτητες
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Ειδικές για τη συνεδρία
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Επικύρωση και δοκιμές

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Αντιμετώπιση προβλημάτων

### Σφάλμα σύνδεσης
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Σφάλμα εισαγωγής
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Δεν βρέθηκε το μοντέλο
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Αργή απόδοση
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Συνήθη μοτίβα

### Βασική συνομιλία
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Λήψη προγράμματος-πελάτη
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Χειρισμός σφαλμάτων
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Ροή δεδομένων
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Επιλογή μοντέλου

| Μοντέλο | Μέγεθος | Κατάλληλο για | Ταχύτητα |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Γρήγορη ταξινόμηση | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Γρήγορη δημιουργία κώδικα | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Δημιουργική γραφή | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Κώδικας, αναδιαμόρφωση | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Γενική χρήση, σύνοψη | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Γενική χρήση, σύνοψη | ⚡⚡ |
| `qwen2.5-7b` | 7B | Σύνθετος συλλογισμός | ⚡ |

---

## 🔗 Πόροι

- **Τεκμηρίωση SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Σύντομη αναφορά**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Συμβουλές

1. **Αποθηκεύστε τα προγράμματα-πελάτες στην cache**: `workshop_utils` αποθηκεύει στην cache για εσάς
2. **Χρησιμοποιήστε μικρότερα μοντέλα**: Ξεκινήστε με `qwen3-0.6b` για δοκιμές
3. **Ενεργοποιήστε τα στατιστικά χρήσης**: Ορίστε `SHOW_USAGE=1` για παρακολούθηση των token
4. **Μαζική επεξεργασία**: Επεξεργαστείτε διαδοχικά πολλές προτροπές
5. **Μειώστε max_tokens**: Μειώνει τον λανθάνοντα χρόνο για γρήγορες απαντήσεις

---

## 🎯 Ροές εργασιών δειγμάτων

### Δοκιμάστε τα πάντα
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Συγκριτική αξιολόγηση μοντέλων
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Αγωγός RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Σύστημα πολλών πρακτόρων
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Γρήγορη βοήθεια**: Εκτελέστε οποιοδήποτε δείγμα με `--help` από τον κατάλογο `samples` ή δείτε το docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Όλα τα δείγματα ενημερώθηκαν τον Οκτώβριο του 2025 με τις βέλτιστες πρακτικές του Foundry Local SDK ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->