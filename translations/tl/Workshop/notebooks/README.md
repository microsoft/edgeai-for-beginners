# Mga Notebook ng Workshop

> **Mga Interaktibong Jupyter Notebook para sa Praktikal na Pag-aaral ng Edge AI**
>
> Mga sunod-sunod at sariling-bilis na tutorial mula sa mga pangunahing pagkumpleto ng chat hanggang sa mga advanced na multi-agent system gamit ang Microsoft Foundry Local at Small Language Models.

---

## 📖 Panimula

Maligayang pagdating sa koleksiyon ng **Mga Notebook ng Workshop ng EdgeAI for Beginners** . Nagbibigay ang mga interaktibong Jupyter notebook na ito ng praktikal na karanasan sa pag-aaral kung saan magsusulat, magpapatakbo, at mag-eeksperimento ka ng Edge AI code nang real-time.

### Bakit Jupyter Notebook?

Di tulad ng mga tradisyonal na tutorial, iniaalok ng mga notebook na ito ang:

- **Interaktibong Pag-aaral**: Magpatakbo ng mga code cell at makita agad ang mga resulta
- **Pag-eeksperimento**: Baguhin ang mga parameter at obserbahan ang mga pagbabago nang real-time
- **Dokumentasyon**: Gagabayan ka ng mga paliwanag at Markdown cell na nakapaloob sa teksto sa mga konsepto
- **Pagiging Reproducible**: Mga kumpletong gumaganang halimbawa na maaari mong sanggunian at gamitin muli
- **Visualization**: Tingnan ang mga sukatan ng performance, embedding, at resulta sa mismong notebook

### Ano ang Natatangi sa mga Notebook na Ito?

Dinisenyo ang bawat notebook alinsunod sa **mga pinakamahuhusay na kasanayang handa para sa produksyon**:

✅ **Komprehensibong Paghawak sa Error** - Maayos na pagharap sa mga problema at nagbibigay-kaalamang mensahe ng error  
✅ **Mga Type Hint at Dokumentasyon** - Malinaw na lagda ng function at docstring  
✅ **Pagsubaybay sa Performance** - Pagsubaybay sa paggamit ng token at pagsukat ng latency  
✅ **Modular na Disenyo** - Mga pattern na magagamit muli at maiiaangkop sa iyong mga proyekto  
✅ **Unti-unting Pagiging Masalimuot** - Sistematikong nagpapatuloy mula sa mga naunang sesyon

---

## 🎯 Mga Layunin sa Pag-aaral

### Mga Pangunahing Kasanayang Matututuhan Mo

Sa pagdaan sa mga notebook na ito, magiging bihasa ka sa:

1. **Pamamahala ng Lokal na AI Service**
   - I-configure at pamahalaan ang mga serbisyo ng Microsoft Foundry Local
   - Pumili at mag-load ng mga angkop na modelo para sa iyong hardware
   - Subaybayan ang paggamit ng mga resource at i-optimize ang performance
   - Pangasiwaan ang pagtukoy sa serbisyo at pagsusuri sa kalusugan nito

2. **Pagbuo ng AI Application**
   - Ipatupad nang lokal ang mga pagkumpleto ng chat na tugma sa OpenAI
   - Bumuo ng mga streaming interface para sa mas mahusay na karanasan ng user
   - Magdisenyo ng mabisang prompt para sa Small Language Models
   - Isama ang mga lokal na modelo sa mga application

3. **Retrieval Augmented Generation (RAG)**
   - Gumawa ng semantikong paghahanap gamit ang mga vector embedding
   - Ibatay ang mga tugon ng LLM sa mga dokumentong partikular sa larangan
   - Suriin ang kalidad ng RAG gamit ang mga sukatan ng RAGAS
   - Palawakin mula prototype hanggang produksyon

4. **Pag-optimize ng Performance**
   - Sistematikong i-benchmark ang maraming modelo
   - Sukatin ang latency, throughput, at oras bago ang unang token
   - Ihambing ang Small Language Models at Large Language Models
   - Pumili ng pinakamainam na modelo batay sa performance/at mga kompromiso sa kalidad

