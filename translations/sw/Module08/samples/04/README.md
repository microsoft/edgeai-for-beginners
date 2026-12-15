# Mfano 04: Programu za Gumzo za Uzalishaji kwa kutumia Chainlit

Mfano wa kina unaoonyesha mbinu mbalimbali za kuunda programu za gumzo zilizo tayari kwa matumizi ya uzalishaji kwa kutumia Microsoft Foundry Local, zikiwa na violesura vya kisasa vya wavuti, majibu yanayotiririshwa, na teknolojia za kisasa za vivinjari.

## Vilivyojumuishwa

- **🚀 Programu ya Gumzo ya Chainlit** (`app.py`): Programu ya gumzo iliyo tayari kwa matumizi ya uzalishaji yenye utiririshaji
- **🌐 Onyesho la WebGPU** (`webgpu-demo/`): Utekelezaji wa AI kwenye kivinjari unaotumia uharakishaji wa maunzi
- **🎨 Uunganishaji wa Open WebUI** (`open-webui-guide.md`): Kiolesura cha kitaalamu kinachofanana na ChatGPT
- **📚 Daftari la Kujifunzia** (`chainlit_app.ipynb`): Nyenzo shirikishi za kujifunzia

## Anza Haraka

### 1. Programu ya Gumzo ya Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Hufunguka kwenye: `http://localhost:8080`

### 2. Onyesho la WebGPU kwenye Kivinjari

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Hufunguka kwenye: `http://localhost:5173`

### 3. Usanidi wa Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Hufunguka kwenye: `http://localhost:3000`

## Miundo ya Usanifu

### Jedwali la Uamuzi kati ya Ndani na Wingu

| Hali | Pendekezo | Sababu |
|----------|----------------|--------|
| **Data Nyeti kwa Faragha** | 🏠 Ndani (Foundry) | Data haiondoki kamwe kwenye kifaa |
| **Hoja Changamani** | ☁️ Wingu (Azure OpenAI) | Ufikiaji wa miundo mikubwa zaidi |
| **Gumzo la Wakati Halisi** | 🏠 Ndani (Foundry) | Kuchelewa kidogo, majibu ya haraka zaidi |
| **Uchambuzi wa Hati** | 🔄 Mseto | Ya ndani kwa uchimbaji, wingu kwa uchambuzi |
| **Uzalishaji wa Msimbo** | 🏠 Ndani (Foundry) | Faragha + miundo maalum |
| **Kazi za Utafiti** | ☁️ Wingu (Azure OpenAI) | Inahitaji msingi mpana wa maarifa |

### Ulinganisho wa Teknolojia

| Teknolojia | Matumizi | Faida | Hasara |
|------------|----------|------|------|
| **Chainlit** | Wasanidi wa Python, uundaji wa mifano kwa haraka | Usanidi rahisi, usaidizi wa utiririshaji | Python pekee |
| **WebGPU** | Faragha ya juu zaidi, matumizi bila mtandao | Hufanya kazi moja kwa moja kwenye kivinjari, hakuna seva inayohitajika | Ukubwa wa modeli ni mdogo |
| **Open WebUI** | Usambazaji wa uzalishaji, timu | Kiolesura cha kitaalamu, usimamizi wa watumiaji | Inahitaji Docker |

## Mahitaji ya Awali

