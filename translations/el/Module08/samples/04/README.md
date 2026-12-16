# Παράδειγμα 04: Εφαρμογές συνομιλίας παραγωγικού περιβάλλοντος με το Chainlit

Ένα ολοκληρωμένο παράδειγμα που παρουσιάζει πολλαπλές προσεγγίσεις για τη δημιουργία εφαρμογών συνομιλίας έτοιμων για παραγωγικό περιβάλλον με χρήση του Microsoft Foundry Local, με σύγχρονες διεπαφές ιστού, αποκρίσεις ροής και προηγμένες τεχνολογίες προγράμματος περιήγησης.

## Περιλαμβάνονται

- **🚀 Εφαρμογή συνομιλίας Chainlit** (`app.py`): Εφαρμογή συνομιλίας έτοιμη για παραγωγικό περιβάλλον με ροή αποκρίσεων
- **🌐 Επίδειξη WebGPU** (`webgpu-demo/`): Συμπερασμός AI μέσω προγράμματος περιήγησης με επιτάχυνση υλικού
- **🎨 Ενσωμάτωση Open WebUI** (`open-webui-guide.md`): Επαγγελματική διεπαφή παρόμοια με το ChatGPT
- **📚 Εκπαιδευτικό σημειωματάριο** (`chainlit_app.ipynb`): Διαδραστικό εκπαιδευτικό υλικό

## Γρήγορη εκκίνηση

### 1. Εφαρμογή συνομιλίας Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Ανοίγει στη διεύθυνση: `http://localhost:8080`

### 2. Επίδειξη WebGPU στο πρόγραμμα περιήγησης

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Ανοίγει στη διεύθυνση: `http://localhost:5173`

### 3. Ρύθμιση του Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Ανοίγει στη διεύθυνση: `http://localhost:3000`

## Μοτίβα αρχιτεκτονικής

### Πίνακας αποφάσεων: τοπικά ή νέφος

| Σενάριο | Πρόταση | Αιτιολογία |
|----------|----------------|--------|
| **Δεδομένα ευαίσθητα ως προς το απόρρητο** | 🏠 Τοπικά (Foundry) | Τα δεδομένα δεν φεύγουν ποτέ από τη συσκευή |
| **Σύνθετος συλλογισμός** | ☁️ Νέφος (Azure OpenAI) | Πρόσβαση σε μεγαλύτερα μοντέλα |
| **Συνομιλία σε πραγματικό χρόνο** | 🏠 Τοπικά (Foundry) | Μικρότερη καθυστέρηση, ταχύτερες αποκρίσεις |
| **Ανάλυση εγγράφων** | 🔄 Υβριδικά | Τοπικά για εξαγωγή, στο νέφος για ανάλυση |
| **Δημιουργία κώδικα** | 🏠 Τοπικά (Foundry) | Απόρρητο + εξειδικευμένα μοντέλα |
| **Ερευνητικές εργασίες** | ☁️ Νέφος (Azure OpenAI) | Απαιτείται ευρεία βάση γνώσεων |

### Σύγκριση τεχνολογιών

| Τεχνολογία | Περίπτωση χρήσης | Πλεονεκτήματα | Μειονεκτήματα |
|------------|----------|------|------|
| **Chainlit** | Προγραμματιστές Python, γρήγορη πρωτοτυποποίηση | Εύκολη ρύθμιση, υποστήριξη ροής | Μόνο Python |
| **WebGPU** | Μέγιστο απόρρητο, περιπτώσεις χρήσης εκτός σύνδεσης | Εγγενές στο πρόγραμμα περιήγησης, δεν απαιτείται διακομιστής | Περιορισμένο μέγεθος μοντέλου |
| **Open WebUI** | Ανάπτυξη παραγωγικού περιβάλλοντος, ομάδες | Επαγγελματική διεπαφή χρήστη, διαχείριση χρηστών | Απαιτείται Docker |

## Προαπαιτούμενα

