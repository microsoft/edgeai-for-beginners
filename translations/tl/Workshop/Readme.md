# EdgeAI para sa mga Baguhan - Workshop

> **Praktikal na Landas sa Pagkatuto para Bumuo ng mga Edge AI Application na Handa sa Produksyon**
>
> Hasain ang kasanayan sa lokal na pag-deploy ng AI gamit ang Microsoft Foundry Local, mula sa unang chat completion hanggang sa pag-oorkestra ng maraming agent sa 6 na sunod-sunod na sesyon.

---

## 🎯 Panimula

Maligayang pagdating sa **EdgeAI para sa mga Baguhan Workshop** — ang praktikal at hands-on na gabay mo sa pagbuo ng mga matalinong application na ganap na tumatakbo sa lokal na hardware. Ginagawa ng workshop na ito na mga kasanayang magagamit sa totoong mundo ang mga teoretikal na konsepto ng Edge AI sa pamamagitan ng mga ehersisyong unti-unting nagiging mas mahirap, gamit ang Microsoft Foundry Local at Small Language Models (SLM).

### Bakit ang Workshop na Ito?

**Narito na ang Rebolusyon ng Edge AI**

Lumilipat ang mga organisasyon sa buong mundo mula sa AI na nakadepende sa cloud tungo sa edge computing dahil sa tatlong mahahalagang dahilan:

1. **Privacy at Pagsunod sa mga Regulasyon** — Iproseso ang sensitibong data nang lokal nang hindi ito ipinapadala sa cloud (HIPAA, GDPR, mga regulasyong pinansyal)
2. **Pagganap** — Alisin ang pagkaantala ng network (50–500ms sa lokal kumpara sa 500–2000ms na balikan sa cloud)
3. **Pagkontrol sa Gastos** — Alisin ang mga bayarin sa API kada token at palawakin ang paggamit nang walang gastos sa cloud

**Pero Naiiba ang Edge AI**

Nangangailangan ng mga bagong kasanayan ang pagpapatakbo ng AI sa sariling lugar:
- Pagpili at pag-optimize ng modelo para sa limitadong mapagkukunan
- Pamamahala ng lokal na serbisyo at pagpapabilis ng hardware
- Prompt engineering para sa mas maliliit na modelo
- Mga paraan ng pag-deploy sa produksyon para sa mga edge device

**Itinuturo ng Workshop na Ito ang mga Kasanayang Iyan**

Sa anim na nakatuong sesyon, uusad ka mula sa isang simpleng lokal na chat sample tungo sa paghahambing ng mga modelo, retrieval, at mga pattern para sa maraming agent. Piliin ang mga opsyonal na ehersisyo ayon sa setup mo at sa oras na mayroon ka.

---

## 📚 Mga Layunin sa Pagkatuto

Pagkatapos makumpleto ang workshop na ito, magagawa mong:

### Mga Pangunahing Kakayahan
1. **Mag-deploy at Mamahala ng mga Lokal na AI Service**
   - Mag-install at mag-configure ng Microsoft Foundry Local
   - Pumili ng angkop na mga modelo para sa edge deployment
   - Pamahalaan ang lifecycle ng modelo (pag-download, pag-load, pag-cache)
   - Subaybayan ang paggamit ng mga resource at i-optimize ang pagganap

2. **Bumuo ng mga Application na Pinapagana ng AI**
   - Magpatupad ng mga lokal na chat completion na tugma sa OpenAI
   - Magdisenyo ng mabisang prompt para sa Small Language Models
   - Pamahalaan ang mga streaming response para sa mas mahusay na UX
   - Isama ang mga lokal na modelo sa mga umiiral nang application

3. **Gumawa ng mga RAG (Retrieval Augmented Generation) system**
   - Bumuo ng semantic search gamit ang mga embedding
   - Ibatay ang mga tugon ng LLM sa kaalamang partikular sa domain
   - Suriin ang kalidad ng RAG gamit ang mga pamantayang sukatan ng industriya
   - Palawakin mula prototype tungo sa produksyon

