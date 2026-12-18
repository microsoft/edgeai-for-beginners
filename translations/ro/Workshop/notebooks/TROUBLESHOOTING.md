# Caiete de atelier - Ghid de depanare

## Cuprins

- [Probleme frecvente și soluții](#common-issues-and-solutions)
- [Probleme specifice sesiunii 04](#session-04-specific-issues)
- [Probleme specifice sesiunii 05](#session-05-specific-issues)
- [Probleme specifice sesiunii 06](#session-06-specific-issues)
- [Probleme specifice hardware-ului](#hardware-specific-issues)
- [Comenzi de diagnosticare](#diagnostic-commands)
- [Solicitarea de ajutor](#getting-help)

---

## Probleme frecvente și soluții

### 🔴 CUDA: memorie insuficientă

**Mesaj de eroare:**
```
CUDA failure 2: out of memory
```

**Cauză principală:** GPU-ul nu are suficientă memorie VRAM pentru a încărca modelul.

**Soluții:**

#### Opțiunea 1: Folosiți variante pentru CPU (Recomandată)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opțiunea 2: Folosiți modele mai mici pe GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opțiunea 3: Eliberați memoria GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opțiunea 4: Măriți memoria GPU (dacă este posibil)
- Închideți filele browserului, editoarele video sau alte aplicații GPU
- Reduceți efectele vizuale din Windows
- Folosiți GPU-ul dedicat dacă aveți atât unul integrat, cât și unul dedicat

---

### 🔴 APIConnectionError: Eroare de conexiune

**Mesaj de eroare:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Cauză principală:** Serviciul Foundry Local nu rulează sau nu este accesibil.

**Soluții:**

#### Pasul 1: Verificați starea serviciului
```bash
foundry server status
```

#### Pasul 2: Porniți serviciul dacă este oprit
```bash
foundry server start
```

#### Pasul 3: Verificați endpointul
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Pasul 4: Încărcați modelele necesare
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Pasul 5: Reporniți nucleul notebookului
După ce porniți serviciul și încărcați modelele, reporniți nucleul notebookului și rulați din nou toate celulele.

---

### 🔴 Modelul nu a fost găsit în catalog

**Mesaj de eroare:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Cauză principală:** Modelul nu este descărcat sau încărcat în Foundry Local.

**Soluții:**

#### Opțiunea 1: Descărcați și încărcați modelele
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

#### Opțiunea 2: Folosiți modul de selecție automată
Actualizați CATALOG pentru a folosi numele modelelor de bază (fără `-cpu` sufix):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK-ul Foundry Local va selecta automat cea mai potrivită variantă (CPU, GPU sau NPU) pentru hardware-ul dvs.

---

### 🔴 HttpResponseError: 500 - Încărcarea modelului a eșuat

**Mesaj de eroare:**
```
HttpResponseError: 500 - Failed loading model
```

**Cauză principală:** Fișierul modelului este corupt sau incompatibil cu hardware-ul.

**Soluții:**

#### Descărcați din nou modelul
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Folosiți o altă variantă
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Niciun modul găsit

**Mesaj de eroare:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Cauză principală:** Pachetul foundry-local-sdk nu este instalat.

**Soluții:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Prima solicitare este lentă

**Simptom:** Prima completare durează peste 30 de secunde, iar solicitările ulterioare sunt rapide.

**Cauză principală:** Acesta este un comportament normal - la prima solicitare, serviciul încarcă modelul în memorie.

**Soluții:**

#### Preîncărcați modelele
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Mențineți serviciul pornit
```bash
# Start service manually and leave it running
foundry server start
```

---

## Probleme specifice sesiunii 04

### Configurare incorectă a portului

**Problemă:** Notebookul folosește un endpoint învechit sau incorect.

**Soluție:**

1. Verificați ce endpoint folosește Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Actualizați celula 10 din notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Reporniți nucleul și rulați din nou celulele 6, 8, 10, 12, 16, 20, 22

---

### Selecție incorectă a modelului

**Problemă:** Notebookul afișează gpt-oss-20b sau qwen2.5-7b în loc de qwen2.5-1.5b

**Soluție:**

1. Reporniți nucleul notebookului (șterge starea veche a variabilelor)
2. Rulați din nou celula 10 (Setați aliasurile modelelor)
3. Rulați din nou celula 12 (Afișați configurația)
4. **Verificați:** Celula 12 ar trebui să afișeze `LLM Model: qwen2.5-1.5b`

---

### Celula de diagnosticare eșuează

**Problemă:** Celula 16 afișează „❌ Serviciul Foundry Local nu a fost găsit!"

**Soluție:**

1. Verificați dacă serviciul rulează:
```bash
foundry server status
```

2. Testați manual endpointul:
```bash
curl http://localhost:<port>/v1/models
```

3. Dacă curl funcționează, dar notebookul nu:
   - Reporniți nucleul notebookului
   - Rulați din nou celulele în ordine: 6, 8, 10, 12, 14, 16

4. Dacă curl eșuează:
   - Porniți serviciul: `foundry server start`
   - Încărcați modelele: `foundry run phi-4-mini` și `foundry run qwen2.5-1.5b`

---

### Verificarea preliminară eșuează

**Problemă:** Celula 20 afișează erori de conexiune, deși diagnosticarea a reușit

**Soluție:**

1. Verificați dacă modelele sunt încărcate:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Dacă lipsesc modele:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Rulați din nou celula 20 după ce modelele sunt încărcate

---

### Comparația eșuează și returnează valori None

**Problemă:** Celula 22 se execută, dar afișează latența ca None

**Soluție:**

1. Asigurați-vă că verificarea preliminară a reușit mai întâi (celula 20)
2. Rulați din nou celula 22 - poate fi necesară încălzirea modelelor la prima solicitare
3. Verificați dacă ambele modele sunt încărcate: `foundry model list`

---

## Probleme specifice sesiunii 05

### Agentul folosește modelul greșit

**Problemă:** Agentul nu folosește modelul așteptat

**Soluție:**

Verificați configurația:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Reporniți nucleul dacă modelele sunt incorecte.

---

### Depășirea limitei memoriei contextuale

**Problemă:** Răspunsurile agentului se degradează în timp

**Soluție:** Deja gestionat automat - agenții păstrează în memorie doar ultimele 6 mesaje.

---

## Probleme specifice sesiunii 06

### Confuzie între modelele CPU și GPU

**Problemă:** Apar erori CUDA la folosirea configurației implicite

**Soluție:** Configurația implicită folosește acum modele CPU. Dacă vedeți erori CUDA:

1. Verificați dacă folosiți catalogul CPU implicit:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Reporniți nucleul și rulați din nou toate celulele

---

### Detectarea intenției nu funcționează

**Problemă:** Solicitările sunt direcționate către modelele greșite

**Soluție:**

Testați detectarea intenției:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Actualizați RULES dacă este necesară ajustarea tiparelor.

---

## Probleme specifice hardware-ului

### GPU NVIDIA

**Verificați starea GPU-ului:**
```bash
nvidia-smi
```

**Probleme frecvente:**
- **Driver învechit**: Actualizați driverele NVIDIA
- **Nepotrivire între versiunile CUDA**: Reinstalați Foundry Local
- **Memoria GPU este fragmentată**: Reporniți sistemul

### NPU Qualcomm

**Verificați starea NPU-ului:**
```bash
foundry device info
```

**Probleme frecvente:**
- **Driverele NPU nu sunt instalate**: Instalați driverele NPU Qualcomm
- **Varianta NPU nu este disponibilă**: Folosiți varianta CPU
- **Versiunea Windows este prea veche**: Actualizați la cea mai recentă versiune de Windows 11

### Sisteme doar cu CPU

**Modele recomandate:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Sfaturi pentru performanță:**
- Folosiți cele mai mici modele
- Reduceți max_tokens
- Aveți mai multă răbdare la prima solicitare

---

## Comenzi de diagnosticare

### Verificați totul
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

### În Python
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

## Solicitarea de ajutor

### 1. Verificați jurnalele
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Probleme pe GitHub
- Căutați probleme existente: https://github.com/microsoft/Foundry-Local/issues
- Creați o problemă nouă cu:
  - Mesajul de eroare (textul complet)
  - Rezultatul comenzii `foundry server status`
  - Rezultatul comenzii `foundry --version`
  - informații despre GPU/informații despre NPU (nvidia-smi etc.)
  - Pașii pentru reproducerea problemei

### 3. Documentație
- **Depozitul principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referință CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Depanare**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Listă de verificare pentru remedieri rapide

Când apar probleme, încercați următoarele, în ordine:

- [ ] Verificați dacă serviciul rulează: `foundry server status`
- [ ] Reporniți serviciul: `foundry server stop && foundry server start`
- [ ] Verificați dacă modelul există: `foundry model list | grep phi-4-mini`
- [ ] Încărcați modelele necesare: `foundry run phi-4-mini`
- [ ] Verificați memoria GPU: `nvidia-smi` (dacă folosiți NVIDIA)
- [ ] Folosiți un alias de bază compatibil cu CPU, cum ar fi `qwen3-0.6b`; lăsați catalogul să selecteze varianta
- [ ] Reporniți nucleul notebookului
- [ ] Ștergeți rezultatele notebookului și rulați din nou toate celulele
- [ ] Reinstalați SDK-ul: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Reporniți sistemul (ca ultimă soluție)

---

## Sfaturi pentru prevenirea problemelor

### Cele mai bune practici

1. **Verificați întotdeauna mai întâi serviciul:**
   ```bash
   foundry server status
   ```

2. **Folosiți implicit variante CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Preîncărcați modelele înainte de a rula notebookurile:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Mențineți serviciul pornit:**
   - Nu opriți și nu/porniți serviciul fără să fie necesar
   - Lăsați-l să ruleze în fundal între sesiuni

5. **Monitorizați resursele:**
   - Verificați memoria GPU înainte de rulare
   - Închideți aplicațiile GPU care nu sunt necesare
   - Folosiți Managerul de activități / nvidia-smi

6. **Actualizați periodic:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Ultima actualizare:** 8 octombrie 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->