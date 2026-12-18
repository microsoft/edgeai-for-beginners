# Työpajamuistikirjat – vianmääritysopas

## Sisällysluettelo

- [Yleiset ongelmat ja ratkaisut](#common-issues-and-solutions)
- [Istunnon 04 erityisongelmat](#session-04-specific-issues)
- [Istunnon 05 erityisongelmat](#session-05-specific-issues)
- [Istunnon 06 erityisongelmat](#session-06-specific-issues)
- [Laitteistokohtaiset ongelmat](#hardware-specific-issues)
- [Diagnostiikkakomennot](#diagnostic-commands)
- [Ohjeen saaminen](#getting-help)

---

## Yleiset ongelmat ja ratkaisut

### 🔴 CUDA-muisti loppui

**Virheilmoitus:**
```
CUDA failure 2: out of memory
```

**Syy:** Grafiikkasuorittimen VRAM-muisti ei riitä mallin lataamiseen.

**Ratkaisut:**

#### Vaihtoehto 1: Käytä CPU-versioita (Suositeltu)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Vaihtoehto 2: Käytä pienempiä malleja grafiikkasuorittimella
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Vaihtoehto 3: Vapauta grafiikkasuorittimen muistia
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Vaihtoehto 4: Lisää grafiikkasuorittimen muistia (jos mahdollista)
- Sulje selaimen välilehdet, videoeditorit ja muut grafiikkasuoritinta käyttävät sovellukset
- Vähennä Windowsin visuaalisia tehosteita
- Käytä erillistä grafiikkasuoritinta, jos käytössäsi on sekä integroitu että erillinen grafiikkasuoritin

---

### 🔴 APIConnectionError: Yhteysvirhe

**Virheilmoitus:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Syy:** Foundry Local -palvelu ei ole käynnissä tai siihen ei saada yhteyttä.

**Ratkaisut:**

#### Vaihe 1: Tarkista palvelun tila
```bash
foundry server status
```

#### Vaihe 2: Käynnistä palvelu, jos se on pysäytetty
```bash
foundry server start
```

#### Vaihe 3: Varmista päätepiste
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Vaihe 4: Lataa tarvittavat mallit
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Vaihe 5: Käynnistä muistikirjan ydin uudelleen
Kun olet käynnistänyt palvelun ja ladannut mallit, käynnistä muistikirjan ydin uudelleen ja suorita kaikki solut uudestaan.

---

### 🔴 Mallia ei löydy luettelosta

**Virheilmoitus:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Syy:** Mallia ei ole ladattu tai otettu käyttöön Foundry Localissa.

**Ratkaisut:**

#### Vaihtoehto 1: Lataa ja ota mallit käyttöön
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

#### Vaihtoehto 2: Käytä automaattista valintatilaa
Päivitä CATALOG käyttämään mallien perusnimiä (ilman `-cpu` päätettä):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK valitsee automaattisesti parhaan version (CPU:lle, GPU:lle tai NPU:lle) laitteistollesi.

---

### 🔴 HttpResponseError: 500 – Mallin lataaminen epäonnistui

**Virheilmoitus:**
```
HttpResponseError: 500 - Failed loading model
```

**Syy:** Mallitiedosto on vioittunut tai ei ole yhteensopiva laitteiston kanssa.

**Ratkaisut:**

#### Lataa malli uudelleen
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Käytä toista versiota
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Moduulia ei löydy

**Virheilmoitus:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Syy:** foundry-local-sdk-pakettia ei ole asennettu.

**Ratkaisut:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Ensimmäinen pyyntö on hidas

**Oire:** Ensimmäinen täydennys kestää yli 30 sekuntia, mutta seuraavat pyynnöt ovat nopeita.

**Syy:** Tämä on normaalia – palvelu lataa mallin muistiin ensimmäisen pyynnön yhteydessä.

**Ratkaisut:**

#### Esilataa mallit
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Pidä palvelu käynnissä
```bash
# Start service manually and leave it running
foundry server start
```

---

## Istunnon 04 erityisongelmat

### Väärä porttimääritys

**Ongelma:** Muistikirja käyttää vanhentunutta tai virheellistä päätepistettä.

**Ratkaisu:**

1. Tarkista, mitä päätepistettä Foundry Local käyttää:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Päivitä muistikirjan solu 10:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Käynnistä ydin uudelleen ja suorita solut 6, 8, 10, 12, 16, 20 ja 22 uudelleen

---

### Väärän mallin valinta

**Ongelma:** Muistikirjassa näkyy qwen2.5-1.5b:n sijaan gpt-oss-20b tai qwen2.5-7b

**Ratkaisu:**

1. Käynnistä muistikirjan ydin uudelleen (tyhjentää vanhan muuttujien tilan)
2. Suorita solu 10 uudelleen (Määritä mallialiakset)
3. Suorita solu 12 uudelleen (Näytä määritys)
4. **Varmista:** Solussa 12 pitäisi näkyä `LLM Model: qwen2.5-1.5b`

---

### Diagnostiikkasolu epäonnistuu

**Ongelma:** Solussa 16 näkyy "❌ Foundry Local -palvelua ei löydy!"

**Ratkaisu:**

1. Varmista, että palvelu on käynnissä:
```bash
foundry server status
```

2. Testaa päätepistettä manuaalisesti:
```bash
curl http://localhost:<port>/v1/models
```

3. Jos curl toimii mutta muistikirja ei:
   - Käynnistä muistikirjan ydin uudelleen
   - Suorita solut järjestyksessä uudelleen: 6, 8, 10, 12, 14 ja 16

4. Jos curl ei toimi:
   - Käynnistä palvelu: `foundry server start`
   - Lataa mallit: `foundry run phi-4-mini` ja `foundry run qwen2.5-1.5b`

---

### Ennakkotarkistus epäonnistuu

**Ongelma:** Solussa 20 näkyy yhteysvirheitä, vaikka diagnostiikka onnistui

**Ratkaisu:**

1. Tarkista, että mallit on ladattu:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Jos malleja puuttuu:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Suorita solu 20 uudelleen, kun mallit on ladattu

---

### Vertailu epäonnistuu None-arvojen vuoksi

**Ongelma:** Solu 22 suoritetaan loppuun, mutta viiveenä näkyy None

**Ratkaisu:**

1. Varmista ensin, että ennakkotarkistus onnistui (solu 20)
2. Suorita solu 22 uudelleen – mallien on ehkä lämmettävä ensimmäisen pyynnön yhteydessä
3. Varmista, että molemmat mallit on ladattu: `foundry model list`

---

## Istunnon 05 erityisongelmat

### Agentti käyttää väärää mallia

**Ongelma:** Agentti ei käytä odotettua mallia

**Ratkaisu:**

Tarkista määritys:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Käynnistä ydin uudelleen, jos mallit ovat virheellisiä.

---

### Muistikonteksti ylittyy

**Ongelma:** Agentin vastaukset heikkenevät ajan myötä

**Ratkaisu:** Tämä hoidetaan jo automaattisesti – agentit säilyttävät muistissa vain 6 viimeisintä viestiä.

---

## Istunnon 06 erityisongelmat

### CPU- ja GPU-mallien sekoittuminen

**Ongelma:** CUDA-virheitä esiintyy oletusmääritystä käytettäessä

**Ratkaisu:** Oletusmääritys käyttää nyt CPU-malleja. Jos näet CUDA-virheitä:

1. Varmista, että käytät oletusarvoista CPU-luetteloa:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Käynnistä ydin uudelleen ja suorita kaikki solut uudestaan

---

### Tarkoituksen tunnistus ei toimi

**Ongelma:** Kehotteet ohjautuvat väärille malleille

**Ratkaisu:**

Testaa tarkoituksen tunnistusta:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Päivitä RULES-sääntöjä, jos malleja on tarpeen muuttaa.

---

## Laitteistokohtaiset ongelmat

### NVIDIA-grafiikkasuoritin

**Tarkista grafiikkasuorittimen tila:**
```bash
nvidia-smi
```

**Yleiset ongelmat:**
- **Vanhentunut ohjain**: Päivitä NVIDIA-ohjaimet
- **CUDA-version ristiriita**: Asenna Foundry Local uudelleen
- **Grafiikkasuorittimen muisti pirstoutunut**: Käynnistä järjestelmä uudelleen

### Qualcomm NPU

**Tarkista NPU:n tila:**
```bash
foundry device info
```

**Yleiset ongelmat:**
- **NPU-ohjaimia ei ole asennettu**: Asenna Qualcomm NPU -ohjaimet
- **NPU-versiota ei ole saatavilla**: Käytä CPU-versiota
- **Windows-versio on liian vanha**: Päivitä uusimpaan Windows 11 -versioon

### Vain CPU:ta käyttävät järjestelmät

**Suositellut mallit:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Suorituskykyvinkkejä:**
- Käytä pienimpiä malleja
- Vähennä max_tokens
- Varaa enemmän aikaa ensimmäiselle pyynnölle

---

## Diagnostiikkakomennot

### Tarkista kaikki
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

### Pythonissa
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

## Ohjeen saaminen

### 1. Tarkista lokit
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-ongelmat
- Etsi olemassa olevia ongelmia: https://github.com/microsoft/Foundry-Local/issues
- Luo uusi ongelma ja lisää siihen:
  - Virheilmoituksen (koko teksti)
  - Tuloste komennosta `foundry server status`
  - Tuloste komennosta `foundry --version`
  - GPU- tai/NPU-tiedot (nvidia-smi jne.)
  - Uudelleentuottamisen vaiheet

### 3. Dokumentaatio
- **Päävarasto**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-viite**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Vianmääritys**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Pikakorjausten tarkistuslista

Kun jokin menee pieleen, kokeile näitä järjestyksessä:

- [ ] Tarkista, että palvelu on käynnissä: `foundry server status`
- [ ] Käynnistä palvelu uudelleen: `foundry server stop && foundry server start`
- [ ] Varmista, että malli on olemassa: `foundry model list | grep phi-4-mini`
- [ ] Lataa tarvittavat mallit: `foundry run phi-4-mini`
- [ ] Tarkista grafiikkasuorittimen muisti: `nvidia-smi` (jos käytössä on NVIDIA)
- [ ] Käytä CPU:ta tukevaa perusaliasta, kuten `qwen3-0.6b`; anna luettelon valita versio
- [ ] Käynnistä muistikirjan ydin uudelleen
- [ ] Tyhjennä muistikirjan tulosteet ja suorita kaikki solut uudestaan
- [ ] Asenna SDK uudelleen: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Käynnistä järjestelmä uudelleen (viimeisenä keinona)

---

## Ennaltaehkäisyvinkkejä

### Parhaat käytännöt

1. **Tarkista aina ensin palvelu:**
   ```bash
   foundry server status
   ```

2. **Käytä oletusarvoisesti CPU-versioita:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Esilataa mallit ennen muistikirjojen suorittamista:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Pidä palvelu käynnissä:**
   - Älä pysäytä/äläkä käynnistä palvelua tarpeettomasti
   - Anna sen toimia taustalla istuntojen välillä

5. **Seuraa resursseja:**
   - Tarkista grafiikkasuorittimen muisti ennen suorittamista
   - Sulje tarpeettomat grafiikkasuoritinta käyttävät sovellukset
   - Käytä Tehtävienhallintaa / nvidia-smi:tä

6. **Päivitä säännöllisesti:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Viimeksi päivitetty:** 8. lokakuuta 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->