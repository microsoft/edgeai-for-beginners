# Το Foundry Local ως δείγμα API

Αυτό το δείγμα χρησιμοποιεί το Foundry Local v2 Python SDK για να φορτώνει μοντέλα από τον κατάλογο και να εκκινεί την προαιρετική υπηρεσία HTTP, και στη συνέχεια παρουσιάζει μοτίβα άμεσης ενσωμάτωσης μέσω HTTP.

## Επισκόπηση

Με βάση τα επίσημα μοτίβα του Foundry Local της Microsoft, αυτό το δείγμα παρέχει:
- Άμεση ενσωμάτωση REST API με το FoundryLocalManager
- Προσαρμοσμένη υλοποίηση προγράμματος-πελάτη HTTP
- Διαχείριση μοντέλων και παρακολούθηση εύρυθμης λειτουργίας
- Χειρισμό αποκρίσεων με ροή και χωρίς ροή
- Έτοιμο για παραγωγή χειρισμό σφαλμάτων και λογική επανάληψης

## Προαπαιτούμενα

1. **Εγκατάσταση του Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Εξαρτήσεις Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Χρησιμοποιήστε Python 3.11–3.13 με τις κοινόχρηστες απαιτήσεις του Module08.

## Αρχιτεκτονική

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Βασικές δυνατότητες

### 1. **Άμεση ενσωμάτωση μέσω HTTP**
- Αμιγείς κλήσεις REST API χωρίς εξαρτήσεις από SDK
- Προσαρμοσμένος έλεγχος ταυτότητας και κεφαλίδες
- Πλήρης έλεγχος του αιτήματος/και της διαχείρισης απόκρισης

### 2. **Διαχείριση μοντέλων**
- Δυναμική φόρτωση και αποφόρτωση μοντέλων
- Παρακολούθηση εύρυθμης λειτουργίας και έλεγχοι κατάστασης
- Συλλογή μετρικών επιδόσεων

### 3. **Μοτίβα παραγωγικής χρήσης**
- Μηχανισμοί επανάληψης με εκθετική καθυστέρηση
- Διακόπτης κυκλώματος για ανοχή σε σφάλματα
- Ολοκληρωμένη καταγραφή και παρακολούθηση

### 4. **Ευέλικτος χειρισμός αποκρίσεων**
- Αποκρίσεις με ροή για εφαρμογές πραγματικού χρόνου
- Μαζική επεξεργασία για σενάρια υψηλής απόδοσης
- Προσαρμοσμένη ανάλυση και επικύρωση αποκρίσεων

## Παραδείγματα χρήσης

### Βασική ενσωμάτωση API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Ενσωμάτωση ροής
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Παρακολούθηση εύρυθμης λειτουργίας
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Δομή αρχείων

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Ενσωμάτωση με το Microsoft Foundry Local

Αυτό το δείγμα ακολουθεί το μοτίβο του Foundry Local v2.5.0 Python SDK:

1. **Ενσωμάτωση SDK**: Αρχικοποιεί `Configuration` και χρησιμοποιεί το `FoundryLocalManager` μοναδικό στιγμιότυπο
2. **Τερματικά σημεία REST**: Άμεσες κλήσεις προς τα `/v1/chat/completions` και άλλα τερματικά σημεία
3. **Έλεγχος ταυτότητας**: Χρησιμοποιεί την τιμή του κλειδιού API της τοπικής υπηρεσίας `none`
4. **Διαχείριση μοντέλων**: Αναζήτηση στον κατάλογο, λήψη, φόρτωση και αποφόρτωση μέσω χειριστών μοντέλων
5. **Χειρισμός σφαλμάτων**: Κωδικοί σφαλμάτων και αποκρίσεις που προτείνονται από τη Microsoft

## Ξεκινώντας

1. **Εγκατάσταση εξαρτήσεων**
   ```bash
   pip install -r requirements.txt
   ```

2. **Εκτέλεση βασικού παραδείγματος**
   ```bash
   python examples/basic_usage.py
   ```

3. **Δοκιμή ροής**
   ```bash
   python examples/streaming.py
   ```

4. **Ρύθμιση για παραγωγική χρήση**
   ```bash
   python examples/production.py
   ```

## Διαμόρφωση

Μεταβλητές περιβάλλοντος για προσαρμογή:
- `FOUNDRY_MODEL`: Προεπιλεγμένο μοντέλο προς χρήση (προεπιλογή: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Χρονικό όριο αιτήματος σε δευτερόλεπτα (προεπιλογή: 30)
- `FOUNDRY_RETRIES`: Αριθμός προσπαθειών επανάληψης (προεπιλογή: 3)
- `FOUNDRY_LOG_LEVEL`: Επίπεδο καταγραφής (προεπιλογή: "INFO")

## Βέλτιστες πρακτικές

1. **Διαχείριση συνδέσεων**: Επαναχρησιμοποιείτε τις συνδέσεις HTTP για καλύτερες επιδόσεις
2. **Χειρισμός σφαλμάτων**: Εφαρμόζετε κατάλληλη λογική επανάληψης με εκθετική καθυστέρηση
3. **Παρακολούθηση πόρων**: Παρακολουθείτε τη χρήση μνήμης και τις επιδόσεις των μοντέλων
4. **Ασφάλεια**: Χρησιμοποιείτε κατάλληλο έλεγχο ταυτότητας ακόμη και για τοπικές υπηρεσίες
5. **Δοκιμές**: Συμπεριλάβετε δοκιμές μονάδας και ενσωμάτωσης

## Αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα

**Η υπηρεσία δεν αποκρίνεται**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Προβλήματα φόρτωσης μοντέλων**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Σφάλματα σύνδεσης**
- Βεβαιωθείτε ότι το επιλεγμένο ψευδώνυμο μοντέλου υπάρχει στον κατάλογο του SDK
- Ελέγξτε τις ρυθμίσεις του τείχους προστασίας
- Βεβαιωθείτε ότι οι κεφαλίδες ελέγχου ταυτότητας είναι σωστές

## Βελτιστοποίηση επιδόσεων

1. **Συγκέντρωση συνδέσεων**: Χρησιμοποιείτε αντικείμενα συνεδρίας για πολλαπλά αιτήματα
2. **Ασύγχρονες λειτουργίες**: Αξιοποιήστε το asyncio για ταυτόχρονα αιτήματα
3. **Προσωρινή αποθήκευση**: Αποθηκεύετε προσωρινά τις αποκρίσεις μοντέλων όπου ενδείκνυται
4. **Παρακολούθηση**: Παρακολουθείτε τους χρόνους απόκρισης και προσαρμόζετε τα χρονικά όρια

## Μαθησιακά αποτελέσματα

Μετά την ολοκλήρωση αυτού του δείγματος, θα κατανοείτε:
- Άμεση ενσωμάτωση REST API με το Foundry Local
- Μοτίβα υλοποίησης προσαρμοσμένων προγραμμάτων-πελατών HTTP
- Έτοιμο για παραγωγή χειρισμό σφαλμάτων και παρακολούθηση
- Αρχιτεκτονική υπηρεσίας Microsoft Foundry Local
- Τεχνικές βελτιστοποίησης επιδόσεων για τοπικές υπηρεσίες AI

## Επόμενα βήματα

- Εξερευνήστε το Δείγμα 08: Εφαρμογή συνομιλίας για Windows 11
- Δοκιμάστε το Δείγμα 09: Ενορχήστρωση πολλαπλών πρακτόρων
- Μάθετε για το Δείγμα 10: Ενσωμάτωση του Foundry Local ως εργαλείων

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->