4. **I-optimize ang Pagganap ng Modelo**
   - I-benchmark ang maraming modelo para sa gamit mo
   - Sukatin ang latency, throughput, at oras bago ang unang token
   - Pumili ng pinakamainam na mga modelo batay sa bilis/mga kompromiso sa kalidad
   - Ihambing ang mga kompromiso ng SLM at LLM sa mga totoong sitwasyon

5. **Mag-orchestrate ng mga Multi-Agent System**
   - Magdisenyo ng mga espesyalisadong agent para sa iba't ibang gawain
   - Magpatupad ng memorya ng agent at pamamahala ng konteksto
   - I-ugnay ang mga agent sa masasalimuot na workflow
   - Matalinong iruta ang mga kahilingan sa iba't ibang modelo

6. **Mag-deploy ng mga Solusyong Handa sa Produksyon**
   - Magpatupad ng paghawak sa error at lohika para sa muling pagsubok
   - Subaybayan ang paggamit ng token at mga resource ng system
   - Bumuo ng mga scalable na arkitektura gamit ang mga pattern na model-as-tools
   - Magplano ng mga landas ng paglipat mula edge patungong hybrid (edge + cloud)

---

## 🎓 Mga Kinalabasan ng Pagkatuto

### Ang Bubuuin Mo

Sa pagtatapos ng workshop na ito, makakagawa ka ng:

| Sesyon | Maipapakitang Gawa | Mga Kasanayang Naipapakita |
|---------|-------------|---------------------|
| **1** | Chat application na may streaming | Pag-setup ng serbisyo, mga pangunahing completion, UX ng streaming |
| **2** | RAG system na may pagsusuri | Mga embedding, semantic search, mga sukatan ng kalidad |
| **3** | Suite para sa pag-benchmark ng maraming modelo | Pagsukat ng pagganap, paghahambing ng modelo |
| **4** | Paghahambing ng SLM at LLM | Pagsusuri ng mga kompromiso, mga estratehiya sa pag-optimize |
| **5** | Orchestrator ng maraming agent | Disenyo ng agent, pamamahala ng memorya, koordinasyon |
| **6** | Matalinong sistema ng pagruruta | Pagtukoy sa layunin, pagpili ng modelo, scalability |

### Talahanayan ng mga Kakayahan

| Antas ng Kasanayan | Sesyon 1–2 | Sesyon 3–4 | Sesyon 5–6 |
|-------------|-------------|-------------|-------------|
| **Baguhan** | ✅ Pag-setup at mga batayan | ⚠️ Mapanghamon | ❌ Masyadong advanced |
| **Katamtaman** | ✅ Mabilisang pagbabalik-aral | ✅ Pangunahing pagkatuto | ⚠️ Mga hamong dagdag |
| **Advanced** | ✅ Madaling matatapos | ✅ Pagpapahusay | ✅ Mga pattern para sa produksyon |

### Mga Kasanayang Magagamit sa Karera

**Pagkatapos ng workshop na ito, magiging handa kang:**

✅ **Bumuo ng mga Application na Inuuna ang Privacy**
- Mga app sa pangangalagang pangkalusugan na humahawak ng PHI/PII nang lokal
- Mga serbisyong pinansyal na may mga kinakailangan sa pagsunod sa regulasyon
- Mga sistema ng pamahalaan na nangangailangan ng soberanya ng data

✅ **Mag-optimize para sa mga Edge Environment**
- Mga IoT device na limitado ang resource
- Mga mobile application na inuuna ang paggamit nang offline
- Mga real-time system na may mababang latency

✅ **Magdisenyo ng mga Matalinong Arkitektura**
- Mga multi-agent system para sa masasalimuot na workflow
- Mga hybrid na deployment sa edge at cloud
- Imprastraktura ng AI na na-optimize ang gastos

