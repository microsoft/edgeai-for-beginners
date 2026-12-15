# Rekodi ya mabadiliko

Mabadiliko yote muhimu ya EdgeAI for Beginners yameandikwa hapa. Mradi huu hutumia maingizo yenye tarehe na mtindo wa Keep a Changelog (Yaliyoongezwa, Yaliyobadilishwa, Yaliyorekebishwa, Yaliyoondolewa, Nyaraka, Yaliyohamishwa).

## 2026-12-13

### Yaliyobadilishwa
- Imehamisha mifano ya wingu la Azure kutoka kwenye `2024-08-01-preview` endpoint yenye tarehe hadi API ya Microsoft Foundry Models v1 inayopatikana kwa ujumla katika `/openai/v1/`.
- Imesasisha kiwango cha chini cha Python OpenAI SDK kuwa 3.68.0 katika mahitaji ya kozi na mifano ya usakinishaji.
- Imeandika kwamba Foundry Local ni bidhaa ya GA huku kifurushi chake cha sasa cha Python SDK kikiwa bado Alpha kwenye PyPI na CLI yake ikiwa bado Preview; kozi inaendelea kutumia toleo la hivi karibuni la kifurushi cha Python kwa kuwa hakuna toleo la GA la Python SDK lililothibitishwa.
- Imesasisha matoleo yaliyobandikwa ya vitegemezi vya Workshop hadi matoleo mapya zaidi yanayotumia kiwango cha chini cha Python 3.11 cha kozi: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1, na Rich 15.0.0. NumPy 2.5 na scikit-learn 1.10 zinahitaji Python 3.12.
- Imesasisha `requests` toleo lililobandikwa la Module08 kuwa 2.34.2.
- Imehamisha sampuli na daftari la RAGAS la Kipindi cha 2 cha Workshop kutoka kwenye `ragas.metrics` instansi zilizopitwa na wakati na `evaluate()` mwito wa `ragas.metrics.collections` kwa kutumia `llm_factory`.
- Imesasisha mifano ya LangChain na Semantic Kernel ya sampuli ya 10 ya Module08 kutumia LangChain 1.x `create_agent` na `async_client` ya Semantic Kernel pamoja na hoja za keyword `kernel.invoke` , na kuinua viwango vya chini vinavyolingana vya mahitaji.

### Yaliyoondolewa
- Imeondoa `asyncio` backport ya PyPI iliyopitwa na wakati kutoka sampuli za 09 na 10 za Module08; `asyncio` huja pamoja na Python.
- Imeondoa utegemezi wa `langchain-community` ambao haukutumika kwenye sampuli ya 10 ya Module08.

## 2026-12-12

### Yaliyobadilishwa
- Imesasisha mifano ya Foundry Local CLI kutumia `foundry run`, `foundry server`ya sasa, na amri za/akiba ya modeli.
- Imefafanua kwamba Foundry Local huweka mlango unaobadilika na kwamba sampuli zinapaswa kutumia endpoint inayoonyeshwa na `foundry server status`.
- Imeondoa madai yasiyoungwa mkono kuhusu jumla ya muda wa kozi na utendaji wa Phi Silica.
- Imesasisha mwongozo wa Gemma na Qwen ili kutofautisha uzito wa modeli unaopatikana na masharti ya leseni, na kurejelea kadi za modeli za sasa.

### Yaliyorekebishwa
- Imerekebisha ulinganishaji wa uingizaji katika hati ya uthibitishaji ya Workshop na kosa la sintaksia la Python.
- Imesasisha kiendeshi cha majaribio ya haraka cha Workshop ili kuendesha sampuli kama moduli na kutumia amri za sasa za hali ya Foundry Local.
- Imerekebisha linter ya CLI ya Markdown ili kuruhusu `foundry model info`, `download`zinazoungwa mkono, na amri za `unload` ; imerejesha mifano yake ya Kiingereza na kuongeza majaribio ya uzuiaji wa hitilafu kurudi tena.
- Imesasisha utegemezi wa Chainlit katika sampuli ya mazungumzo ya Module08 hadi toleo la sasa lenye viraka.