5. **Orkestra ng Multi-Agent**
   - Magdisenyo ng mga espesyalisadong agent para sa iba't ibang gawain
   - Magpatupad ng memorya ng agent at pamamahala ng konteksto
   - Magtugma ng maraming agent sa mga masalimuot na workflow
   - Bumuo ng mga pattern ng coordinator para sa pagtutulungan ng mga agent

6. **Matalinong Pagruruta ng Modelo**
   - Magpatupad ng pagtukoy sa layunin at pagtutugma ng pattern
   - Awtomatikong iruta ang mga query sa mga angkop na modelo
   - Bumuo ng mga pipeline na may maraming hakbang (magplano → magsagawa → magpahusay)
   - Magdisenyo ng mga arkitekturang scalable na gumagamit ng modelo bilang mga tool

---

## 🎓 Mga Kinalabasan ng Pag-aaral

### Ano ang Bubuuin Mo

| Notebook | Output | Ipinakikitang mga Kasanayan | Antas ng Hirap |
|----------|-------------|---------------------|------------|
| **Sesyon 01** | Chat app na may streaming | Pagse-set up ng serbisyo, mga pangunahing completion, karanasan sa streaming | ⭐ Baguhan |
| **Sesyon 02 (RAG)** | Pipeline ng RAG na may pagsusuri | Mga embedding, semantikong paghahanap, mga sukatan ng kalidad | ⭐⭐ Katamtaman |
| **Sesyon 02 (Pagsusuri)** | Tagasuri ng kalidad ng RAG | Mga sukatan ng RAGAS, sistematikong pagsusuri | ⭐⭐ Katamtaman |
| **Sesyon 03** | Benchmark ng maraming modelo | Pagsukat ng performance, paghahambing ng mga modelo | ⭐⭐ Katamtaman |
| **Sesyon 04** | Panghambing ng SLM at LLM | Pagsusuri ng mga kompromiso, mga estratehiya sa pag-optimize | ⭐⭐⭐ Advanced |
| **Sesyon 05** | Orkestra ng multi-agent | Disenyo ng agent, memorya, koordinasyon | ⭐⭐⭐ Advanced |
| **Sesyon 06 (Router)** | Matalinong sistema ng pagruruta | Pagtukoy sa layunin, pagpili ng modelo | ⭐⭐⭐ Advanced |
| **Sesyon 06 (Pipeline)** | Pipeline na may maraming hakbang | Magplano/magsagawa/magpahusay ng mga workflow | ⭐⭐⭐ Advanced |

### Pag-unlad ng Kakayahan

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Iskedyul ng Workshop

### 🚀 Kalahating Araw na Workshop (3.5 oras)

**Angkop para sa: Mga sesyon ng pagsasanay ng team, hackathon, workshop sa kumperensiya**

| Oras | Tagal | Sesyon | Mga Paksa | Mga Aktibidad |
|------|----------|---------|--------|------------|
| **0:00** | 30 minuto | Pagse-setup at Panimula | Pagse-setup ng kapaligiran, pag-install ng Foundry Local | I-install ang mga dependency, tiyaking maayos ang setup |
| **0:30** | 30 minuto | Sesyon 01 | Mga pangunahing pagkumpleto ng chat, streaming | Patakbuhin ang notebook, baguhin ang mga prompt |
| **1:00** | 45 minuto | Sesyon 02 | Pipeline ng RAG, mga embedding, pagsusuri | Bumuo ng RAG system, subukan ang mga query |
| **1:45** | 15 minuto | Pahinga | ☕ Kape at mga tanong | — |
| **2:00** | 30 minuto | Sesyon 03 | Pag-benchmark ng maraming modelo | Ihambing ang 3 o higit pang modelo |
| **2:30** | 30 minuto | Sesyon 04 | Mga kompromiso ng SLM at LLM | Suriin ang performance/kalidad |
| **3:00** | 30 minuto | Sesyon 05-06 | Mga multi-agent system at pagruruta | Tuklasin ang mga advanced na pattern |

**Output**: Uuwi ang mga kalahok na may 6 na gumaganang Edge AI application at mga pattern ng code na handa para sa produksyon.

---

### 🎓 Buong Araw na Workshop (6 na oras)

