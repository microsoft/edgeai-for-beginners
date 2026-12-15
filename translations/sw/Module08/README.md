# Moduli ya 08: Kutumia Microsoft Foundry Local kwa Vitendo - Zana Kamili ya Msanidi Programu

## Muhtasari

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) inawakilisha kizazi kijacho cha uundaji wa AI kwenye vifaa vya pembeni, ikiwapa wasanidi programu zana madhubuti za kujenga, kusambaza na kupanua programu za AI ndani ya kifaa huku ikidumisha muunganisho usio na mshono na Azure AI Foundry. Moduli hii inatoa maelezo ya kina kuhusu Foundry Local, kuanzia usakinishaji hadi uundaji wa mawakala wa hali ya juu.

**Teknolojia Muhimu:**
- CLI na SDK za Microsoft Foundry Local
- Muunganisho wa Azure AI Foundry
- Uendeshaji wa modeli kwenye kifaa
- Uhifadhi akiba wa modeli za ndani na uboreshaji
- Miundo ya usanifu inayotegemea mawakala

## Malengo ya Kujifunza

Baada ya kukamilisha moduli hii, utaweza:

- **Bobea katika Foundry Local**: Kusakinisha, kusanidi na kuboresha mazingira ya uundaji ya Windows 11
- **Sambaza Modeli Mbalimbali**: Kuendesha modeli za phi, qwen, deepseek na GPT ndani ya kifaa kwa kutumia amri za CLI
- **Jenga Suluhisho za Matumizi Halisi**: Kuunda programu za AI kwa kutumia uhandisi wa vidokezo wa hali ya juu na ujumuishaji wa data
- **Tumia Mfumo wa Programu Huria**: Kuunganisha modeli za Hugging Face na michango ya jumuiya
- **Tengeneza Mawakala wa AI**: Kujenga mawakala werevu wenye uwezo wa kutumia taarifa za msingi na kuratibu kazi
- **Tekeleza Miundo ya Biashara**: Kuunda suluhisho za AI za moduli zinazoweza kupanuliwa kwa ajili ya kusambazwa katika matumizi halisi

## Muundo wa Vipindi

### [1: Kuanza na Foundry Local](./01.FoundryLocalSetup.md)
**Lengo**: Usakinishaji, usanidi wa CLI, usambazaji wa modeli na uboreshaji wa maunzi

**Mada Muhimu**: Usakinishaji kamili • Amri za CLI • Uhifadhi akiba wa modeli • Uharakishaji wa maunzi • Usambazaji wa modeli nyingi

**Sampuli**: [Mwanzo wa Haraka wa REST Chat](./samples/01/README.md) • [Muunganisho wa OpenAI SDK](./samples/02/README.md) • [Ugunduzi na Upimaji wa Utendaji wa Modeli](./samples/03/README.md)

**Muda**: Saa 2-3 | **Kiwango**: Mwanzo

---

### [2: Jenga Suluhisho za AI kwa Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Lengo**: Uhandisi wa vidokezo wa hali ya juu, ujumuishaji wa data na muunganisho wa wingu

**Mada Muhimu**: Uhandisi wa vidokezo • Ujumuishaji wa data • Mitiririko ya kazi ya Azure • Uboreshaji wa utendaji • Ufuatiliaji

**Sampuli**: [Programu ya Chainlit RAG](./samples/04/README.md)

**Muda**: Saa 2-3 | **Kiwango**: Wastani

---

### [3: Modeli za Programu Huria katika Foundry Local](./03.OpenSourceModels.md)
**Lengo**: Ujumuishaji wa Hugging Face, mikakati ya BYOM na modeli za jumuiya

**Mada Muhimu**: Ujumuishaji wa HuggingFace • Leta modeli yako mwenyewe • Maarifa ya Model Mondays • Michango ya jumuiya • Uteuzi wa modeli

**Sampuli**: [Uratibu wa Mawakala Wengi](./samples/05/README.md)

