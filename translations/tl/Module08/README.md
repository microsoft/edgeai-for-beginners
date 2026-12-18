# Module 08: Hands-on sa Microsoft Foundry Local - Kumpletong Toolkit para sa Developer

## Pangkalahatang-ideya

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) ang kumakatawan sa susunod na henerasyon ng edge AI development, na nagbibigay sa mga developer ng mahuhusay na tool para bumuo, mag-deploy, at magpalawak ng mga AI application nang lokal habang pinananatili ang tuluy-tuloy na integrasyon sa Azure AI Foundry. Nagbibigay ang module na ito ng komprehensibong pagtalakay sa Foundry Local, mula sa pag-install hanggang sa pagbuo ng mga advanced na agent.

**Mga Pangunahing Teknolohiya:**
- Microsoft Foundry Local CLI at SDK
- Integrasyon sa Azure AI Foundry
- Inference ng modelo sa device
- Pag-cache at pag-optimize ng lokal na modelo
- Mga arkitekturang nakabatay sa agent

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng module na ito, magagawa mong:

- **Maging bihasa sa Foundry Local**: I-install, i-configure, at i-optimize ito para sa development sa Windows 11
- **Mag-deploy ng Iba't Ibang Modelo**: Patakbuhin nang lokal ang mga modelong phi, qwen, deepseek, at GPT gamit ang mga CLI command
- **Bumuo ng mga Solusyong Handa para sa Produksyon**: Gumawa ng mga AI application gamit ang advanced na prompt engineering at integrasyon ng data
- **Gamitin ang Open-Source Ecosystem**: Isama ang mga modelo ng Hugging Face at mga kontribusyon ng komunidad
- **Bumuo ng mga AI Agent**: Bumuo ng mga matatalinong agent na may kakayahan sa grounding at orchestration
- **Magpatupad ng mga Enterprise Pattern**: Gumawa ng mga modular at scalable na AI solution para sa deployment sa produksyon

## Istruktura ng Sesyon

### [1: Pagsisimula sa Foundry Local](./01.FoundryLocalSetup.md)
**Pokus**: Pag-install, pag-setup ng CLI, pag-deploy ng modelo, at pag-optimize ng hardware

**Mga Pangunahing Paksa**: Kumpletong pag-install • Mga CLI command • Pag-cache ng modelo • Hardware acceleration • Pag-deploy ng maraming modelo

**Halimbawa**: [REST Chat Quickstart](./samples/01/README.md) • [Integrasyon ng OpenAI SDK](./samples/02/README.md) • [Pagtuklas at Pag-benchmark ng Modelo](./samples/03/README.md)

**Tagal**: 2-3 oras | **Antas**: Baguhan

---

### [2: Bumuo ng mga AI Solution gamit ang Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Pokus**: Advanced na prompt engineering, integrasyon ng data, at koneksiyon sa cloud

**Mga Pangunahing Paksa**: Prompt engineering • Integrasyon ng data • Mga workflow sa Azure • Pag-optimize ng performance • Pagsubaybay

**Halimbawa**: [Chainlit RAG Application](./samples/04/README.md)

**Tagal**: 2-3 oras | **Antas**: Katamtaman

---

### [3: Mga Open-Source Model sa Foundry Local](./03.OpenSourceModels.md)
**Pokus**: Integrasyon sa Hugging Face, mga estratehiya ng BYOM, at mga modelo ng komunidad

**Mga Pangunahing Paksa**: Integrasyon sa HuggingFace • Dalhin ang sarili mong modelo • Mga insight mula sa Model Mondays • Mga kontribusyon ng komunidad • Pagpili ng modelo

**Halimbawa**: [Multi-Agent Orchestration](./samples/05/README.md)

**Tagal**: 2-3 oras | **Antas**: Katamtaman

---

### [4: Tuklasin ang mga Makabagong Modelo](./04.CuttingEdgeModels.md)
**Pokus**: Mga LLM kumpara sa SLM, pagpapatupad ng EdgeAI, at mga advanced na demo

**Mga Pangunahing Paksa**: Paghahambing ng modelo • Inference sa edge kumpara sa cloud • Phi + ONNX Runtime • Chainlit RAG app • Pag-optimize ng WebGPU

**Halimbawa**: [Models-as-Tools Router](./samples/06/README.md)

**Tagal**: 3-4 na oras | **Antas**: Advanced

---

### [5: Mabilis na Bumuo ng mga AI-Powered Agent](./05.AIPoweredAgents.md)
**Pokus**: Mga arkitektura ng agent, system prompt, grounding, at orchestration

