# Οδηγός γρήγορης εκκίνησης του Workshop

## Προαπαιτούμενα

### 1. Εγκαταστήστε το Foundry Local

Ακολουθήστε τον επίσημο οδηγό εγκατάστασης:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Εγκαταστήστε τις εξαρτήσεις Python

Από τον κατάλογο Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Εκτέλεση δειγμάτων του Workshop

### Συνεδρία 01: Βασική συνομιλία

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Μεταβλητές περιβάλλοντος:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Συνεδρία 02: Ροή RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Μεταβλητές περιβάλλοντος:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Συνεδρία 02: Αξιολόγηση RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Σημείωση**: Απαιτεί την εγκατάσταση πρόσθετων εξαρτήσεων μέσω `requirements.txt`

### Συνεδρία 03: Συγκριτική αξιολόγηση

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Μεταβλητές περιβάλλοντος:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Έξοδος**: JSON με μετρήσεις καθυστέρησης, διεκπεραιωτικής ικανότητας και χρόνου έως το πρώτο διακριτικό

### Συνεδρία 04: Σύγκριση μοντέλων

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Μεταβλητές περιβάλλοντος:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Συνεδρία 05: Ενορχήστρωση πολλαπλών πρακτόρων

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Μεταβλητές περιβάλλοντος:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Συνεδρία 06: Δρομολογητής μοντέλων

```bash
cd Workshop/samples
python -m session06.models_router
```

**Ελέγχει τη λογική δρομολόγησης** με πολλαπλές προθέσεις (κώδικας, σύνοψη, ταξινόμηση)

### Συνεδρία 06: Ροή εργασιών

```bash
python -m session06.models_pipeline
```

**Σύνθετη ροή εργασιών πολλών βημάτων** με σχεδιασμό, εκτέλεση και βελτίωση

## Σενάρια

### Εξαγωγή αναφοράς συγκριτικής αξιολόγησης

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Έξοδος**: Πίνακας Markdown + μετρήσεις JSON

### Μοτίβα CLI για έλεγχο Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Σκοπός**: Εντοπισμός παρωχημένων μοτίβων CLI στην τεκμηρίωση

## Δοκιμές

### Δοκιμές βασικής λειτουργίας

```bash
cd Workshop
python -m tests.smoke
```

**Δοκιμάζει**: τη βασική λειτουργικότητα βασικών δειγμάτων

## Αντιμετώπιση προβλημάτων

### Η υπηρεσία δεν εκτελείται

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Σφάλματα εισαγωγής μονάδων

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Σφάλματα σύνδεσης

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Το μοντέλο δεν βρέθηκε

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Αναφορά μεταβλητών περιβάλλοντος

### Βασικές ρυθμίσεις
| Μεταβλητή | Προεπιλογή | Περιγραφή |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Ποικίλλει | Ψευδώνυμο μοντέλου προς χρήση |
| `FOUNDRY_LOCAL_ENDPOINT` | (κενό) | Σύνδεση σε υπάρχουσα υπηρεσία συμβατή με OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Προαιρετικό URL σύνδεσης υπηρεσίας τοπικού SDK |
| `SHOW_USAGE` | `0` | Εμφάνιση στατιστικών χρήσης διακριτικών |
| `RETRY_ON_FAIL` | `1` | Ενεργοποίηση λογικής επανάληψης |
| `RETRY_BACKOFF` | `1.0` | Αρχική καθυστέρηση επανάληψης (δευτερόλεπτα) |

### Ειδικά για κάθε συνεδρία
| Μεταβλητή | Προεπιλογή | Περιγραφή |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Μοντέλο ενσωμάτωσης |
| `RAG_QUESTION` | Δείτε το δείγμα | Ερώτηση δοκιμής RAG |
| `BENCH_MODELS` | Ποικίλλει | Μοντέλα διαχωρισμένα με κόμματα |
| `BENCH_ROUNDS` | `3` | Επαναλήψεις συγκριτικής αξιολόγησης |
| `BENCH_PROMPT` | Δείτε το δείγμα | Προτροπή συγκριτικής αξιολόγησης |
| `BENCH_STREAM` | `0` | Μέτρηση καθυστέρησης έως το πρώτο διακριτικό |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Μοντέλο κύριου πράκτορα |
| `AGENT_MODEL_EDITOR` | Κύριο | Μοντέλο πράκτορα επεξεργασίας |
| `SLM_ALIAS` | `qwen3-0.6b` | Μικρό γλωσσικό μοντέλο |
| `LLM_ALIAS` | `qwen2.5-7b` | Μεγάλο γλωσσικό μοντέλο |
| `COMPARE_PROMPT` | Δείτε το δείγμα | Προτροπή σύγκρισης |

## Προτεινόμενα μοντέλα

### Ανάπτυξη και δοκιμές
- **qwen3-0.6b** - Μικρή επιλογή εκκίνησης με δυνατότητα εκτέλεσης σε CPU
- **phi-4-mini** - Ισορροπημένη ποιότητα και ταχύτητα
- **qwen2.5-0.5b** - Πολύ γρήγορο για ταξινόμηση
- **qwen3-1.7b** - Μεγαλύτερη επιλογή Qwen 3

### Σενάρια παραγωγής
- **phi-4-mini** - Γενικής χρήσης
- **qwen2.5-coder-0.5b** - Δημιουργία κώδικα
- **qwen2.5-7b** - Απαντήσεις υψηλής ποιότητας

## Τεκμηρίωση SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Λήψη βοήθειας

1. Ελέγξτε την κατάσταση της υπηρεσίας: `foundry server status`
2. Προβολή αρχείων καταγραφής: Ελέγξτε τα αρχεία καταγραφής της υπηρεσίας Foundry Local
3. Ελέγξτε την τεκμηρίωση SDK: https://github.com/microsoft/Foundry-Local
4. Εξετάστε τον ενδεικτικό κώδικα: Όλα τα δείγματα έχουν λεπτομερή docstring

## Επόμενα βήματα

1. Ολοκληρώστε όλες τις συνεδρίες του Workshop με τη σειρά
2. Πειραματιστείτε με διαφορετικά μοντέλα
3. Τροποποιήστε τα δείγματα για τις δικές σας περιπτώσεις χρήσης

---

**Τελευταία ενημέρωση**: 2025-01-08  
**Έκδοση Workshop**: Τελευταία  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->