✅ **Manguna sa mga Inisyatiba sa Edge AI**
- Suriin kung praktikal gamitin ang Edge AI sa mga proyekto
- Pumili ng angkop na mga modelo at framework
- Magdisenyo ng mga scalable na lokal na solusyon sa AI

---

## 🗺️ Istruktura ng Workshop

### Pangkalahatang-ideya ng mga Sesyon (6 na Sesyon × 30 Minuto = 3 Oras)

| Sesyon | Paksa | Pokus | Tagal |
|---------|-------|-------|----------|
| **1** | Pagsisimula sa Foundry Local | Pag-install, pagpapatunay, mga unang completion | 30 min |
| **2** | Pagbuo ng mga Solusyon sa AI gamit ang RAG | Prompt engineering, mga embedding, pagsusuri | 30 min |
| **3** | Mga Open Source Model | Pagtuklas, pag-benchmark, at pagpili ng modelo | 30 min |
| **4** | Mga Makabagong Modelo | SLM at LLM, pag-optimize, mga framework | 30 min |
| **5** | Mga Agent na Pinapagana ng AI | Disenyo ng agent, pag-oorkestra, memorya | 30 min |
| **6** | Mga Modelo bilang Tool | Pagruruta, pag-uugnay, mga estratehiya sa pagpapalawak | 30 min |

---

## 🚀 Mabilisang Pagsisimula

### Mga Kinakailangan

**Mga Kinakailangan ng System:**
- **OS**: Windows 10/11, macOS 11+, o Linux (Ubuntu 20.04+)
- **RAM**: 8GB minimum, 16GB+ ang inirerekomenda
- **Imbakan**: 10GB+ na bakanteng espasyo para sa mga modelo
- **CPU**: Makabagong processor na may suporta sa AVX2
- **GPU** (opsyonal): Tugma sa CUDA o Qualcomm NPU para sa pagpapabilis