**Angkop para sa: Masinsinang pagsasanay, bootcamp, kurso sa unibersidad**

| Oras | Tagal | Sesyon | Mga Paksa | Mga Aktibidad |
|------|----------|---------|--------|------------|
| **0:00** | 45 minuto | Pagse-setup at Teorya | Pagse-setup ng kapaligiran, mga batayan ng Edge AI | Mag-install, magsuri, talakayin ang mga gamit |
| **0:45** | 45 minuto | Sesyon 01 | Mas malalim na pagtalakay sa mga pagkumpleto ng chat | Magpatupad ng basic at streaming na chat |
| **1:30** | 30 minuto | Pahinga | ☕ Kape at pakikipagkilala | — |
| **2:00** | 60 minuto | Sesyon 02 (Pareho) | Pipeline ng RAG at pagsusuri gamit ang RAGAS | Bumuo ng kumpletong RAG system |
| **3:00** | 30 minuto | Praktikal na Gawaan 1 | Pasadyang RAG para sa iyong larangan | Ilapat sa sarili mong mga dokumento |
| **3:30** | 30 minuto | Tanghalian | 🍽️ | — |
| **4:00** | 45 minuto | Sesyon 03 | Pamamaraan ng pag-benchmark | Sistematikong paghahambing ng mga modelo |
| **4:45** | 45 minuto | Sesyon 04 | Mga estratehiya sa pag-optimize | Pagsusuri sa SLM at LLM |
| **5:30** | 60 minuto | Sesyon 05-06 | Advanced na orkestra | Mga multi-agent system, pagruruta |
| **6:30** | 30 minuto | Praktikal na Gawaan 2 | Bumuo ng pasadyang agent system | Magdisenyo ng sarili mong orchestrator |

**Output**: Malalim na pag-unawa sa mga pattern ng Edge AI at 2 pasadyang proyekto.

---

### 📚 Sariling-Bilis na Pag-aaral (2 linggo)

**Angkop para sa: Mga indibidwal na nag-aaral, online na kurso, sariling pag-aaral**

#### Linggo 1: Mga Saligan (6 na oras)

| Araw | Pokus | Tagal | Mga Notebook | Takdang-Aralin |
|-----|-------|----------|-----------|----------|
| **Lun** | Pagse-setup at Mga Pangunahing Kaalaman | 1.5 oras | Sesyon 01 | Baguhin ang mga prompt, subukan ang streaming |
| **Miy** | Mga Saligan ng RAG | 2 oras | Sesyon 02 (pareho) | Idagdag ang sarili mong mga dokumento |
| **Biy** | Pag-benchmark | 1.5 oras | Sesyon 03 | Ihambing ang mga karagdagang modelo |
| **Sab** | Pagbabalik-aral at Pagsasanay | 1 oras | Lahat ng Linggo 1 | Tapusin ang mga pagsasanay, maghanap at mag-ayos ng mga error |

#### Linggo 2: Advanced (5 oras)

| Araw | Pokus | Tagal | Mga Notebook | Takdang-Aralin |
|-----|-------|----------|-----------|----------|
| **Lun** | Pag-optimize | 1.5 oras | Sesyon 04 | Idokumento ang mga kompromiso |
| **Miy** | Mga Multi-Agent System | 2 oras | Sesyon 05 | Magdisenyo ng mga pasadyang agent |
| **Biy** | Matalinong Pagruruta | 1.5 oras | Sesyon 06 (pareho) | Bumuo ng lohika sa pagruruta |
| **Sab** | Panghuling Proyekto | 2 oras | Integrasyon | Pagsamahin ang maraming pattern |

**Output**: Kahusayan sa mga pattern ng Edge AI at proyektong maidaragdag sa portfolio.

---

## 📔 Mga Paglalarawan ng Notebook

### 📘 Sesyon 01: Paunang Pag-setup ng Chat
**File**: `session01_chat_bootstrap.ipynb`  
**Tagal**: 20-30 minuto  
**Mga Kailangang Kaalaman**: Wala  
**Antas ng Hirap**: ⭐ Baguhan

