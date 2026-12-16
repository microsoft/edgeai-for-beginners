# Δείγμα 01: Γρήγορη συνομιλία μέσω OpenAI SDK

Ένα απλό παράδειγμα συνομιλίας που δείχνει πώς να χρησιμοποιήσετε το OpenAI SDK με το Microsoft Foundry Local για τοπική εξαγωγή συμπερασμάτων από AI.

## Επισκόπηση

Αυτό το δείγμα δείχνει πώς να:
- Χρησιμοποιήσετε το OpenAI Python SDK με το Foundry Local
- Χειριστείτε τόσο τις ρυθμίσεις Azure OpenAI όσο και τις τοπικές ρυθμίσεις Foundry
- Εφαρμόσετε κατάλληλο χειρισμό σφαλμάτων και στρατηγικές εναλλακτικής λειτουργίας
- Χρησιμοποιήσετε το FoundryLocalManager για τη διαχείριση υπηρεσιών

## Προαπαιτούμενα

- **Foundry Local**: Εγκατεστημένο και διαθέσιμο στο PATH
- **Python**: 3.11–3.13 (κοινόχρηστες απαιτήσεις του Module08)
- **Μοντέλο**: Ένα ψευδώνυμο μοντέλου διαθέσιμο στο Foundry Local (προεπιλογή: `qwen3-0.6b`)

## Εγκατάσταση

1. **Ρυθμίστε το περιβάλλον Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Εγκαταστήστε τις εξαρτήσεις:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Επιλέξτε ένα μοντέλο (προαιρετικό):** ορίστε `MODEL` σε ένα ψευδώνυμο από τον κατάλογο Foundry Local. Το SDK πραγματοποιεί λήψη και φόρτωσή του.

## Χρήση

### Foundry Local (Προεπιλογή)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Η διαδρομή cloud χρησιμοποιεί το γενικά διαθέσιμο API Microsoft Foundry Models v1 στη διεύθυνση
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`· δεν χρειάζεται ρύθμιση έκδοσης API με ημερομηνία.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Δυνατότητες κώδικα

### Ενσωμάτωση του FoundryLocalManager

Το δείγμα χρησιμοποιεί το επίσημο SDK του Foundry Local για την κατάλληλη διαχείριση υπηρεσιών:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Χειρισμός σφαλμάτων

Το δείγμα αναφέρει σφάλματα φόρτωσης μοντέλου και αιτημάτων. Το Azure OpenAI παραμένει διαθέσιμο όταν έχουν ρυθμιστεί το τελικό σημείο και το κλειδί του.

## Μεταβλητές περιβάλλοντος

| Μεταβλητή | Περιγραφή | Προεπιλογή | Απαιτείται |
|----------|-------------|---------|----------|
| `MODEL` | Ψευδώνυμο Foundry Local ή όνομα ανάπτυξης Azure | `qwen3-0.6b` | Όχι |
| `AZURE_OPENAI_ENDPOINT` | Τελικό σημείο πόρου Azure OpenAI, χωρίς `/openai/v1/` | - | Για Azure |
| `AZURE_OPENAI_API_KEY` | Κλειδί API Azure OpenAI | - | Για Azure |

## Αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα

1. **Σφάλμα εισαγωγής SDK:** εγκαταστήστε τις καρφιτσωμένες απαιτήσεις του Module08.

2. **Η σύνδεση απορρίφθηκε:**
   - Επιβεβαιώστε ότι το επιλεγμένο ψευδώνυμο καταλόγου είναι διαθέσιμο και ότι είναι εγκατεστημένος ο τοπικός χρόνος εκτέλεσης.

3. **Το μοντέλο δεν βρέθηκε:**
   - Καταχωρίστε τα διαθέσιμα μοντέλα: `foundry model ls`
   - Ελέγξτε το ψευδώνυμο με την εντολή `manager.catalog.list_models()` και δοκιμάστε ξανά τη λήψη.

### Επαλήθευση

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Αναφορές

- [Τεκμηρίωση του Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub του Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Αναφορά API συμβατού με OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->