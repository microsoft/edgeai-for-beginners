# Σημειωματάρια Workshop - Οδηγός γρήγορης εκκίνησης

## Πίνακας περιεχομένων

- [Προαπαιτούμενα](#prerequisites)
- [Αρχική ρύθμιση](#initial-setup)
- [Συνεδρία 04: Σύγκριση μοντέλων](#session-04-model-comparison)
- [Συνεδρία 05: Ενορχηστρωτής πολλαπλών πρακτόρων](#session-05-multi-agent-orchestrator)
- [Συνεδρία 06: Δρομολόγηση μοντέλων βάσει πρόθεσης](#session-06-intent-based-model-routing)
- [Μεταβλητές περιβάλλοντος](#environment-variables)
- [Συνήθεις εντολές](#common-commands)

---

## Προαπαιτούμενα

### 1. Εγκατάσταση του Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Επαλήθευση εγκατάστασης:**
```bash
foundry --version
```

### 2. Εγκατάσταση εξαρτήσεων Python

```bash
cd Workshop
pip install -r requirements.txt
```

Ή εγκαταστήστε τα μεμονωμένα:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Αρχική ρύθμιση

### Εκκίνηση της υπηρεσίας Foundry Local

**Απαιτείται πριν από την εκτέλεση οποιουδήποτε σημειωματαρίου:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Αναμενόμενη έξοδος:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Λήψη και φόρτωση μοντέλων

Τα σημειωματάρια χρησιμοποιούν από προεπιλογή αυτά τα μοντέλα:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Επαλήθευση ρύθμισης

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Συνεδρία 04: Σύγκριση μοντέλων

### Σκοπός
Σύγκριση επιδόσεων μεταξύ μικρών γλωσσικών μοντέλων (SLM) και μεγάλων γλωσσικών μοντέλων (LLM).

### Γρήγορη ρύθμιση

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Εκτέλεση του σημειωματαρίου

1. **Ανοίξτε το** `session04_model_compare.ipynb` στο VS Code ή στο Jupyter
2. **Επανεκκίνηση πυρήνα** (Πυρήνας → Επανεκκίνηση πυρήνα)
3. **Εκτέλεση όλων των κελιών** με τη σειρά

### Βασικές ρυθμίσεις

**Προεπιλεγμένα μοντέλα:**
- **SLM:** `phi-4-mini` (~4 GB RAM, ταχύτερο)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, βελτιστοποιημένο για μνήμη)

**Μεταβλητές περιβάλλοντος (προαιρετικό):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Αναμενόμενη έξοδος

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Προσαρμογή

**Χρήση διαφορετικών μοντέλων:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Προσαρμοσμένη προτροπή:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Λίστα ελέγχου επικύρωσης

- [ ] Το κελί 12 εμφανίζει τα σωστά μοντέλα (phi-4-mini, qwen2.5-1.5b)
- [ ] Το κελί 12 εμφανίζει το σωστό τελικό σημείο (θύρα <port>)
- [ ] Ο διαγνωστικός έλεγχος του κελιού 16 επιτυγχάνει (✅ Η υπηρεσία εκτελείται)
- [ ] Ο προκαταρκτικός έλεγχος του κελιού 20 επιτυγχάνει (και τα δύο μοντέλα είναι εντάξει)
- [ ] Η σύγκριση του κελιού 22 ολοκληρώνεται με τιμές καθυστέρησης
- [ ] Η επικύρωση του κελιού 24 εμφανίζει 🎉 ΟΛΟΙ ΟΙ ΕΛΕΓΧΟΙ ΕΠΙΤΥΧΗΚΑΝ!

### Εκτίμηση χρόνου
- **Πρώτη εκτέλεση:** 5-10 λεπτά (συμπεριλαμβανομένης της λήψης μοντέλων)
- **Επόμενες εκτελέσεις:** 1-2 λεπτά

---

## Συνεδρία 05: Ενορχηστρωτής πολλαπλών πρακτόρων

### Σκοπός
Επίδειξη συνεργασίας πολλαπλών πρακτόρων με χρήση του Foundry Local SDK - οι πράκτορες συνεργάζονται για να παράγουν βελτιωμένα αποτελέσματα.

### Γρήγορη ρύθμιση

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Εκτέλεση του σημειωματαρίου

1. **Ανοίξτε το** `session05_agents_orchestrator.ipynb`
2. **Επανεκκίνηση πυρήνα**
3. **Εκτέλεση όλων των κελιών** με τη σειρά

### Βασικές ρυθμίσεις

**Προεπιλεγμένη ρύθμιση (Ίδιο μοντέλο και για τους δύο πράκτορες):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Προηγμένη ρύθμιση (Διαφορετικά μοντέλα):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Αρχιτεκτονική

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Αναμενόμενη έξοδος

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Επεκτάσεις

**Προσθήκη περισσότερων πρακτόρων:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Δοκιμές δέσμης:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Εκτίμηση χρόνου
- **Πρώτη εκτέλεση:** 3-5 λεπτά
- **Επόμενες εκτελέσεις:** 1-2 λεπτά ανά ερώτηση

---

## Συνεδρία 06: Δρομολόγηση μοντέλων βάσει πρόθεσης

### Σκοπός
Έξυπνη δρομολόγηση προτροπών σε εξειδικευμένα μοντέλα, με βάση την πρόθεση που ανιχνεύεται.

### Γρήγορη ρύθμιση

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Σημείωση:** Η Συνεδρία 06 χρησιμοποιεί από προεπιλογή μοντέλα CPU για μέγιστη συμβατότητα.

### Εκτέλεση του σημειωματαρίου

1. **Ανοίξτε το** `session06_models_router.ipynb`
2. **Επανεκκίνηση πυρήνα**
3. **Εκτέλεση όλων των κελιών** με τη σειρά

### Βασικές ρυθμίσεις

**Προεπιλεγμένος κατάλογος (Μοντέλα CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Εναλλακτική (Μοντέλα GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Ανίχνευση πρόθεσης

Ο δρομολογητής χρησιμοποιεί μοτίβα regex για να ανιχνεύει την πρόθεση:

| Πρόθεση | Παραδείγματα μοτίβων | Δρομολογείται σε |
|--------|-----------------|-----------|
| `code` | «refactor», «implement function» | phi-3.5-mini |
| `classification` | «categorize», «classify this» | qwen2.5-0.5b |
| `summarize` | «summarize», «tl;dr» | qwen3-0.6b |
| `general` | Οτιδήποτε άλλο | qwen3-0.6b |

### Αναμενόμενη έξοδος

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Προσαρμογή

**Προσθήκη προσαρμοσμένης πρόθεσης:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Ενεργοποίηση παρακολούθησης διακριτικών:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Μετάβαση σε μοντέλα GPU

Αν διαθέτετε VRAM 8 GB ή περισσότερη:

1. Στο **Κελί #6**, σχολιάστε τον κατάλογο CPU
2. Αφαιρέστε τον σχολιασμό από τον κατάλογο GPU
3. Φορτώστε τα μοντέλα GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Επανεκκινήστε τον πυρήνα και εκτελέστε ξανά το σημειωματάριο

### Εκτίμηση χρόνου
- **Πρώτη εκτέλεση:** 5-10 λεπτά (φόρτωση μοντέλων)
- **Επόμενες εκτελέσεις:** 30-60 δευτερόλεπτα ανά δοκιμή

---

## Μεταβλητές περιβάλλοντος

### Καθολική ρύθμιση

Ορίστε τις πριν από την εκκίνηση του Jupyter/VS Code:

**Windows (Γραμμή εντολών):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Ρύθμιση μέσα στο σημειωματάριο

Ορίστε τις στην αρχή οποιουδήποτε σημειωματαρίου:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Συνήθεις εντολές

### Διαχείριση υπηρεσίας

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Διαχείριση μοντέλων

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Δοκιμή τελικών σημείων

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Διαγνωστικές εντολές

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Βέλτιστες πρακτικές

### Πριν ξεκινήσετε οποιοδήποτε σημειωματάριο

1. **Ελέγξτε ότι η υπηρεσία εκτελείται:**
   ```bash
   foundry server status
   ```

2. **Επαληθεύστε ότι έχουν φορτωθεί τα μοντέλα:**
   ```bash
   foundry model list
   ```

3. **Επανεκκινήστε τον πυρήνα του σημειωματαρίου** αν το εκτελείτε ξανά

4. **Εκκαθαρίστε όλες τις εξόδους** για καθαρή εκτέλεση

### Διαχείριση πόρων

1. **Χρησιμοποιείτε μοντέλα CPU από προεπιλογή** για συμβατότητα
2. **Μεταβείτε σε μοντέλα GPU** μόνο αν διαθέτετε VRAM 8 GB ή περισσότερη
3. **Κλείστε άλλες εφαρμογές GPU** πριν από την εκτέλεση
4. **Διατηρείτε την υπηρεσία σε λειτουργία** μεταξύ των συνεδριών σημειωματαρίου
5. **Παρακολουθείτε τη χρήση πόρων** με τη Διαχείριση Εργασιών / nvidia-smi

### Αντιμετώπιση προβλημάτων

1. **Ελέγχετε πάντα πρώτα την υπηρεσία** πριν από τον εντοπισμό σφαλμάτων στον κώδικα
2. **Επανεκκινήστε τον πυρήνα** αν δείτε παρωχημένες ρυθμίσεις
3. **Εκτελέστε ξανά τα διαγνωστικά κελιά** μετά από κάθε αλλαγή
4. **Ελέγξτε τα ονόματα των μοντέλων** ώστε να αντιστοιχούν σε όσα έχουν φορτωθεί
5. **Επαληθεύστε τη θύρα του τελικού σημείου** ώστε να αντιστοιχεί στην κατάσταση της υπηρεσίας

---

## Γρήγορη αναφορά: Ψευδώνυμα μοντέλων

### Συνήθη μοντέλα

| Ψευδώνυμο | Μέγεθος | Κατάλληλο για | RAM/VRAM | Παραλλαγές |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Γενική συνομιλία, σύνοψη | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Παραγωγή κώδικα, αναδιαμόρφωση | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Γενικές εργασίες, αποδοτικό | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Γρήγορο, χαμηλή χρήση πόρων | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Ταξινόμηση, ελάχιστη χρήση πόρων | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Ονομασία παραλλαγών

- **Βασικό όνομα** (π.χ., `phi-4-mini`): Επιλέγει αυτόματα την καταλληλότερη παραλλαγή για το υλικό σας
- **`-cpu`**: Βελτιστοποιημένο για CPU, λειτουργεί παντού
- **`-cuda-gpu`**: Βελτιστοποιημένο για NVIDIA GPU, απαιτεί VRAM 8 GB ή περισσότερη
- **`-npu`**: Βελτιστοποιημένο για Qualcomm NPU, απαιτεί προγράμματα οδήγησης NPU

**Σύσταση:** Χρησιμοποιήστε τα βασικά ονόματα (χωρίς επίθημα) και αφήστε το Foundry Local να επιλέξει αυτόματα την καταλληλότερη παραλλαγή.

---

## Ενδείξεις επιτυχίας

Είστε έτοιμοι όταν δείτε:

✅ `foundry server status` εμφανίζει «running»
✅ `foundry model list` εμφανίζει τα απαιτούμενα μοντέλα
✅ Η υπηρεσία είναι προσβάσιμη στο σωστό τελικό σημείο
✅ Ο έλεγχος εύρυθμης λειτουργίας επιστρέφει 200 OK
✅ Τα διαγνωστικά κελιά του σημειωματαρίου επιτυγχάνουν
✅ Δεν υπάρχουν σφάλματα σύνδεσης στην έξοδο

---

## Λήψη βοήθειας

### Τεκμηρίωση
- **Κύριο αποθετήριο**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Αναφορά CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Αντιμετώπιση προβλημάτων**: Δείτε το `troubleshooting.md` σε αυτόν τον κατάλογο

### Ζητήματα στο GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Τελευταία ενημέρωση:** 8 Οκτωβρίου 2025
**Έκδοση:** Σημειωματάρια Workshop 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->