## 2025-10-30

### Yaliyoongezwa - Maboresho Kamili ya Module06 AI Agents
- **Ujumuishaji wa Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Sehemu kamili kuhusu Microsoft Agent Framework kwa ajili ya uundaji wa mawakala walio tayari kutumika katika uzalishaji
  - Miundo ya kina ya ujumuishaji na Foundry Local kwa ajili ya uwekaji wa AI kwenye vifaa vya edge
  - Mifano ya uratibu wa mawakala wengi kwa kutumia modeli maalumu za SLM
  - Miundo ya uwekaji wa kiwango cha biashara yenye usimamizi na ufuatiliaji wa rasilimali
  - Vipengele vya usalama na uzingatiaji wa kanuni kwa mifumo ya mawakala wa edge
  - Mifano ya utekelezaji katika ulimwengu halisi (rejareja, huduma za afya, huduma kwa wateja)

- **Mikakati ya Uwekaji wa SLM katika Uzalishaji**:
  - **Foundry Local**: Nyaraka kamili za runtime ya AI ya edge ya kiwango cha biashara, zenye usakinishaji, usanidi na miundo ya uzalishaji
  - **Ollama**: Uwekaji ulioboreshwa unaolenga jamii, wenye ufuatiliaji wa kina na usimamizi wa modeli
  - **VLLM**: Injini ya uingizaji wa utendaji wa juu yenye mbinu za hali ya juu za uboreshaji na vipengele vya biashara
  - Orodha za ukaguzi za uwekaji wa uzalishaji na majedwali ya ulinganisho kwa mifumo yote mitatu

- **Maboresho ya Miundo ya SLM Iliyoboreshwa kwa Edge**:
  - **ONNX Runtime**: Sehemu mpya ya kina kuhusu uwekaji wa mawakala wa SLM katika mifumo mbalimbali
  - Miundo ya uwekaji ya jumla katika Windows, Linux, macOS, iOS na Android
  - Chaguo za uharakishaji wa maunzi (CPU, GPU, NPU) pamoja na utambuzi wa kiotomatiki
  - Vipengele vilivyo tayari kwa uzalishaji na uboreshaji maalumu kwa mawakala
  - Mifano kamili ya utekelezaji yenye ujumuishaji wa Microsoft Agent Framework

- **Marejeleo na Usomaji Zaidi**:
  - Maktaba pana ya nyenzo yenye vyanzo zaidi ya 100 vinavyoaminika
  - Makala muhimu za utafiti kuhusu mawakala wa AI na Small Language Models
  - Nyaraka rasmi za mifumo na zana zote kuu
  - Ripoti za sekta, uchanganuzi wa soko na vipimo vya kiufundi
  - Nyenzo za elimu, mikutano na majukwaa ya jamii
  - Viwango, vipimo na mifumo ya uzingatiaji wa kanuni

### Yaliyobadilishwa - Usasishaji wa Maudhui ya Module06
- **Malengo ya Kujifunza Yaliyoboreshwa**: Imeongeza umahiri wa Microsoft Agent Framework na uwezo wa uwekaji wa edge
- **Mwelekeo wa Uzalishaji**: Imehamisha mwelekeo kutoka maelezo ya dhana hadi mwongozo ulio tayari kwa utekelezaji, wenye mifano ya uzalishaji
- **Mifano ya Msimbo**: Imesasisha mifano yote kutumia miundo ya kisasa ya SDK na mbinu bora
- **Miundo ya Usanifu**: Imeongeza usanifu wa mawakala wa ngazi mbalimbali na uratibu kati ya edge na wingu
- **Uboreshaji wa Utendaji**: Imeboresha kwa mapendekezo ya usimamizi wa rasilimali na kuongeza ukubwa kiotomatiki