**Ano ang Matututuhan Mo**:
- I-install at i-configure ang Foundry Local Python SDK
- Gamitin ang `FoundryLocalManager` para sa awtomatikong pagtukoy sa serbisyo
- Magpatupad ng mga pangunahing pagkumpleto ng chat gamit ang API na tugma sa OpenAI
- Bumuo ng mga streaming response para sa mas mahusay na karanasan ng user
- Maayos na pangasiwaan ang mga error at hindi pagiging available ng serbisyo

**Mahahalagang Konsepto**: Pamamahala ng serbisyo, mga pagkumpleto ng chat, streaming, paghawak sa error

**Ang Bubuuin Mo**: Interaktibong chat application na may suporta sa streaming

---

### 📗 Sesyon 02: Pipeline ng RAG
**File**: `session02_rag_pipeline.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Sesyon 01  
**Antas ng Hirap**: ⭐⭐ Katamtaman

**Ano ang Matututuhan Mo**:
- Magpatupad ng Retrieval Augmented Generation (RAG) pattern
- Gumawa ng mga vector embedding gamit ang sentence-transformers
- Bumuo ng semantikong paghahanap gamit ang cosine similarity
- Ibatay ang mga tugon ng LLM sa mga dokumento ng iyong larangan
- Pangasiwaan ang mga opsyonal na dependency gamit ang mga pananggalang sa import

**Mahahalagang Konsepto**: Arkitektura ng RAG, mga embedding, semantikong paghahanap, vector similarity

**Ang Bubuuin Mo**: Sistema ng pagsagot sa mga tanong batay sa mga dokumento

---

### 📗 Sesyon 02: Pagsusuri ng RAG gamit ang RAGAS
**File**: `session02_rag_eval_ragas.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Sesyon 02 Pipeline ng RAG  
**Antas ng Hirap**: ⭐⭐ Katamtaman

**Ano ang Matututuhan Mo**:
- Suriin ang kalidad ng RAG gamit ang mga pamantayang sukatan ng industriya
- Sukatin ang kaugnayan ng konteksto at sagot, at ang katapatan
- Gamitin ang RAGAS framework para sa sistematikong pagsusuri
- Tukuyin at ayusin ang mga problema sa kalidad ng RAG
- Bumuo ng mga dataset para sa pagsusuri na angkop sa iyong larangan

**Mahahalagang Konsepto**: Pagsusuri ng RAG, mga sukatan ng RAGAS, pagsukat ng kalidad, sistematikong pagsubok

**Ang Bubuuin Mo**: Framework para sa pagsusuri ng kalidad ng RAG

---

### 📙 Sesyon 03: Pag-benchmark ng mga OSS Model
**File**: `session03_benchmark_oss_models.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Sesyon 01  
**Antas ng Hirap**: ⭐⭐ Katamtaman

**Ano ang Matututuhan Mo**:
- Sistematikong i-benchmark ang maraming modelo
- Sukatin ang latency, throughput, at oras bago ang unang token
- Maayos na pangasiwaan ang pagpalya ng mga modelo
- Ihambing ang performance sa iba't ibang pamilya ng modelo
- I-visualize at suriin ang mga resulta ng benchmark

**Mahahalagang Konsepto**: Pag-benchmark ng performance, pagsukat ng latency, paghahambing ng modelo, pagsusuring estadistikal

**Ang Bubuuin Mo**: Suite para sa pag-benchmark ng maraming modelo

---

### 📙 Sesyon 04: Paghahambing ng Modelo (SLM at LLM)
**File**: `session04_model_compare.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Mga Sesyon 01, 03  
**Antas ng Hirap**: ⭐⭐⭐ Advanced

**Ano ang Matututuhan Mo**:
- Ihambing ang Small Language Models at Large Language Models
- Suriin ang mga kompromiso sa pagitan ng performance at kalidad
- Sukatin ang mga sukatan ng pagiging angkop sa edge
- Pumili ng pinakamainam na modelo ayon sa mga limitasyon sa deployment
- Idokumento ang mga pamantayan sa pagpili ng modelo

**Mahahalagang Konsepto**: Pagpili ng modelo, pagsusuri ng mga kompromiso, mga estratehiya sa pag-optimize, pagpaplano ng deployment

**Ang Bubuuin Mo**: Framework ng paghahambing ng SLM at LLM

