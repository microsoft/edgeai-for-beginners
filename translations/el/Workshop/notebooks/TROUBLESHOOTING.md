# Σημειωματάρια Workshop - Οδηγός αντιμετώπισης προβλημάτων

## Πίνακας περιεχομένων

- [Συνήθη προβλήματα και λύσεις](#common-issues-and-solutions)
- [Ειδικά προβλήματα της συνεδρίας 04](#session-04-specific-issues)
- [Ειδικά προβλήματα της συνεδρίας 05](#session-05-specific-issues)
- [Ειδικά προβλήματα της συνεδρίας 06](#session-06-specific-issues)
- [Προβλήματα ανάλογα με το υλικό](#hardware-specific-issues)
- [Διαγνωστικές εντολές](#diagnostic-commands)
- [Λήψη βοήθειας](#getting-help)

---

## Συνήθη προβλήματα και λύσεις

### 🔴 Ανεπαρκής μνήμη CUDA

**Μήνυμα σφάλματος:**
```
CUDA failure 2: out of memory
```

**Βασική αιτία:** Η GPU δεν διαθέτει αρκετή VRAM για τη φόρτωση του μοντέλου.

**Λύσεις:**

#### Επιλογή 1: Χρήση εκδόσεων για CPU (Συνιστάται)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Επιλογή 2: Χρήση μικρότερων μοντέλων στην GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Επιλογή 3: Εκκαθάριση της μνήμης GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Επιλογή 4: Αύξηση της μνήμης GPU (αν είναι δυνατό)
- Κλείστε καρτέλες του προγράμματος περιήγησης, προγράμματα επεξεργασίας βίντεο ή άλλες εφαρμογές GPU
- Μειώστε τα οπτικά εφέ των Windows
- Χρησιμοποιήστε αποκλειστική GPU, αν διαθέτετε ενσωματωμένη και αποκλειστική

---

### 🔴 APIConnectionError: Σφάλμα σύνδεσης

**Μήνυμα σφάλματος:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Βασική αιτία:** Η υπηρεσία Foundry Local δεν εκτελείται ή δεν είναι προσβάσιμη.

**Λύσεις:**

#### Βήμα 1: Έλεγχος κατάστασης υπηρεσίας
```bash
foundry server status
```

#### Βήμα 2: Εκκίνηση της υπηρεσίας, αν έχει διακοπεί
```bash
foundry server start
```

#### Βήμα 3: Επαλήθευση του endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Βήμα 4: Φόρτωση των απαιτούμενων μοντέλων
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Βήμα 5: Επανεκκίνηση του πυρήνα του notebook
Αφού εκκινήσετε την υπηρεσία και φορτώσετε τα μοντέλα, επανεκκινήστε τον πυρήνα του notebook και εκτελέστε ξανά όλα τα κελιά.

---

### 🔴 Το μοντέλο δεν βρέθηκε στον κατάλογο

**Μήνυμα σφάλματος:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Βασική αιτία:** Το μοντέλο δεν έχει ληφθεί ή φορτωθεί στο Foundry Local.

**Λύσεις:**

#### Επιλογή 1: Λήψη και φόρτωση μοντέλων
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Επιλογή 2: Χρήση λειτουργίας αυτόματης επιλογής
Ενημερώστε το CATALOG ώστε να χρησιμοποιεί ονόματα βασικών μοντέλων (χωρίς `-cpu` επίθημα):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Το Foundry Local SDK θα επιλέξει αυτόματα την καταλληλότερη παραλλαγή (CPU, GPU ή NPU) για το υλικό σας.

---

### 🔴 HttpResponseError: 500 - Αποτυχία φόρτωσης μοντέλου

**Μήνυμα σφάλματος:**
```
HttpResponseError: 500 - Failed loading model
```

**Βασική αιτία:** Το αρχείο του μοντέλου είναι κατεστραμμένο ή ασύμβατο με το υλικό.

**Λύσεις:**

#### Κατεβάστε ξανά το μοντέλο
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Χρησιμοποιήστε διαφορετική παραλλαγή
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Δεν βρέθηκε μονάδα

**Μήνυμα σφάλματος:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Βασική αιτία:** Το πακέτο foundry-local-sdk δεν είναι εγκατεστημένο.

**Λύσεις:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Αργό πρώτο αίτημα

**Σύμπτωμα:** Η πρώτη ολοκλήρωση διαρκεί πάνω από 30 δευτερόλεπτα, ενώ τα επόμενα αιτήματα είναι γρήγορα.

**Βασική αιτία:** Αυτή είναι φυσιολογική συμπεριφορά — η υπηρεσία φορτώνει το μοντέλο στη μνήμη κατά το πρώτο αίτημα.

**Λύσεις:**

#### Προφόρτωση μοντέλων
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Διατηρήστε την υπηρεσία σε λειτουργία
```bash
# Start service manually and leave it running
foundry server start
```

---

## Ειδικά προβλήματα της συνεδρίας 04

### Εσφαλμένη ρύθμιση θύρας

**Πρόβλημα:** Το notebook χρησιμοποιεί παρωχημένο ή εσφαλμένο endpoint.

**Λύση:**

1. Ελέγξτε ποιο endpoint χρησιμοποιεί το Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Ενημερώστε το κελί 10 του notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Επανεκκινήστε τον πυρήνα και εκτελέστε ξανά τα κελιά 6, 8, 10, 12, 16, 20, 22

---

### Εσφαλμένη επιλογή μοντέλου

**Πρόβλημα:** Το notebook εμφανίζει gpt-oss-20b ή qwen2.5-7b αντί για qwen2.5-1.5b

**Λύση:**

1. Επανεκκινήστε τον πυρήνα του notebook (διαγράφει την παλιά κατάσταση μεταβλητών)
2. Εκτελέστε ξανά το κελί 10 (Ορίστε ψευδώνυμα μοντέλων)
3. Εκτελέστε ξανά το κελί 12 (Εμφάνιση ρύθμισης)
4. **Επαληθεύστε:** Το κελί 12 πρέπει να εμφανίζει `LLM Model: qwen2.5-1.5b`

---

### Αποτυχία διαγνωστικού κελιού

**Πρόβλημα:** Το κελί 16 εμφανίζει «❌ Δεν βρέθηκε η υπηρεσία Foundry Local!"

**Λύση:**

1. Επαληθεύστε ότι η υπηρεσία εκτελείται:
```bash
foundry server status
```

2. Δοκιμάστε χειροκίνητα το endpoint:
```bash
curl http://localhost:<port>/v1/models
```

3. Αν το curl λειτουργεί αλλά το notebook όχι:
   - Επανεκκινήστε τον πυρήνα του notebook
   - Εκτελέστε ξανά τα κελιά με τη σειρά: 6, 8, 10, 12, 14, 16

4. Αν το curl αποτύχει:
   - Εκκινήστε την υπηρεσία: `foundry server start`
   - Φορτώστε τα μοντέλα: `foundry run phi-4-mini` και `foundry run qwen2.5-1.5b`

---

### Αποτυχία ελέγχου πριν από την εκτέλεση

**Πρόβλημα:** Το κελί 20 εμφανίζει σφάλματα σύνδεσης, παρόλο που ο διαγνωστικός έλεγχος ήταν επιτυχής

**Λύση:**

1. Ελέγξτε αν έχουν φορτωθεί τα μοντέλα:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Αν λείπουν μοντέλα:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Εκτελέστε ξανά το κελί 20 αφού φορτωθούν τα μοντέλα

---

### Η σύγκριση αποτυγχάνει με τιμές None

**Πρόβλημα:** Το κελί 22 ολοκληρώνεται, αλλά εμφανίζει την καθυστέρηση ως None

**Λύση:**

1. Βεβαιωθείτε πρώτα ότι ο προκαταρκτικός έλεγχος ήταν επιτυχής (Κελί 20)
2. Εκτελέστε ξανά το κελί 22 — τα μοντέλα ίσως χρειαστεί να προθερμανθούν κατά το πρώτο αίτημα
3. Επαληθεύστε ότι έχουν φορτωθεί και τα δύο μοντέλα: `foundry model list`

---

## Ειδικά προβλήματα της συνεδρίας 05

### Ο agent χρησιμοποιεί λάθος μοντέλο

**Πρόβλημα:** Ο agent δεν χρησιμοποιεί το αναμενόμενο μοντέλο

**Λύση:**

Επαληθεύστε τη ρύθμιση:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Επανεκκινήστε τον πυρήνα αν τα μοντέλα δεν είναι σωστά.

---

### Υπερχείλιση του πλαισίου μνήμης

**Πρόβλημα:** Οι απαντήσεις του agent υποβαθμίζονται με την πάροδο του χρόνου

**Λύση:** Αυτό αντιμετωπίζεται ήδη αυτόματα — οι agents διατηρούν στη μνήμη μόνο τα 6 πιο πρόσφατα μηνύματα.

---

## Ειδικά προβλήματα της συνεδρίας 06

### Σύγχυση μεταξύ μοντέλων CPU και GPU

**Πρόβλημα:** Εμφάνιση σφαλμάτων CUDA κατά τη χρήση της προεπιλεγμένης ρύθμισης

**Λύση:** Η προεπιλεγμένη ρύθμιση χρησιμοποιεί πλέον μοντέλα CPU. Αν δείτε σφάλματα CUDA:

1. Βεβαιωθείτε ότι χρησιμοποιείτε τον προεπιλεγμένο κατάλογο CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Επανεκκινήστε τον πυρήνα και εκτελέστε ξανά όλα τα κελιά

---

### Δεν λειτουργεί ο εντοπισμός πρόθεσης

**Πρόβλημα:** Τα prompt δρομολογούνται σε λάθος μοντέλα

**Λύση:**

Δοκιμάστε τον εντοπισμό πρόθεσης:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Ενημερώστε το RULES αν χρειάζεται προσαρμογή των μοτίβων.

---

## Προβλήματα ανάλογα με το υλικό

### NVIDIA GPU

**Έλεγχος κατάστασης GPU:**
```bash
nvidia-smi
```

**Συνήθη προβλήματα:**
- **Παλιό πρόγραμμα οδήγησης**: Ενημερώστε τα προγράμματα οδήγησης NVIDIA
- **Ασυμφωνία έκδοσης CUDA**: Επανεγκαταστήστε το Foundry Local
- **Κατακερματισμένη μνήμη GPU**: Επανεκκινήστε το σύστημα

### Qualcomm NPU

**Έλεγχος κατάστασης NPU:**
```bash
foundry device info
```

**Συνήθη προβλήματα:**
- **Δεν έχουν εγκατασταθεί τα προγράμματα οδήγησης NPU**: Εγκαταστήστε τα προγράμματα οδήγησης NPU της Qualcomm
- **Η παραλλαγή NPU δεν είναι διαθέσιμη**: Χρησιμοποιήστε παραλλαγή CPU
- **Η έκδοση των Windows είναι πολύ παλιά**: Ενημερώστε στην πιο πρόσφατη έκδοση των Windows 11

### Συστήματα μόνο με CPU

**Συνιστώμενα μοντέλα:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Συμβουλές απόδοσης:**
- Χρησιμοποιήστε τα μικρότερα μοντέλα
- Μειώστε το max_tokens
- Δείξτε υπομονή κατά το πρώτο αίτημα

---

## Διαγνωστικές εντολές

### Έλεγχος όλων
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Στην Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Λήψη βοήθειας

### 1. Έλεγχος αρχείων καταγραφής
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Ζητήματα στο GitHub
- Αναζητήστε υπάρχοντα ζητήματα: https://github.com/microsoft/Foundry-Local/issues
- Δημιουργήστε νέο ζήτημα με:
  - Μήνυμα σφάλματος (πλήρες κείμενο)
  - Έξοδος του `foundry server status`
  - Έξοδος του `foundry --version`
  - GPU/πληροφορίες NPU (nvidia-smi κ.λπ.)
  - Βήματα αναπαραγωγής

### 3. Τεκμηρίωση
- **Κύριο αποθετήριο**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Αναφορά CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Αντιμετώπιση προβλημάτων**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Λίστα γρήγορων διορθώσεων

Όταν κάτι πάει στραβά, δοκιμάστε τα παρακάτω με τη σειρά:

- [ ] Ελέγξτε ότι η υπηρεσία εκτελείται: `foundry server status`
- [ ] Επανεκκινήστε την υπηρεσία: `foundry server stop && foundry server start`
- [ ] Επαληθεύστε ότι υπάρχει το μοντέλο: `foundry model list | grep phi-4-mini`
- [ ] Φορτώστε τα απαιτούμενα μοντέλα: `foundry run phi-4-mini`
- [ ] Ελέγξτε τη μνήμη GPU: `nvidia-smi` (αν χρησιμοποιείτε NVIDIA)
- [ ] Χρησιμοποιήστε ένα βασικό ψευδώνυμο συμβατό με CPU, όπως `qwen3-0.6b`· αφήστε τον κατάλογο να επιλέξει την παραλλαγή
- [ ] Επανεκκινήστε τον πυρήνα του notebook
- [ ] Εκκαθαρίστε τις εξόδους του notebook και εκτελέστε ξανά όλα τα κελιά
- [ ] Επανεγκαταστήστε το SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Επανεκκινήστε το σύστημα (έσχατη λύση)

---

## Συμβουλές πρόληψης

### Βέλτιστες πρακτικές

1. **Ελέγχετε πάντα πρώτα την υπηρεσία:**
   ```bash
   foundry server status
   ```

2. **Χρησιμοποιείτε προεπιλεγμένα παραλλαγές CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Προφορτώνετε τα μοντέλα πριν εκτελέσετε τα notebook:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Διατηρείτε την υπηρεσία σε λειτουργία:**
   - Μην τη διακόπτετε/και μην εκκινείτε την υπηρεσία χωρίς λόγο
   - Αφήστε την να εκτελείται στο παρασκήνιο μεταξύ των συνεδριών

5. **Παρακολουθείτε τους πόρους:**
   - Ελέγχετε τη μνήμη GPU πριν από την εκτέλεση
   - Κλείνετε τις περιττές εφαρμογές GPU
   - Χρησιμοποιήστε τη Διαχείριση εργασιών / nvidia-smi

6. **Ενημερώνετε τακτικά:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Τελευταία ενημέρωση:** 8 Οκτωβρίου 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->