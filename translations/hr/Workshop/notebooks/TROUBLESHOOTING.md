# Bilježnice radionice – vodič za rješavanje problema

## Sadržaj

- [Uobičajeni problemi i rješenja](#common-issues-and-solutions)
- [Problemi specifični za sesiju 04](#session-04-specific-issues)
- [Problemi specifični za sesiju 05](#session-05-specific-issues)
- [Problemi specifični za sesiju 06](#session-06-specific-issues)
- [Problemi specifični za hardver](#hardware-specific-issues)
- [Dijagnostičke naredbe](#diagnostic-commands)
- [Zatražite pomoć](#getting-help)

---

## Uobičajeni problemi i rješenja

### 🔴 Nedovoljno memorije CUDA

**Poruka o pogrešci:**
```
CUDA failure 2: out of memory
```

**Osnovni uzrok:** GPU nema dovoljno VRAM-a za učitavanje modela.

**Rješenja:**

#### Opcija 1: upotrijebite varijante za CPU (Preporučeno)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opcija 2: upotrijebite manje modele na GPU-u
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opcija 3: oslobodite memoriju GPU-a
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opcija 4: povećajte memoriju GPU-a (ako je moguće)
- Zatvorite kartice preglednika, uređivače videozapisa i druge aplikacije koje upotrebljavaju GPU
- Smanjite vizualne efekte sustava Windows
- Upotrijebite zaseban GPU ako imate integrirani i zaseban GPU

---

### 🔴 APIConnectionError: pogreška veze

**Poruka o pogrešci:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Osnovni uzrok:** Usluga Foundry Local nije pokrenuta ili joj nije moguće pristupiti.

**Rješenja:**

#### 1. korak: provjerite status usluge
```bash
foundry server status
```

#### 2. korak: pokrenite uslugu ako je zaustavljena
```bash
foundry server start
```

#### 3. korak: provjerite krajnju točku
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4. korak: učitajte potrebne modele
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5. korak: ponovno pokrenite jezgru bilježnice
Nakon pokretanja usluge i učitavanja modela ponovno pokrenite jezgru bilježnice i izvršite sve ćelije.

---

### 🔴 Model nije pronađen u katalogu

**Poruka o pogrešci:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Osnovni uzrok:** Model nije preuzet ni učitan u Foundry Local.

**Rješenja:**

#### Opcija 1: preuzmite i učitajte modele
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

#### Opcija 2: upotrijebite način automatskog odabira
Ažurirajte CATALOG tako da upotrebljava osnovne nazive modela (bez `-cpu` sufiksa):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK automatski će odabrati najbolju varijantu (CPU, GPU ili NPU) za vaš hardver.

---

### 🔴 HttpResponseError: 500 – učitavanje modela nije uspjelo

**Poruka o pogrešci:**
```
HttpResponseError: 500 - Failed loading model
```

**Osnovni uzrok:** Datoteka modela oštećena je ili nije kompatibilna s hardverom.

**Rješenja:**

#### Ponovno preuzmite model
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Upotrijebite drugu varijantu
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: modul nije pronađen

**Poruka o pogrešci:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Osnovni uzrok:** Paket foundry-local-sdk nije instaliran.

**Rješenja:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Prvi zahtjev je spor

**Simptom:** Prvo dovršavanje traje više od 30 sekundi, a sljedeći su zahtjevi brzi.

**Osnovni uzrok:** To je uobičajeno ponašanje – usluga pri prvom zahtjevu učitava model u memoriju.

**Rješenja:**

#### Unaprijed učitajte modele
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Ostavite uslugu pokrenutom
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemi specifični za sesiju 04

### Pogrešna konfiguracija priključka

**Problem:** Bilježnica upotrebljava zastarjelu ili netočnu krajnju točku.

**Rješenje:**

1. Provjerite koju krajnju točku upotrebljava Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Ažurirajte ćeliju 10 u bilježnici:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Ponovno pokrenite jezgru i izvršite ćelije 6, 8, 10, 12, 16, 20, 22

---

### Pogrešan odabir modela

**Problem:** Bilježnica prikazuje gpt-oss-20b ili qwen2.5-7b umjesto qwen2.5-1.5b

**Rješenje:**

1. Ponovno pokrenite jezgru bilježnice (briše prethodno stanje varijabli)
2. Ponovno izvršite ćeliju 10 (Postavite pseudonime modela)
3. Ponovno izvršite ćeliju 12 (Prikažite konfiguraciju)
4. **Provjerite:** Ćelija 12 trebala bi prikazivati `LLM Model: qwen2.5-1.5b`

---

### Dijagnostička ćelija ne uspijeva

**Problem:** Ćelija 16 prikazuje „❌ Usluga Foundry Local nije pronađena!"

**Rješenje:**

1. Provjerite je li usluga pokrenuta:
```bash
foundry server status
```

2. Ručno testirajte krajnju točku:
```bash
curl http://localhost:<port>/v1/models
```

3. Ako curl radi, ali bilježnica ne radi:
   - Ponovno pokrenite jezgru bilježnice
   - Ponovno izvršite ćelije redom: 6, 8, 10, 12, 14, 16

4. Ako curl ne radi:
   - Pokrenite uslugu: `foundry server start`
   - Učitajte modele: `foundry run phi-4-mini` i `foundry run qwen2.5-1.5b`

---

### Provjera prije pokretanja ne uspijeva

**Problem:** Ćelija 20 prikazuje pogreške veze iako je dijagnostika prošla

**Rješenje:**

1. Provjerite jesu li modeli učitani:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ako nedostaju modeli:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Ponovno izvršite ćeliju 20 nakon učitavanja modela

---

### Usporedba ne uspijeva i prikazuje vrijednosti None

**Problem:** Ćelija 22 dovrši se, ali prikazuje latenciju kao None

**Rješenje:**

1. Najprije provjerite je li provjera prije pokretanja prošla (Ćelija 20)
2. Ponovno izvršite ćeliju 22 – modeli će se možda morati zagrijati pri prvom zahtjevu
3. Provjerite jesu li oba modela učitana: `foundry model list`

---

## Problemi specifični za sesiju 05

### Agent upotrebljava pogrešan model

**Problem:** Agent ne upotrebljava očekivani model

**Rješenje:**

Provjerite konfiguraciju:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Ponovno pokrenite jezgru ako modeli nisu ispravni.

---

### Prekoračenje memorijskog konteksta

**Problem:** Odgovori agenta s vremenom postaju lošiji

**Rješenje:** To se već automatski rješava – agenti u memoriji zadržavaju samo posljednjih 6 poruka.

---

## Problemi specifični za sesiju 06

### Zabuna oko CPU i GPU modela

**Problem:** Pojavljuju se pogreške CUDA pri upotrebi zadane konfiguracije

**Rješenje:** Zadana konfiguracija sada upotrebljava CPU modele. Ako se pojave pogreške CUDA:

1. Provjerite upotrebljavate li zadani CPU katalog:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Ponovno pokrenite jezgru i izvršite sve ćelije

---

### Prepoznavanje namjere ne radi

**Problem:** Upiti se usmjeravaju na pogrešne modele

**Rješenje:**

Testirajte prepoznavanje namjere:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Ažurirajte RULES ako je potrebno prilagoditi obrasce.

---

## Problemi specifični za hardver

### NVIDIA GPU

**Provjera statusa GPU-a:**
```bash
nvidia-smi
```

**Uobičajeni problemi:**
- **Upravljački program je zastario**: Ažurirajte upravljačke programe NVIDIA
- **Nepodudaranje verzije CUDA**: Ponovno instalirajte Foundry Local
- **Memorija GPU-a je fragmentirana**: Ponovno pokrenite sustav

### Qualcomm NPU

**Provjera statusa NPU-a:**
```bash
foundry device info
```

**Uobičajeni problemi:**
- **Upravljački programi za NPU nisu instalirani**: Instalirajte upravljačke programe za Qualcomm NPU
- **Varijanta za NPU nije dostupna**: Upotrijebite varijantu za CPU
- **Verzija sustava Windows je prestara**: Ažurirajte na najnoviju verziju sustava Windows 11

### Sustavi koji upotrebljavaju samo CPU

**Preporučeni modeli:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Savjeti za performanse:**
- Upotrebljavajte najmanje modele
- Smanjite max_tokens
- Budite strpljiviji pri prvom zahtjevu

---

## Dijagnostičke naredbe

### Provjerite sve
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

### U Pythonu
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

## Zatražite pomoć

### 1. Provjerite zapisnike
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problemi na GitHubu
- Pretražite postojeće probleme: https://github.com/microsoft/Foundry-Local/issues
- Prilikom izrade novog problema navedite:
  - Poruka o pogrešci (cijeli tekst)
  - Izlaz naredbe `foundry server status`
  - Izlaz naredbe `foundry --version`
  - GPU/informacije o NPU-u (nvidia-smi itd.)
  - Koraci za ponavljanje problema

### 3. Dokumentacija
- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referenca za CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Rješavanje problema**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Popis za brza rješenja

Kada nešto pođe po zlu, pokušajte ovim redom:

- [ ] Provjerite je li usluga pokrenuta: `foundry server status`
- [ ] Ponovno pokrenite uslugu: `foundry server stop && foundry server start`
- [ ] Provjerite postoji li model: `foundry model list | grep phi-4-mini`
- [ ] Učitajte potrebne modele: `foundry run phi-4-mini`
- [ ] Provjerite memoriju GPU-a: `nvidia-smi` (ako koristite NVIDIA)
- [ ] Upotrijebite osnovni pseudonim kompatibilan s CPU-om, kao što je `qwen3-0.6b`; prepustite katalogu odabir varijante
- [ ] Ponovno pokrenite jezgru bilježnice
- [ ] Očistite izlaze bilježnice i ponovno izvršite sve ćelije
- [ ] Ponovno instalirajte SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Ponovno pokrenite sustav (u krajnjem slučaju)

---

## Savjeti za sprječavanje problema

### Najbolji postupci

1. **Uvijek najprije provjerite uslugu:**
   ```bash
   foundry server status
   ```

2. **Zadano upotrebljavajte varijante za CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Unaprijed učitajte modele prije pokretanja bilježnica:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Ostavite uslugu pokrenutom:**
   - Nemojte zaustavljati ni/pokretati uslugu bez potrebe
   - Ostavite je da radi u pozadini između sesija

5. **Pratite resurse:**
   - Prije pokretanja provjerite memoriju GPU-a
   - Zatvorite nepotrebne aplikacije koje upotrebljavaju GPU
   - Upotrijebite Upravitelj zadataka / nvidia-smi

6. **Redovito ažurirajte:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Posljednje ažuriranje:** 8. listopada 2025.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->