# Foundry Local SDK - Γρήγορη αναφορά

Τα παραδείγματα αφορούν το Foundry Local Python SDK 2.5.0. Το προϊόν είναι GA, αλλά το PyPI
ταξινομεί αυτό το πακέτο Python ως Alpha· το Foundry Local CLI βρίσκεται σε Preview.

## Εγκατάσταση

```bash
# Install the pinned Python SDK
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install Foundry Local service
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

## Διαχείριση υπηρεσιών

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# List models
foundry model list

# Download model
foundry model download qwen3-0.6b

# Get model info
foundry model info qwen3-0.6b
```

## Βασικό μοτίβο χρήσης

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

alias = "qwen3-0.6b"
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Download and load the catalog model.
model = manager.catalog.get_model(alias)
if model is None:
    raise ValueError(f"Model {alias!r} was not found in the catalog")
model.download()
model.load()
model_id = model.id

# Start the optional service before reading its bound endpoint.
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0].rstrip('/')}/v1", api_key="none")

# Chat completion
response = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

## Απόκριση ροής

```python
stream = client.chat.completions.create(
    model=model_id,
    messages=[{"role": "user", "content": "Tell me a story"}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Βοηθητικά εργαλεία workshop (Απλοποιημένα)

```python
from workshop_utils import chat_once

# Single call with caching and retry
text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "What is AI?"}],
    max_tokens=100,
    temperature=0.7
)

print(text)
print(f"Tokens used: {usage.total_tokens}")
```

## Μεταβλητές περιβάλλοντος

```python
import os

# Show token usage
os.environ['SHOW_USAGE'] = '1'

# Enable retries
os.environ['RETRY_ON_FAIL'] = '1'

# Set retry delay
os.environ['RETRY_BACKOFF'] = '2.0'

# Connect to an existing local or remote service
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>'

# Optional: bind the SDK-managed local service to a custom address
os.environ['FOUNDRY_LOCAL_BIND_URL'] = 'http://127.0.0.1:<port>'
```

## Συνήθη ψευδώνυμα μοντέλων

| Ψευδώνυμο | Μέγεθος | Κατάλληλο για |
|-------|------|----------|
| `qwen3-0.6b` | 0.6B | Συνομιλία με μικρό μοντέλο που υποστηρίζει CPU |
| `phi-4-mini` | ~4B | Γενική χρήση, σύνοψη |
| `phi-3.5-mini` | ~3.5B | Κώδικας, αναδιαμόρφωση |
| `qwen2.5-0.5b` | ~0.5B | Γρήγορη ταξινόμηση |
| `qwen2.5-coder-0.5b` | ~0.5B | Δημιουργία κώδικα |
| `qwen3-1.7b` | 1.7B | Δημιουργική γραφή |

## Χειρισμός σφαλμάτων

```python
from openai import OpenAIError

try:
    text, usage = chat_once('qwen3-0.6b', messages=[...])
except RuntimeError as e:
    print(f"Manager initialization failed: {e}")
    print("Check: foundry server status")
except OpenAIError as e:
    print(f"API call failed: {e}")
    print("Check: foundry model list")
except Exception as e:
    print(f"Unexpected error: {e}")
```

## Αντιμετώπιση προβλημάτων

### Σφάλμα σύνδεσης
```bash
# Check service
foundry server status

# Restart
foundry server stop
foundry server start

# Test endpoint
curl http://localhost:<port>/v1/models
```

### Το μοντέλο δεν βρέθηκε
```bash
# List available
foundry model list

# Download if needed
foundry model download qwen3-0.6b
```

### Σφάλμα εισαγωγής
```bash
# Reinstall SDK
pip uninstall foundry-local-sdk
pip install foundry-local-sdk==2.5.0
```

## Για προχωρημένους: Πολλαπλά μοντέλα

```python
from workshop_utils import get_client

# Initialize multiple models
models = ['phi-4-mini', 'qwen2.5-0.5b', 'phi-3.5-mini']

clients = {}
for alias in models:
    manager, client, model_id = get_client(alias)
    clients[alias] = (client, model_id)

# Use different models
for alias, (client, model_id) in clients.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "Hello"}],
        max_tokens=50
    )
    print(f"{alias}: {response.choices[0].message.content}")
```

## Συμβουλές απόδοσης

1. **Αποθηκεύστε τους clients στην προσωρινή μνήμη**: Επαναχρησιμοποιήστε `FoundryLocalManager` στιγμιότυπα
2. **Ομαδοποιήστε αιτήματα**: Επεξεργαστείτε διαδοχικά πολλά prompts
3. **Προσαρμόστε max_tokens**: Μικρότερη τιμή = ταχύτερες αποκρίσεις
4. **Προφορτώστε τα μοντέλα**: Πραγματοποιήστε λήψη πριν από τη χρήση σε παραγωγή
5. **Παρακολουθήστε τη χρήση**: Παρακολουθήστε τα tokens με `SHOW_USAGE=1`

## Πόροι

- **GitHub**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Discord**: https://aka.ms/foundry-local-discord
- **Ζητήματα**: https://github.com/microsoft/Foundry-Local/issues

---

**Γρήγορη εκκίνηση:**
```bash
# Install everything
winget install Microsoft.FoundryLocal
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Test in Python
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; from openai import OpenAI; web=Configuration.WebService(urls='http://127.0.0.1:0'); FoundryLocalManager.initialize(Configuration(app_name='workshop', web=web)); m=FoundryLocalManager.instance; model=m.catalog.get_model('qwen3-0.6b'); model.download(); model.load(); m.start_web_service(); c=OpenAI(base_url=m.urls[0]+'/v1', api_key='none'); r=c.chat.completions.create(model=model.id, messages=[{'role':'user','content':'Hi'}]); print(r.choices[0].message.content)"
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->