**Mga Kinakailangan sa Software:**
- **Python 3.11+** ([I-download](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Gabay sa Pag-install](#1-install-foundry-local))
- **Git** ([I-download](https://git-scm.com/downloads))
- **Visual Studio Code** (inirerekomenda) ([I-download](https://code.visualstudio.com/))

### Pag-setup sa 3 Hakbang

#### 1. I-install ang Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**I-verify ang Pag-install:**
```bash
foundry --version
foundry server status
```

**Simulan ang Foundry Local para sa halimbawang ito gamit ang tahasang port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Tiyaking gumagana ito:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Paghahanap ng mga Available na Modelo**
Para makita kung aling mga modelo ang available sa instance mo ng Foundry Local, maaari mong i-query ang endpoint ng mga modelo:

```bash
# cmd/bash/powershell
foundry model list
```

Paggamit ng Web Endpoint 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. I-clone ang Repository at I-install ang mga Dependency

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Patakbuhin ang Una Mong Sample

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Tagumpay!** Dapat kang makakita ng streaming response tungkol sa edge AI.

---

## 📦 Mga Resource ng Workshop

### Mga Python Sample

Mga sunod-sunod na hands-on na halimbawa na nagpapakita ng bawat konsepto:

| Sesyon | Sample | Paglalarawan | Oras ng Pagpapatakbo |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Pangunahing chat at streaming | ~30s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG gamit ang mga embedding | ~45s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Pagsusuri ng kalidad ng RAG | ~60s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Pag-benchmark ng maraming modelo | ~2–3m |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Paghahambing ng SLM at LLM | ~45s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Multi-agent system | ~60s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Pagruruta batay sa layunin | ~45s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline na maraming hakbang | ~60s |

### Mga Jupyter Notebook

Interaktibong paggalugad na may mga paliwanag at visualization:

| Sesyon | Notebook | Paglalarawan | Antas ng Hirap |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Mga batayan ng chat at streaming | ⭐ Baguhan |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Bumuo ng RAG system | ⭐⭐ Katamtaman |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Suriin ang kalidad ng RAG | ⭐⭐ Katamtaman |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Pag-benchmark ng modelo | ⭐⭐ Katamtaman |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Paghahambing ng modelo | ⭐⭐ Katamtaman |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Pag-oorkestra ng agent | ⭐⭐⭐ Advanced |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Pagruruta ng layunin | ⭐⭐⭐ Advanced |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Pag-oorkestra ng pipeline | ⭐⭐⭐ Advanced |

### Dokumentasyon

Mga komprehensibong gabay at sanggunian:

| Dokumento | Paglalarawan | Gamitin Kapag |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Gabay sa mabilis na pag-setup | Nagsisimula sa simula |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Cheat sheet ng mga command at API | Kailangan ng mabilis na sagot |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Mga pattern at halimbawa ng SDK | Nagsusulat ng code |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Gabay sa mga environment variable | Kino-configure ang mga sample |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Mga karaniwang problema at solusyon | Nagde-debug ng mga problema |

---

## 🎓 Mga Rekomendasyon sa Landas ng Pagkatuto

### Para sa mga Baguhan (3–4 na oras)
1. ✅ Sesyon 1: Pagsisimula (ituon ang pansin sa pag-setup at pangunahing chat)
2. ✅ Sesyon 2: Mga Batayan ng RAG (laktawan muna ang pagsusuri)
3. ✅ Sesyon 3: Simpleng Pag-benchmark (2 modelo lang)
4. ⏭️ Laktawan muna ang mga Sesyon 4–6
5. 🔄 Balikan ang mga Sesyon 4–6 pagkatapos buuin ang unang application

### Para sa mga Developer na may Katamtamang Karanasan (3 oras)
1. ⚡ Sesyon 1: Mabilisang pagpapatunay ng setup
2. ✅ Sesyon 2: Kumpletong RAG pipeline na may pagsusuri
3. ✅ Sesyon 3: Kumpletong suite sa pag-benchmark
4. ✅ Sesyon 4: Pag-optimize ng modelo
5. ✅ Mga Sesyon 5–6: Ituon ang pansin sa mga pattern ng arkitektura

### Para sa mga Advanced na Practitioner (2–3 oras)
1. ⚡ Mga Sesyon 1–3: Mabilisang pagbabalik-aral at pagpapatunay
2. ✅ Sesyon 4: Masusing pag-aaral sa pag-optimize
3. ✅ Sesyon 5: Arkitektura ng maraming agent
4. ✅ Sesyon 6: Mga pattern para sa produksyon at pagpapalawak
5. 🚀 Palawakin: Bumuo ng sarili mong lohika sa pagruruta at mga hybrid na deployment

---

## Pakete ng mga Sesyon ng Workshop (Mga Nakatuong Lab na Tig-30 Minuto)

Kung susundin mo ang pinaikling format ng workshop na may 6 na sesyon, gamitin ang mga nakalaang gabay na ito (bawat isa ay tumutugma at umaakma sa mas malawak na mga dokumento ng module sa itaas):

| Sesyon ng Workshop | Gabay | Pangunahing Pokus |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Pag-install, pagpapatunay, pagpapatakbo ng phi at GPT-OSS-20B, pagpapabilis |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Prompt engineering, mga pattern ng RAG, pag-ground sa CSV at mga dokumento, paglipat |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Pagsasama sa Hugging Face, pag-benchmark, pagpili ng modelo |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM at LLM, WebGPU, Chainlit RAG, pagpapabilis gamit ang ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Mga papel ng agent, memorya, tool, pag-oorkestra |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Pagruruta, pag-uugnay, landas ng pagpapalawak patungong Azure |

Kasama sa bawat session file ang: abstrak, mga layunin sa pagkatuto, 30-minutong daloy ng demo, panimulang proyekto, checklist ng pagpapatunay, pag-troubleshoot, at mga sanggunian sa opisyal na Foundry Local Python SDK.

### Mga Halimbawang Script

I-install ang mga dependency ng workshop (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Kung pinapatakbo ang serbisyo ng Foundry Local sa ibang (Windows) machine o VM mula sa macOS, i-export ang endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesyon | Script(s) | Paglalarawan |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Pagsisimula ng serbisyo at streaming chat |
| 2 | `samples/session02/rag_pipeline.py` | Minimal na RAG (mga embedding na nasa memorya) |
|   | `samples/session02/rag_eval_ragas.py` | Pagsusuri ng RAG gamit ang mga sukatan ng ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Pag-benchmark ng latency at throughput ng maraming modelo |
| 4 | `samples/session04/model_compare.py` | Paghahambing ng SLM at LLM (latency at halimbawang output) |
| 5 | `samples/session05/agents_orchestrator.py` | Pipeline ng pananaliksik → editoryal na proseso na may dalawang ahente |
| 6 | `samples/session06/models_router.py` | Demo ng pagruruta batay sa layunin |
|   | `samples/session06/models_pipeline.py` | Planong may maraming hakbang/isagawa/chain ng pagpino |

### Mga Variable ng Environment (Karaniwan sa Lahat ng Sample)

| Variable | Gamit | Halimbawa |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Default na alias ng iisang modelo para sa mga pangunahing sample | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Tahasan na pagpili sa pagitan ng SLM at mas malaking modelo para sa paghahambing | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Listahan ng mga alias na pinaghihiwalay ng kuwit para i-benchmark | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Bilang ng mga pag-uulit ng benchmark para sa bawat modelo | `3` |
| `BENCH_PROMPT` | Prompt na gagamitin sa pag-benchmark | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modelo ng embedding na sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Palitan ang test query para sa RAG pipeline | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Palitan ang query para sa pipeline ng mga ahente | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias ng modelo para sa ahente ng pananaliksik | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias ng modelo para sa ahente ng editor (maaaring magkaiba) | `gpt-oss-20b` |
| `SHOW_USAGE` | Kapag `1`, ipinapakita ang paggamit ng token sa bawat completion | `1` |
| `RETRY_ON_FAIL` | Kapag `1`, subukang muli nang isang beses kapag nagkaroon ng pansamantalang error sa chat | `1` |
| `RETRY_BACKOFF` | Mga segundong hihintayin bago muling subukan | `1.0` |

Kung hindi nakatakda ang isang variable, gagamit ang mga script ng angkop na default. Para sa mga demo na iisang modelo lang ang gamit, karaniwan ay kailangan mo lang `FOUNDRY_LOCAL_ALIAS`.

### Utility Module

Gumagamit na ngayon ang lahat ng sample ng iisang helper `samples/workshop_utils.py` na nagbibigay ng:

* Naka-cache na `FoundryLocalManager` + paggawa ng OpenAI client
* `chat_once()` helper na may opsyonal na muling pagsubok at pagpapakita ng paggamit
* Simpleng pag-uulat ng paggamit ng token (i-enable gamit ang `SHOW_USAGE=1`)

Binabawasan nito ang pag-uulit at itinatampok ang pinakamahuhusay na kagawian para sa mahusay na pagsasaayos ng mga lokal na modelo.

## Mga Opsyonal na Pagpapahusay (Sa Iba't Ibang Sesyon)

| Tema | Pagpapahusay | Mga Sesyon | Environment / Pang-on/off |
|-------|-------------|----------|--------------|
| Determinismo | Nakapirming temperature at matatag na hanay ng mga prompt | 1–6 | Itakda `temperature=0`, `top_p=1` |
| Pagpapakita ng Paggamit ng Token | Pare-parehong pagtuturo sa/kahusayan sa gastos | 1–6 | `SHOW_USAGE=1` |
| Streaming ng Unang Token | Sukatan ng latency na nararanasan ng user | 1,3,4,6 | `BENCH_STREAM=1` (benchmark) |
| Katatagan sa Muling Pagsubok | Pinangangasiwaan ang pansamantalang pagkaantala sa cold-start | Lahat | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Mga Ahenteng Gumagamit ng Maraming Modelo | Espesyalisasyon ng magkakaibang tungkulin | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptive na Pagruruta | Mga heuristic batay sa layunin at gastos | 6 | Palawakin ang router gamit ang lohika ng escalation |
| Vector Memory | Pangmatagalang semantikong pag-alala | 2,5,6 | Isama ang FAISS/Chroma embedding index |
| Pag-export ng Trace | Pag-audit at pagsusuri | 2,5,6 | Magdagdag ng JSON lines sa bawat hakbang |
| Mga Rubric sa Kalidad | Pagsubaybay na kwalitatibo | 3–6 | Mga pangalawang prompt para sa pagmamarka |
| Mga Smoke Test | Mabilis na pagpapatunay bago ang workshop | Lahat | `python Workshop/tests/smoke.py` |

### Mabilis na Pagsisimula na Deterministiko

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Asahang magiging matatag ang bilang ng token sa magkakaparehong input na paulit-ulit na ginagamit.

### Pagsusuri ng RAG (Sesyon 2)

Gamitin ang `rag_eval_ragas.py` upang kalkulahin ang kaugnayan ng sagot, pagiging tapat, at katumpakan ng konteksto sa isang maliit na sintetikong dataset:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Palawakin ito sa pamamagitan ng pagbibigay ng mas malaking JSONL na naglalaman ng mga tanong, konteksto, at ground truth, at pagkatapos ay i-convert ito sa Hugging Face `Dataset`.

## Apendise ng Katumpakan ng CLI Command

Sadyang ginagamit lamang ng workshop ang mga / matatag na CLI command ng Foundry Local na kasalukuyang nakadokumento.

### Mga Matatag na Command na Binanggit

| Kategorya | Command | Gamit |
|----------|---------|---------|
| Pangunahin | `foundry --version` | Ipakita ang naka-install na bersyon |
| Serbisyo | `foundry server start` | Simulan ang lokal na serbisyo (kung hindi ito awtomatikong nagsimula) |
| Serbisyo | `foundry server status` | Ipakita ang status ng serbisyo |
| Mga Modelo | `foundry model list` | Ilista ang katalogo / mga available na modelo |
| Mga Modelo | `foundry model download <alias>` | I-download ang mga timbang ng modelo papunta sa cache |
| Mga Modelo | `foundry run <alias>` | Magpatakbo ng modelo; ida-download ito ng CLI kung kinakailangan |
| Mga Modelo | `foundry model unload <alias>` | I-unload ang modelo mula sa memorya |
| Mga Modelo | `foundry complete <model> "<prompt>"` | Magpadala ng prompt na isang beses lang gagamitin |
| Serbisyo | `foundry server stop` | Ihinto ang Foundry Local server |
| Cache | `foundry cache remove <alias>` | Alisin ang naka-cache na modelo |
| Cache | `foundry cache list` | Ilista ang mga naka-cache na (na-download na) modelo |

### Padron ng Prompt na Isang Beses Lang Gagamitin

Sa halip na gumamit ng hindi na sinusuportahang `model chat` subcommand, gamitin ang:

```powershell
foundry complete <alias> "Your question here"
```

Isinasagawa nito ang iisang prompt/at tugon, saka lalabas.

### Inalis na / Mga Padron na Dapat Iwasan

| Hindi na sinusuportahan / Hindi nakadokumento | Kapalit / Gabay |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Gumamit ng payak na `foundry model list` |
| `foundry model list --cached` | Gamitin ang `foundry cache list` |
| `foundry model stats <model>` | Gamitin ang benchmark Python script at mga tool ng OS (Task Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Pag-benchmark at Telemetry

- Latency, p95, mga token/seg: `samples/session03/benchmark_oss_models.py`
- Latency ng unang token (streaming): itakda ang `BENCH_STREAM=1`
- Paggamit ng mga resource: mga monitor ng OS (Task Manager, Activity Monitor, `nvidia-smi`).

Kapag naging matatag na ang mga bagong CLI telemetry command sa upstream, maisasama ang mga ito sa pamamagitan ng kaunting pagbabago sa mga Markdown ng sesyon.

### Awtomatikong Lint Guard

Pinipigilan ng awtomatikong linter ang muling pagpasok ng mga hindi na sinusuportahang CLI pattern sa loob ng mga naka-fence na code block ng mga Markdown file:

Script: `Workshop/scripts/lint_markdown_cli.py`

Hinaharangan ang mga hindi na sinusuportahang pattern sa loob ng mga code fence.

Mga inirerekomendang kapalit:
| Hindi na sinusuportahan | Kapalit |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Benchmark script at mga system tool |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Patakbuhin nang lokal:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` tumatakbo sa bawat push at PR.

Opsyonal na pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Mabilisang Talahanayan ng Paglipat mula CLI patungong SDK

| Gawain | CLI One-Liner | SDK (Python) Katumbas | Mga Tala |
|------|---------------|-------------------------|-------|
| Magpatakbo ng modelo nang isang beses (prompt) | `foundry complete qwen3-0.6b "Hello"` | I-initialize `FoundryLocalManager` gamit ang `Configuration`, gamitin ang `manager.catalog.get_model("qwen3-0.6b")`, i-download/i-load ito, tawagin ang `manager.start_web_service()`, pagkatapos ay gamitin ang `manager.urls[0] + "/v1"` | Gumagamit ng singleton sa SDK 2.5.0 at opsyonal na pattern ng web service |
| I-download (cache) modelo | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Kunin ang modelo mula sa katalogo ng SDK |
| Ilista ang katalogo | `foundry model list` | `# use manager for each alias or maintain known list` | Pinagsasama-sama ng CLI ang mga resulta; kasalukuyang kailangang i-instantiate ang bawat alias sa SDK |
| Ilista ang mga naka-cache na modelo | `foundry cache list` | Gamitin ang Foundry Local CLI para tingnan ang mga na-download na modelo | Pinamamahalaan ng SDK 2.5.0 ang mga modelo sa pamamagitan ng katalogo |
| Kunin ang URL ng endpoint | (implicit) | `manager.urls[0] + "/v1"` | Nangangailangan ng pag-configure sa opsyonal na web service |
| Paandarin muna ang isang modelo | `foundry run <alias>` pagkatapos ay ang unang prompt | `chat_once(alias, messages=[...])` (utility) | Pinaiinit ng mga utility ang modelo upang malampasan ang paunang cold latency |
| Sukatin ang latency | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (o bagong exporter script) | Mas mainam ang script para sa magkakatugmang sukatan |
| Ihinto / i-unload ang modelo | `foundry model unload <alias>` | (Hindi ito inilalantad – i-restart ang proseso ng serbisyo / proseso) | Karaniwang hindi ito kailangan sa daloy ng workshop |
| Kunin ang paggamit ng token | (tingnan ang output) | `resp.usage.total_tokens` | Ibinibigay ito kung nagbabalik ang backend ng usage object |

## Pag-export ng Benchmark bilang Markdown

Gamitin ang script `Workshop/scripts/export_benchmark_markdown.py` para magpatakbo ng bagong benchmark (kapareho ng lohika ng `samples/session03/benchmark_oss_models.py`) at gumawa ng Markdown table na madaling gamitin sa GitHub, pati na ng raw JSON.

### Halimbawa

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Mga nabuong file:
| File | Mga Nilalaman |
|------|----------|
| `benchmark_report.md` | Markdown table at mga pahiwatig sa pagpapakahulugan |
| `benchmark_report.json` | Array ng mga raw na sukatan (para sa paghahambing / pagsubaybay sa trend) |

Itakda ang `BENCH_STREAM=1` sa environment para maisama ang latency ng unang token kung sinusuportahan ito.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->