---

### 📕 Sesyon 05: Orchestrator ng Multi-Agent
**File**: `session05_agents_orchestrator.ipynb`  
**Tagal**: 45-60 minuto  
**Mga Kailangang Kaalaman**: Mga Sesyon 01-02  
**Antas ng Hirap**: ⭐⭐⭐ Advanced

**Ano ang Matututuhan Mo**:
- Magdisenyo ng mga espesyalisadong agent para sa iba't ibang gawain
- Magpatupad ng memorya ng agent at pamamahala ng konteksto
- Bumuo ng mga pattern ng coordinator para sa pagtutulungan ng mga agent
- Pangasiwaan ang komunikasyon at pagpapasa ng gawain sa pagitan ng mga agent
- Subaybayan ang performance ng multi-agent system

**Mahahalagang Konsepto**: Arkitektura ng agent, mga pattern ng coordinator, pamamahala ng memorya, orkestra ng agent

**Ang Bubuuin Mo**: Multi-agent system na may coordinator at mga espesyalista

---

### 📕 Sesyon 06: Router ng Modelo
**File**: `session06_models_router.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Mga Sesyon 01, 03  
**Antas ng Hirap**: ⭐⭐⭐ Advanced

**Ano ang Matututuhan Mo**:
- Magpatupad ng pagtukoy sa layunin at pagtutugma ng pattern
- Bumuo ng pagruruta ng modelo batay sa mga keyword
- Awtomatikong iruta ang mga query sa mga angkop na modelo
- I-configure ang mga rehistro ng maraming modelo
- Subaybayan ang mga desisyon sa pagruruta at performance

**Mahahalagang Konsepto**: Pagtukoy sa layunin, pagruruta ng modelo, pagtutugma ng pattern, matalinong pagpili

**Ang Bubuuin Mo**: Matalinong sistema ng pagruruta ng modelo

---

### 📕 Sesyon 06: Pipeline na May Maraming Hakbang
**File**: `session06_models_pipeline.ipynb`  
**Tagal**: 30-45 minuto  
**Mga Kailangang Kaalaman**: Mga Sesyon 01, 06 Router  
**Antas ng Hirap**: ⭐⭐⭐ Advanced

**Ano ang Matututuhan Mo**:
- Bumuo ng mga AI pipeline na may maraming hakbang (magplano → magsagawa → magpahusay)
- Isama ang router para sa matalinong pagpili ng modelo
- Magpatupad ng paghawak at pagbawi mula sa mga error sa pipeline
- Subaybayan ang performance at mga yugto ng pipeline
- Magdisenyo ng mga arkitekturang scalable na gumagamit ng modelo bilang mga tool

**Mahahalagang Konsepto**: Arkitektura ng pipeline, pagproseso sa maraming yugto, pagbawi mula sa error, mga pattern para sa scalability

**Ang Bubuuin Mo**: Matalinong pipeline na may maraming hakbang at pagruruta

---

## 🚀 Magsimula

### Mga Kailangang Kaalaman

**Mga Kinakailangan ng System**:
- **OS**: Windows 10/11, macOS 11+, o Linux (Ubuntu 20.04+)
- **RAM**: 8GB minimum, inirerekomenda ang 16GB+
- **Imbakan**: 10GB+ na bakanteng espasyo para sa mga modelo
- **Hardware**: CPU na may AVX2; GPU (CUDA, Qualcomm NPU) opsyonal

**Mga Kinakailangan sa Software**:
- **Python 3.11+** na may pip
- **Jupyter Notebook** o **VS Code** na may Jupyter extension
- **Microsoft Foundry Local** naka-install at naka-configure
- **Git** (para i-clone ang repository)

### Mga Hakbang sa Pag-install

#### 1. I-install ang Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Tiyakin ang Pag-install**:
```bash
foundry --version
```

#### 2. I-set Up ang Python Environment

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Simulan ang Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Buksan ang Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Mabilisang Pagsusuri

Patakbuhin ito sa isang Python cell para tiyakin ang setup:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Inaasahang Output**: Isang pagbating tugon mula sa lokal na modelo.

---

## 📝 Mga Pinakamahusay na Kasanayan sa Workshop

### Para sa mga Instruktor

**Bago ang Workshop**:
- ✅ Ipadala ang mga tagubilin sa pag-install 1 linggo bago ang workshop
- ✅ Subukan ang lahat ng notebook sa target na hardware
- ✅ Maghanda ng gabay sa pag-troubleshoot para sa mga karaniwang isyu
- ✅ Maghanda ng mga backup na modelo (phi-3.5-mini kung pumalya ang phi-4-mini)
- ✅ Mag-set up ng pinagsasaluhang chat channel para sa mga tanong

**Habang Isinasagawa ang Workshop**:
- ✅ Magsimula sa mabilisang pagsusuri ng environment (5 minuto)
- ✅ Ibahagi agad ang mga mapagkukunan sa pag-troubleshoot
- ✅ Hikayatin ang pag-eeksperimento at pagbabago
- ✅ Planuhin nang wasto ang mga pahinga (pagkatapos ng bawat 2 session)
- ✅ Maglaan ng mga TA para sa indibidwal na tulong

**Pagkatapos ng Workshop**:
- ✅ Ibahagi ang kumpleto at gumaganang mga notebook at solusyon
- ✅ Magbigay ng mga link sa karagdagang mapagkukunan
- ✅ Gumawa ng survey para sa puna at pagpapahusay
- ✅ Mag-alok ng oras para sa konsultasyon kaugnay ng mga susunod na tanong

### Para sa mga Mag-aaral

**Sulitin ang Iyong Pag-aaral**:
- ✅ Kumpletuhin ang setup bago magsimula ang workshop
- ✅ Patakbuhin mismo ang bawat code cell (huwag lang basahin)
- ✅ Mag-eksperimento sa mga parameter at prompt
- ✅ Magtala ng mga natutuhan at dapat tandaan
- ✅ Magtanong kapag nahihirapan (malamang ay iyon din ang tanong ng iba)

**Mga Karaniwang Pagkakamaling Dapat Iwasan**:
- ❌ Paglaktaw sa pagkakasunod-sunod ng pagpapatakbo ng mga cell (patakbuhin nang sunud-sunod)
- ❌ Hindi maingat na pagbasa sa mga mensahe ng error
- ❌ Pagmamadali nang hindi inuunawa ang ginagawa
- ❌ Pagbalewala sa mga paliwanag sa Markdown
- ❌ Hindi pag-save sa mga binagong notebook

**Mga Tip sa Pag-debug**:
1. **Hindi Gumagana ang Serbisyo**: Tingnan kung `foundry server status`
2. **Mga Error sa Pag-import**: Tiyaking naka-activate ang virtual environment
3. **Hindi Nahanap ang Modelo**: Patakbuhin ang `foundry model list` para ilista ang mga na-load na modelo
4. **Mabagal ang Pagganap**: Tingnan ang paggamit ng RAM at isara ang iba pang application
5. **Hindi Inaasahang mga Resulta**: I-restart ang kernel at patakbuhin ang lahat ng cell mula sa simula

---

## 🔗 Karagdagang Mapagkukunan

### Mga Materyal ng Workshop

- **[Pangunahing Gabay sa Workshop](../Readme.md)** - Pangkalahatang-ideya, mga layunin sa pag-aaral, mga resulta sa karera
- **[Mga Halimbawa sa Python](../../../../Workshop/samples)** - Mga katumbas na Python script para sa bawat session
- **[Mga Gabay sa Session](../../../../Workshop)** - Mga detalyadong gabay sa Markdown (Session01-06)
- **[Mga Script](../../../../Workshop/scripts)** - Mga utility para sa pagpapatunay at pagsubok
- **[Pag-troubleshoot](./TROUBLESHOOTING.md)** - Mga karaniwang isyu at solusyon
- **[Mabilisang Pagsisimula](./quickstart.md)** - Gabay para mabilis na makapagsimula

### Dokumentasyon

- **[Dokumentasyon ng Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Opisyal na dokumentasyon ng Microsoft
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Sanggunian para sa OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentasyon ng mga embedding model
- **[RAGAS Framework](https://docs.ragas.io/)** - Mga sukatan sa pagsusuri ng RAG

### Komunidad

- **[Mga Talakayan sa GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Magtanong at magbahagi ng mga proyekto
- **[Azure AI Foundry Discord](https://discord.com/invite/ByRwuEEgH4)** - Suporta mula sa komunidad nang real time
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Mga tanong at sagot tungkol sa teknikal na paksa

---

## 🎯 Mga Rekomendasyon sa Landas ng Pag-aaral

### Landas para sa Nagsisimula (Magsimula Dito)

1. **Session 01** - Pag-set up ng Chat
2. **Session 02** - RAG Pipeline
3. **Session 03** - Pag-benchmark sa mga Modelo

**Tagal**: ~2 oras | **Pokus**: Mga pundamental na pattern

---

### Landas para sa Nasa Gitna na ang Kaalaman

1. Kumpletuhin ang Landas para sa Nagsisimula
2. **Session 02** - Pagsusuri ng RAG
3. **Session 04** - Paghahambing ng Modelo

**Tagal**: ~4 na oras | **Pokus**: Kalidad at pag-optimize

---

### Mas Abanteng Landas (Buong Workshop)

1. Kumpletuhin ang Landas para sa Nasa Gitna na ang Kaalaman
2. **Session 05** - Multi-Agent Orchestrator
3. **Session 06** - Model Router
4. **Session 06** - Multi-Step Pipeline

**Tagal**: ~6 na oras | **Pokus**: Mga pattern para sa production

---

### Landas para sa Sariling Proyekto

1. Kumpletuhin ang Landas para sa Nagsisimula (Sessions 01-03)
2. Pumili ng ISANG abanteng session batay sa iyong layunin:
   - **Pagbuo ng RAG app?** → Pagsusuri sa Session 02
   - **Pag-optimize ng performance?** → Paghahambing sa Session 04
   - **Mga kumplikadong workflow?** → Orchestrator sa Session 05
   - **Nasusukat na arkitektura?** → Router + Pipeline sa Session 06

**Tagal**: ~3 oras | **Pokus**: Mga kasanayang partikular sa proyekto

---

## 📊 Mga Sukatan ng Tagumpay

Subaybayan ang iyong progreso gamit ang mga milestone na ito:

- [ ] **Kumpleto na ang Setup** - Gumagana ang Foundry Local at naka-install ang lahat ng dependency
- [ ] **Unang Chat** - Nakumpleto ang Session 01 at gumagana ang streaming chat
- [ ] **Nabuo na ang RAG** - Nakumpleto ang Session 02 at gumagana ang sistema para sa pagtatanong tungkol sa mga dokumento
- [ ] **Na-benchmark na ang mga Modelo** - Nakumpleto ang Session 03 at nakalap na ang datos ng performance
- [ ] **Nasuri na ang mga Trade-off** - Nakumpleto ang Session 04 at naidokumento na ang pamantayan sa pagpili ng modelo
- [ ] **Na-orchestrate na ang mga Agent** - Nakumpleto ang Session 05 at gumagana ang multi-agent system
- [ ] **Naipatupad na ang Routing** - Nakumpleto ang Session 06 at gumagana ang matalinong pagpili ng modelo
- [ ] **Sariling Proyekto** - Inilapat ang mga pattern ng workshop sa sarili mong kaso ng paggamit

---

## 🤝 Pag-aambag

May napansin kang isyu o may mungkahi ka? Tinatanggap namin ang mga kontribusyon!

- **Mag-ulat ng mga Isyu**: [Mga Isyu sa GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Magmungkahi ng mga Pagpapahusay**: [Mga Talakayan sa GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Magsumite ng mga PR**: Sundin ang [Mga Alituntunin sa Pag-aambag](../../AGENTS.md)

---

## 📄 Lisensya

Bahagi ang workshop na ito ng repository na [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) at lisensyado ito sa ilalim ng [MIT License](../../../../LICENSE).

---

**Handa ka na bang bumuo ng mga Edge AI application na handa para sa production?**  
**Magsimula sa [Session 01: Pag-set up ng Chat](./session01_chat_bootstrap.ipynb) →**

---

*Huling Na-update: Oktubre 8, 2025 | Bersyon ng Workshop: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->