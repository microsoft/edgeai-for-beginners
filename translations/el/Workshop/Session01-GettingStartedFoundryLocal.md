# Συνεδρία 1: Ξεκινώντας με το Foundry Local

## Περίληψη

Μάθετε να εγκαθιστάτε, να ρυθμίζετε και να εκτελείτε τα πρώτα σας μοντέλα AI χρησιμοποιώντας το Microsoft Foundry Local. Αυτή η πρακτική συνεδρία παρέχει μια εισαγωγή βήμα προς βήμα στην τοπική εξαγωγή συμπερασμάτων, από την εγκατάσταση έως τη δημιουργία της πρώτης σας εφαρμογής συνομιλίας με μοντέλα όπως τα Phi-4, Qwen και DeepSeek.

**Κατάσταση έκδοσης:** Το Foundry Local είναι προϊόν γενικής διαθεσιμότητας (GA), αλλά το τρέχον πακέτο Python SDK
χαρακτηρίζεται ως Alpha στο PyPI και το CLI ως Preview. Αυτό το εργαστήριο
χρησιμοποιεί το τρέχον πακέτο SDK στα παραδείγματά του· ελέγξτε την [κατάσταση πακέτου](https://pypi.org/project/foundry-local-sdk/)
και τον [κύκλο ζωής του CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
πριν χρησιμοποιήσετε αυτές τις διεπαφές σε περιβάλλον παραγωγής.

## Μαθησιακοί στόχοι

Στο τέλος αυτής της συνεδρίας, θα μπορείτε να:

- **Εγκατάσταση και ρύθμιση παραμέτρων**: Ρυθμίσετε το Foundry Local και να επαληθεύσετε σωστά την εγκατάσταση
- **Εξοικείωση με τις λειτουργίες CLI**: Χρησιμοποιείτε το CLI του Foundry Local για διαχείριση και ανάπτυξη μοντέλων
- **Εκτέλεση του πρώτου σας μοντέλου**: Αναπτύξετε και να αλληλεπιδράσετε επιτυχώς με ένα τοπικό μοντέλο AI
- **Δημιουργία εφαρμογής συνομιλίας**: Δημιουργήσετε μια βασική εφαρμογή συνομιλίας χρησιμοποιώντας το Python SDK του Foundry Local
- **Κατανόηση της τοπικής AI**: Κατανοήσετε τις βασικές αρχές της τοπικής εξαγωγής συμπερασμάτων και της διαχείρισης μοντέλων

## Προαπαιτούμενα

### Απαιτήσεις συστήματος

- **Windows**: Windows 11 (22H2 ή νεότερη έκδοση) Ή **macOS**: macOS 11+ (περιορισμένη υποστήριξη)
- **RAM**: 8 GB ελάχιστο, συνιστώνται 16 GB+
- **Χώρος αποθήκευσης**: 10 GB+ ελεύθερου χώρου για μοντέλα
- **Python**: Εγκατεστημένη έκδοση 3.11 ή νεότερη
- **Πρόσβαση διαχειριστή**: Δικαιώματα διαχειριστή για την εγκατάσταση

### Περιβάλλον ανάπτυξης

- Visual Studio Code με την επέκταση Python (συνιστάται)
- Πρόσβαση στη γραμμή εντολών (PowerShell στα Windows, Terminal στο macOS)
- Git για την κλωνοποίηση αποθετηρίων (προαιρετικό)

## Ροή εργαστηρίου (30 λεπτά)

### Βήμα 1: Εγκατάσταση του Foundry Local (5 λεπτά)

#### Εγκατάσταση στα Windows

Εγκαταστήστε το Foundry Local χρησιμοποιώντας τη διαχείριση πακέτων των Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Εναλλακτικά: Κατεβάστε το απευθείας από το [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Εγκατάσταση σε macOS (Περιορισμένη υποστήριξη)

> [!NOTE]
> Η υποστήριξη macOS βρίσκεται προς το παρόν σε προεπισκόπηση. Ελέγξτε την επίσημη τεκμηρίωση για τις πιο πρόσφατες πληροφορίες διαθεσιμότητας.

Εάν είναι διαθέσιμο, εγκαταστήστε το χρησιμοποιώντας το Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Εναλλακτική για χρήστες macOS:**
- Χρησιμοποιήστε μια εικονική μηχανή Windows 11 (Parallels/UTM) και ακολουθήστε τα βήματα για Windows
- Εκτελέστε το μέσω κοντέινερ, εάν είναι διαθέσιμο, και ρυθμίστε το `FOUNDRY_LOCAL_ENDPOINT`

### Βήμα 2: Επαλήθευση εγκατάστασης (3 λεπτά)

Μετά την εγκατάσταση, επανεκκινήστε το τερματικό σας και επαληθεύστε ότι το Foundry Local λειτουργεί:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Το αναμενόμενο αποτέλεσμα θα πρέπει να εμφανίζει πληροφορίες έκδοσης και τις διαθέσιμες εντολές.

### Βήμα 3: Ρύθμιση περιβάλλοντος Python (5 λεπτά)

Δημιουργήστε ένα αποκλειστικό περιβάλλον Python για αυτό το εργαστήριο:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Βήμα 4: Εκτέλεση του πρώτου σας μοντέλου (7 λεπτά)

Τώρα ας εκτελέσουμε το πρώτο μας μοντέλο AI τοπικά!

#### Ξεκινήστε με το Phi-4 Mini (Συνιστώμενο πρώτο μοντέλο)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Αυτή η εντολή κατεβάζει το μοντέλο (την πρώτη φορά) και εκκινεί αυτόματα την υπηρεσία Foundry Local.

#### Έλεγχος των διεργασιών που εκτελούνται

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Δοκιμή διαφορετικών μοντέλων

Μόλις λειτουργήσει το phi-4-mini, πειραματιστείτε με άλλα μοντέλα:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Βήμα 5: Δημιουργία της πρώτης σας εφαρμογής συνομιλίας (10 λεπτά)

Τώρα ας δημιουργήσουμε μια εφαρμογή Python που χρησιμοποιεί τα μοντέλα που μόλις ξεκινήσαμε.

#### Δημιουργία του σεναρίου συνομιλίας

Δημιουργήστε ένα νέο αρχείο με όνομα `my_first_chat.py` (ή χρησιμοποιήστε το παρεχόμενο δείγμα):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Σχετικά παραδείγματα**: Για πιο προχωρημένη χρήση, δείτε:
>
> - **Δείγμα Python**: `Workshop/samples/session01/chat_bootstrap.py` - Περιλαμβάνει αποκρίσεις σε ροή και χειρισμό σφαλμάτων
> - **Σημειωματάριο Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Διαδραστική έκδοση με λεπτομερείς επεξηγήσεις

#### Δοκιμή της εφαρμογής συνομιλίας

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Εναλλακτικά: Χρησιμοποιήστε απευθείας τα παρεχόμενα δείγματα

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ή εξερευνήστε το διαδραστικό σημειωματάριο
Ανοίξτε το εργαστήριο/σημειωματάρια/session01_chat_bootstrap.ipynb στο VS Code

Δοκιμάστε αυτές τις ενδεικτικές συνομιλίες:

- «Τι είναι το Microsoft Foundry Local;»
- «Αναφέρετε 3 πλεονεκτήματα της τοπικής εκτέλεσης μοντέλων AI»
- «Βοηθήστε με να κατανοήσω την AI στην άκρη του δικτύου»

## Τι καταφέρατε

Συγχαρητήρια! Καταφέρατε να:

1. ✅ **Εγκαταστήσετε το Foundry Local** και να επαληθεύσετε ότι λειτουργεί
2. ✅ **Εκκινήσετε το πρώτο σας μοντέλο AI** (qwen3-0.6b) τοπικά
3. ✅ **Δοκιμάσετε διαφορετικά μοντέλα** μέσω γραμμής εντολών
4. ✅ **Δημιουργήσετε μια εφαρμογή συνομιλίας** που συνδέεται με την τοπική σας AI
5. ✅ **Δοκιμάσετε την τοπική εξαγωγή συμπερασμάτων AI** χωρίς εξάρτηση από το cloud

## Κατανόηση όσων συνέβησαν

### Τοπική εξαγωγή συμπερασμάτων AI

- Τα μοντέλα AI εκτελούνται εξ ολοκλήρου στον υπολογιστή σας
- Δεν αποστέλλονται δεδομένα στο cloud
- Οι αποκρίσεις δημιουργούνται τοπικά, χρησιμοποιώντας την CPU/GPU
- Διατηρούνται το απόρρητο και η ασφάλεια

### Διαχείριση μοντέλων

- `foundry run` κατεβάζει και εκκινεί μοντέλα
- **Foundry Local SDK 2.5.0** αρχικοποιεί τη διαχείριση, την προαιρετική υπηρεσία web και το μοντέλο καταλόγου
- Τα μοντέλα αποθηκεύονται προσωρινά τοπικά για μελλοντική χρήση
- Μπορείτε να κατεβάσετε πολλά μοντέλα, αλλά συνήθως εκτελείται ένα κάθε φορά
- Η υπηρεσία διαχειρίζεται αυτόματα τον κύκλο ζωής των μοντέλων

### Προσεγγίσεις SDK και CLI

- **Προσέγγιση CLI**: Μη αυτόματη διαχείριση μοντέλων με `foundry run <model>`
- **Προσέγγιση SDK**: Αρχικοποιήστε `FoundryLocalManager` με `Configuration`, έπειτα κατεβάστε/και φορτώστε ένα μοντέλο καταλόγου
- **Σύσταση**: Χρησιμοποιήστε το SDK για εφαρμογές και το CLI για δοκιμές και εξερεύνηση

## Αναφορά κοινών εντολών

### Βασικές εντολές CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Συστάσεις μοντέλων

- **qwen3-0.6b**: Μικρό αρχικό μοντέλο που μπορεί να εκτελεστεί σε CPU
- **phi-4-mini**: Μεγαλύτερο μοντέλο γενικής χρήσης
- **qwen2.5-0.5b**: Ταχύτερη εξαγωγή συμπερασμάτων, ελάχιστη χρήση μνήμης
- **gpt-oss-20b**: Αποκρίσεις υψηλότερης ποιότητας, απαιτεί περισσότερους πόρους
- **qwen2.5-coder-0.5b**: Βελτιστοποιημένο για προγραμματισμό και εργασίες κώδικα

## Αντιμετώπιση προβλημάτων

### «Δεν βρέθηκε η εντολή Foundry»

**Λύση:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «Αποτυχία φόρτωσης μοντέλου»

**Λύση:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Άρνηση σύνδεσης στο localhost»

**Λύση:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Επόμενα βήματα

### Άμεσες επόμενες ενέργειες

1. **Πειραματιστείτε** με διαφορετικά μοντέλα και προτροπές
2. **Τροποποιήστε** την εφαρμογή συνομιλίας σας για να δοκιμάσετε διαφορετικά μοντέλα
3. **Δημιουργήστε** τις δικές σας προτροπές και δοκιμάστε τις αποκρίσεις
4. **Εξερευνήστε** Συνεδρία 2: Δημιουργία εφαρμογών RAG

### Προηγμένη εκπαιδευτική διαδρομή

1. **Συνεδρία 2**: Δημιουργία λύσεων AI με RAG (Παραγωγή επαυξημένης με ανάκτηση)
2. **Συνεδρία 3**: Σύγκριση διαφορετικών μοντέλων ανοικτού κώδικα
3. **Συνεδρία 4**: Εργασία με πρωτοποριακά μοντέλα
4. **Συνεδρία 5**: Δημιουργία συστημάτων AI πολλαπλών πρακτόρων

## Μεταβλητές περιβάλλοντος (Προαιρετικό)

Για πιο προχωρημένη χρήση, μπορείτε να ορίσετε αυτές τις μεταβλητές περιβάλλοντος:

| Μεταβλητή | Σκοπός | Παράδειγμα |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Προεπιλεγμένο μοντέλο προς χρήση | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Παράκαμψη URL τελικού σημείου | `http://localhost:<port>/v1` |

Δημιουργήστε ένα αρχείο `.env` στον κατάλογο του έργου σας:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Αντικαταστήστε `<port>` με τη θύρα που εμφανίζεται από το `foundry server status`.

## Πρόσθετοι πόροι

### Τεκμηρίωση

- [Αναφορά Python SDK του Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Οδηγός εγκατάστασης του Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Κατάλογος μοντέλων](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Δείγματα κώδικα

- **Δείγμα Python της Συνεδρίας 01**: `Workshop/samples/session01/chat_bootstrap.py` - Πλήρης εφαρμογή συνομιλίας με αποκρίσεις σε ροή
- **Σημειωματάριο της Συνεδρίας 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Διαδραστικό εκπαιδευτικό υλικό
- [Δείγμα 01 της Ενότητας 08](../Module08/samples/01/README.md) - Γρήγορη εκκίνηση συνομιλίας REST
- [Δείγμα 02 της Ενότητας 08](../Module08/samples/02/README.md) - Ενσωμάτωση OpenAI SDK
- [Δείγμα 03 της Ενότητας 08](../Module08/samples/03/README.md) - Ανακάλυψη και αξιολόγηση επιδόσεων μοντέλων

### Κοινότητα

- [Συζητήσεις στο GitHub του Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Κοινότητα Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Διάρκεια συνεδρίας**: 30 λεπτά πρακτικής εξάσκησης + 15 λεπτά ερωτήσεων και απαντήσεων
**Επίπεδο δυσκολίας**: Αρχάριοι
**Προαπαιτούμενα**: Windows 11/macOS 11+, Python 3.11+, πρόσβαση διαχειριστή

## Παράδειγμα σεναρίου εργαστηρίου

### Πλαίσιο πραγματικού κόσμου

**Σενάριο**: Μια ομάδα IT σε μια επιχείρηση χρειάζεται να αξιολογήσει την εξαγωγή συμπερασμάτων AI στη συσκευή για την επεξεργασία ευαίσθητων σχολίων εργαζομένων, χωρίς να αποστέλλει δεδομένα σε εξωτερικές υπηρεσίες.

**Ο στόχος σας**: Αποδείξτε ότι τα τοπικά μοντέλα AI μπορούν να παρέχουν ποιοτικές αποκρίσεις με καθυστέρηση μικρότερη από ένα δευτερόλεπτο, διατηρώντας παράλληλα πλήρες απόρρητο δεδομένων.

### Προτροπές δοκιμής

Χρησιμοποιήστε αυτές τις προτροπές για να επαληθεύσετε τη ρύθμισή σας:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Κριτήρια επιτυχίας

- ✅ Λαμβάνονται αποκρίσεις σε όλες τις προτροπές σε λιγότερο από 2 δευτερόλεπτα
- ✅ Κανένα δεδομένο δεν αποχωρεί από τον τοπικό σας υπολογιστή
- ✅ Οι αποκρίσεις είναι σχετικές και χρήσιμες
- ✅ Η εφαρμογή συνομιλίας σας λειτουργεί ομαλά

Αυτή η επαλήθευση διασφαλίζει ότι η ρύθμιση του Foundry Local είναι έτοιμη για τα προχωρημένα εργαστήρια των Συνεδριών 2–6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->