### Nyaraka - Uboreshaji wa Muundo wa Module06
- **Ufikiaji Kamili wa Agent Framework**: Kuanzia dhana za msingi hadi uwekaji wa kiwango cha biashara
- **Mikakati ya Uwekaji wa Uzalishaji**: Miongozo kamili ya Foundry Local, Ollama na VLLM
- **Uboreshaji wa Mifumo Mbalimbali**: Imeongeza ONNX Runtime kwa uwekaji wa jumla
- **Maktaba ya Nyenzo**: Marejeleo mengi kwa ajili ya kuendelea kujifunza na kutekeleza

### Yaliyoongezwa - Usasishaji wa Nyaraka za Model Context Protocol ya Module06 (MCP) Usasishaji wa Nyaraka
- **Uboreshaji wa Utangulizi wa MCP** (`Module06/03.IntroduceMCP.md`):
  - Imesasishwa kwa vipimo vya hivi karibuni vya MCP kutoka modelcontextprotocol.io (toleo la 2025-06-18)
  - Imeongeza ulinganisho rasmi wa USB-C unaoonyesha miunganisho sanifu ya programu za AI
  - Imesasisha sehemu ya usanifu kwa muundo rasmi wa tabaka mbili (Tabaka la Data + Tabaka la Usafirishaji)
  - Imeboresha nyaraka za vipengele vya msingi kwa kuongeza vipengele vya seva (Zana, Rasilimali, Vidokezo) na vipengele vya mteja (Sampuli, Ufafanuzi, Uwekaji kumbukumbu)

