# Οδηγός ενσωμάτωσης Open WebUI + Foundry Local

Αυτός ο οδηγός δείχνει πώς να συνδέσετε το Open WebUI με το Microsoft Foundry Local, για μια επαγγελματική διεπαφή παρόμοια με το ChatGPT, με την υποστήριξη των τοπικών μοντέλων AI σας.

## Επισκόπηση

Το Open WebUI παρέχει μια σύγχρονη, εύχρηστη διεπαφή συνομιλίας που μπορεί να συνδεθεί με οποιοδήποτε API συμβατό με το OpenAI. Συνδέοντάς το με το Foundry Local, αποκτάτε:

- **Επαγγελματική διεπαφή χρήστη**: Διεπαφή παρόμοια με το ChatGPT, με σύγχρονο σχεδιασμό
- **Τοπικό απόρρητο**: Όλη η επεξεργασία γίνεται στη συσκευή σας
- **Εναλλαγή μοντέλων**: Εύκολη εναλλαγή μεταξύ διαφορετικών τοπικών μοντέλων
- **Ιστορικό συνομιλιών**: Μόνιμο ιστορικό συνομιλιών και περιεχόμενο συμφραζομένων
- **Μεταφορτώσεις αρχείων**: Δυνατότητες ανάλυσης εγγράφων και επεξεργασίας αρχείων
- **Προσαρμοσμένες περσόνες**: Προσαρμογή προτροπών συστήματος και ρόλων

## Προαπαιτούμενα

### Απαιτούμενο λογισμικό

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Φόρτωση μοντέλου

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Γρήγορη ρύθμιση (Συνιστάται)

### Βήμα 1: Εκτέλεση του Open WebUI με Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Βήμα 2: Αρχική ρύθμιση

1. **Άνοιγμα προγράμματος περιήγησης**: Μεταβείτε στη διεύθυνση `http://localhost:3000`
2. **Δημιουργία λογαριασμού**: Δημιουργήστε έναν λογαριασμό διαχειριστή (ο πρώτος χρήστης γίνεται διαχειριστής)
3. **Επαλήθευση σύνδεσης**: Τα μοντέλα θα εμφανιστούν αυτόματα στο αναπτυσσόμενο μενού

### Βήμα 3: Δοκιμή της σύνδεσης

1. Επιλέξτε το μοντέλο σας από το αναπτυσσόμενο μενού (π.χ. «qwen3-0.6b»)
2. Πληκτρολογήστε ένα δοκιμαστικό μήνυμα: "Γεια σας! Μπορείτε να συστηθείτε;"
3. Θα δείτε μια σταδιακή απόκριση από το τοπικό μοντέλο σας

## Σύνθετες ρυθμίσεις

### Μεταβλητές περιβάλλοντος

| Μεταβλητή | Σκοπός | Προεπιλογή | Παράδειγμα |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Τελικό σημείο του Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Κλειδί API (απαιτείται, αλλά δεν χρησιμοποιείται τοπικά) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Κλειδί κρυπτογράφησης περιόδου λειτουργίας | δημιουργείται αυτόματα | `your-secret-key` |
| `ENABLE_SIGNUP` | Να επιτρέπεται η εγγραφή νέων χρηστών | `True` | `False` |

### Μη αυτόματη ρύθμιση (Εναλλακτική)

Αν οι μεταβλητές περιβάλλοντος δεν λειτουργούν, κάντε τη ρύθμιση χειροκίνητα:

1. **Άνοιγμα ρυθμίσεων**: Κάντε κλικ στις Ρυθμίσεις (εικονίδιο γραναζιού)
2. **Μεταβείτε στις Συνδέσεις**: Ρυθμίσεις → Συνδέσεις → OpenAI
3. **Ορισμός στοιχείων API**:
   - Βασική διεύθυνση URL API: `http://host.docker.internal:<port>/v1`
   - Κλειδί API: `foundry-local-key` (οποιαδήποτε τιμή είναι αποδεκτή)
4. **Αποθήκευση και δοκιμή**: Κάντε κλικ στην επιλογή «Αποθήκευση» και, στη συνέχεια, δοκιμάστε με ένα μοντέλο

### Μόνιμη αποθήκευση δεδομένων

Για να διατηρούνται οι συνομιλίες και οι ρυθμίσεις:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Αντιμετώπιση προβλημάτων

### Προβλήματα σύνδεσης

**Πρόβλημα**: "Η σύνδεση απορρίφθηκε

**Λύσεις**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Το μοντέλο δεν εμφανίζεται

**Πρόβλημα**: Το Open WebUI δεν εμφανίζει μοντέλα στο αναπτυσσόμενο μενού

**Βήματα εντοπισμού σφαλμάτων**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Επιδιόρθωση**: Βεβαιωθείτε ότι το μοντέλο έχει φορτωθεί σωστά:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Προβλήματα δικτύου Docker

