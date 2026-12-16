# Esimerkki 04: tuotantokäyttöön tarkoitetut keskustelusovellukset Chainlitillä

Kattava esimerkki, jossa esitellään useita tapoja rakentaa tuotantokäyttöön soveltuvia keskustelusovelluksia Microsoft Foundry Localin avulla. Esimerkissä käytetään moderneja verkkokäyttöliittymiä, suoratoistovastauksia ja huipputason selaintekniikoita.

## Sisältö

- **🚀 Chainlit-keskustelusovellus** (`app.py`): Tuotantokäyttöön valmis keskustelusovellus suoratoistolla
- **🌐 WebGPU-demo** (`webgpu-demo/`): selainpohjainen tekoälypäättely laitteistokiihdytyksellä
- **🎨 Open WebUI -integraatio** (`open-webui-guide.md`): ammattimainen, ChatGPT:n kaltainen käyttöliittymä
- **📚 Opetuskäyttöön tarkoitettu muistikirja** (`chainlit_app.ipynb`): vuorovaikutteista oppimateriaalia

## Pika-aloitus

### 1. Chainlit-keskustelusovellus

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Avautuu osoitteessa: `http://localhost:8080`

### 2. WebGPU-selaindemo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Avautuu osoitteessa: `http://localhost:5173`

### 3. Open WebUI -määritys

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Avautuu osoitteessa: `http://localhost:3000`

## Arkkitehtuurimallit

### Paikallisen ja pilvipalvelun valintamatriisi

| Käyttötapaus | Suositus | Perustelu |
|----------|----------------|--------|
| **Tietosuojan kannalta arkaluonteiset tiedot** | 🏠 Paikallinen (Foundry) | Tiedot eivät koskaan poistu laitteesta |
| **Monimutkainen päättely** | ☁️ Pilvipalvelu (Azure OpenAI) | Käytettävissä suuremmat mallit |
| **Reaaliaikainen keskustelu** | 🏠 Paikallinen (Foundry) | Pienempi viive ja nopeammat vastaukset |
| **Asiakirjojen analysointi** | 🔄 Hybridi | Paikallisesti poimintaan, pilvipalvelussa analysointiin |
| **Koodin generointi** | 🏠 Paikallinen (Foundry) | Tietosuoja + erikoistuneet mallit |
| **Tutkimustehtävät** | ☁️ Pilvipalvelu (Azure OpenAI) | Tarvitaan laaja tietopohja |

### Teknologioiden vertailu

| Teknologia | Käyttötapaus | Edut | Haitat |
|------------|----------|------|------|
| **Chainlit** | Python-kehittäjät, nopea prototypointi | Helppo käyttöönotto, suoratoiston tuki | Vain Python |
| **WebGPU** | Mahdollisimman hyvä tietosuoja, offline-käyttö | Natiivi selaimessa, palvelinta ei tarvita | Mallin koko on rajallinen |
| **Open WebUI** | Tuotantokäyttöönotto, tiimit | Ammattimainen käyttöliittymä, käyttäjien hallinta | Edellyttää Dockeria |

## Edellytykset

