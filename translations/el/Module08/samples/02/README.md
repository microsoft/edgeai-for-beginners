# Δείγμα 02: Ενσωμάτωση OpenAI SDK

Αυτό το δείγμα παρουσιάζει προηγμένη ενσωμάτωση με το OpenAI Python SDK, με υποστήριξη τόσο για το Microsoft Foundry Local όσο και για το Azure OpenAI, με αποκρίσεις ροής και κατάλληλο χειρισμό σφαλμάτων.

## Επισκόπηση

Αυτό το δείγμα παρουσιάζει:
- Απρόσκοπτη εναλλαγή μεταξύ Foundry Local και Azure OpenAI
- Συμπληρώσεις συνομιλίας σε ροή για καλύτερη εμπειρία χρήστη
- Ορθή χρήση του SDK FoundryLocalManager
- Ισχυρός χειρισμός σφαλμάτων και μηχανισμοί εναλλακτικής λειτουργίας
- Μοτίβα κώδικα έτοιμα για παραγωγή

Η διαδρομή Azure cloud χρησιμοποιεί το GA Microsoft Foundry Models v1 API. Ορίστε το
τελικό σημείο πόρου χωρίς διαδρομή· το δείγμα προσθέτει `/openai/v1/` και δεν
απαιτεί μια `api-version` ρύθμιση.

## Προαπαιτούμενα

- **Foundry Local**: Εγκατεστημένο (το SDK φορτώνει το επιλεγμένο μοντέλο και μπορεί να εκκινήσει την προαιρετική υπηρεσία HTTP)
- **Python**: 3.11–3.13 με τις κοινές απαιτήσεις του Module08 και το OpenAI SDK
- **Azure OpenAI**: Έγκυρο τελικό σημείο και κλειδί API (για εξαγωγή συμπερασμάτων στο cloud)

## Εγκατάσταση

1. **Ρύθμιση περιβάλλοντος Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Εγκατάσταση εξαρτήσεων:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Επιλογή τοπικού μοντέλου (προαιρετικά):** ορίστε `MODEL` σε ένα ψευδώνυμο καταλόγου· η προεπιλογή είναι `qwen3-0.6b`.

Το παράδειγμα ροής εμφανίζει προειδοποίηση όταν το μοντέλο δεν επιστρέφει ορατό κείμενο ή φτάνει το όριο
εξόδου. Μια επιτυχής απόκριση HTTP δεν σημαίνει πάντα ότι η απάντηση είναι ολοκληρωμένη.
Με το προεπιλεγμένο μοντέλο Qwen3 του Foundry Local, η γρήγορη εκκίνηση προσθέτει την τεκμηριωμένη
`/no_think` επιλογή και χρησιμοποιεί τουλάχιστον 512 tokens εξόδου, ώστε η σύντομη επίδειξη να έχει αρκετό χώρο
για ορατό κείμενο. Άλλοι πάροχοι και ψευδώνυμα μοντέλων διατηρούν τις υπάρχουσες ρυθμίσεις τους.

## Σενάρια χρήσης

### Foundry Local (Προεπιλογή)

**Επιλογή 1: Χρήση του FoundryLocalManager (Συνιστάται)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Αρχιτεκτονική κώδικα

### Μοτίβο εργοστασίου πελατών

Το δείγμα χρησιμοποιεί το μοτίβο εργοστασίου για τη δημιουργία κατάλληλων πελατών:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Αποκρίσεις ροής

Το δείγμα παρουσιάζει τη ροή για δημιουργία αποκρίσεων σε πραγματικό χρόνο:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Μεταβλητές περιβάλλοντος

### Ρύθμιση παραμέτρων του Foundry Local

| Μεταβλητή | Περιγραφή | Προεπιλογή | Απαιτείται |
|----------|-------------|---------|----------|
| `MODEL` | Ψευδώνυμο Foundry Local ή όνομα ανάπτυξης Azure | `qwen3-0.6b` | Όχι |

### Ρύθμιση παραμέτρων του Azure OpenAI

| Μεταβλητή | Περιγραφή | Προεπιλογή | Απαιτείται |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Τελικό σημείο πόρου Azure OpenAI | - | Ναι |
| `AZURE_OPENAI_API_KEY` | Κλειδί API Azure OpenAI | - | Ναι |
| `MODEL` | Όνομα ανάπτυξης Azure | `your-deployment-name` | Ναι |

## Προηγμένες λειτουργίες

### Αυτόματος εντοπισμός υπηρεσίας

Το δείγμα εντοπίζει αυτόματα την κατάλληλη υπηρεσία με βάση τις μεταβλητές περιβάλλοντος:

1. **Λειτουργία Azure**: Εάν `AZURE_OPENAI_ENDPOINT` και `AZURE_OPENAI_API_KEY` έχουν οριστεί
2. **Foundry Local**: Χρησιμοποιείται από προεπιλογή όταν δεν έχουν ρυθμιστεί διαπιστευτήρια Azure

### Χειρισμός σφαλμάτων

- Σαφή μηνύματα σφαλμάτων για την αντιμετώπιση προβλημάτων
- Σαφή μηνύματα σφαλμάτων για την αντιμετώπιση προβλημάτων
- Ορθός χειρισμός εξαιρέσεων για προβλήματα δικτύου
- Επικύρωση των απαιτούμενων μεταβλητών περιβάλλοντος

## Ζητήματα απόδοσης

### Συμβιβασμοί μεταξύ τοπικής και cloud εκτέλεσης

**Πλεονεκτήματα του Foundry Local:**
- ✅ Χωρίς κόστος API
- ✅ Απόρρητο δεδομένων (δεν εξέρχονται δεδομένα από τη συσκευή)
- ✅ Χαμηλή καθυστέρηση για τα υποστηριζόμενα μοντέλα
- ✅ Λειτουργεί χωρίς σύνδεση

**Πλεονεκτήματα του Azure OpenAI:**
- ✅ Πρόσβαση στα πιο πρόσφατα μεγάλα μοντέλα
- ✅ Υψηλότερη απόδοση
- ✅ Δεν απαιτούνται τοπικοί υπολογιστικοί πόροι
- ✅ SLA εταιρικού επιπέδου

## Αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα

1. **Σφάλμα εισαγωγής SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Σφάλματα ελέγχου ταυτότητας Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Το μοντέλο δεν είναι διαθέσιμο:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Έλεγχοι εύρυθμης λειτουργίας

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Επόμενα βήματα

- **Δείγμα 03**: Εντοπισμός μοντέλων και συγκριτική αξιολόγηση
- **Δείγμα 04**: Δημιουργία εφαρμογής RAG με Chainlit
- **Δείγμα 05**: Ενορχήστρωση πολλαπλών πρακτόρων
- **Δείγμα 06**: Δρομολόγηση μοντέλων ως εργαλεία

## Αναφορές

- [Τεκμηρίωση του Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Κύκλος ζωής του Microsoft Foundry Models v1 API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Αναφορά SDK του Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Τεκμηρίωση του OpenAI Python SDK](https://github.com/openai/openai-python)
- [Οδηγός συμπληρώσεων ροής](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->