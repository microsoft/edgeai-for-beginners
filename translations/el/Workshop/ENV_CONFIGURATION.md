# Οδηγός διαμόρφωσης περιβάλλοντος

## Επισκόπηση

Τα δείγματα του Workshop χρησιμοποιούν μεταβλητές περιβάλλοντος για τη διαμόρφωση, οι οποίες συγκεντρώνονται στο `.env` αρχείο στη ρίζα του αποθετηρίου. Αυτό επιτρέπει την εύκολη προσαρμογή χωρίς τροποποίηση κώδικα.

## Γρήγορη εκκίνηση

### 1. Επαλήθευση προαπαιτούμενων

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Διαμόρφωση περιβάλλοντος

Το `.env` αρχείο έχει ήδη διαμορφωθεί με κατάλληλες προεπιλεγμένες τιμές. Οι περισσότεροι χρήστες δεν χρειάζεται να αλλάξουν τίποτα.

**Προαιρετικά**: Ελέγξτε και προσαρμόστε τις ρυθμίσεις:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Εφαρμογή διαμόρφωσης

**Για σενάρια Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Για σημειωματάρια:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Αναφορά μεταβλητών περιβάλλοντος

### Βασική διαμόρφωση

| Μεταβλητή | Προεπιλογή | Περιγραφή |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Προεπιλεγμένο μοντέλο για τα δείγματα |
| `FOUNDRY_LOCAL_ENDPOINT` | (κενό) | Σύνδεση σε υπάρχουσα υπηρεσία συμβατή με OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Προαιρετικό URL σύνδεσης της τοπικής υπηρεσίας ιστού SDK |
| `PYTHONPATH` | Διαδρομές Workshop | Διαδρομή αναζήτησης μονάδων Python |

**Πότε να οριστεί FOUNDRY_LOCAL_ENDPOINT:**
- Απομακρυσμένη παρουσία Foundry Local
- Χρησιμοποιήστε HTTPS για κεντρικούς υπολογιστές που δεν είναι loopback· το HTTP γίνεται δεκτό μόνο για localhost ή διεύθυνση IP loopback.

**Παράδειγμα:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Μεταβλητές ανά συνεδρία

#### Συνεδρία 02: Αγωγός RAG
| Μεταβλητή | Προεπιλογή | Σκοπός |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Μοντέλο ενσωμάτωσης |
| `RAG_QUESTION` | Προρυθμισμένο | Ερώτηση δοκιμής |

#### Συνεδρία 03: Συγκριτική αξιολόγηση
| Μεταβλητή | Προεπιλογή | Σκοπός |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Μοντέλα προς αξιολόγηση |
| `BENCH_ROUNDS` | `3` | Επαναλήψεις ανά μοντέλο |
| `BENCH_PROMPT` | Προρυθμισμένο | Ερώτημα δοκιμής |
| `BENCH_STREAM` | `0` | Μέτρηση καθυστέρησης πρώτου token |

#### Συνεδρία 04: Σύγκριση μοντέλων
| Μεταβλητή | Προεπιλογή | Σκοπός |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Μικρό γλωσσικό μοντέλο |
| `LLM_ALIAS` | `qwen2.5-7b` | Μεγάλο γλωσσικό μοντέλο |
| `COMPARE_PROMPT` | Προρυθμισμένο | Ερώτημα σύγκρισης |
| `COMPARE_RETRIES` | `2` | Προσπάθειες επανάληψης |

#### Συνεδρία 05: Ενορχήστρωση πολλαπλών πρακτόρων
| Μεταβλητή | Προεπιλογή | Σκοπός |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Μοντέλο πράκτορα ερευνητή |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Μοντέλο πράκτορα επιμελητή |
| `AGENT_QUESTION` | Προρυθμισμένο | Ερώτηση δοκιμής |

### Διαμόρφωση αξιοπιστίας

| Μεταβλητή | Προεπιλογή | Σκοπός |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Εκτύπωση χρήσης token |
| `RETRY_ON_FAIL` | `1` | Ενεργοποίηση λογικής επανάληψης |
| `RETRY_BACKOFF` | `1.0` | Καθυστέρηση επανάληψης (δευτερόλεπτα) |