- **Foundry Local**: Asennettuna ja käynnissä ([Lataa](https://aka.ms/foundry-local-installer))
- **Python**: 3.11–3.13 virtuaaliympäristössä
- **Chainlit**: 2.12.0, asennettu komennolla `Module08/requirements.txt`
- **Malli**: Yhteensopiva paikallinen malli, kuten `qwen3-0.6b`
- **Selain**: Chrome/Edge WebGPU-tuella demoja varten
- **Docker**: Open WebUI:ta varten (valinnainen)

## Asennus ja määritys

### 1. Python-ympäristön määritys

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Localin määritys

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

## Esimerkkisovellukset

### Chainlit-keskustelusovellus

**Ominaisuudet:**
- 🚀 **Reaaliaikainen suoratoisto**: Tunnukset tulevat näkyviin sitä mukaa kuin niitä luodaan
- 🛡️ **Vankka virheenkäsittely**: Hallittu toiminnan heikkeneminen ja palautuminen
- 🎨 **Moderni käyttöliittymä**: Ammattimainen keskustelukäyttöliittymä heti käyttövalmiina
- 🔧 **Joustava määritys**: Ympäristömuuttujat ja automaattinen tunnistus
- 📱 **Mukautuva suunnittelu**: Toimii pöytäkoneilla ja mobiililaitteilla

**Pika-aloitus:**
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

### WebGPU-selaindemo

**Ominaisuudet:**
- 🌐 **Selaimessa toimiva tekoäly**: Palvelinta ei tarvita, kaikki toimii suoraan selaimessa
- ⚡ **WebGPU-kiihdytys**: Laitteistokiihdytys käytettävissä olevilla laitteilla
- 🔒 **Mahdollisimman hyvä tietosuoja**: Tiedot eivät koskaan poistu laitteestasi
- 🎯 **Ei asennusta**: Toimii missä tahansa yhteensopivassa selaimessa
- 🔄 **Hallittu varatoiminto**: Siirtyy käyttämään suoritinta, jos WebGPU ei ole käytettävissä

**Suoritus:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open WebUI -integraatio

**Ominaisuudet:**
- 🎨 **ChatGPT:n kaltainen käyttöliittymä**: Ammattimainen ja tuttu käyttöliittymä
- 👥 **Usean käyttäjän tuki**: Käyttäjätilit ja keskusteluhistoria
- 📁 **Tiedostojen käsittely**: Lataa ja analysoi asiakirjoja
- 🔄 **Mallin vaihtaminen**: Helppo vaihtaa eri mallien välillä
- 🐳 **Käyttöönotto Dockerilla**: Tuotantokäyttöön valmis kontitettuun ympäristöön perustuva määritys

**Pika-asennus:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Määritysopas

### Ympäristömuuttujat

| Muuttuja | Kuvaus | Oletusarvo | Esimerkki |
|----------|-------------|---------|----------|
| `MODEL` | Käytettävä mallin alias | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry Local -päätepiste | Tunnistetaan automaattisesti | `http://localhost:<port>` |
| `API_KEY` | API-avain (valinnainen paikallisessa käytössä) | `""` | `your-api-key` |

## Vianmääritys

### Yleisiä ongelmia

**Chainlit-sovellus:**

1. **Palvelu ei ole käytettävissä:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Porttiristiriidat:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Python-ympäristön ongelmat:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-demo:**

1. **WebGPU ei ole tuettu:**
   - Päivitä Chrome/tai Edge-versioon 113 tai uudempaan
   - Ota WebGPU käyttöön: `chrome://flags/#enable-unsafe-webgpu`
   - Tarkista näytönohjaimen tila: `chrome://gpu`
   - Demo siirtyy automaattisesti käyttämään suoritinta

2. **Mallin latausvirheet:**
   - Varmista, että internet-yhteys toimii mallin lataamista varten
   - Tarkista selaimen konsolista CORS-virheet
   - Varmista, että sisältöä tarjotaan HTTP:n kautta (ei file:-protokollan kautta//)

**Open WebUI:**

1. **Yhteyttä ei voitu muodostaa:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Mallit eivät näy:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Tarkistuslista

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

## Edistynyt käyttö

### Suorituskyvyn optimointi

**Chainlit:**
- Käytä suoratoistoa, jotta suorituskyky vaikuttaa paremmalta
- Ota käyttöön yhteyksien yhdistäminen suuren samanaikaisuuden hallintaan
- Tallenna mallin vastaukset välimuistiin toistuvia kyselyitä varten
- Seuraa muistinkäyttöä, kun keskusteluhistoria on laaja

**WebGPU:**
- Käytä WebGPU:ta tietosuojan ja nopeuden maksimoimiseksi
- Toteuta mallien kvantisointi pienempiä malleja varten
- Käytä Web Workereita taustakäsittelyyn
- Tallenna käännetyt mallit selaimen tallennustilaan välimuistiksi

**Open WebUI:**
- Käytä pysyviä taltioita keskusteluhistorian tallentamiseen
- Määritä Docker-kontin resurssirajat
- Toteuta käyttäjätietojen varmuuskopiointikäytännöt
- Määritä käänteisvälityspalvelin SSL-yhteyden päättämistä varten

### Integraatiomallit

**Paikallinen hybridi/Pilvipalvelu:**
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

**Monimuotoinen käsittelyputki:**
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

## Tuotantokäyttöönotto

### Tietoturvaan liittyviä huomioita

- **API-avaimet**: Käytä ympäristömuuttujia, älä koskaan kirjoita avaimia suoraan koodiin
- **Verkko**: Käytä tuotannossa HTTPS-yhteyttä ja harkitse VPN-yhteyttä tiimin käyttöön
- **Käyttöoikeuksien hallinta**: Ota käyttöön Open WebUI:n todennus
- **Tietosuoja**: Tarkista, mitkä tiedot pysyvät paikallisina ja mitkä siirtyvät pilvipalveluun
- **Päivitykset**: Pidä Foundry Local ja kontit ajan tasalla

### Valvonta ja ylläpito

- **Kuntotarkistukset**: Ota käyttöön päätepisteiden valvonta
- **Lokitus**: Keskitä kaikkien komponenttien lokit
- **Mittarit**: Seuraa vasteaikoja, virhetiheyksiä ja resurssien käyttöä
- **Varmuuskopiointi**: Varmuuskopioi keskustelutiedot ja määritykset säännöllisesti

## Viitteet ja resurssit

### Ohjeet
- [Chainlit-dokumentaatio](https://docs.chainlit.io/) – Kattava kehysopas
- [Foundry Local -dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) – Microsoftin viralliset ohjeet
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) – WebGPU-integraatio
- [Open WebUI -dokumentaatio](https://docs.openwebui.com/) – Edistynyt määritys

### Esimerkkitiedostot
- [`app.py`](../../../../../Module08/samples/04/app.py) – Tuotantokäyttöön tarkoitettu Chainlit-sovellus
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) – Opetuskäyttöön tarkoitettu muistikirja
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) – Selainpohjainen tekoälypäättely
- [`open-webui-guide.md`](./open-webui-guide.md) – Open WebUI:n täydellinen määritys

### Aiheeseen liittyvät esimerkit
- [Istunnon 4 dokumentaatio](../../04.CuttingEdgeModels.md) – Istunnon täydellinen opas
- [Foundry Local -esimerkit](https://github.com/microsoft/foundry-local/tree/main/samples) – Viralliset esimerkit

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->