- **Foundry Local**: Εγκατεστημένο και σε λειτουργία ([Λήψη](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 έως 3.13 με εικονικό περιβάλλον
- **Chainlit**: 2.12.0, εγκατεστημένο από `Module08/requirements.txt`
- **Μοντέλο**: Ένα συμβατό τοπικό μοντέλο, όπως `qwen3-0.6b`
- **Πρόγραμμα περιήγησης**: Chrome/Edge με υποστήριξη WebGPU για επιδείξεις
- **Docker**: Για το Open WebUI (προαιρετικό)

## Εγκατάσταση και ρύθμιση

### 1. Ρύθμιση περιβάλλοντος Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Ρύθμιση του Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Εφαρμογές παραδείγματος

### Εφαρμογή συνομιλίας Chainlit

**Δυνατότητες:**
- 🚀 **Ροή σε πραγματικό χρόνο**: Τα διακριτικά εμφανίζονται καθώς δημιουργούνται
- 🛡️ **Ισχυρός χειρισμός σφαλμάτων**: Ομαλή υποβάθμιση λειτουργίας και ανάκαμψη
- 🎨 **Σύγχρονη διεπαφή χρήστη**: Επαγγελματική διεπαφή συνομιλίας, έτοιμη προς χρήση
- 🔧 **Ευέλικτη ρύθμιση**: Μεταβλητές περιβάλλοντος και αυτόματος εντοπισμός
- 📱 **Προσαρμοζόμενη σχεδίαση**: Λειτουργεί σε υπολογιστές και κινητές συσκευές

**Γρήγορη εκκίνηση:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Επίδειξη WebGPU στο πρόγραμμα περιήγησης

**Δυνατότητες:**
- 🌐 **Εγγενικό AI στο πρόγραμμα περιήγησης**: Δεν απαιτείται διακομιστής, εκτελείται εξ ολοκλήρου στο πρόγραμμα περιήγησης
- ⚡ **Επιτάχυνση WebGPU**: Επιτάχυνση υλικού όταν είναι διαθέσιμη
- 🔒 **Μέγιστο απόρρητο**: Τα δεδομένα δεν φεύγουν ποτέ από τη συσκευή σας
- 🎯 **Χωρίς εγκατάσταση**: Λειτουργεί σε κάθε συμβατό πρόγραμμα περιήγησης
- 🔄 **Ομαλή εναλλακτική λειτουργία**: Χρησιμοποιεί εναλλακτικά την CPU αν το WebGPU δεν είναι διαθέσιμο

**Εκτέλεση:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Ενσωμάτωση Open WebUI

**Δυνατότητες:**
- 🎨 **Διεπαφή παρόμοια με το ChatGPT**: Επαγγελματική, οικεία διεπαφή
- 👥 **Υποστήριξη πολλών χρηστών**: Λογαριασμοί χρηστών και ιστορικό συνομιλιών
- 📁 **Επεξεργασία αρχείων**: Μεταφόρτωση και ανάλυση εγγράφων
- 🔄 **Εναλλαγή μοντέλων**: Εύκολη εναλλαγή μεταξύ διαφορετικών μοντέλων
- 🐳 **Ανάπτυξη Docker**: Ρύθμιση με κοντέινερ, έτοιμη για παραγωγικό περιβάλλον

**Γρήγορη ρύθμιση:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Αναφορά ρυθμίσεων

### Μεταβλητές περιβάλλοντος

| Μεταβλητή | Περιγραφή | Προεπιλογή | Παράδειγμα |
|----------|-------------|---------|----------|
| `MODEL` | Ψευδώνυμο μοντέλου προς χρήση | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Τελικό σημείο Foundry Local | Αυτόματος εντοπισμός | `http://localhost:<port>` |
| `API_KEY` | Κλειδί API (προαιρετικό για τοπική χρήση) | `""` | `your-api-key` |

## Αντιμετώπιση προβλημάτων

### Συνήθη προβλήματα

**Εφαρμογή Chainlit:**

1. **Η υπηρεσία δεν είναι διαθέσιμη:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Διενέξεις θυρών:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Προβλήματα περιβάλλοντος Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Επίδειξη WebGPU:**

1. **Το WebGPU δεν υποστηρίζεται:**
   - Ενημερώστε το Chrome/Edge 113+
   - Ενεργοποιήστε το WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Ελέγξτε την κατάσταση της GPU: `chrome://gpu`
   - Η επίδειξη θα χρησιμοποιήσει αυτόματα την CPU ως εναλλακτική

2. **Σφάλματα φόρτωσης μοντέλου:**
   - Βεβαιωθείτε ότι υπάρχει σύνδεση στο διαδίκτυο για τη λήψη του μοντέλου
   - Ελέγξτε την κονσόλα του προγράμματος περιήγησης για σφάλματα CORS
   - Βεβαιωθείτε ότι η πρόσβαση γίνεται μέσω HTTP (και όχι μέσω file://)

**Open WebUI:**

1. **Άρνηση σύνδεσης:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Δεν εμφανίζονται μοντέλα:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Λίστα ελέγχου επικύρωσης

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Προηγμένη χρήση

### Βελτιστοποίηση απόδοσης

**Chainlit:**
- Χρησιμοποιήστε ροή για καλύτερη αντιληπτή απόδοση
- Εφαρμόστε συγκέντρωση συνδέσεων για υψηλή ταυτόχρονη χρήση
- Αποθηκεύστε προσωρινά τις αποκρίσεις μοντέλων για επαναλαμβανόμενα ερωτήματα
- Παρακολουθείτε τη χρήση μνήμης με μεγάλα ιστορικά συνομιλιών

**WebGPU:**
- Χρησιμοποιήστε το WebGPU για μέγιστο απόρρητο και ταχύτητα
- Εφαρμόστε κβαντοποίηση μοντέλων για μικρότερα μοντέλα
- Χρησιμοποιήστε Web Workers για επεξεργασία στο παρασκήνιο
- Αποθηκεύστε προσωρινά τα μεταγλωττισμένα μοντέλα στον αποθηκευτικό χώρο του προγράμματος περιήγησης

**Open WebUI:**
- Χρησιμοποιήστε μόνιμους τόμους για το ιστορικό συνομιλιών
- Ρυθμίστε όρια πόρων για το κοντέινερ Docker
- Εφαρμόστε στρατηγικές δημιουργίας αντιγράφων ασφαλείας για τα δεδομένα χρηστών
- Ρυθμίστε αντίστροφο διακομιστή μεσολάβησης για τον τερματισμό SSL

### Μοτίβα ενσωμάτωσης

**Υβριδικό τοπικό/νέφος:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Αγωγός πολλαπλών τρόπων:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Ανάπτυξη παραγωγικού περιβάλλοντος

### Θέματα ασφάλειας

- **Κλειδιά API**: Χρησιμοποιείτε μεταβλητές περιβάλλοντος, μην ενσωματώνετε ποτέ τις τιμές στον κώδικα
- **Δίκτυο**: Χρησιμοποιείτε HTTPS σε παραγωγικό περιβάλλον και εξετάστε τη χρήση VPN για πρόσβαση ομάδας
- **Έλεγχος πρόσβασης**: Εφαρμόστε έλεγχο ταυτότητας για το Open WebUI
- **Απόρρητο δεδομένων**: Ελέγξτε ποια δεδομένα παραμένουν τοπικά και ποια αποστέλλονται στο νέφος
- **Ενημερώσεις**: Διατηρείτε ενημερωμένα το Foundry Local και τα κοντέινερ

### Παρακολούθηση και συντήρηση

- **Έλεγχοι εύρυθμης λειτουργίας**: Εφαρμόστε παρακολούθηση τελικών σημείων
- **Καταγραφή**: Συγκεντρώστε τα αρχεία καταγραφής από όλα τα στοιχεία
- **Μετρικές**: Παρακολουθείτε τους χρόνους απόκρισης, τα ποσοστά σφαλμάτων και τη χρήση πόρων
- **Αντίγραφα ασφαλείας**: Τακτική δημιουργία αντιγράφων ασφαλείας των δεδομένων συνομιλιών και των ρυθμίσεων

## Αναφορές και πόροι

### Τεκμηρίωση
- [Τεκμηρίωση Chainlit](https://docs.chainlit.io/) - Ολοκληρωμένος οδηγός πλαισίου εργασίας
- [Τεκμηρίωση Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Επίσημη τεκμηρίωση της Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Ενσωμάτωση WebGPU
- [Τεκμηρίωση Open WebUI](https://docs.openwebui.com/) - Προηγμένη ρύθμιση

### Αρχεία παραδείγματος
- [`app.py`](../../../../../Module08/samples/04/app.py) - Εφαρμογή Chainlit παραγωγικού περιβάλλοντος
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Εκπαιδευτικό σημειωματάριο
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Συμπερασμός AI μέσω προγράμματος περιήγησης
- [`open-webui-guide.md`](./open-webui-guide.md) - Πλήρης ρύθμιση Open WebUI

### Σχετικά παραδείγματα
- [Τεκμηρίωση συνεδρίας 4](../../04.CuttingEdgeModels.md) - Πλήρης οδηγός συνεδρίας
- [Παραδείγματα Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Επίσημα παραδείγματα

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->