**Muda**: Saa 2-3 | **Kiwango**: Wastani

---

### [4: Chunguza Modeli za Kisasa Zaidi](./04.CuttingEdgeModels.md)
**Lengo**: LLM dhidi ya SLM, utekelezaji wa EdgeAI na maonyesho ya hali ya juu

**Mada Muhimu**: Ulinganisho wa modeli • Uendeshaji wa inference kwenye kifaa dhidi ya wingu • Phi + ONNX Runtime • Programu ya Chainlit RAG • Uboreshaji wa WebGPU

**Sampuli**: [Kielekezaji cha Modeli kama Zana](./samples/06/README.md)

**Muda**: Saa 3-4 | **Kiwango**: Juu

---

### [5: Jenga Mawakala Wanaotumia AI kwa Haraka](./05.AIPoweredAgents.md)
**Lengo**: Miundo ya usanifu wa mawakala, vidokezo vya mfumo, kutumia taarifa za msingi na uratibu

**Mada Muhimu**: Miundo ya usanifu wa mawakala • Uhandisi wa vidokezo vya mfumo • Mbinu za kutumia taarifa za msingi • Mifumo ya mawakala wengi • Usambazaji katika matumizi halisi

**Sampuli**: [Uratibu wa Mawakala Wengi](./samples/05/README.md) • [Mfumo wa Hali ya Juu wa Mawakala Wengi](./samples/09/README.md)

**Muda**: Saa 3-4 | **Kiwango**: Juu

---

### [6: Foundry Local - Modeli kama Zana](./06.ModelsAsTools.md)
**Lengo**: Suluhisho za AI za moduli, upanuzi wa kiwango cha biashara na miundo ya matumizi halisi

**Mada Muhimu**: Modeli kama zana • Usambazaji kwenye kifaa • SDK/Muunganisho wa API • Miundo ya usanifu wa biashara • Mikakati ya upanuzi

**Sampuli**: [Kielekezaji cha Modeli kama Zana](./samples/06/README.md) • [Mfumo wa Zana za Foundry](./samples/10/README.md)

**Muda**: Saa 3-4 | **Kiwango**: Mtaalamu

---

### [7: Miundo ya Muunganisho wa API wa Moja kwa Moja](./samples/07/README.md)
**Lengo**: Muunganisho wa REST API pekee bila kutegemea SDK, kwa udhibiti wa juu kabisa

**Mada Muhimu**: Utekelezaji wa kiteja cha HTTP • Uthibitishaji maalum • Ufuatiliaji wa afya ya modeli • Majibu ya mtiririko • Ushughulikiaji wa hitilafu kwa matumizi halisi

**Sampuli**: [Kiteja cha API cha Moja kwa Moja](./samples/07/README.md)

**Muda**: Saa 2-3 | **Kiwango**: Wastani

---

### [8: Programu Asilia ya Mazungumzo ya Windows 11](./samples/08/README.md)
**Lengo**: Kujenga programu za kisasa asilia za mazungumzo zenye muunganisho wa Foundry Local

**Mada Muhimu**: Uendelezaji wa Electron • Mfumo wa Fluent Design • Muunganisho asilia wa Windows • Utiririshaji wa wakati halisi • Muundo wa kiolesura cha mazungumzo

**Sampuli**: [Programu ya Mazungumzo ya Windows 11](./samples/08/README.md)

**Muda**: Saa 3-4 | **Kiwango**: Juu

---

### [9: Uratibu wa Hali ya Juu wa Mawakala Wengi](./samples/09/README.md)
**Lengo**: Uratibu changamano wa mawakala, ugawaji wa kazi maalum na mitiririko ya kazi shirikishi ya AI

**Mada Muhimu**: Uratibu werevu wa mawakala • Miundo ya kuita vitendaji • Mawasiliano kati ya mawakala • Uratibu wa mitiririko ya kazi • Mbinu za kuhakikisha ubora

