# Workshop Notebooks - pikaopas

## Sisällysluettelo

- [Edellytykset](#prerequisites)
- [Alkuasetukset](#initial-setup)
- [Sessio 04: Mallien vertailu](#session-04-model-comparison)
- [Sessio 05: Moniagenttinen orkestroija](#session-05-multi-agent-orchestrator)
- [Sessio 06: Aikomuspohjainen mallien reititys](#session-06-intent-based-model-routing)
- [Ympäristömuuttujat](#environment-variables)
- [Yleiset komennot](#common-commands)

---

## Edellytykset

### 1. Asenna Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Asennuksen tarkistaminen:**
```bash
foundry --version
```

### 2. Asenna Python-riippuvuudet

```bash
cd Workshop
pip install -r requirements.txt
```

Tai asenna yksitellen:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Alkuasetukset

### Käynnistä Foundry Local -palvelu

**Vaaditaan ennen minkään muistikirjan suorittamista:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Odotettu tuloste:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Lataa ja ota mallit käyttöön

Muistikirjat käyttävät oletusarvoisesti näitä malleja:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Tarkista asetukset

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sessio 04: Mallien vertailu

### Tarkoitus
Vertaa pienten kielimallien suorituskykyä (SLM) ja suurten kielimallien suorituskykyyn (LLM).

### Pika-asennus

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Muistikirjan suorittaminen

1. **Avaa** `session04_model_compare.ipynb` VS Codessa tai Jupyterissa
2. **Käynnistä ydin uudelleen** (Ydin → Käynnistä ydin uudelleen)
3. **Suorita kaikki solut** järjestyksessä

### Tärkeät asetukset

**Oletusmallit:**
- **SLM:** `phi-4-mini` (~4 Gt RAM-muistia, nopeampi)
- **LLM:** `qwen2.5-1.5b` (~3 Gt RAM-muistia, optimoitu muistinkäyttöön)

**Ympäristömuuttujat (valinnainen):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Odotettu tuloste

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Mukauttaminen

**Käytä eri malleja:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Mukautettu kehote:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Tarkistuslista

- [ ] Solu 12 näyttää oikeat mallit (phi-4-mini, qwen2.5-1.5b)
- [ ] Solu 12 näyttää oikean päätepisteen (portti <port>)
- [ ] Solun 16 diagnostiikka läpäistään (✅ Palvelu on käynnissä)
- [ ] Solun 20 käynnistystä edeltävä tarkistus läpäistään (molemmat mallit kunnossa)
- [ ] Solun 22 vertailu valmistuu ja näyttää viivearvot
- [ ] Solun 24 tarkistus näyttää 🎉 KAIKKI TARKISTUKSET LÄPÄISTY!

### Arvioitu kesto
- **Ensimmäinen suoritus:** 5–10 minuuttia (sisältäen mallien lataamisen)
- **Seuraavat suoritukset:** 1–2 minuuttia

---

## Sessio 05: Moniagenttinen orkestroija

### Tarkoitus
Esitellään moniagenttista yhteistyötä Foundry Local SDK:n avulla – agentit työskentelevät yhdessä tuottaakseen viimeisteltyjä tuloksia.

### Pika-asennus

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Muistikirjan suorittaminen

1. **Avaa** `session05_agents_orchestrator.ipynb`
2. **Käynnistä ydin uudelleen**
3. **Suorita kaikki solut** järjestyksessä

### Tärkeät asetukset

**Oletusasetus (Sama malli molemmille agenteille):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Lisäasetukset (Eri mallit):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arkkitehtuuri

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Odotettu tuloste

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Laajennukset

**Lisää agentteja:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Erätestaus:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Arvioitu kesto
- **Ensimmäinen suoritus:** 3–5 minuuttia
- **Seuraavat suoritukset:** 1–2 minuuttia kysymystä kohden

---

## Sessio 06: Aikomuspohjainen mallien reititys

### Tarkoitus
Ohjaa kehotteet älykkäästi erikoistuneille malleille havaitun aikomuksen perusteella.

### Pika-asennus

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Huomautus:** Sessio 06 käyttää oletusarvoisesti suoritinyksiköllä toimivia malleja parhaan yhteensopivuuden varmistamiseksi.

### Muistikirjan suorittaminen

1. **Avaa** `session06_models_router.ipynb`
2. **Käynnistä ydin uudelleen**
3. **Suorita kaikki solut** järjestyksessä

### Tärkeät asetukset

**Oletusluettelo (Suoritinmallit):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Vaihtoehto (Grafiikkasuoritinmallit):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Aikomuksen tunnistaminen

Reititin tunnistaa aikomuksen säännöllisten lausekkeiden avulla:

| Aikomus | Esimerkkikuvioita | Reititetään mallille |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Kaikki muu | qwen3-0.6b |

### Odotettu tuloste

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Mukauttaminen

**Lisää mukautettu aikomus:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Ota käyttöön tunnusten seuranta:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Siirtyminen grafiikkasuoritinmalleihin

Jos käytössäsi on vähintään 8 Gt VRAM-muistia:

1. Kohdassa **solu #6**, kommentoi suoritinmallien luettelo pois käytöstä
2. Poista kommentointi grafiikkasuoritinmallien luettelosta
3. Lataa grafiikkasuoritinmallit:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Käynnistä ydin uudelleen ja suorita muistikirja uudelleen

### Arvioitu kesto
- **Ensimmäinen suoritus:** 5–10 minuuttia (mallien lataaminen)
- **Seuraavat suoritukset:** 30–60 sekuntia testiä kohden

---

## Ympäristömuuttujat

### Yleiset asetukset

Aseta ennen Jupyterin käynnistämistä/VS Code:

**Windows (Komentokehote):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Muistikirjan sisäiset asetukset

Aseta minkä tahansa muistikirjan alussa:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Yleiset komennot

### Palvelun hallinta

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Mallien hallinta

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Päätepisteiden testaus

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Diagnostiikkakomennot

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Parhaat käytännöt

### Ennen minkään muistikirjan käynnistämistä

1. **Tarkista, että palvelu on käynnissä:**
   ```bash
   foundry server status
   ```

2. **Varmista, että mallit on ladattu:**
   ```bash
   foundry model list
   ```

3. **Käynnistä muistikirjan ydin uudelleen** jos suoritat uudelleen

4. **Tyhjennä kaikki tulosteet** puhtaan suorituksen varmistamiseksi

### Resurssien hallinta

1. **Käytä oletusarvoisesti suoritinmalleja** yhteensopivuuden varmistamiseksi
2. **Siirry grafiikkasuoritinmalleihin** vain jos VRAM-muistia on vähintään 8 Gt
3. **Sulje muut grafiikkasuoritinta käyttävät sovellukset** ennen suorittamista
4. **Pidä palvelu käynnissä** muistikirjaistuntojen välillä
5. **Seuraa resurssien käyttöä** Tehtävienhallinnalla / nvidia-smi:llä

### Vianmääritys

1. **Tarkista aina ensin palvelu** ennen koodin virheiden selvittämistä
2. **Käynnistä ydin uudelleen** jos asetukset vaikuttavat vanhentuneilta
3. **Suorita diagnostiikkasolut uudelleen** muutosten jälkeen
4. **Tarkista, että mallien nimet** vastaavat ladattuja malleja
5. **Varmista, että päätepisteen portti** vastaa palvelun tilaa

---

## Pikaopas: Mallialiakset

### Yleiset mallit

| Alias | Koko | Sopii parhaiten | RAM/VRAM | Muunnelmat |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Yleinen keskustelu, tiivistäminen | 4–6 Gt | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Koodin generointi, refaktorointi | 3–5 Gt | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Yleiset tehtävät, tehokas | 3–4 Gt | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Nopea, vähän resursseja kuluttava | 2–3 Gt | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Luokittelu, hyvin vähän resursseja kuluttava | 1–2 Gt | `-cpu`, `-cuda-gpu` |

### Muunnelmien nimeäminen

- **Perusnimi** (esim. `phi-4-mini`): Valitsee automaattisesti laitteistollesi parhaiten sopivan muunnelman
- **`-cpu`**: Suorittimelle optimoitu, toimii kaikkialla
- **`-cuda-gpu`**: NVIDIA-grafiikkasuorittimelle optimoitu, vaatii vähintään 8 Gt VRAM-muistia
- **`-npu`**: Qualcomm NPU:lle optimoitu, vaatii NPU-ajurit

**Suositus:** Käytä perusnimiä (ilman päätettä) ja anna Foundry Localin valita automaattisesti paras muunnelma.

---

## Onnistumisen merkit

Kaikki on valmista, kun näet:

✅ `foundry server status` näyttää tilan "running"
✅ `foundry model list` näyttää tarvitsemasi mallit
✅ Palveluun saa yhteyden oikeasta päätepisteestä
✅ Kuntotarkistus palauttaa 200 OK
✅ Muistikirjan diagnostiikkasolut läpäistään
✅ Tulosteessa ei ole yhteysvirheitä

---

## Ohjeiden saaminen

### Dokumentaatio
- **Päätietovarasto**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-viite**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Vianmääritys**: Katso `troubleshooting.md` tästä hakemistosta

### GitHub-ongelmat
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Päivitetty viimeksi:** 8. lokakuuta 2025
**Versio:** Workshop Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->