## Συνήθεις διαμορφώσεις

### Ρύθμιση ανάπτυξης (Γρήγορη επανάληψη)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Ρύθμιση παραγωγής (Έμφαση στην ποιότητα)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Ρύθμιση συγκριτικής αξιολόγησης
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Εξειδίκευση πολλαπλών πρακτόρων
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Απομακρυσμένη ανάπτυξη
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Προτεινόμενα μοντέλα

### Ανά περίπτωση χρήσης

**Γενικής χρήσης:**
- `phi-4-mini` - Ισορροπημένη ποιότητα και ταχύτητα

**Γρήγορες απαντήσεις:**
- `qwen2.5-0.5b` - Πολύ γρήγορο, κατάλληλο για ταξινόμηση
- `phi-4-mini` - Γρήγορο με καλή ποιότητα

**Υψηλή ποιότητα:**
- `qwen2.5-7b` - Κορυφαία ποιότητα, με μεγαλύτερη χρήση πόρων
- `phi-4-mini` - Καλή ποιότητα, με λιγότερους πόρους

**Δημιουργία κώδικα:**
- `qwen2.5-coder-0.5b` - Εξειδικευμένο για κώδικα
- `phi-4-mini` - Προγραμματισμός γενικής χρήσης

### Ανάλογα με τη διαθεσιμότητα πόρων

**Περιορισμένοι πόροι (< 8GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Μέτριοι πόροι (8-16GB RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Άφθονοι πόροι (16GB+ RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Σύνθετη διαμόρφωση

### Προσαρμοσμένα τελικά σημεία

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Θερμοκρασία και δειγματοληψία (Παράκαμψη στον κώδικα)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Υβριδική ρύθμιση Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Τα δείγματα Azure cloud χρησιμοποιούν το API Foundry Models v1 γενικής διαθεσιμότητας στη διεύθυνση
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`· δεν απαιτείται ρύθμιση `api-version` με ημερομηνία.
Δείτε τον [κύκλο ζωής του API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Αντιμετώπιση προβλημάτων

### Δεν φορτώνονται οι μεταβλητές περιβάλλοντος

**Συμπτώματα:**
- Τα σενάρια χρησιμοποιούν λάθος μοντέλα
- Σφάλματα σύνδεσης
- Οι μεταβλητές δεν αναγνωρίζονται

**Λύσεις:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Προβλήματα σύνδεσης υπηρεσίας

**Συμπτώματα:**
- Σφάλματα «Η σύνδεση απορρίφθηκε»
- «Η υπηρεσία δεν είναι διαθέσιμη»
- Σφάλματα χρονικού ορίου

**Λύσεις:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Το μοντέλο δεν βρέθηκε

**Συμπτώματα:**
- Σφάλματα «Το μοντέλο δεν βρέθηκε»
- «Το ψευδώνυμο δεν αναγνωρίζεται»

**Λύσεις:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Σφάλματα εισαγωγής

**Συμπτώματα:**
- Σφάλματα «Η μονάδα δεν βρέθηκε»

**Λύσεις:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Δοκιμή διαμόρφωσης

### Επαλήθευση φόρτωσης περιβάλλοντος

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Δοκιμή σύνδεσης Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Βέλτιστες πρακτικές ασφάλειας

### 1. Μην υποβάλλετε ποτέ μυστικά στοιχεία στο αποθετήριο

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Χρησιμοποιείτε ξεχωριστά αρχεία .env

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Ανανεώνετε τα κλειδιά API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Χρησιμοποιείτε διαμόρφωση ανά περιβάλλον

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Τεκμηρίωση SDK

- **Κύριο αποθετήριο**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Τεκμηρίωση API**: Ελέγξτε το αποθετήριο SDK για την πιο πρόσφατη έκδοση

## Πρόσθετοι πόροι

- `QUICK_START.md` - Οδηγός έναρξης
- `Workshop/samples/*/README.md` - Οδηγοί για συγκεκριμένα δείγματα

---

**Τελευταία ενημέρωση**: 2025-01-08  
**Έκδοση**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->