**Mga Pangunahing Paksa**: Mga pattern sa disenyo ng agent • System prompt engineering • Mga pamamaraan ng grounding • Mga multi-agent system • Deployment sa produksyon

**Halimbawa**: [Multi-Agent Orchestration](./samples/05/README.md) • [Advanced Multi-Agent System](./samples/09/README.md)

**Tagal**: 3-4 na oras | **Antas**: Advanced

---

### [6: Foundry Local - Mga Modelo bilang Tool](./06.ModelsAsTools.md)
**Pokus**: Mga modular na AI solution, pagpapalawak para sa enterprise, at mga pattern sa produksyon

**Mga Pangunahing Paksa**: Mga modelo bilang tool • Deployment sa device • SDK/Integrasyon ng API • Mga arkitektura para sa enterprise • Mga estratehiya sa pagpapalawak

**Halimbawa**: [Models-as-Tools Router](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Tagal**: 3-4 na oras | **Antas**: Eksperto

---

### [7: Mga Pattern sa Direktang Integrasyon ng API](./samples/07/README.md)
**Pokus**: Direktang integrasyon ng REST API nang walang dependency sa SDK para sa pinakamataas na kontrol

**Mga Pangunahing Paksa**: Pagpapatupad ng HTTP client • Custom na authentication • Pagsubaybay sa kalusugan ng modelo • Mga streaming response • Pangangasiwa ng error sa produksyon

**Halimbawa**: [Direct API Client](./samples/07/README.md)

**Tagal**: 2-3 oras | **Antas**: Katamtaman

---

### [8: Katutubong Chat Application para sa Windows 11](./samples/08/README.md)
**Pokus**: Pagbuo ng mga makabagong katutubong chat application na may integrasyon sa Foundry Local

**Mga Pangunahing Paksa**: Pag-develop gamit ang Electron • Fluent Design System • Katutubong integrasyon sa Windows • Real-time streaming • Disenyo ng chat interface

**Halimbawa**: [Windows 11 Chat Application](./samples/08/README.md)

**Tagal**: 3-4 na oras | **Antas**: Advanced

---

### [9: Advanced na Multi-Agent Orchestration](./samples/09/README.md)
**Pokus**: Mahusay na koordinasyon ng agent, pagtatalaga ng mga espesyalisadong gawain, at mga collaborative na AI workflow

**Mga Pangunahing Paksa**: Matalinong koordinasyon ng agent • Mga pattern ng function calling • Komunikasyon sa pagitan ng mga agent • Workflow orchestration • Mga mekanismo ng pagtitiyak ng kalidad

**Halimbawa**: [Advanced Multi-Agent System](./samples/09/README.md)

**Tagal**: 4-5 oras | **Antas**: Eksperto

---

### [10: Foundry Local bilang Tools Framework](./samples/10/README.md)
**Pokus**: Arkitekturang inuuna ang tool para maisama ang Foundry Local sa mga umiiral na application at framework

**Mga Pangunahing Paksa**: Integrasyon sa LangChain • Mga function ng Semantic Kernel • Mga REST API framework • Mga CLI tool • Integrasyon sa Jupyter • Mga pattern ng deployment sa produksyon

**Halimbawa**: [Foundry Tools Framework](./samples/10/README.md)

**Tagal**: 4-5 oras | **Antas**: Eksperto

## Mga Kinakailangan

Naglalaan ang Foundry Local ng dynamic na port bilang default. Sinisimulan ng mga Python sample na gumagamit ng v2
SDK ang opsyonal na serbisyong HTTP at kinukuha ang URL nito mula sa `manager.urls`; maaaring kailanganin ng mga panlabas na
client ang port na ipinapakita ng `foundry server status`.

### Mga Kinakailangan sa System
- **Operating System**: Windows 11 (22H2 o mas bago)
- **Memorya**: 16GB RAM (Inirerekomenda ang 32GB para sa mas malalaking modelo)
- **Storage**: 50GB na libreng espasyo para sa pag-cache ng modelo
- **Hardware**: Inirerekomenda ang device na may NPU (Copilot+ PC), opsyonal ang GPU
- **Network**: Mabilis na internet para sa paunang pag-download ng mga modelo

### Kapaligiran ng Development
- Visual Studio Code na may AI Toolkit extension
- Python 3.11–3.13 at pip (compatible sa mga requirement ng Module08 na ginagamit ng lahat)
- Git para sa version control
- PowerShell o Command Prompt
- Azure CLI (opsyonal para sa integrasyon sa cloud)

### Mga Paunang Kaalaman
- Pangunahing pag-unawa sa AI/Mga konsepto ng ML
- Pamilyaridad sa command line
- Mga batayan ng Python programming
- Mga konsepto ng REST API
- Pangunahing kaalaman sa pagbuo ng prompt at inference ng modelo

## Timeline ng Module

**Tinatayang kabuuang oras ng mga seksyon**: 28-38 oras kung pagsasamahin ang mga tinatayang oras ng lahat ng sampung seksyon. Muling ginagamit sa ilang seksyon ang parehong mga sample, kaya hindi kumakatawan ang kabuuang ito sa oras na kailangan para makumpleto nang tig-iisang beses ang bawat natatanging sample.

| Sesyon | Pokus | Mga Sample | Oras | Antas ng Kahirapan |
|---------|------------|---------|------|------------|
|  1 | Pag-setup at Mga Batayan | 01, 02, 03 | 2-3 oras | Baguhan |
|  2 | Mga AI Solution | 04 | 2-3 oras | Katamtaman |
|  3 | Open Source | 05 | 2-3 oras | Katamtaman |
|  4 | Mga Advanced na Modelo | 06 | 3-4 na oras | Advanced |
|  5 | Mga AI Agent | 05, 09 | 3-4 na oras | Advanced |
|  6 | Mga Enterprise Tool | 06, 10 | 3-4 na oras | Eksperto |
|  7 | Direktang Integrasyon ng API | 07 | 2-3 oras | Katamtaman |
|  8 | Windows 11 Chat App | 08 | 3-4 na oras | Advanced |
|  9 | Advanced na Multi-Agent | 09 | 4-5 oras | Eksperto |
| 10 | Tools Framework | 10 | 4-5 oras | Eksperto |

## Mahahalagang Mapagkukunan

**Opisyal na Dokumentasyon:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - Source code at mga opisyal na sample
- [Dokumentasyon ng Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Kumpletong gabay sa pag-setup at paggamit
- [Serye ng Model Mondays](https://aka.ms/model-mondays) - Lingguhang tampok na mga modelo at tutorial

**Komunidad at Suporta:**
- [Mga Talakayan sa Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Mga tanong at sagot ng komunidad at mga kahilingan para sa feature
- [Komunidad ng Microsoft AI Developer](https://techcommunity.microsoft.com/category/artificialintelligence) - Pinakabagong balita at pinakamahuhusay na pamamaraan

## Mga Kinalabasan ng Pagkatuto

Sa pagtatapos ng module na ito, magkakaroon ka ng kakayahang:

### Kasanayang Teknikal
- **Mag-deploy at Mamahala**: ng mga pag-install ng Foundry Local sa mga kapaligiran ng development at produksyon
- **Magsama ng mga Modelo**: Walang putol na gumamit ng iba't ibang pamilya ng modelo mula sa Microsoft, Hugging Face, at mga mapagkukunan ng komunidad
- **Bumuo ng mga Application**: Gumawa ng mga AI application na handa para sa produksyon, na may mga advanced na feature at pag-optimize
- **Bumuo ng mga Agent**: Magpatupad ng mga sopistikadong AI agent na may grounding, pangangatwiran, at integrasyon ng tool

### Pag-unawang Estratehiko
- **Mga Pasya sa Arkitektura**: Gumawa ng matalinong pagpili sa pagitan ng lokal na deployment at deployment sa cloud
- **Pag-optimize ng Performance**: I-optimize ang performance ng inference sa iba't ibang konfigurasyon ng hardware
- **Pagpapalawak para sa Enterprise**: Magdisenyo ng mga application na maaaring lumawak mula sa lokal na prototype hanggang sa deployment sa enterprise
- **Privacy at Seguridad**: Magpatupad ng mga AI solution na nagpoprotekta sa privacy gamit ang lokal na inference

### Mga Kakayahan sa Inobasyon
- **Mabilis na Prototyping**: Mabilis na bumuo at sumubok ng mga konsepto ng AI application gamit ang lahat ng 10 pattern ng sample
- **Integrasyon sa Komunidad**: Gamitin ang mga open-source na modelo at mag-ambag sa ecosystem
- **Mga Advanced na Pattern**: Magpatupad ng mga makabagong AI pattern kabilang ang RAG, mga agent, at integrasyon ng tool
- **Kahusayan sa mga Framework**: Ekspertong antas ng integrasyon sa LangChain, Semantic Kernel, Chainlit, at Electron
- **Deployment sa Produksyon**: Mag-deploy ng mga scalable na AI solution mula sa mga lokal na prototype hanggang sa mga enterprise system
- **Pag-develop na Handa para sa Hinaharap**: Bumuo ng mga application na handa para sa mga umuusbong na teknolohiya at pattern ng AI

## Pagsisimula

1. **Pag-setup ng Kapaligiran**: Tiyaking Windows 11 ang gamit at may inirerekomendang hardware (tingnan ang Mga Kinakailangan)
2. **I-install ang Foundry Local**: Sundin ang Sesyon 1 para sa kumpletong pag-install at konfigurasyon
3. **Patakbuhin ang Sample 01**: Magsimula sa pangunahing integrasyon ng REST API para tiyaking maayos ang setup
4. **Isa-isang Kumpletuhin ang mga Sample**: Kumpletuhin ang mga sample 01-10 para sa komprehensibong kahusayan

## Mga Sukatan ng Tagumpay

Subaybayan ang iyong pag-usad sa lahat ng 10 komprehensibong sample:

### Antas ng Pundasyon (Mga Sample 01-03)
- [ ] Matagumpay na i-install at i-configure ang Foundry Local
- [ ] Kumpletuhin ang integrasyon ng REST API (Sample 01)
- [ ] Ipatupad ang compatibility sa OpenAI SDK (Sample 02)
- [ ] Magsagawa ng pagtuklas at pag-benchmark ng modelo (Sample 03)

### Antas ng Application (Mga Sample 04-06)
- [ ] Mag-deploy at magpatakbo ng hindi bababa sa 4 na magkakaibang pamilya ng modelo
- [ ] Bumuo ng gumaganang RAG chat application (Sample 04)
- [ ] Gumawa ng multi-agent orchestration system (Sample 05)
- [ ] Magpatupad ng matalinong pagruruta ng modelo (Sample 06)

### Antas ng Advanced na Integrasyon (Mga Sample 07-10)
- [ ] Bumuo ng API client na handa para sa produksyon (Sample 07)
- [ ] Bumuo ng katutubong chat application para sa Windows 11 (Sample 08)
- [ ] Magpatupad ng advanced na multi-agent system (Sample 09)
- [ ] Gumawa ng komprehensibong tools framework (Sample 10)

### Mga Palatandaan ng Kahusayan
- [ ] Matagumpay na patakbuhin ang lahat ng 10 sample nang walang error
- [ ] Iangkop ang hindi bababa sa 3 sample para sa mga partikular na gamit
- [ ] Mag-deploy ng 2 o higit pang sample sa mga kapaligirang kahawig ng produksyon
- [ ] Mag-ambag ng mga pagpapahusay o extension sa sample code
- [ ] Isama ang mga pattern ng Foundry Local sa mga personal/at propesyonal na proyekto

## Gabay sa Mabilisang Pagsisimula - Lahat ng 10 Sample

### Pag-setup ng Kapaligiran (Kinakailangan para sa Lahat ng Sample)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Mga Pangunahing Sample ng Pundasyon (01-06)

**Sample 01: REST Chat Quickstart**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Sample 02: Integrasyon ng OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Sample 03: Pagtuklas at Pag-benchmark ng Modelo**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Sample 04: Chainlit RAG Application**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Sample 05: Multi-Agent Orchestration**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Sample 06: Models-as-Tools Router**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Mga Sample ng Advanced na Integrasyon (07-10)

**Sample 07: Direct API Client**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Sample 08: Windows 11 Chat Application**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Sample 09: Advanced Multi-Agent System**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Halimbawa 10: Foundry Tools Framework**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Pag-troubleshoot ng mga Karaniwang Isyu

**Mga Error sa Koneksyon ng Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Mga Isyu sa Pag-load ng Modelo**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Mga Isyu sa Dependency**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Buod

Kinakatawan ng module na ito ang pinakabagong pag-unlad sa edge AI, na pinagsasama ang mga tool ng Microsoft na pang-enterprise at ang kakayahang umangkop at inobasyon ng open-source ecosystem. Sa pamamagitan ng pag-master sa Foundry Local gamit ang lahat ng 10 komprehensibong sample, mapapabilang ka sa mga nangunguna sa pagbuo ng mga AI application.

**Kumpletong Landas ng Pagkatuto:**
- **Mga Batayan** (Mga Sample 01-03): Pagsasama ng API at pamamahala ng modelo
- **Mga Application** (Mga Sample 04-06): RAG, mga agent, at matalinong pagruruta 
- **Pang-advance** (Mga Sample 07-10): Mga framework para sa produksyon at pagsasama sa enterprise

Para sa pagsasama sa Azure OpenAI (Sesyon 2), tingnan ang mga indibidwal na README file ng sample para sa mga kinakailangang environment variable at setting ng bersyon ng API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->