- **Foundry Local**: Imesakinishwa na inaendeshwa ([Pakua](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 hadi 3.13 yenye mazingira pepe
- **Chainlit**: 2.12.0, imesakinishwa kutoka `Module08/requirements.txt`
- **Modeli**: Modeli ya ndani inayooana, kama vile `qwen3-0.6b`
- **Kivinjari**: Chrome/Edge yenye usaidizi wa WebGPU kwa maonyesho
- **Docker**: Kwa Open WebUI (si lazima)

## Usakinishaji na Usanidi

### 1. Usanidi wa Mazingira ya Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Usanidi wa Foundry Local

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

## Programu za Mfano

### Programu ya Gumzo ya Chainlit

**Vipengele:**
- 🚀 **Utiririshaji wa Wakati Halisi**: Tokeni huonekana zinapozalishwa
- 🛡️ **Udhibiti Imara wa Makosa**: Kushughulikia hitilafu na kurejesha utendaji kwa utulivu
- 🎨 **Kiolesura cha Kisasa**: Kiolesura cha kitaalamu cha gumzo kinachopatikana tayari
- 🔧 **Usanidi Unaonyumbulika**: Vigezo vya mazingira na utambuzi wa kiotomatiki
- 📱 **Muundo Unaobadilika**: Hufanya kazi kwenye vifaa vya mezani na vya mkononi

**Anza Haraka:**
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

### Onyesho la WebGPU kwenye Kivinjari

**Vipengele:**
- 🌐 **AI inayofanya kazi moja kwa moja kwenye kivinjari**: Haihitaji seva, hufanya kazi kikamilifu ndani ya kivinjari
- ⚡ **Uharakishaji wa WebGPU**: Uharakishaji wa maunzi unapopatikana
- 🔒 **Faragha ya Juu Zaidi**: Data haiondoki kamwe kwenye kifaa chako
- 🎯 **Hakuna Usakinishaji**: Hufanya kazi kwenye kivinjari chochote kinachooana
- 🔄 **Kibadala Laini**: Hutumia CPU kama WebGPU haipatikani

**Inaendeshwa:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Uunganishaji wa Open WebUI

**Vipengele:**
- 🎨 **Kiolesura kinachofanana na ChatGPT**: Kiolesura cha kitaalamu na kinachofahamika
- 👥 **Usaidizi wa Watumiaji Wengi**: Akaunti za watumiaji na historia ya mazungumzo
- 📁 **Uchakataji wa Faili**: Pakia na uchanganue hati
- 🔄 **Kubadilisha Modeli**: Kubadilisha modeli tofauti kwa urahisi
- 🐳 **Usambazaji wa Docker**: Usanidi wa kontena ulio tayari kwa matumizi ya uzalishaji

**Usanidi wa Haraka:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Marejeleo ya Usanidi

### Vigezo vya Mazingira

| Kigezo | Maelezo | Chaguomsingi | Mfano |
|----------|-------------|---------|----------|
| `MODEL` | Jina mbadala la modeli litakalotumika | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Mwisho wa Foundry Local | Imetambuliwa kiotomatiki | `http://localhost:<port>` |
| `API_KEY` | Ufunguo wa API (si lazima kwa matumizi ya ndani) | `""` | `your-api-key` |

## Utatuzi wa Matatizo

### Matatizo ya Kawaida

**Programu ya Chainlit:**

1. **Huduma haipatikani:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Migongano ya bandari:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Matatizo ya mazingira ya Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Onyesho la WebGPU:**

1. **WebGPU haitumiki:**
   - Sasisha hadi Chrome/Edge 113+
   - Washa WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Angalia hali ya GPU: `chrome://gpu`
   - Onyesho litabadilika na kutumia CPU kiotomatiki

2. **Hitilafu za kupakia modeli:**
   - Hakikisha kuwa kuna muunganisho wa intaneti ili kupakua modeli
   - Angalia hitilafu za CORS kwenye dashibodi ya kivinjari
   - Hakikisha unaihudumia kupitia HTTP (si file://)

**Open WebUI:**

1. **Muunganisho umekataliwa:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modeli hazionekani:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Orodha Hakiki ya Uthibitishaji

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

## Matumizi ya Kina

### Uboreshaji wa Utendaji

**Chainlit:**
- Tumia utiririshaji ili utendaji uonekane bora zaidi
- Tekeleza mkusanyiko wa miunganisho ili kusaidia matumizi mengi kwa wakati mmoja
- Hifadhi majibu ya modeli kwenye akiba kwa hoja zinazojirudia
- Fuatilia matumizi ya kumbukumbu kwa historia ndefu za mazungumzo

**WebGPU:**
- Tumia WebGPU kwa faragha na kasi ya juu zaidi
- Tekeleza upunguzaji wa ukubwa wa modeli kwa modeli ndogo zaidi
- Tumia Web Workers kwa uchakataji wa chinichini
- Hifadhi modeli zilizokusanywa kwenye hifadhi ya kivinjari

**Open WebUI:**
- Tumia hifadhi endelevu kwa historia ya mazungumzo
- Sanidi vikomo vya rasilimali kwa kontena la Docker
- Tekeleza mikakati ya kuhifadhi nakala za data za watumiaji
- Sanidi proksi ya nyuma ili kukamilisha SSL

### Miundo ya Uunganishaji

**Mseto wa Ndani/Wingu:**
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

**Mtiririko wa Kazi wa Miundo Nyingi:**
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

## Usambazaji wa Uzalishaji

### Mazingatio ya Usalama

- **Vifunguo vya API**: Tumia vigezo vya mazingira; usiviweke moja kwa moja kwenye msimbo kamwe
- **Mtandao**: Tumia HTTPS katika mazingira ya uzalishaji; zingatia VPN kwa ufikiaji wa timu
- **Udhibiti wa Ufikiaji**: Tekeleza uthibitishaji kwa Open WebUI
- **Faragha ya Data**: Kagua ni data gani inabaki ndani na ipi huenda kwenye wingu
- **Masasisho**: Sasisha Foundry Local na kontena

### Ufuatiliaji na Matengenezo

- **Ukaguzi wa Hali**: Tekeleza ufuatiliaji wa miisho
- **Uwekaji wa Kumbukumbu**: Kusanya kumbukumbu kutoka kwa vipengele vyote sehemu moja
- **Vipimo**: Fuatilia muda wa majibu, viwango vya hitilafu na matumizi ya rasilimali
- **Hifadhi Nakala**: Hifadhi nakala za mara kwa mara za data za mazungumzo na usanidi

## Marejeleo na Rasilimali

### Nyaraka
- [Nyaraka za Chainlit](https://docs.chainlit.io/) - Mwongozo kamili wa mfumo
- [Nyaraka za Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Nyaraka rasmi za Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Uunganishaji wa WebGPU
- [Nyaraka za Open WebUI](https://docs.openwebui.com/) - Usanidi wa kina

### Faili za Mfano
- [`app.py`](../../../../../Module08/samples/04/app.py) - Programu ya Chainlit ya uzalishaji
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Daftari la kujifunzia
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Utekelezaji wa AI kwenye kivinjari
- [`open-webui-guide.md`](./open-webui-guide.md) - Usanidi kamili wa Open WebUI

### Mifano Husika
- [Nyaraka za Kipindi cha 4](../../04.CuttingEdgeModels.md) - Mwongozo kamili wa kipindi
- [Mifano ya Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Mifano rasmi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->