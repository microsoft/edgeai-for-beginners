# Delovni zvezki delavnice – vodnik za odpravljanje težav

## Kazalo

- [Pogoste težave in rešitve](#common-issues-and-solutions)
- [Posebne težave v seji 04](#session-04-specific-issues)
- [Posebne težave v seji 05](#session-05-specific-issues)
- [Posebne težave v seji 06](#session-06-specific-issues)
- [Težave, povezane s strojno opremo](#hardware-specific-issues)
- [Diagnostični ukazi](#diagnostic-commands)
- [Pridobivanje pomoči](#getting-help)

---

## Pogoste težave in rešitve

### 🔴 Premalo pomnilnika CUDA

**Sporočilo o napaki:**
```
CUDA failure 2: out of memory
```

**Osnovni vzrok:** Na grafičnem procesorju ni dovolj pomnilnika VRAM za nalaganje modela.

**Rešitve:**

#### Možnost 1: Uporabite različice za CPE (Priporočeno)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Možnost 2: Uporabite manjše modele na grafičnem procesorju
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Možnost 3: Sprostite pomnilnik grafičnega procesorja
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Možnost 4: Povečajte pomnilnik grafičnega procesorja (če je mogoče)
- Zaprite zavihke brskalnika, urejevalnike videoposnetkov ali druge aplikacije, ki uporabljajo grafični procesor
- Zmanjšajte vizualne učinke sistema Windows
- Če imate vgrajeni in ločeni grafični procesor, uporabite ločenega

---

### 🔴 APIConnectionError: Napaka povezave

**Sporočilo o napaki:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Osnovni vzrok:** Storitev Foundry Local se ne izvaja ali ni dostopna.

**Rešitve:**

#### 1. korak: Preverite stanje storitve
```bash
foundry server status
```

#### 2. korak: Zaženite zaustavljeno storitev
```bash
foundry server start
```

#### 3. korak: Preverite končno točko
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4. korak: Naložite zahtevane modele
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5. korak: Znova zaženite jedro zvezka
Ko zaženete storitev in naložite modele, znova zaženite jedro zvezka in ponovno zaženite vse celice.

---

### 🔴 Modela ni v katalogu

**Sporočilo o napaki:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Osnovni vzrok:** Model ni prenesen ali naložen v Foundry Local.

**Rešitve:**

#### Možnost 1: Prenesite in naložite modele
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

#### Možnost 2: Uporabite način samodejne izbire
Posodobite CATALOG, da bo uporabljal osnovna imena modelov (brez `-cpu` pripone):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

SDK Foundry Local bo samodejno izbral najprimernejšo različico (CPE, grafični procesor ali NPU) za vašo strojno opremo.

---

### 🔴 HttpResponseError: 500 – Nalaganje modela ni uspelo

**Sporočilo o napaki:**
```
HttpResponseError: 500 - Failed loading model
```

**Osnovni vzrok:** Datoteka modela je poškodovana ali nezdružljiva s strojno opremo.

**Rešitve:**

#### Znova prenesite model
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Uporabite drugo različico
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Modul ni najden

**Sporočilo o napaki:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Osnovni vzrok:** Paket foundry-local-sdk ni nameščen.

**Rešitve:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### Počasna prva zahteva

**Simptom:** Prvo dokončanje traja več kot 30 sekund, nadaljnje zahteve pa so hitre.

**Osnovni vzrok:** To je običajno – storitev ob prvi zahtevi naloži model v pomnilnik.

**Rešitve:**

#### Vnaprej naložite modele
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Storitev naj ostane zagnana
```bash
# Start service manually and leave it running
foundry server start
```

---

## Posebne težave v seji 04

### Napačna konfiguracija vrat

**Težava:** Zvezek uporablja zastarelo ali napačno končno točko.

**Rešitev:**

1. Preverite, katero končno točko uporablja Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Posodobite celico 10 v zvezku:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Znova zaženite jedro in ponovno zaženite celice 6, 8, 10, 12, 16, 20, 22

---

### Napačna izbira modela

**Težava:** Zvezek prikazuje gpt-oss-20b ali qwen2.5-7b namesto qwen2.5-1.5b

**Rešitev:**

1. Znova zaženite jedro zvezka (s tem počistite staro stanje spremenljivk)
2. Znova zaženite celico 10 (Nastavite vzdevke modelov)
3. Znova zaženite celico 12 (Prikaz konfiguracije)
4. **Preverite:** Celica 12 mora prikazati `LLM Model: qwen2.5-1.5b`

---

### Diagnostična celica ne deluje

**Težava:** Celica 16 prikazuje »❌ Storitev Foundry Local ni najdena!"

**Rešitev:**

1. Preverite, ali se storitev izvaja:
```bash
foundry server status
```

2. Ročno preizkusite končno točko:
```bash
curl http://localhost:<port>/v1/models
```

3. Če curl deluje, zvezek pa ne:
   - Znova zaženite jedro zvezka
   - Po vrsti znova zaženite celice 6, 8, 10, 12, 14, 16

4. Če curl ne deluje:
   - Zaženite storitev: `foundry server start`
   - Naložite modele: `foundry run phi-4-mini` in `foundry run qwen2.5-1.5b`

---

### Preverjanje pred zagonom ne uspe

**Težava:** Celica 20 prikazuje napake povezave, čeprav je diagnostika uspešna

**Rešitev:**

1. Preverite, ali so modeli naloženi:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Če manjkajo modeli:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Ko so modeli naloženi, znova zaženite celico 20

---

### Primerjava ne uspe in vrne vrednosti None

**Težava:** Celica 22 se izvede, vendar za zakasnitev prikaže None

**Rešitev:**

1. Najprej preverite, ali je preverjanje pred zagonom uspešno (Celica 20)
2. Znova zaženite celico 22 – modeli se bodo morda morali ogreti ob prvi zahtevi
3. Preverite, ali sta naložena oba modela: `foundry model list`

---

## Posebne težave v seji 05

### Agent uporablja napačen model

**Težava:** Agent ne uporablja pričakovanega modela

**Rešitev:**

Preverite konfiguracijo:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Če modeli niso pravilni, znova zaženite jedro.

---

### Prekoračitev konteksta pomnilnika

**Težava:** Odgovori agenta se sčasoma poslabšujejo

**Rešitev:** To je že samodejno urejeno – agenti v pomnilniku ohranijo le zadnjih 6 sporočil.

---

## Posebne težave v seji 06

### Zmeda med modeli CPE in grafičnega procesorja

**Težava:** Pri uporabi privzete konfiguracije prihaja do napak CUDA

**Rešitev:** Privzeta konfiguracija zdaj uporablja modele za CPE. Če se pojavijo napake CUDA:

1. Preverite, ali uporabljate privzeti katalog za CPE:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Znova zaženite jedro in ponovno zaženite vse celice

---

### Zaznavanje namena ne deluje

**Težava:** Pozivi so usmerjeni k napačnim modelom

**Rešitev:**

Preizkusite zaznavanje namena:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Po potrebi prilagodite vzorce v RULES.

---

## Težave, povezane s strojno opremo

### Grafični procesor NVIDIA

**Preverite stanje grafičnega procesorja:**
```bash
nvidia-smi
```

**Pogoste težave:**
- **Zastarel gonilnik**: Posodobite gonilnike NVIDIA
- **Neujemanje različice CUDA**: Znova namestite Foundry Local
- **Pomnilnik grafičnega procesorja je razdrobljen**: Znova zaženite sistem

### NPU Qualcomm

**Preverite stanje NPU:**
```bash
foundry device info
```

**Pogoste težave:**
- **Gonilniki NPU niso nameščeni**: Namestite gonilnike NPU Qualcomm
- **Različica za NPU ni na voljo**: Uporabite različico za CPE
- **Različica sistema Windows je prestara**: Posodobite na najnovejšo različico sistema Windows 11

### Sistemi samo s CPE

**Priporočeni modeli:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Nasveti za učinkovitost:**
- Uporabite najmanjše modele
- Zmanjšajte max_tokens
- Pri prvi zahtevi bodite potrpežljivejši

---

## Diagnostični ukazi

### Preverite vse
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

### V Pythonu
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

## Pridobivanje pomoči

### 1. Preverite dnevnike
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Težave v GitHubu
- Poiščite obstoječe težave: https://github.com/microsoft/Foundry-Local/issues
- Ustvarite novo težavo z naslednjim:
  - Sporočilo o napaki (celotno besedilo)
  - Izhod ukaza `foundry server status`
  - Izhod ukaza `foundry --version`
  - Podatki o grafičnem procesorju/Podatki o NPU (nvidia-smi itd.)
  - Koraki za ponovitev

### 3. Dokumentacija
- **Glavni repozitorij**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referenca CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Odpravljanje težav**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Seznam hitrih rešitev

Ko gre kaj narobe, poskusite po tem vrstnem redu:

- [ ] Preverite, ali se storitev izvaja: `foundry server status`
- [ ] Znova zaženite storitev: `foundry server stop && foundry server start`
- [ ] Preverite, ali model obstaja: `foundry model list | grep phi-4-mini`
- [ ] Naložite zahtevane modele: `foundry run phi-4-mini`
- [ ] Preverite pomnilnik grafičnega procesorja: `nvidia-smi` (če uporabljate NVIDIA)
- [ ] Uporabite osnovni vzdevek, ki podpira CPE, na primer `qwen3-0.6b`; katalog naj izbere ustrezno različico
- [ ] Znova zaženite jedro zvezka
- [ ] Počistite izhode zvezka in ponovno zaženite vse celice
- [ ] Znova namestite SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Znova zaženite sistem (zadnja možnost)

---

## Nasveti za preprečevanje težav

### Najboljše prakse

1. **Vedno najprej preverite storitev:**
   ```bash
   foundry server status
   ```

2. **Privzeto uporabljajte različice za CPE:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Pred zagonom zvezkov vnaprej naložite modele:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Storitev naj ostane zagnana:**
   - Ne zaustavljajte in/ne zaganjajte storitve po nepotrebnem
   - Med sejami naj deluje v ozadju

5. **Spremljajte porabo virov:**
   - Pred zagonom preverite pomnilnik grafičnega procesorja
   - Zaprite nepotrebne aplikacije, ki uporabljajo grafični procesor
   - Uporabite Upravitelja opravil / nvidia-smi

6. **Redno posodabljajte:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Nazadnje posodobljeno:** 8. oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->