- **Marejeleo na Nyenzo Kamili za MCP**:
  - Imeongeza **MCP kwa Wanaoanza** kiungo (https://aka.ms/mcp-for-beginners) 
  - Nyaraka na vipimo rasmi vya MCP (modelcontextprotocol.io)
  - Nyenzo za uendelezaji, zikiwemo MCP Inspector na utekelezaji wa marejeleo
  - Viwango vya kiufundi (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Yaliyoongezwa - Ujumuishaji wa Qualcomm QNN wa Module04
- **Sehemu Mpya ya 7: Qualcomm QNN Optimization Suite** (`Module04/05.QualcommQNN.md`):
  - Mwongozo kamili wenye zaidi ya mistari 400 kuhusu mfumo wa pamoja wa uingizaji wa AI wa Qualcomm
  - Maelezo ya kina kuhusu kompyuta mseto (Hexagon NPU, Adreno GPU, Kryo CPU)
  - Uboreshaji unaozingatia maunzi kwa majukwaa ya Snapdragon, wenye usambazaji mahiri wa mzigo wa kazi
  - Mbinu za hali ya juu za quantization (INT8, INT16, usahihi mchanganyiko) kwa uwekaji kwenye vifaa vya mkononi
  - Uboreshaji wa uingizaji unaotumia nishati kwa ufanisi kwa vifaa vinavyotumia betri na programu za wakati halisi
  - Mwongozo kamili wa usakinishaji wenye usanidi wa QNN SDK na mazingira
  - Mifano ya vitendo: ubadilishaji wa PyTorch hadi QNN, uboreshaji wa backend nyingi, utengenezaji wa binary ya muktadha
  - Miundo ya matumizi ya hali ya juu: usanidi maalumu wa backend, quantization inayobadilika, uchanganuzi wa utendaji
  - Sehemu kamili ya utatuzi wa matatizo na nyenzo za jamii

- **Muundo wa Module04 ulioboreshwa**:
  - Imesasisha README.md kujumuisha sehemu 7 zinazoendelea hatua kwa hatua (zilikuwa 6)
  - Imeongeza Qualcomm QNN kwenye jedwali la vipimo vya utendaji (Kuongezeka kwa kasi ya utendaji mara 5-15, kupungua kwa matumizi ya kumbukumbu kwa asilimia 50-80)
  - Matokeo kamili ya kujifunza kwa ajili ya uwekaji wa AI kwenye vifaa vya mkononi na uboreshaji wa matumizi ya nishati

### Yaliyobadilishwa - Masasisho ya Nyaraka za Module04
- **Uboreshaji wa nyaraka za Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Imeongeza sehemu kamili ya "Hifadhi ya Olive Recipes" inayohusu mapishi zaidi ya 100 ya uboreshaji yaliyotayarishwa awali
  - Maelezo ya kina kuhusu familia za modeli zinazoungwa mkono (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Mifano ya vitendo ya kubinafsisha mapishi na michango ya jamii
  - Imeboresha kwa vipimo vya utendaji na mwongozo wa ujumuishaji

- **Kupanga upya sehemu katika Module04**:
  - Apple MLX imehamishwa hadi Sehemu ya 5 (ilikuwa Sehemu ya 6)
  - Muhtasari wa Mchakato umehamishwa hadi Sehemu ya 6 (ilikuwa Sehemu ya 7)  
  - Qualcomm QNN imewekwa kama Sehemu ya 7 (maalumu kwa vifaa vya mkononi/inayolenga edge)
  - Imesasisha marejeleo yote ya faili na viungo vya urambazaji ipasavyo

### Yaliyorekebishwa - Uthibitishaji wa Sampuli za Workshop
- **chat_bootstrap.py uthibitishaji na urekebishaji**:
  - Imerekebisha kauli ya import iliyoharibika (`util.util.workshop_utils` → `util.workshop_utils`)
  - Imeunda `__init__.py` iliyokosekana kwenye kifurushi cha util kwa ajili ya utatuzi sahihi wa moduli za Python
  - Imesakinisha vitegemezi vinavyohitajika (openai, foundry-local-sdk) katika mazingira ya conda
  - Imethibitisha kwa mafanikio utekelezaji wa sampuli kwa kutumia prompt za kawaida na maalumu
  - Imethibitisha ujumuishaji na huduma ya Foundry Local na upakiaji wa modeli (phi-4-mini yenye uboreshaji wa CUDA)

### Nyaraka - Masasisho Kamili ya Mwongozo
- **Muundo mpya kamili wa Module04 README.md**:
  - Imeongeza Qualcomm QNN kama mfumo mkuu wa uboreshaji pamoja na OpenVINO, Olive na MLX
  - Imesasisha matokeo ya kujifunza ya sura ili yajumuishe uwekaji wa AI kwenye vifaa vya mkononi na uboreshaji wa matumizi ya nishati
  - Imeboresha jedwali la ulinganisho wa utendaji kwa vipimo vya QNN na matumizi ya/edge kwenye vifaa vya mkononi
  - Imehifadhi mfuatano wenye mantiki kutoka suluhisho za biashara hadi uboreshaji mahususi kwa majukwaa

- **Marejeleo mtambuka na urambazaji**:
  - Imesasisha viungo vyote vya ndani na marejeleo ya faili kwa ajili ya nambari mpya za sehemu
  - Imeboresha maelezo ya muhtasari wa mchakato ili yajumuishe mazingira ya vifaa vya mkononi, kompyuta za mezani na wingu
  - Imeongeza viungo kamili vya nyenzo za mfumo ikolojia wa wasanidi programu wa Qualcomm

## 2025-10-08

### Yaliyoongezwa - Usasishaji Kamili wa Workshop
- **Uandikaji upya kamili wa Workshop README.md**:
  - Imeongeza utangulizi kamili unaoeleza thamani ya Edge AI (faragha, utendaji, gharama)
  - Imeunda malengo 6 ya msingi ya kujifunza yenye umahiri uliofafanuliwa kwa kina
  - Imeongeza jedwali la matokeo ya kujifunza lenye kazi za kuwasilisha na matriki ya umahiri
  - Imejumuisha sehemu ya ujuzi unaotayarisha kwa taaluma ili kuendana na mahitaji ya sekta
  - Imeongeza mwongozo wa kuanza haraka wenye mahitaji ya awali na usanidi wa hatua 3
  - Imeunda majedwali ya nyenzo za sampuli za Python (faili 8 zenye muda wa utekelezaji)
  - Imeongeza jedwali la daftari za Jupyter (madaftari 8 yenye ukadiriaji wa ugumu)
  - Imeunda jedwali la nyaraka (nyaraka 7 muhimu zenye mwongozo wa "Wakati wa Kutumia")
  - Imeongeza mapendekezo ya njia za kujifunza kwa viwango tofauti vya ujuzi

- **Miundombinu ya uthibitishaji na majaribio ya Workshop**:
  - Imeunda `scripts/validate_samples.py` - Zana kamili ya uthibitishaji wa sintaksia, imports na mbinu bora
  - Imeunda `scripts/test_samples.py` - Kiendeshi cha majaribio ya haraka cha sampuli zote za Python
  - Imeongeza nyaraka za uthibitishaji kwenye `scripts/README.md`

- **Nyaraka kamili**:
  - Imeunda `SAMPLES_UPDATE_SUMMARY.md` - Mwongozo wa kina wenye zaidi ya mistari 400 unaoeleza maboresho yote
  - Imeunda `UPDATE_COMPLETE.md` - Muhtasari wa kiutendaji wa kukamilika kwa usasishaji
  - Imeunda `QUICK_REFERENCE.md` - Kadi ya marejeleo ya haraka ya Workshop

### Yaliyobadilishwa - Usasishaji wa Sampuli za Python za Workshop
- **Sampuli zote 8 za Python zimesasishwa kwa mbinu bora**:
  - Udhibiti wa hitilafu umeboreshwa kwa vizuizi vya try-except kuzunguka shughuli zote za I/O
  - Imeongeza vidokezo vya aina na docstring za kina
  - Imetekeleza muundo thabiti wa [INFO]/[ERROR]/[RESULT] uwekaji kumbukumbu
  - Imelinda imports za hiari kwa vidokezo vya usakinishaji
  - Imeboresha maoni kwa mtumiaji katika sampuli zote

- **session01/chat_bootstrap.py**:
  - Uanzishaji wa mteja umeboreshwa kwa ujumbe kamili wa hitilafu
  - Udhibiti wa hitilafu za utiririshaji umeboreshwa kwa uthibitishaji wa vipande
  - Imeongeza udhibiti bora wa vighairi huduma isipatikane

- **session02/rag_pipeline.py**:
  - Imeongeza vizuizi vya import kwa sentence-transformers pamoja na vidokezo vya usakinishaji
  - Udhibiti wa hitilafu umeboreshwa kwa shughuli za uwekaji wa vekta na uzalishaji
  - Uumbizaji wa matokeo umeboreshwa kwa matokeo yaliyopangwa

- **session02/rag_eval_ragas.py**:
  - Imelinda imports za hiari (ragas, datasets) kwa ujumbe rahisi kueleweka kwa watumiaji
  - Imeongeza udhibiti wa hitilafu kwa vipimo vya tathmini
  - Uumbizaji wa matokeo umeboreshwa kwa matokeo ya tathmini

- **session03/benchmark_oss_models.py**:
  - Imetekeleza upunguzaji wa utendaji kwa utaratibu (huendelea hata modeli zinaposhindwa)
  - Imeongeza taarifa za kina za maendeleo na udhibiti wa hitilafu kwa kila modeli
  - Ukokotoaji wa takwimu umeboreshwa kwa urejeshaji kamili wa hitilafu

- **session04/model_compare.py**:
  - Imeongeza vidokezo vya aina (aina za matokeo za Tuple)
  - Uumbizaji wa matokeo umeboreshwa kwa matokeo ya JSON yaliyopangwa
  - Imetekeleza udhibiti wa hitilafu kwa kila modeli pamoja na urejeshaji

- **session05/agents_orchestrator.py**:
  - Imeboresha Agent.act() kwa docstring kamili
  - Imeongeza udhibiti wa hitilafu za pipeline pamoja na uwekaji kumbukumbu wa kila hatua
  - Usimamizi wa kumbukumbu na ufuatiliaji wa hali umeboreshwa

- **session06/models_router.py**:
  - Imeboresha nyaraka za kitendaji kwa vipengele vyote vya uelekezaji
  - Imeongeza uwekaji kumbukumbu wa kina katika() kitendaji cha route
  - Matokeo ya majaribio yameboreshwa kwa matokeo yaliyopangwa

- **session06/models_pipeline.py**:
  - Imeongeza udhibiti wa hitilafu kwenye() kitendaji saidizi cha chat
  - Imeboresha pipeline() kwa uwekaji kumbukumbu wa hatua na taarifa za maendeleo
  - Imeboresha main() kwa urejeshaji kamili wa hitilafu

### Nyaraka - Uboreshaji wa Nyaraka za Workshop
- Imesasisha README.md kuu kwa kuongeza sehemu ya Workshop inayoangazia njia ya kujifunza kwa vitendo
- Imeboresha STUDY_GUIDE.md kwa kuongeza sehemu kamili ya Workshop inayojumuisha:
  - Malengo ya kujifunza na maeneo ya kuzingatia katika masomo
  - Maswali ya kujitathmini
  - Mazoezi ya vitendo yenye makadirio ya muda
  - Mgao wa muda kwa masomo ya muda wote na ya muda wa ziada
  - Imeongeza Workshop kwenye kiolezo cha kufuatilia maendeleo
- Imesasisha mwongozo wa mgao wa muda kutoka saa 20 hadi saa 30 (pamoja na Workshop)
- Imeongeza maelezo ya sampuli za Workshop na matokeo ya kujifunza kwenye README

### Yaliyorekebishwa
- Imesuluhisha miundo isiyolingana ya udhibiti wa hitilafu katika sampuli za Workshop
- Imerekebisha hitilafu za uingizaji wa vitegemezi vya hiari kwa kutumia vizuizi sahihi
- Imerekebisha vidokezo vya aina vilivyokosekana katika vitendaji muhimu
- Imeshughulikia maoni yasiyotosha kwa mtumiaji wakati wa hitilafu
- Imerekebisha matatizo ya uthibitishaji kwa kutumia miundombinu kamili ya majaribio

---

## 2025-09-23

### Imebadilishwa - Uboreshaji Mkuu wa Module 08
- **Ulinganifu wa kina na mifumo ya hazina ya Microsoft Foundry-Local**
  - Mifano yote ya msimbo imesasishwa ili kutumia `FoundryLocalManager` na muunganisho wa OpenAI SDK
  - Imeondoa simu za mikono zilizopitwa na wakati `requests` na kuzibadilisha kwa matumizi sahihi ya SDK
  - Mifumo ya utekelezaji imewekwa sambamba na nyaraka na mifano rasmi ya Microsoft

- **Uboreshaji wa 05.AIPoweredAgents.md**:
  - Uratibu wa mawakala wengi umesasishwa ili kutumia mifumo ya kisasa ya SDK
  - Utekelezaji wa mratibu umeboreshwa kwa vipengele vya hali ya juu (mizunguko ya mrejesho, ufuatiliaji wa utendaji)
  - Ushughulikiaji wa kina wa hitilafu na ukaguzi wa hali ya huduma umeongezwa
  - Marejeleo yanayofaa kwa sampuli za ndani yameunganishwa (`samples/05/multi_agent_orchestration.ipynb`)
  - Mifano ya kuita vitendaji imesasishwa ili kutumia ya kisasa `tools` parameta badala ya ile iliyopitwa na wakati `functions`
  - Mifumo iliyo tayari kwa uzalishaji imeongezwa, pamoja na ufuatiliaji na takwimu

- **06.ModelsAsTools.md imeandikwa upya kikamilifu**:
  - Usajili wa msingi wa zana umebadilishwa na utekelezaji wa kipanga njia mahiri cha modeli
  - Uteuzi wa modeli kulingana na maneno muhimu umeongezwa kwa aina tofauti za kazi (ya jumla, hoja, msimbo, ubunifu)
  - Usanidi unaotegemea mazingira umeunganishwa, ukiwa na ugawaji wa modeli unaoweza kubadilika
  - Ufuatiliaji wa kina wa hali ya huduma na ushughulikiaji wa hitilafu vimeongezwa
  - Mifumo ya uwekaji katika uzalishaji imeongezwa, pamoja na ufuatiliaji wa maombi na utendaji
  - Imewekwa sambamba na utekelezaji wa ndani katika `samples/06/router.py` na `samples/06/model_router.ipynb`

- **Maboresho ya muundo wa nyaraka**:
  - Sehemu za muhtasari zilizoangazia uboreshaji na ulinganifu wa SDK zimeongezwa
  - Emoji na uumbizaji bora vimeongezwa ili kuboresha usomaji
  - Marejeleo yanayofaa ya faili za sampuli za ndani yameongezwa katika nyaraka zote
  - Mwongozo wa utekelezaji ulio tayari kwa uzalishaji na mbinu bora umejumuishwa

### Imeongezwa
- Sehemu za muhtasari wa kina katika faili za Module 08 zinazoangazia muunganisho wa kisasa wa SDK
- Mambo muhimu ya usanifu yanayoonyesha vipengele vya hali ya juu (mifumo ya mawakala wengi, uelekezaji mahiri)
- Marejeleo ya moja kwa moja ya utekelezaji wa sampuli za ndani kwa uzoefu wa vitendo
- Mwongozo wa uwekaji katika uzalishaji wenye mifumo ya ufuatiliaji na ushughulikiaji wa hitilafu
- Mifano shirikishi ya daftari la Jupyter yenye vipengele vya hali ya juu na vipimo vya utendaji

### Imerekebisha
- Tofauti za ulinganifu kati ya nyaraka na utekelezaji halisi wa sampuli
- Mifumo ya zamani ya matumizi ya SDK katika Module 08 nzima
- Marejeleo yaliyokosekana ya maktaba pana ya sampuli za ndani
- Mbinu zisizolingana za utekelezaji katika sehemu mbalimbali

---

## 2025-09-18

### Imeongezwa
- Module 08: Microsoft Foundry Local – Kifurushi Kamili cha Zana za Wasanidi Programu
  - Vipindi sita: usanidi, muunganisho wa Azure AI Foundry, modeli huria, maonyesho ya kisasa, mawakala na modeli kama zana
  - Sampuli zinazoweza kutekelezwa katika `Module08/samples/01`–`06` pamoja na maagizo ya Windows cmd
    - `01` Mazungumzo ya haraka kupitia REST (`chat_quickstart.py`)
    - `02` Mwanzo wa haraka wa SDK na OpenAI/Usaidizi wa Foundry Local na Azure OpenAI (`sdk_quickstart.py`)
    - `03` Orodhesha na pima utendaji kupitia CLI (`list_and_bench.cmd`)
    - `04` Onyesho la Chainlit (`app.py`)
    - `05` Uratibu wa mawakala wengi (`python -m samples.05.agents.coordinator`)
    - `06` Kipanga njia cha modeli kama zana (`router.py`)
- Usaidizi wa Azure OpenAI katika sampuli ya SDK ya Kipindi cha 2, ukiwa na usanidi wa kigezo cha mazingira
- `.vscode/settings.json` kuelekeza kwenye `Module08/.venv` na kuboresha utatuzi wa msimbo wa Python
- `.env` pamoja na `PYTHONPATH` kidokezo cha VS Code/utambuzi wa Pylance

### Imebadilishwa
- Modeli chaguomsingi imesasishwa kuwa `phi-4-mini` katika nyaraka na sampuli zote za Module 08; zilizobaki zimeondolewa `phi-3.5` marejeleo ndani ya Module 08
- Kipanga njia (`Module08/samples/06/router.py`) maboresho:
  - Ugunduzi wa endpoint kupitia `foundry service status` kwa uchanganuzi wa regex
  - `/v1/models` ukaguzi wa hali wakati wa kuwasha
  - Rejesta ya modeli inayosanidiwa kupitia mazingira (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Mahitaji yamesasishwa: `Module08/requirements.txt` sasa inajumuisha `openai` (pamoja na `requests`, `chainlit`)
- Mwongozo wa sampuli ya Chainlit umefafanuliwa na utatuzi wa matatizo umeongezwa; utatuzi wa uingizaji kupitia mipangilio ya eneo la kazi

### Imerekebisha
- Matatizo ya uingizaji yametatuliwa:
  - Kipanga njia hakitegemei tena moduli ya `utils` ambayo haipo; vitendaji vimejumuishwa moja kwa moja
  - Mratibu hutumia uingizaji wa njia husika (`from .specialists import ...`) na huendeshwa kupitia njia ya moduli
  - VS Code/Usanidi wa Pylance ili kutatua `chainlit` na uingizaji wa vifurushi
- Imesahihisha kosa dogo la tahajia katika `STUDY_GUIDE.md` na kuongeza ufunikaji wa Module 08

### Imeondoa
- Imefuta isiyotumika `Module08/infra/obs.py` na kuondoa tupu `infra/` saraka; mifumo ya uangalizi imehifadhiwa kama hiari katika nyaraka

### Imehamisha
- Maonyesho ya Module 08 yamekusanywa chini ya `Module08/samples` yakiwa na folda zilizopewa nambari za vipindi
  - Programu ya Chainlit imehamishiwa kwenye `samples/04`
  - Mawakala wamehamishiwa kwenye `samples/05` na kuongeza `__init__.py` faili kwa ajili ya utatuzi wa vifurushi

### Nyaraka
- Nyaraka za vipindi vya Module 08 na faili zote za README za sampuli zimeboreshwa kwa marejeleo ya Microsoft Learn na wachuuzi wanaoaminika
- `Module08/README.md` imesasishwa kwa Muhtasari wa Sampuli, usanidi wa kipanga njia na vidokezo vya uthibitishaji
- `Module07/README.md` Sehemu ya Windows Foundry Local imethibitishwa kwa kulinganisha na nyaraka za Learn
- `STUDY_GUIDE.md` imesasishwa:
  - Module 08 imeongezwa kwenye muhtasari, ratiba na kifuatiliaji cha maendeleo
  - Sehemu ya Marejeleo ya kina imeongezwa (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Ya kihistoria (muhtasari)
- Usanifu na moduli za kozi zimeanzishwa (Moduli 01–07)
- Uboreshaji wa maudhui kwa hatua, usanifishaji wa uumbizaji na tafiti za mifano zimeongezwa
- Ufunikaji wa mifumo ya uboreshaji umepanuliwa (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Haijatolewa / Mambo yanayosubiri (mapendekezo)
- Majaribio ya hiari ya haraka kwa kila sampuli ili kuthibitisha upatikanaji wa Foundry Local
- Pitia tafsiri ili kulinganisha marejeleo ya modeli (kwa mfano, `phi-4-mini`) panapofaa
- Ongeza usanidi mdogo wa pyright ikiwa timu zinapendelea ukali katika eneo lote la kazi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->