**Sampuli**: [Mfumo wa Hali ya Juu wa Mawakala Wengi](./samples/09/README.md)

**Muda**: Saa 4-5 | **Kiwango**: Mtaalamu

---

### [10: Foundry Local kama Mfumo wa Zana](./samples/10/README.md)
**Lengo**: Usanifu unaotanguliza zana ili kuunganisha Foundry Local kwenye programu na mifumo iliyopo

**Mada Muhimu**: Muunganisho wa LangChain • Vitendaji vya Semantic Kernel • Mifumo ya REST API • Zana za CLI • Muunganisho wa Jupyter • Miundo ya usambazaji kwa matumizi halisi

**Sampuli**: [Mfumo wa Zana za Foundry](./samples/10/README.md)

**Muda**: Saa 4-5 | **Kiwango**: Mtaalamu

## Mahitaji ya Awali

Foundry Local hutenga mlango unaobadilika kwa chaguo-msingi. Sampuli za Python zinazotumia v2
SDK huanzisha huduma ya hiari ya HTTP na kusoma URL yake kutoka `manager.urls`; wateja wa nje
huenda wakahitaji mlango unaoonyeshwa na `foundry server status`.

### Mahitaji ya Mfumo
- **Mfumo wa Uendeshaji**: Windows 11 (22H2 au toleo la baadaye)
- **Kumbukumbu**: RAM ya GB 16 (GB 32 inapendekezwa kwa modeli kubwa zaidi)
- **Hifadhi**: Nafasi ya GB 50 iliyo huru kwa ajili ya kuhifadhi akiba ya modeli
- **Maunzi**: Kifaa chenye NPU kinapendekezwa (Copilot+ PC), GPU ni hiari
- **Mtandao**: Intaneti ya kasi ya juu kwa upakuaji wa awali wa modeli

### Mazingira ya Uendelezaji
- Visual Studio Code yenye kiendelezi cha AI Toolkit
- Python 3.11–3.13 na pip (inayooana na mahitaji ya Module08 yanayotumiwa pamoja)
- Git kwa udhibiti wa matoleo
- PowerShell au Command Prompt
- Azure CLI (ni hiari kwa muunganisho wa wingu)

### Maarifa ya Awali
- Uelewa wa msingi wa AI/Dhana za ML
- Uzoefu wa kutumia mstari wa amri
- Misingi ya programu ya Python
- Dhana za REST API
- Ujuzi wa msingi wa uundaji wa vidokezo na uendeshaji wa inference ya modeli

## Ratiba ya Moduli

**Jumla ya makadirio ya sehemu**: Saa 28-38 ukijumlisha makadirio ya sehemu zote kumi. Sehemu kadhaa hutumia tena sampuli zilezile, kwa hivyo jumla hii haiwakilishi muda unaohitajika kukamilisha kila sampuli ya kipekee mara moja.

| Kipindi | Eneo la Lengo | Sampuli | Muda | Utata |
|---------|------------|---------|------|------------|
|  1 | Usanidi na Misingi | 01, 02, 03 | Saa 2-3 | Mwanzo |
|  2 | Suluhisho za AI | 04 | Saa 2-3 | Wastani |
|  3 | Programu Huria | 05 | Saa 2-3 | Wastani |
|  4 | Modeli za Hali ya Juu | 06 | Saa 3-4 | Juu |
|  5 | Mawakala wa AI | 05, 09 | Saa 3-4 | Juu |
|  6 | Zana za Biashara | 06, 10 | Saa 3-4 | Mtaalamu |
|  7 | Muunganisho wa API wa Moja kwa Moja | 07 | Saa 2-3 | Wastani |
|  8 | Programu ya Mazungumzo ya Windows 11 | 08 | Saa 3-4 | Juu |
|  9 | Mawakala Wengi wa Hali ya Juu | 09 | Saa 4-5 | Mtaalamu |
| 10 | Mfumo wa Zana | 10 | Saa 4-5 | Mtaalamu |