**Πρόβλημα**: `host.docker.internal` δεν γίνεται επίλυση

**Λύση για Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Εναλλακτική**: Βρείτε τη διεύθυνση IP του υπολογιστή σας:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Προβλήματα απόδοσης

**Αργές αποκρίσεις**:
1. Ελέγξτε ότι το μοντέλο χρησιμοποιεί επιτάχυνση GPU: `foundry model ls`
2. Βεβαιωθείτε ότι υπάρχουν επαρκείς πόροι συστήματος (Μνήμη RAM/Μνήμη GPU)
3. Για δοκιμή, εξετάστε το ενδεχόμενο χρήσης μικρότερου μοντέλου

**Προβλήματα μνήμης**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Οδηγός χρήσης

### Βασική συνομιλία

1. **Επιλογή μοντέλου**: Επιλέξτε από το αναπτυσσόμενο μενού (εμφανίζει τα μοντέλα του Foundry Local)
2. **Πληκτρολόγηση μηνύματος**: Χρησιμοποιήστε το πεδίο εισαγωγής κειμένου στο κάτω μέρος
3. **Αποστολή**: Πατήστε Enter ή κάντε κλικ στο κουμπί «Αποστολή»
4. **Προβολή απόκρισης**: Δείτε την απόκριση σε πραγματικό χρόνο καθώς δημιουργείται

### Σύνθετες λειτουργίες

**Μεταφόρτωση αρχείου**:
1. Κάντε κλικ στο εικονίδιο συνδετήρα
2. Μεταφορτώστε ένα έγγραφο (PDF, TXT κ.λπ.)
3. Κάντε ερωτήσεις σχετικά με το περιεχόμενο
4. Το μοντέλο θα αναλύσει το έγγραφο και θα απαντήσει βάσει αυτού

**Προσαρμοσμένες προτροπές συστήματος**:
1. Ρυθμίσεις → Εξατομίκευση
2. Ορίστε μια προσαρμοσμένη προτροπή συστήματος
3. Δημιουργεί σταθερή προσωπικότητα AI/συμπεριφορά

**Διαχείριση συνομιλιών**:
- **Νέα συνομιλία**: Κάντε κλικ στο «+» για να ξεκινήσετε μια νέα συνομιλία
- **Ιστορικό συνομιλιών**: Αποκτήστε πρόσβαση σε προηγούμενες συνομιλίες από την πλευρική γραμμή
- **Εξαγωγή**: Λήψη του ιστορικού συνομιλιών ως κειμένου/JSON

**Σύγκριση μοντέλων**:
1. Ανοίξτε πολλές καρτέλες του προγράμματος περιήγησης με το ίδιο Open WebUI
2. Επιλέξτε διαφορετικά μοντέλα σε κάθε καρτέλα
3. Συγκρίνετε τις απαντήσεις στις ίδιες προτροπές

### Μοτίβα ενσωμάτωσης

**Ροή εργασιών ανάπτυξης**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Ανάπτυξη σε περιβάλλον παραγωγής

### Ασφαλής ρύθμιση

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Ρύθμιση πολλών χρηστών

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Παρακολούθηση και καταγραφή

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Εκκαθάριση

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Επόμενα βήματα

### Ιδέες για βελτιώσεις

1. **Προσαρμοσμένα μοντέλα**: Προσθέστε τα δικά σας μοντέλα με περαιτέρω εκπαίδευση στο Foundry Local
2. **Ενσωμάτωση API**: Συνδεθείτε με εξωτερικά API μέσω των λειτουργιών του Open WebUI
3. **Επεξεργασία εγγράφων**: Ρυθμίστε προηγμένες διοχετεύσεις RAG
4. **Πολλαπλοί τύποι δεδομένων**: Ρυθμίστε μοντέλα όρασης για ανάλυση εικόνων

### Παράγοντες κλιμάκωσης

- **Εξισορρόπηση φορτίου**: Πολλαπλές παρουσίες του Foundry Local πίσω από αντίστροφο διακομιστή μεσολάβησης
- **Δρομολόγηση μοντέλων**: Διαφορετικά μοντέλα για διαφορετικές περιπτώσεις χρήσης
- **Διαχείριση πόρων**: Βελτιστοποίηση μνήμης GPU για ταυτόχρονους χρήστες
- **Στρατηγική δημιουργίας αντιγράφων ασφαλείας**: Τακτική δημιουργία αντιγράφων ασφαλείας των δεδομένων συνομιλιών και των ρυθμίσεων

## Αναφορές

- [Τεκμηρίωση Open WebUI](https://docs.openwebui.com/)
- [Αποθετήριο Open WebUI στο GitHub](https://github.com/open-webui/open-webui)
- [Τεκμηρίωση Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Οδηγός εγκατάστασης Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->