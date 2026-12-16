# AGENTS.md

> **Οδηγός προγραμματιστών για συνεισφορά στο EdgeAI for Beginners**
> 
> Αυτό το έγγραφο παρέχει ολοκληρωμένες πληροφορίες για προγραμματιστές, AI agents και συνεισφέροντες που εργάζονται με αυτό το αποθετήριο. Καλύπτει τη ρύθμιση, τις ροές εργασίας ανάπτυξης, τις δοκιμές και τις βέλτιστες πρακτικές.
> 
> **Τελευταία ενημέρωση**: 12 Δεκεμβρίου 2026 | **Έκδοση εγγράφου**: 3.1

## Πίνακας περιεχομένων

- [Επισκόπηση έργου](#project-overview)
- [Δομή αποθετηρίου](#repository-structure)
- [Προαπαιτούμενα](#prerequisites)
- [Εντολές ρύθμισης](#setup-commands)
- [Ροή εργασίας ανάπτυξης](#development-workflow)
- [Οδηγίες δοκιμών](#testing-instructions)
- [Οδηγίες στυλ κώδικα](#code-style-guidelines)
- [Οδηγίες για αιτήματα έλξης](#pull-request-guidelines)
- [Σύστημα μετάφρασης](#translation-system)
- [Ενσωμάτωση του Foundry Local](#foundry-local-integration)
- [Δόμηση και ανάπτυξη](#build-and-deployment)
- [Συνήθη προβλήματα και αντιμετώπιση](#common-issues-and-troubleshooting)
- [Πρόσθετοι πόροι](#additional-resources)
- [Σημειώσεις ειδικές για το έργο](#project-specific-notes)
- [Λήψη βοήθειας](#getting-help)

## Επισκόπηση έργου

Το EdgeAI for Beginners είναι ένα ολοκληρωμένο εκπαιδευτικό αποθετήριο για την ανάπτυξη Edge AI με Μικρά Γλωσσικά Μοντέλα (SLM). Το μάθημα καλύπτει τις βασικές αρχές του EdgeAI, την ανάπτυξη μοντέλων, τεχνικές βελτιστοποίησης και υλοποιήσεις έτοιμες για παραγωγή με χρήση του Microsoft Foundry Local και διαφόρων πλαισίων AI.

**Βασικές τεχνολογίες:**
- Python 3.8+ για γενικά παραδείγματα· Python 3.11+ για παραδείγματα του Foundry Local SDK
- .NET C# (AI/Δείγματα ML)
- JavaScript/Node.js με Electron (για εφαρμογές υπολογιστή)
- Microsoft Foundry Local SDK
- Microsoft Windows ML 
- VSCode AI Toolkit
- OpenAI SDK
- Πλαίσια AI: LangChain, Semantic Kernel, Chainlit
- Βελτιστοποίηση μοντέλων: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Τύπος αποθετηρίου:** Αποθετήριο εκπαιδευτικού περιεχομένου με 8 ενότητες και 10 ολοκληρωμένες εφαρμογές-δείγματα

**Αρχιτεκτονική:** Διαδρομή μάθησης πολλών ενοτήτων με πρακτικά δείγματα που παρουσιάζουν μοτίβα ανάπτυξης edge AI

## Δομή αποθετηρίου

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Προαπαιτούμενα

### Απαιτούμενα εργαλεία

- **Python 3.11+** - Για δείγματα του Foundry Local SDK 2.5.0· τα άλλα παραδείγματα ενδέχεται να έχουν δικές τους απαιτήσεις
- **Node.js 16+** - Για την εφαρμογή-δείγμα Electron
- **Git** - Για τον έλεγχο εκδόσεων
- **Microsoft Foundry Local** - Για την τοπική εκτέλεση μοντέλων AI

### Προτεινόμενα εργαλεία

- **Visual Studio Code** - Με επεκτάσεις Python, Jupyter και Pylance
- **Windows Terminal** - Για καλύτερη εμπειρία γραμμής εντολών (χρήστες Windows)
- **Docker** - Για ανάπτυξη σε κοντέινερ (προαιρετικό)

### Απαιτήσεις συστήματος

- **Μνήμη RAM**: Ελάχιστο 8 GB, συνιστώνται 16 GB+ για σενάρια πολλών μοντέλων
- **Χώρος αποθήκευσης**: 10 GB+ ελεύθερου χώρου για μοντέλα και εξαρτήσεις
- **Λειτουργικό σύστημα**: Windows 10/11, macOS 11+ ή Linux (Ubuntu 20.04+)
- **Υλικό**: CPU με υποστήριξη AVX2· GPU (CUDA, Qualcomm NPU) προαιρετικό αλλά συνιστάται

### Προαπαιτούμενες γνώσεις

- Βασική κατανόηση του προγραμματισμού Python
- Εξοικείωση με διεπαφές γραμμής εντολών
- Κατανόηση εννοιών/AI/ML (για την ανάπτυξη δειγμάτων)
- Ροές εργασίας Git και διαδικασίες αιτημάτων έλξης

## Εντολές ρύθμισης

### Ρύθμιση αποθετηρίου

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Ρύθμιση δειγμάτων Python (Δείγματα Module08 και Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Ρύθμιση δειγμάτων Node.js (Δείγμα 08 - Εφαρμογή συνομιλίας Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Ρύθμιση του Foundry Local

Το Foundry Local απαιτείται για την εκτέλεση των δειγμάτων. Κατεβάστε το και εγκαταστήστε το από το επίσημο αποθετήριο:

**Εγκατάσταση:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Μη αυτόματα**: Λήψη από τη [σελίδα εκδόσεων](https://github.com/microsoft/Foundry-Local/releases)

**Γρήγορη εκκίνηση:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Σημείωση**: Το Foundry Local επιλέγει αυτόματα την καλύτερη παραλλαγή μοντέλου για το υλικό σας (GPU CUDA, Qualcomm NPU ή CPU).

### Κατάσταση GA και οδηγίες για το API

- Η Microsoft ανακοίνωσε ότι το Foundry Local είναι γενικά διαθέσιμο, αλλά μην υποθέτετε ότι κάθε SDK ή εργαλείο έχει τον ίδιο κύκλο ζωής. Στις 2026-12-13, το πιο πρόσφατο πακέτο Python, `foundry-local-sdk` 2.5.0, ταξινομείται ως Alpha στο PyPI· και το προηγούμενο πακέτο 1.2.4 ταξινομείται επίσης ως Alpha. Χρησιμοποιήστε το καρφιτσωμένο πακέτο 2.5.0 για αυτά τα δείγματα, αλλά περιγράψτε το Python API ως Alpha μέχρι τα επίσημα μεταδεδομένα του πακέτου να υποδεικνύουν έκδοση GA.
- Το CLI του Foundry Local είναι σε Preview στο Microsoft Learn. Η πιο πρόσφατη έκδοση CLI είναι `cli-preview-0.14.0`· περιγράψτε τις οδηγίες CLI ως Preview και όχι ως GA.
- Τα παραδείγματα cloud του μαθήματος χρησιμοποιούν το γενικά διαθέσιμο API Microsoft Foundry Models v1, συμβατό με το OpenAI. Ορίστε τη βασική διεύθυνση URL σε `<resource-endpoint>/openai/v1/`· μην προσθέσετε παράμετρο `api-version` . Το μάθημα δεν χρησιμοποιεί επί του παρόντος `azure-ai-projects`, επομένως μην το προσθέσετε ως αχρησιμοποίητη εξάρτηση.
- Η ελάχιστη έκδοση του προγράμματος-πελάτη OpenAI για Python στα περιβάλλοντα του μαθήματος είναι `3.68.0`. Διατηρήστε αυτήν την ελάχιστη έκδοση συγχρονισμένη στα αρχεία requirements και στα κελιά εγκατάστασης των notebook.

Επίσημες αναφορές κατάστασης:

- [Ανακοίνωση GA του Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [Foundry Local Python SDK στο PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Αναφορά CLI του Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Κύκλος ζωής του API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [OpenAI Python SDK στο PyPI](https://pypi.org/project/openai/)

## Ροή εργασίας ανάπτυξης

### Ανάπτυξη περιεχομένου

Αυτό το αποθετήριο περιλαμβάνει κυρίως **εκπαιδευτικό περιεχόμενο Markdown**. Κατά την πραγματοποίηση αλλαγών:

1. Επεξεργαστείτε τα `.md` αρχεία στους κατάλληλους καταλόγους ενοτήτων
2. Ακολουθήστε τα υπάρχοντα μοτίβα μορφοποίησης
3. Βεβαιωθείτε ότι τα παραδείγματα κώδικα είναι ακριβή και δοκιμασμένα
4. Ενημερώστε το αντίστοιχο μεταφρασμένο περιεχόμενο, αν χρειάζεται (ή αφήστε τον αυτοματισμό να το διαχειριστεί)

### Ανάπτυξη εφαρμογών-δειγμάτων

Για τα δείγματα Python του Module08 (δείγματα 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Για τα δείγματα Python του Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Για το δείγμα Electron (δείγμα 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Δοκιμή εφαρμογών-δειγμάτων

Τα δείγματα Python δεν διαθέτουν αυτοματοποιημένες δοκιμές, αλλά μπορείτε να τα επικυρώσετε εκτελώντας τα:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

Το δείγμα Electron διαθέτει υποδομή δοκιμών:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Οδηγίες δοκιμών

### Επικύρωση περιεχομένου

Το αποθετήριο χρησιμοποιεί αυτοματοποιημένες ροές εργασίας μετάφρασης. Δεν απαιτούνται μη αυτόματες δοκιμές για τις μεταφράσεις.

**Μη αυτόματη επικύρωση για αλλαγές περιεχομένου:**
1. Ελέγξτε την απόδοση του Markdown κάνοντας προεπισκόπηση των `.md` αρχείων
2. Επαληθεύστε ότι όλοι οι σύνδεσμοι οδηγούν σε έγκυρους προορισμούς
3. Δοκιμάστε τυχόν αποσπάσματα κώδικα που περιλαμβάνονται στην τεκμηρίωση
4. Ελέγξτε ότι οι εικόνες φορτώνονται σωστά

### Δοκιμές εφαρμογών-δειγμάτων

**Module08/δείγματα/08 (Η εφαρμογή Electron) διαθέτει ολοκληρωμένες δοκιμές:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Τα δείγματα Python πρέπει να δοκιμάζονται μη αυτόματα:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Οδηγίες στυλ κώδικα

### Περιεχόμενο Markdown

- Χρησιμοποιείτε συνεπή ιεραρχία επικεφαλίδων (# για τίτλο, ## για κύριες ενότητες, ### για υποενότητες)
- Συμπεριλάβετε μπλοκ κώδικα με προσδιοριστές γλώσσας: ```python, ```bash, ```javascript
- Ακολουθήστε την υπάρχουσα μορφοποίηση για πίνακες, λίστες και έμφαση
- Διατηρείτε τις γραμμές ευανάγνωστες (επιδιώξτε ~80-100 χαρακτήρες, χωρίς αυστηρό όριο)
- Χρησιμοποιείτε σχετικούς συνδέσμους για εσωτερικές αναφορές

### Στυλ κώδικα Python

- Ακολουθείτε τις συμβάσεις PEP 8
- Χρησιμοποιείτε υποδείξεις τύπων όπου ενδείκνυται
- Συμπεριλαμβάνετε docstrings για συναρτήσεις και κλάσεις
- Χρησιμοποιείτε περιγραφικά ονόματα μεταβλητών
- Διατηρείτε τις συναρτήσεις εστιασμένες και σύντομες

### JavaScript/Στυλ κώδικα Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Βασικές συμβάσεις:**
- Παρέχεται διαμόρφωση ESLint στο δείγμα 08
- Χρησιμοποιείτε Prettier για τη μορφοποίηση κώδικα
- Χρησιμοποιείτε σύγχρονη σύνταξη ES6+
- Ακολουθείτε τα υπάρχοντα μοτίβα στη βάση κώδικα

## Οδηγίες για αιτήματα έλξης

### Ροή εργασίας συνεισφοράς

1. **Δημιουργήστε ένα fork του αποθετηρίου** και δημιουργήστε έναν νέο κλάδο από το `main`
2. **Πραγματοποιήστε τις αλλαγές σας** ακολουθώντας τις οδηγίες στυλ κώδικα
3. **Εκτελέστε διεξοδικές δοκιμές** χρησιμοποιώντας τις παραπάνω οδηγίες δοκιμών
4. **Κάντε commit με σαφή μηνύματα** ακολουθώντας τη μορφή conventional commits
5. **Κάντε push στο fork σας** και δημιουργήστε ένα αίτημα έλξης
6. **Απαντήστε στα σχόλια** των συντηρητών κατά την αναθεώρηση

### Σύμβαση ονομασίας κλάδων

- `feature/<module>-<description>` - Για νέες λειτουργίες ή περιεχόμενο
- `fix/<module>-<description>` - Για διορθώσεις σφαλμάτων
- `docs/<description>` - Για βελτιώσεις τεκμηρίωσης
- `refactor/<description>` - Για αναδιάρθρωση κώδικα

### Μορφή μηνυμάτων commit

Ακολουθήστε το πρότυπο [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Παραδείγματα:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Μορφή τίτλου
```
[ModuleXX] Brief description of change
```
ή
```
[Module08/samples/XX] Description for sample changes
```

### Κώδικας δεοντολογίας

Όλοι οι συνεισφέροντες πρέπει να τηρούν τον [Κώδικα δεοντολογίας ανοιχτού κώδικα της Microsoft](https://opensource.microsoft.com/codeofconduct/). Διαβάστε [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) πριν συνεισφέρετε.

### Πριν από την υποβολή

**Για αλλαγές περιεχομένου:**
- Κάντε προεπισκόπηση όλων των τροποποιημένων αρχείων Markdown
- Επαληθεύστε ότι οι σύνδεσμοι και οι εικόνες λειτουργούν
- Ελέγξτε για τυπογραφικά και γραμματικά λάθη

**Για αλλαγές σε δείγματα κώδικα (Module08/δείγματα/08):**
```bash
npm run lint
npm test
```

**Για αλλαγές σε δείγματα Python:**
- Δοκιμάστε ότι το δείγμα εκτελείται με επιτυχία
- Επαληθεύστε ότι ο χειρισμός σφαλμάτων λειτουργεί
- Ελέγξτε τη συμβατότητα με το Foundry Local

### Διαδικασία αναθεώρησης

- Οι αλλαγές στο εκπαιδευτικό περιεχόμενο ελέγχονται ως προς την ακρίβεια και τη σαφήνεια
- Τα δείγματα κώδικα ελέγχονται ως προς τη λειτουργικότητα
- Οι ενημερώσεις μεταφράσεων διεκπεραιώνονται αυτόματα από το GitHub Actions

## Σύστημα μετάφρασης

**ΣΗΜΑΝΤΙΚΟ:** Αυτό το αποθετήριο χρησιμοποιεί αυτοματοποιημένη μετάφραση μέσω του GitHub Actions.

- Οι μεταφράσεις βρίσκονται στον κατάλογο `/translations/` directory (50+ γλώσσες)
- Αυτοματοποιούνται μέσω της ροής εργασίας `co-op-translator.yml` workflow
- **ΜΗΝ επεξεργάζεστε μη αυτόματα τα αρχεία μετάφρασης** - θα αντικατασταθούν
- Επεξεργάζεστε μόνο τα αγγλικά αρχεία προέλευσης στη ρίζα και στους καταλόγους των ενοτήτων
- Οι μεταφράσεις δημιουργούνται αυτόματα κατά το push στον κλάδο `main` branch

## Ενσωμάτωση του Foundry Local

Τα περισσότερα δείγματα του Module08 απαιτούν να εκτελείται το Microsoft Foundry Local.

### Εγκατάσταση και ρύθμιση

**Εγκαταστήστε το Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Εγκαταστήστε το Python SDK:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Εκκίνηση του Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Χρήση του SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Επαλήθευση του Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Μεταβλητές περιβάλλοντος για δείγματα

Τα περισσότερα δείγματα χρησιμοποιούν αυτές τις μεταβλητές περιβάλλοντος:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Σημείωση**: Το Foundry Local SDK 2.5.0 εκτελεί την εξαγωγή συμπερασμάτων εντός της διεργασίας από προεπιλογή. Τα δείγματα που χρησιμοποιούν HTTP συμβατό με το OpenAI πρέπει να εκκινούν ρητά την προαιρετική υπηρεσία web και να χρησιμοποιούν τη διεύθυνση URL που αναφέρει. Τα ψευδώνυμα καταλόγου και οι διαθέσιμες παραλλαγές εξαρτώνται από το υλικό και μπορεί να αλλάξουν με τον χρόνο. Το πακέτο Python κατατάσσεται ως Alpha· το CLI ως Preview.

## Δόμηση και ανάπτυξη

### Ανάπτυξη περιεχομένου

Αυτό το αποθετήριο αποτελεί κυρίως τεκμηρίωση - δεν απαιτείται διαδικασία δόμησης για το περιεχόμενο.

### Δόμηση εφαρμογών-δειγμάτων

**Εφαρμογή Electron (Module08/δείγματα/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Δείγματα Python:**
Δεν απαιτείται διαδικασία δόμησης - τα δείγματα εκτελούνται απευθείας με τον διερμηνευτή Python.

## Συνήθη προβλήματα και αντιμετώπιση

> **Συμβουλή**: Ελέγξτε τα [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) για γνωστά προβλήματα και λύσεις.

### Κρίσιμα προβλήματα (Αποκλειστικά)

#### Το Foundry Local δεν εκτελείται
**Πρόβλημα:** Τα δείγματα αποτυγχάνουν με σφάλματα σύνδεσης

**Λύση:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Συνήθη προβλήματα (Μέτρια)

#### Προβλήματα εικονικού περιβάλλοντος Python
**Πρόβλημα:** Σφάλματα εισαγωγής λειτουργικών μονάδων

**Λύση:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Προβλήματα δόμησης Electron
**Πρόβλημα:** Αποτυχίες του npm install ή της δόμησης

**Λύση:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Προβλήματα ροής εργασίας (Μικρά)

#### Συγκρούσεις στη ροή εργασίας μετάφρασης
**Πρόβλημα:** Σύγκρουση του αιτήματος έλξης μετάφρασης με τις αλλαγές σας

**Λύση:**
- Επεξεργάζεστε μόνο τα αγγλικά αρχεία προέλευσης
- Αφήστε τη ροή εργασίας αυτοματοποιημένης μετάφρασης να χειριστεί τις μεταφράσεις
- Αν προκύψουν συγκρούσεις, συγχωνεύστε το `main` στον κλάδο σας αφού συγχωνευτούν οι μεταφράσεις

#### Αποτυχίες λήψης μοντέλων
**Πρόβλημα:** Το Foundry Local αποτυγχάνει να κατεβάσει μοντέλα

**Λύση:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Πρόσθετοι πόροι

### Διαδρομές μάθησης
- **Διαδρομή αρχαρίων:** Ενότητες 01-02 (7-9 ώρες)
- **Ενδιάμεση διαδρομή:** Ενότητες 03-04 (9-11 ώρες)
- **Προχωρημένη διαδρομή:** Ενότητες 05-07 (12-15 ώρες)
- **Διαδρομή ειδικών:** Ενότητα 08 (8-10 ώρες)
- **Πρακτικό εργαστήριο:** Υλικό εργαστηρίου (6-8 ώρες)

### Βασικό περιεχόμενο ενοτήτων
- **Module01:** Βασικές αρχές EdgeAI και μελέτες περιπτώσεων από τον πραγματικό κόσμο
- **Module02:** Μικρών Γλωσσικών Μοντέλων (SLM) οικογένειες και αρχιτεκτονικές
- **Module03:** Στρατηγικές τοπικής ανάπτυξης και ανάπτυξης στο cloud
- **Module04:** Βελτιστοποίηση μοντέλων με πολλαπλά frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - λειτουργίες παραγωγής
- **Module06:** Πράκτορες AI και κλήση συναρτήσεων
- **Module07:** Υλοποιήσεις ειδικές για κάθε πλατφόρμα
- **Module08:** Εργαλειοθήκη Foundry Local με 10 ολοκληρωμένα παραδείγματα

### Εξωτερικές εξαρτήσεις
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Περιβάλλον εκτέλεσης μοντέλων AI τοπικά, με API συμβατό με το OpenAI
  - [Τεκμηρίωση](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [Python SDK 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [JavaScript SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Πλαίσιο βελτιστοποίησης
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Εργαλειοθήκη βελτιστοποίησης μοντέλων
- [OpenVINO](https://docs.openvino.ai/) - Εργαλειοθήκη βελτιστοποίησης της Intel

## Σημειώσεις ειδικές για το έργο

### Δείγματα εφαρμογών του Module08

Το αποθετήριο περιλαμβάνει 10 ολοκληρωμένα δείγματα εφαρμογών:

1. **01-REST Chat Quickstart** - Βασική ενσωμάτωση του OpenAI SDK
2. **02-OpenAI SDK Integration** - Προηγμένες δυνατότητες SDK
3. **03-Model Discovery & Benchmarking** - Εργαλεία σύγκρισης μοντέλων
4. **04-Chainlit RAG Application** - Δημιουργία με επαυξημένη ανάκτηση
5. **05-Multi-Agent Orchestration** - Βασικός συντονισμός πρακτόρων
6. **06-Models-as-Tools Router** - Έξυπνη δρομολόγηση μοντέλων
7. **07-Direct API Client** - Ενσωμάτωση API χαμηλού επιπέδου
8. **08-Windows 11 Chat App** - Εγγενής εφαρμογή υπολογιστή Electron
9. **09-Advanced Multi-Agent System** - Σύνθετος συντονισμός πρακτόρων
10. **10-Foundry Tools Framework** - LangChain/Ενσωμάτωση με το Semantic Kernel

### Δείγματα εφαρμογών του Workshop

Το Workshop περιλαμβάνει 6 σταδιακά μαθήματα με πρακτικές υλοποιήσεις:

1. **Συνεδρία 01** - Εκκίνηση συνομιλίας με ενσωμάτωση του Foundry Local
2. **Συνεδρία 02** - Αγωγός RAG και αξιολόγηση με το RAGAS
3. **Συνεδρία 03** - Συγκριτική αξιολόγηση μοντέλων ανοιχτού κώδικα
4. **Συνεδρία 04** - Σύγκριση και επιλογή μοντέλων
5. **Συνεδρία 05** - Συστήματα συντονισμού πολλαπλών πρακτόρων
6. **Συνεδρία 06** - Δρομολόγηση μοντέλων και διαχείριση αγωγών

Κάθε δείγμα παρουσιάζει διαφορετικές πτυχές της ανάπτυξης Edge AI με το Foundry Local.

### Παράγοντες απόδοσης

- Τα SLM είναι βελτιστοποιημένα για ανάπτυξη σε edge συσκευές (2-16GB RAM)
- Η τοπική εξαγωγή συμπερασμάτων παρέχει χρόνους απόκρισης 50-500ms
- Οι τεχνικές κβαντοποίησης επιτυγχάνουν μείωση μεγέθους κατά 75% με διατήρηση του 85% της απόδοσης
- Δυνατότητες συνομιλίας σε πραγματικό χρόνο με τοπικά μοντέλα

### Ασφάλεια και απόρρητο

- Όλη η επεξεργασία γίνεται τοπικά - δεν αποστέλλονται δεδομένα στο cloud
- Κατάλληλο για εφαρμογές ευαίσθητες ως προς το απόρρητο (υγειονομική περίθαλψη, χρηματοοικονομικά)
- Καλύπτει τις απαιτήσεις κυριαρχίας δεδομένων
- Το Foundry Local εκτελείται εξ ολοκλήρου σε τοπικό υλικό

## Λήψη βοήθειας

### Τεκμηρίωση

- **Κύριο README**: [README.md](README.md) - Επισκόπηση αποθετηρίου και διαδρομές μάθησης
- **Οδηγός μελέτης**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Εκπαιδευτικοί πόροι και χρονοδιάγραμμα
- **Υποστήριξη**: [SUPPORT.md](SUPPORT.md) - Πώς να λάβετε βοήθεια
- **Ασφάλεια**: [SECURITY.md](SECURITY.md) - Αναφορά ζητημάτων ασφάλειας

### Υποστήριξη κοινότητας

- **Ζητήματα GitHub**: [Αναφέρετε σφάλματα ή ζητήστε νέες δυνατότητες](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Συζητήσεις GitHub**: [Κάντε ερωτήσεις και μοιραστείτε ιδέες](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Ζητήματα Foundry Local**: [Τεχνικά ζητήματα με το Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Επικοινωνία

- **Υπεύθυνοι συντήρησης**: Δείτε το [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Ζητήματα ασφάλειας**: Ακολουθήστε την υπεύθυνη διαδικασία γνωστοποίησης στο [SECURITY.md](SECURITY.md)
- **Υποστήριξη Microsoft**: Για εταιρική υποστήριξη, επικοινωνήστε με την εξυπηρέτηση πελατών της Microsoft

### Πρόσθετοι πόροι

- **Microsoft Learn**: [Διαδρομές μάθησης για AI και μηχανική μάθηση](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Τεκμηρίωση Foundry Local**: [Επίσημη τεκμηρίωση](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Δείγματα κοινότητας**: Ελέγξτε τις [Συζητήσεις GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) για συνεισφορές της κοινότητας

---

**Αυτό είναι ένα εκπαιδευτικό αποθετήριο που εστιάζει στη διδασκαλία της ανάπτυξης Edge AI. Ο κύριος τρόπος συνεισφοράς είναι η βελτίωση του εκπαιδευτικού περιεχομένου και η προσθήκη/και η βελτίωση δειγμάτων εφαρμογών που παρουσιάζουν έννοιες του Edge AI.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->