## Rasilimali Muhimu

**Nyaraka Rasmi:**
- [GitHub ya Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Msimbo chanzo na sampuli rasmi
- [Nyaraka za Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Mwongozo kamili wa usanidi na matumizi
- [Mfululizo wa Model Mondays](https://aka.ms/model-mondays) - Muhtasari wa modeli na mafunzo ya kila wiki

**Jumuiya na Usaidizi:**
- [Majadiliano ya Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Maswali na majibu ya jumuiya na maombi ya vipengele
- [Jumuiya ya Wasanidi Programu wa Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Habari za hivi punde na mbinu bora

## Matokeo ya Kujifunza

Baada ya kukamilisha moduli hii, utakuwa na uwezo wa:

### Umahiri wa Kiufundi
- **Sambaza na Simamia**: Usakinishaji wa Foundry Local katika mazingira ya uendelezaji na matumizi halisi
- **Unganisha Modeli**: Kufanya kazi kwa urahisi na familia mbalimbali za modeli kutoka Microsoft, Hugging Face na vyanzo vya jumuiya
- **Jenga Programu**: Kuunda programu za AI zilizo tayari kwa matumizi halisi zenye vipengele na maboresho ya hali ya juu
- **Tengeneza Mawakala**: Kutekeleza mawakala wa AI changamano wenye uwezo wa kutumia taarifa za msingi, kufikiri na kuunganisha zana

### Uelewa wa Kimkakati
- **Maamuzi ya Usanifu**: Kufanya maamuzi sahihi kati ya usambazaji wa ndani na wa wingu
- **Uboreshaji wa Utendaji**: Kuboresha utendaji wa inference katika usanidi tofauti wa maunzi
- **Upanuzi wa Kiwango cha Biashara**: Kubuni programu zinazopanuka kutoka mifano ya majaribio ya ndani hadi usambazaji wa kiwango cha biashara
- **Faragha na Usalama**: Kutekeleza suluhisho za AI zinazolinda faragha kwa kutumia inference ya ndani

### Uwezo wa Ubunifu
- **Uundaji wa Haraka wa Vielelezo**: Kujenga na kujaribu kwa haraka dhana za programu za AI katika miundo yote 10 ya sampuli
- **Ushirikiano wa Jumuiya**: Kutumia modeli za programu huria na kuchangia katika mfumo wake
- **Miundo ya Hali ya Juu**: Kutekeleza miundo ya kisasa ya AI, ikijumuisha RAG, mawakala na uunganishaji wa zana
- **Umahiri wa Mifumo**: Ujumuishaji wa kiwango cha kitaalamu na LangChain, Semantic Kernel, Chainlit na Electron
- **Usambazaji kwa Matumizi Halisi**: Kusambaza suluhisho za AI zinazopanuka kutoka mifano ya majaribio ya ndani hadi mifumo ya biashara
- **Uendelezaji Ulio Tayari kwa Wakati Ujao**: Kujenga programu zilizo tayari kwa teknolojia na miundo mipya ya AI

## Kuanza

1. **Usanidi wa Mazingira**: Hakikisha una Windows 11 pamoja na maunzi yanayopendekezwa (tazama Mahitaji ya Awali)
2. **Sakinisha Foundry Local**: Fuata Kipindi cha 1 kwa usakinishaji na usanidi kamili
3. **Endesha Sampuli ya 01**: Anza na muunganisho wa msingi wa REST API ili kuthibitisha usanidi
4. **Endelea na Sampuli**: Kamilisha sampuli 01-10 ili kupata umahiri wa kina

## Vipimo vya Mafanikio

Fuatilia maendeleo yako katika sampuli zote 10 za kina:

### Kiwango cha Msingi (Sampuli 01-03)
- [ ] Kusakinisha na kusanidi Foundry Local kwa mafanikio
- [ ] Kukamilisha muunganisho wa REST API (Sampuli ya 01)
- [ ] Kutekeleza uoanifu wa OpenAI SDK (Sampuli ya 02)
- [ ] Kufanya ugunduzi wa modeli na upimaji wa utendaji (Sampuli ya 03)

### Kiwango cha Programu (Sampuli 04-06)
- [ ] Kusambaza na kuendesha angalau familia 4 tofauti za modeli
- [ ] Kujenga programu ya mazungumzo ya RAG inayofanya kazi (Sampuli ya 04)
- [ ] Kuunda mfumo wa uratibu wa mawakala wengi (Sampuli ya 05)
- [ ] Kutekeleza uelekezaji werevu wa modeli (Sampuli ya 06)

### Kiwango cha Ujumuishaji wa Hali ya Juu (Sampuli 07-10)
- [ ] Kujenga kiteja cha API kilicho tayari kwa matumizi halisi (Sampuli ya 07)
- [ ] Kutengeneza programu asilia ya mazungumzo ya Windows 11 (Sampuli ya 08)
- [ ] Kutekeleza mfumo wa hali ya juu wa mawakala wengi (Sampuli ya 09)
- [ ] Kuunda mfumo kamili wa zana (Sampuli ya 10)

### Viashiria vya Umahiri
- [ ] Kuendesha sampuli zote 10 kwa mafanikio bila hitilafu
- [ ] Kubinafsisha angalau sampuli 3 kwa matumizi mahususi
- [ ] Kusambaza sampuli 2 au zaidi katika mazingira yanayofanana na matumizi halisi
- [ ] Kuchangia maboresho au viendelezi kwenye msimbo wa sampuli
- [ ] Kuunganisha miundo ya Foundry Local katika miradi ya kibinafsi/na ya kikazi

## Mwongozo wa Kuanza Haraka - Sampuli Zote 10

### Usanidi wa Mazingira (Inahitajika kwa Sampuli Zote)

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

### Sampuli za Msingi (01-06)

**Sampuli ya 01: Mwanzo wa Haraka wa REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Sampuli ya 02: Muunganisho wa OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Sampuli ya 03: Ugunduzi na Upimaji wa Utendaji wa Modeli**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Sampuli ya 04: Programu ya Chainlit RAG**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Sampuli ya 05: Uratibu wa Mawakala Wengi**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Sampuli ya 06: Kielekezaji cha Modeli kama Zana**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Sampuli za Ujumuishaji wa Hali ya Juu (07-10)

**Sampuli ya 07: Kiteja cha API cha Moja kwa Moja**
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

**Sampuli ya 08: Programu ya Mazungumzo ya Windows 11**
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

**Sampuli ya 09: Mfumo wa Hali ya Juu wa Mawakala Wengi**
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

**Mfano wa 10: Mfumo wa Zana za Foundry**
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

### Utatuzi wa Matatizo ya Kawaida

**Hitilafu za Muunganisho wa Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Matatizo ya Kupakia Miundo**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Matatizo ya Vitegemezi**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Muhtasari

Moduli hii inawakilisha maendeleo ya kisasa kabisa katika uundaji wa AI ya edge, ikiunganisha zana za Microsoft za kiwango cha biashara na unyumbufu pamoja na ubunifu wa mfumo huria. Kwa kuifahamu Foundry Local kupitia mifano yote 10 ya kina, utakuwa katika nafasi ya mbele kabisa katika uundaji wa programu za AI.

**Njia Kamili ya Kujifunza:**
- **Misingi** (Mifano 01-03): ujumuishaji wa API na usimamizi wa modeli
- **Programu** (Mifano 04-06): RAG, mawakala na uelekezaji mahiri 
- **Ya Juu** (Mifano 07-10): mifumo ya uzalishaji na ujumuishaji wa biashara

Kwa ujumuishaji wa Azure OpenAI (Kipindi cha 2), tazama faili za README za sampuli husika ili kupata maelezo kuhusu vigeu vya mazingira vinavyohitajika na mipangilio ya toleo la API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->