# Zana ya AI kwa Visual Studio Code - Mwongozo wa Maendeleo ya AI ya Edge

## Utangulizi

Karibu katika mwongozo kamili wa kutumia Zana ya AI kwa Visual Studio Code katika maendeleo ya AI ya Edge. Kadiri akili bandia inavyoelekea kutoka kwenye kompyuta za wingu za kit centralized hadi vifaa vya edge vilivyosambazwa, watengenezaji wanahitaji zana zenye nguvu, zilizojumuishwa zinazoweza kushughulikia changamoto za kipekee za ueneaji wa edge - kutoka kwa vikwazo vya rasilimali hadi mahitaji ya uendeshaji wa offline.

Zana ya AI kwa Visual Studio Code inaunganisha pengo hili kwa kutoa mazingira kamili ya maendeleo yaliyoundwa mahsusi kwa ajili ya kujenga, kupima, na kuboresha programu za AI zinazotumia rasilimali kikamilifu kwenye vifaa vya edge. Ikiwa unatengeneza kwa sensorer za IoT, vifaa vya rununu, mifumo iliyobebwa ndani, au seva za edge, zana hii hurekebisha mchakato wako wote wa maendeleo ndani ya mazingira uliyofahamu ya VS Code.

Mwongozo huu utakufundisha dhana muhimu, zana, na mbinu bora za kutumia Zana ya AI katika miradi yako ya AI ya Edge, kuanzia uteuzi wa modeli hadi ueneaji wa uzalishaji.

## Muhtasari

AI Toolkit for Visual Studio Code ni kiendelezi chenye nguvu kinachorahisisha uundaji wa mawakala na uundaji wa programu za AI. Zana hii hutoa uwezo kamili wa kuchunguza, kutathmini na kusambaza modeli za AI kutoka kwa watoa huduma kama vile Microsoft Foundry Models, Anthropic, OpenAI na Google, huku ikisaidia kuendesha modeli kwenye kifaa cha ndani kwa kutumia ONNX na Ollama.

Kinachofanya Zana ya AI kuwa tofauti ni mtazamo wake kamili wa mzunguko mzima wa maendeleo ya AI. Tofauti na zana za kawaida za maendeleo ya AI zinazojikita kwa vipengele moja, Zana ya AI hutoa mazingira yaliyojumuishwa ambayo yanashughulikia ugunduzi wa modeli, majaribio, maendeleo ya wakala, tathmini, na upakuaji — yote ndani ya mazingira ya VS Code uliyoyafahamu.

Jukwaa hili limeundwa mahsusi kwa ajili ya prototyping ya haraka na ueneaji wa uzalishaji, likiwa na vipengele kama uundaji wa maelekezo, waanzilishi wa haraka, ushirikiano wa zana za MCP (Model Context Protocol), na uwezo mkubwa wa tathmini. Kwa maendeleo ya AI ya Edge, hili linamaanisha unaweza kuendeleza, kupima, na kuboresha programu za AI kwa ufanisi kwa mazingira ya ueneaji wa edge huku ukidumisha mchakato kamili wa maendeleo ndani ya VS Code.

## Malengo ya Kujifunza

Mwisho wa mwongozo huu, utaweza:

### Uwezo Msingi
- **Sakinisha na usanidi** Zana ya AI kwa Visual Studio Code kwa michakato ya maendeleo ya AI ya Edge
- **Naviga na tumia** kiolesura cha Zana ya AI, ikijumuisha Katalogi ya Modeli, Tambarare, na Mjenzi wa Wakala
- **Chagua na tathmini** modeli za AI zinazofaa kwa ueneaji wa edge kulingana na utendakazi na vikwazo vya rasilimali
- **Badilisha na boresha** modeli kwa kutumia muundo wa ONNX na mbinu za quantization kwa vifaa vya edge

### Ujuzi wa Maendeleo ya AI ya Edge
- **Tengeneza na tekeleza** programu za AI za Edge kwa kutumia mazingira ya maendeleo yaliyojumuishwa
- **Fanya majaribio ya modeli** katika hali zinazofanana na za edge kwa kutumia inference ya ndani na ufuatiliaji wa rasilimali
- **Tengeneza na badilisha** mawakala wa AI walioboreshwa kwa mazingira ya ueneaji wa edge
- **Tathmini utendakazi wa modeli** kwa kutumia vipimo vinavyohusiana na kompyuta za edge (kuchelewa, matumizi ya kumbukumbu, usahihi)

### Uboreshaji na Ueneaji
- **Tumia mbinu za quantization na pruning** kupunguza ukubwa wa modeli huku ukidumisha utendakazi unaokubalika
- **Boresha modeli** kwa majukwaa maalum ya vifaa vya edge ikijumuisha kuendesha kwa CPU, GPU, na NPU
- **Tekeleza mbinu bora** kwa maendeleo ya AI ya edge ikijumuisha usimamizi wa rasilimali na mikakati ya dharura
- **Andaa modeli na programu** kwa ajili ya ueneaji wa uzalishaji kwenye vifaa vya edge

### Dhana za Juu za AI ya Edge
- **Jumlisha na mifumo ya AI ya edge** ikijumuisha ONNX Runtime, Windows ML, na TensorFlow Lite
- **Tekeleza miundo ya modeli mingi** na hali za kujifunza kwa ushirikiano kwa mazingira ya edge
- **Tatua matatizo ya kawaida ya AI ya edge** ikijumuisha vikwazo vya kumbukumbu, kasi ya inference, na ushawishi wa vifaa
- **Tengeneza mbinu za ufuatiliaji na kuandika kumbukumbu** kwa programu za AI za edge katika uzalishaji

### Matumizi Halisi
- **Jenga suluhisho kamili za AI ya Edge** kutoka kwenye uteuzi wa modeli hadi ueneaji
- **Onyesha ujuzi** katika michakato ya maendeleo maalum ya edge na mbinu za uboreshaji
- **Tumia dhana ulizojifunza** kwenye matumizi halisi ya AI ya edge ikijumuisha IoT, rununu, na programu zilizobebwa ndani
- **Tathmini na linganisha** mbinu tofauti za ueneaji wa AI ya edge na mapungufu yao

## Vipengele Muhimu vya Maendeleo ya AI ya Edge

### 1. Katalogi ya Modeli na Ugunduzi
- **Usaidizi wa Watoa Huduma Wengi**: Vinjari na ufikie modeli za AI kutoka Microsoft Foundry Models, Anthropic, OpenAI, Google na watoa huduma wengine
- **Ujumuishaji wa Modeli za Ndani**: Ugunduzi uliorahisishwa wa modeli za ONNX na Ollama kwa ajili ya usambazaji kwenye vifaa vya pembeni
- **Microsoft Foundry Models**: Unganisha kwenye modeli zilizowekwa kwa kutumia endpoint ya mradi wa Foundry na ufunguo wa API au uthibitishaji wa Microsoft Entra
- **Ulinganisho wa Modeli**: Linganisha modeli bega kwa bega ili kupata uwiano bora kwa kuzingatia vikwazo vya vifaa vya pembeni

### 2. Tambarare Isiyoshirikiana
- **Mazingira ya Mtihani wa Kihisia**: Jaribu haraka uwezo wa modeli katika mazingira yaliyodhibitiwa
- **Msaada wa Modalities Mbalimbali**: Jaribu kwa kutumia picha, maandishi, na pembejeo nyingine zinazotumika katika mazingira ya edge
- **Jaribio la Wakati Halisi**: Pata maoni mara moja juu ya majibu na utendakazi wa modeli
- **Uboreshaji wa Vigezo**: Rekebisha vigezo vya modeli kwa mahitaji ya ueneaji wa edge

### 3. Mjenzi wa Maelekezo (Wakala)
- **Uundaji wa Lugha Asilia**: Tengeneza maelekezo ya kuanzia kwa kutumia maelezo ya lugha asilia
- **Usahihishaji wa Kurudia**: Boresha maelekezo kulingana na majibu na utendakazi wa modeli
- **Ugawaji wa Kazi**: Gawanya kazi ngumu kwa mnyororo wa maelekezo na matokeo yaliyojengwa
- **Msaada wa Vigezo**: Tumia vigezo katika maelekezo kwa mwenendo wa wakala unaobadilika
- **Uundaji wa Msimbo wa Uzalishaji**: Tengeneza msimbo tayari kwa uzalishaji kwa maendeleo ya haraka ya programu

### 4. Endeshaji kwa Wingi na Tathmini
- **Mtihani wa Modeli Nyingi**: Endesha maelekezo mengi kwa wakati mmoja kwa modeli zilizochaguliwa
- **Mtihani Bora kwa Kiwango Kikubwa**: Jaribu pembejeo na usanidi mbalimbali kwa ufanisi
- **Kesi Maalum za Mtihani**: Endesha mawakala na kesi za mtihani kuthibitisha utendaji
- **Ulinganishi wa Utendakazi**: Linganisha matokeo kati ya modeli na usanidi tofauti

### 5. Tathmini ya Modeli kwa Hifadhidata
- **Vipimo vya Kawaida**: Jaribu modeli za AI ukitumia wachunguzi waliyojumuishwa (alfa F1, uhusiano, kufanana, muafaka)
- **Wachunguzi Maalum**: Tengeneza vipimo vyako vya tathmini kwa matumizi maalum
- **Ujumuishaji wa Hifadhidata**: Jaribu modeli dhidi ya hifadhidata kamili
- **Upimaji wa Utendakazi**: Pima utendakazi wa modeli kwa maamuzi ya ueneaji wa edge

### 6. Uwezo wa Urekebishaji
- **Urekebishaji wa Modeli**: Rekebisha modeli kwa matumizi na nyanja mahususi
- **Ubadilishaji Maalum**: Kumbatia modeli kwa nyanja maalum na mahitaji
- **Uboreshaji wa Edge**: Rekebisha modeli mahsusi kwa vikwazo vya ueneaji wa edge
- **Mafunzo Maalum ya Nyanja**: Tengeneza modeli zilizolengwa kwa matumizi maalum ya edge

### 7. Ujumuishaji wa Zana za MCP
- **Muunganisho wa Zana za Nje**: Unganisha mawakala na zana za nje kupitia seva za Model Context Protocol
- **Vitendo Halisi**: Wezesha mawakala kuuliza hifadhidata, kupata APIs, au kutekeleza mantiki maalum
- **Seva Zilizopo za MCP**: Tumia zana kutoka kwa amri (stdio) au HTTP (server-sent event) protocols
- **Uundaji wa MCP Maalum**: Jenga na tengeneza seva mpya za MCP kwa majaribio katika Mjenzi wa Wakala

### 8. Maendeleo na Majaribio ya Wakala
- **Msaada wa Kupiga Simu za Kazi**: Wezesha mawakala kuita kazi za nje kwa mwelekeo wa wakati halisi
- **Majaribio ya Ujumuishaji wa Wakati Halisi**: Jaribu ujumuishaji kwa mikondo ya wakati halisi na matumizi ya zana
- **Toleo la Wakala**: Udhibiti wa toleo la mawakala kwa uwezo wa kulinganisha matokeo ya tathmini
- **Ufuatiliaji na Urekebishaji**: Uwezo wa ufuatiliaji wa ndani na urekebishaji kwa maendeleo ya wakala

## Mchakato wa Maendeleo ya AI ya Edge

### Awamu 1: Ugunduzi na Uteuzi wa Modeli
1. **Chunguza Katalogi ya Modeli**: Tumia katalogi ya modeli kupata modeli zinazofaa kwa ueneaji wa edge
2. **Linganisheni Utendaji**: Tathmini modeli kulingana na ukubwa, usahihi, na kasi ya inference
3. **Jaribu Ndani**: Tumia modeli za Ollama au ONNX kufanya majaribio ndani kabla ya utoaji wa edge
4. **Tathmini Mahitaji ya Rasilimali**: Amua mahitaji ya kumbukumbu na kompyuta kwa vifaa lengwa vya edge

### Awamu 2: Uboreshaji wa Modeli
1. **Badilisha kuwa ONNX**: Badilisha modeli zilizochaguliwa kuwa muundo wa ONNX kwa ufanisi wa edge
2. **Tumia Quantization**: Punguza ukubwa wa modeli kwa quantization ya INT8 au INT4
3. **Boresha Vifaa**: Boresha kwa vifaa lengwa vya edge (ARM, x86, viongezi maalum)
4. **Thibitisha Utendakazi**: Hakikisha modeli zilizoboreshwa zina usahihi unaokubalika

### Awamu 3: Maendeleo ya Programu
1. **Ubunifu wa Wakala**: Tumia Mjenzi wa Wakala kutengeneza mawakala wa AI walioboreshwa kwa edge
2. **Uhandisi wa Maelekezo**: Tengeneza maelekezo yanayofanya kazi vyema na modeli ndogo za edge
3. **Majaribio ya Ujumuishaji**: Jaribu mawakala katika hali zinazofanana na edge
4. **Uundaji wa Msimbo**: Tengeneza msimbo wa uzalishaji ulioboreshwa kwa ueneaji wa edge

### Awamu 4: Tathmini na Majaribio
1. **Tathmini kwa Kundi**: Jaribu usanidi mengi kupata mipangilio bora ya edge
2. **Uchambuzi wa Utendakazi**: Changanua kasi ya inference, matumizi ya kumbukumbu, na usahihi
3. **Uigaji wa Edge**: Jaribu katika hali zinazofanana na mazingira lengwa ya ueneaji wa edge
4. **Majaribio ya Msongo**: Tathmini utendakazi chini ya masharti mbalimbali ya mzigo

### Awamu 5: Maandalizi ya Ueneaji
1. **Uboreshaji wa Mwisho**: Tumia maboresho ya mwisho kulingana na matokeo ya majaribio
2. **Kufungashia Ueneaji**: Pakia modeli na msimbo kwa ueneaji wa edge
3. **Nyaraka**: Andika mahitaji na usanidi wa ueneaji
4. **Mipangilio ya Ufuatiliaji**: Andaa ufuatiliaji na kuandika kumbukumbu kwa ueneaji wa edge

## Watu Lengwa kwa Maendeleo ya AI ya Edge

### Watengenezaji wa AI ya Edge
- Watengenezaji wa programu wanaojenga vifaa vya edge vinavyoendeshwa na AI na suluhisho za IoT
- Watengenezaji wa mifumo iliyobebwa ndani wanaojumuisha uwezo wa AI kwenye vifaa vyenye vikwazo vya rasilimali
- Watengenezaji wa simu wanatengeneza programu za AI ndani ya vifaa vya simu na vidonge

### Wahandisi wa AI ya Edge
- Wahandisi wa AI wanaoboresha modeli kwa ueneaji wa edge na kusimamia mistari ya inference
- Wahandisi wa DevOps wanaoeneza na kusimamia modeli za AI katika miundombinu ya edge iliyosambazwa
- Wahandisi wa utendaji wanaoboresha mzigo wa AI kwa vikwazo vya vifaa vya edge

### Watafiti na Wakufunzi 
- Watafiti wa AI wanaoendeleza modeli na algoriti za ufanisi kwa kompyuta za edge
- Wakufunzi wanaofundisha dhana za AI ya edge na kuonyesha mbinu za uboreshaji
- Wanafunzi wanaojifunza changamoto na suluhisho katika ueneaji wa AI ya edge

## Matumizi ya AI ya Edge

### Vifaa Smart vya IoT
- **Utambuzi wa Picha kwa Wakati Halisi**: Tumia modeli za kuona kwa kompyuta kwenye kamera na sensa za IoT
- **Usindikaji wa Sauti**: Tekeleza utambuzi wa hotuba na usindikaji wa lugha asilia kwenye spika smart
- **Matengenezo ya Kutabirika**: Endesha modeli za utambuzi wa kasoro kwenye vifaa vya viwanda vya edge
- **Ufuatiliaji wa Mazingira**: Tumia modeli za uchambuzi wa data za sensa kwa matumizi ya mazingira

### Programu za Mobile na Zilizobebwa Ndani
- **Tafsiri Ndani ya Kifaa**: Tekeleza modeli za tafsiri za lugha zinazofanya kazi bila mtandao
- **Uhalisia Ulioboreshwa**: Tumia utambuzi na ufuatiliaji wa vitu kwa wakati halisi kwa programu za AR
- **Ufuatiliaji wa Afya**: Endesha modeli za uchambuzi wa afya kwenye vifaa vinavyovaa na vifaa vya matibabu
- **Mifumo Yenye Kujitegemea**: Tekeleza modeli za ufanyaji maamuzi kwa drones, roboti, na magari

### Miundombinu ya Kompyuta za Edge
- **Vituo vya Data vya Edge**: Tumia modeli za AI katika vituo vya data vya edge kwa programu za kuchelewa kidogo
- **Ujumuishaji wa CDN**: Jumuisha uwezo wa usindikaji wa AI kwenye mitandao ya usambazaji wa maudhui
- **Edge ya 5G**: Tumia ueneaji wa AI unaoendeshwa na kompyuta za Edge za 5G
- **Kompyuta za Kemikali (Fog Computing)**: Tekeleza usindikaji wa AI katika mazingira ya kompyuta za kemikali

## Usakinishaji na Usanidi

### Usakinishaji wa Nyongeza
Sakinisha nyongeza ya Zana ya AI moja kwa moja kutoka Marketplace ya Visual Studio Code:

**Kitambulisho cha Nyongeza**: `ms-windows-ai-studio.windows-ai-studio`

**Njia za Usakinishaji**:
1. **Marketplace ya VS Code**: Tafuta "Zana ya AI" katika sehemu ya Extensions
2. **Kipengele cha Amri**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Usakinishaji wa Moja kwa Moja**: Pakua kutoka [VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Sharti za Awali kwa Maendeleo ya AI ya Edge
- **Visual Studio Code**: Toleo la hivi karibuni linapendekezwa
- **Mazingira ya Python**: Python 3.8+ na maktaba zinazohitajika za AI
- **ONNX Runtime** (hiari): Kwa inference ya modeli za ONNX
- **Ollama** (hiari): Kwa huduma ya modeli ya ndani
- **Zana za Kuongeza Kasi Vifaa**: CUDA, OpenVINO, au viongezi vya jukwaa mahususi

### Usanidi wa Awali
1. **Uwezeshaji wa Kiendelezi**: Fungua VS Code na uthibitishe kuwa AI Toolkit inaonekana kwenye Upau wa Shughuli
2. **Usanidi wa Mtoa Huduma wa Modeli**: Sanidi ufikiaji wa Microsoft Foundry Models, OpenAI, Anthropic au watoa huduma wengine wa modeli
3. **Mazingira ya Ndani**: Sanidi mazingira ya Python na usakinishe vifurushi vinavyohitajika
4. **Uharakishaji wa Vifaa**: Sanidi GPU/uharakishaji wa NPU ikiwa unapatikana
5. **Muunganisho wa MCP**: Sanidi seva za Model Context Protocol ikihitajika

### Orodha ya Ukaguzi kwa Usanidi wa Kwanza
- [ ] Zana ya AI imewekwa na kuamshwa
- [ ] Katalogi ya modeli inapatikana na modeli zinaweza kugundulika
- [ ] Tambarare iko tayari kwa majaribio ya modeli
- [ ] Mjenzi wa Wakala upatikane kwa maendeleo ya maelekezo
- [ ] Mazingira ya maendeleo ya ndani yamesanidiwa
- [ ] Kuongeza kasi vifaa (ikiwa inapatikana) kumesanidiwa kwa usahihi

## Kuanza na Zana ya AI

### Mwongozo wa Kuanzia Haraka

Microsoft Foundry Models ndiyo njia inayopendekezwa ya kutumia modeli za wingu katika mwongozo huu. GitHub Models ilisitishwa tarehe 30 Julai 2026, kwa hiyo playground yake, katalogi na API ya inference hazipatikani tena. Badala yake, tumia endpoint ya mradi wa Foundry na ufunguo wa API au uthibitishaji wa Microsoft Entra.

1. **Usakinishaji**: Fuata [mwongozo wa usakinishaji](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) ili kusanidi AI Toolkit kwa kifaa chako
2. **Ugunduzi wa Modeli**: Kutoka kwenye mwonekano wa mti wa viendelezi, chagua **KATALOGI > Modeli** ili kuchunguza modeli zinazopatikana
3. **Unganisha kwenye Foundry**: Katika mwonekano wa Gumzo, chagua **Dhibiti Miundo ya Lugha**, chagua **Ongeza Modeli** > **Azure**, na uweke endpoint ya mradi wa Foundry na ufunguo wa API kama ilivyoelezwa katika mwongozo wa uhamishaji.
4. **Majaribio ya Playground**: Kutoka kwenye kadi yoyote ya modeli, chagua **Jaribu katika Playground** ili kuanza kujaribu uwezo wa modeli

Endpoint ya mradi wa Foundry na endpoint ya rasilimali inayooana na OpenAI ni URL tofauti. Endpoint ya mradi huwa na umbo la `https://<resource>.services.ai.azure.com/api/projects/<project>` na hutumiwa pamoja na SDK ya mradi wa Foundry. SDK ya OpenAI badala yake huunganishwa na `https://<resource>.openai.azure.com/openai/v1/`.

Kwa mfano, SDK ya mradi wa Foundry inaweza kutumia uthibitishaji wa Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Kwa programu zinazotumia OpenAI SDK moja kwa moja, weka `model` kuwa jina la deployment. Weka `AZURE_INFERENCE_CREDENTIAL` kuwa ufunguo wa API wa Foundry, au tumia mtoa tokeni wa Microsoft Entra badala yake.

**Sera ya ukaguzi wa usambazaji:** Ukaguzi huu unahitaji muda wa angalau miezi minane uliosalia kuanzia Desemba 12, 2026. Sambaza tu modeli halisi ya GA ya Microsoft Foundry/toleo/ofa/eneo ikiwa ushahidi rasmi wa mzunguko wa maisha unaonyesha kuwa haitasitishwa kabla ya Agosti 12, 2027. Angalia ratiba ya sasa ya [ratiba ya kustaafu kwa modeli za Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) na [upatikanaji wa eneo](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Tarehe ya kustaafu iliyo baada ya tarehe ya mwisho haithibitishi kuwa tarehe ya kuondolewa kwenye huduma ni ya baadaye. Ikiwa vyanzo havithibitishi muda unaohitajika uliosalia, acha usambazaji kama kishikilia nafasi na usidai kuwa unatii sera.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Hii hudumisha mtiririko wa kazi uliozoeleka wa OpenAI SDK: endpoint ya rasilimali hutambua rasilimali ya Foundry, kigezo cha mazingira hutoa ufunguo, na `model` hutaja deployment. Kwa maelezo ya uhamishaji, angalia [Hamisha kutoka GitHub Models hadi Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Anza kutumia Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code), na [Hamisha hadi OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Maendeleo ya AI ya Edge Hatua kwa Hatua

#### Hatua 1: Ugunduzi na Uteuzi wa Modeli
1. Fungua mwonekano wa AI Toolkit katika Upau wa Shughuli wa VS Code
2. Vinjari Katalogi ya Modeli ili kupata modeli zinazofaa kwa uwekaji wa edge
3. Chuja kulingana na mtoa huduma (Microsoft Foundry Models, ONNX, Ollama) kulingana na mahitaji yako ya edge
4. Tumia **Jaribu katika Playground** ili kujaribu uwezo wa modeli mara moja

#### Hatua 2: Maendeleo ya Wakala
1. Tumia **Mjenzi wa Maelekezo (Wakala)** kutengeneza mawakala wa AI walioboreshwa kwa edge
2. Tengeneza maelekezo ya kuanzia kwa kutumia maelezo ya lugha asilia
3. Rudia na boresha maelekezo kulingana na majibu ya modeli
4. Jumuisha zana za MCP kwa uwezo wa wakala ulioboresha

#### Hatua ya 3: Upimaji na Tathmini
1. Tumia **Endesha Kwa Wingi** kujaribu maelekezo mengi kwenye mifano iliyochaguliwa
2. Endesha mawakala na kesi za mtihani kuthibitisha utendaji kazi
3. Tathmini usahihi na utendaji kwa kutumia vipimo vilivyojengwa ndani au vya kawaida
4. Linganisha mifano na mpangilio tofauti

#### Hatua ya 4: Urekebishaji na Uboreshaji
1. Badilisha mifano kwa matumizi maalum ya mwisho
2. Tumia urekebishaji maalum wa eneo
3. Boresha kwa vizingiti vya usambazaji wa mwisho
4. Tumia toleo na linganisha mipangilio tofauti ya wakala

#### Hatua ya 5: Maandalizi ya Usambazaji
1. Tengeneza msimbo tayari kwa uzalishaji kwa kutumia Mjenzi wa Wakala
2. Weka mikondo ya seva ya MCP kwa matumizi ya uzalishaji
3. Andaa vifurushi vya usambazaji kwa vifaa vya mwisho
4. Sanidi vipimo vya ufuatiliaji na tathmini

## Sampuli kwa AI Toolkit 

Jaribu Sampuli Zetu
[Sampuli za AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) zimetengenezwa kusaidia watengenezaji na watafiti kuchunguza na kutekeleza suluhisho za AI kwa ufanisi.

Sampuli zetu ni pamoja na:

Msimbo wa Sampuli: Mifano iliyojengwa tayari kuonyesha kazi za AI, kama mafunzo, usambazaji, au kuunganisha mifano kwenye programu.
Nyaraka: Mwongozo na mafunzo kusaidia watumiaji kuelewa sifa za AI Toolkit na jinsi ya kuzitumia.
Masharti ya awali

- Visual Studio Code
- AI Toolkit for Visual Studio Code
- Ncha ya mwisho ya mradi wa Microsoft Foundry
- Ufunguo wa API wa Foundry au uthibitishaji wa Microsoft Entra
- Foundry Local

## Mbinu Bora za Maendeleo ya AI ya Mwisho

### Uchaguzi wa Mfano
- **Vizingiti vya Ukubwa**: Chagua mifano inayofaa kwa vikwazo vya kumbukumbu vya vifaa lengwa
- **Mwendo wa Ufafanuzi**: Prioritize mifano yenye muda wa ufafanuzi wa haraka kwa programu za wakati halisi
- **Mabadiliko ya Usahihi**: Sambaza usahihi wa mfano na vizingiti vya rasilimali
- **Ulinganifu wa Muundo**: Upende formati za ONNX au zilizoboreshwa kwa vifaa kwa usambazaji wa mwisho

### Mbinu za Uboreshaji
- **Kiwango**: Tumia kiwango cha INT8 au INT4 kupunguza ukubwa wa mfano na kuboresha kasi
- **Kupunguza**: Ondoa vigezo visivyo vya lazima kupunguza mahitaji ya kompyuta
- **Kuondoa Maarifa**: Tengeneza mifano midogo inayodumisha utendaji wa ile mikubwa
- **Kuongeza Kasi ya Vifaa**: Tumia NPUs, GPUs, au vyema vya kipekee inapopatikana

### Mtiririko wa Maendeleo
- **Upimaji Mararufu**: Jaribu mara kwa mara katika hali zinazofanana na mwisho wakati wa maendeleo
- **Ufuatiliaji wa Utendaji**: Fuata matumizi ya rasilimali na mwendo wa ufafanuzi bila kusimama
- **Udhibiti wa Toleo**: Fuata matoleo ya mfano na mipangilio ya uboreshaji
- **Nyaraka**: Andika maamuzi yote ya uboreshaji na mabadiliko ya utendaji

### Mambo ya Kuzingatia katika Usambazaji
- **Ufuatiliaji wa Rasilimali**: Fuata kumbukumbu, CPU, na matumizi ya nguvu wakati wa uzalishaji
- **Mbinu za Kushughulikia Matatizo**: Tekeleza mbinu za kurudisha hali ya awali wanapotokea matatizo ya mfano
- **Mbinu za Sasisho**: Panga sasisho za mfano na usimamizi wa matoleo
- **Usalama**: Tekeleza hatua za usalama zinazofaa kwa programu za AI za mwisho

## Ulinganishi na Mifumo ya AI ya Mwisho

### ONNX Runtime
- **Usambazaji wa Kiviplatifomu**: Sambaza mifano ya ONNX kwenye majukwaa mbalimbali ya mwisho
- **Uboreshaji wa Vifaa**: Tumia uboreshaji wa ONNX Runtime kwa vifaa maalum
- **Msaada wa Simu za Mkononi**: Tumia ONNX Runtime Mobile kwa programu za simu na vidonge
- **Uunganisho wa IoT**: Sambaza kwenye vifaa vya IoT kwa kutumia matoleo mepesi ya ONNX Runtime

### Windows ML
- **Vifaa vya Windows**: Boresha kwa vifaa vya mwisho vinavyotumia Windows na kompyuta binafsi
- **Kuongeza Kasi ya NPU**: Tumia Neural Processing Units kwenye vifaa vya Windows
- **DirectML**: Tumia DirectML kwa kuongeza kasi ya GPU kwenye majukwaa ya Windows
- **Uunganisho wa UWP**: Unganisha na programu za Universal Windows Platform

### TensorFlow Lite
- **Uboreshaji wa Simu za Mkononi**: Sambaza mifano ya TensorFlow Lite kwenye simu na vifaa vilivyojumuishwa
- **Wakilishi wa Vifaa**: Tumia wakala maalum wa vifaa kwa kuongeza kasi
- **Mikontrolleri Midogo**: Sambaza kwenye mikontrolleri kwa kutumia TensorFlow Lite Micro
- **Msaada wa Kiviplatifomu**: Sambaza kwenye Android, iOS, na mifumo ya Linux iliyojumuishwa

### Azure IoT Edge
- **Mchanganyiko wa Wingu na Mwisho**: Changanya mafunzo ya wingu na ufafanuzi wa mwisho
- **Usambazaji wa Moduli**: Sambaza mifano ya AI kama moduli za IoT Edge
- **Usimamizi wa Vifaa**: Simamia vifaa vya mwisho na sasisho za mfano kwa mbali
- **Telemetry**: Kusanya data ya utendaji na vipimo vya mfano kutoka kwa usambazaji wa mwisho

## Matukio ya Juu ya AI ya Mwisho

### Usambazaji wa Mifano Mingi
- **Mkusanyiko wa Mifano**: Sambaza mifano mingi kwa usahihi ulioboreshwa au rudufu
- **Mtihani wa A/B**: Jaribu mifano tofauti kwa wakati mmoja kwenye vifaa vya mwisho
- **Uchaguzi wa Kiwimbi**: Chagua mifano kulingana na hali za sasa za kifaa
- **Kugawana Rasilimali**: Boresha matumizi ya rasilimali kwa mifano mingi iliyosambazwa

### Mafunzo ya Kuweka Pamoja
- **Mafunzo ya Kusambazwa**: Fanya mafunzo ya mifano kwenye vifaa vingi vya mwisho
- **Hifadhi ya Faragha**: Weka data za mafunzo ndani huku ukishiriki maboresho ya mfano
- **Mafunzo ya Ushirikiano**: Wezesha vifaa kujifunza kutokana na uzoefu wa pamoja
- **Uratibu wa Wingu-Mwisho**: Ratibu mafunzo kati ya vifaa vya mwisho na miundombinu ya wingu

### Usindikaji wa Wakati Halisi
- **Usindikaji wa Mtiririko**: Fanya usindikaji wa data unaoendelea kwenye vifaa vya mwisho
- **Ufanuzi wa Chelezo Ndogo**: Boresha kwa kurahisisha muda wa ufafanuzi
- **Usindikaji wa Kambi**: Fanya usindikaji wa makundi ya data kwa ufanisi kwenye vifaa vya mwisho
- **Usindikaji Uwezeshaji**: Rekebisha usindikaji kulingana na uwezo wa kifaa wakati huo

## Utatuzi wa Matatizo ya Maendeleo ya AI ya Mwisho

### Masuala ya Kawaida
- **Vizingiti vya Kumbukumbu**: Mfano ni mkubwa mno kwa kumbukumbu ya kifaa lengwa
- **Mwendo wa Ufafanuzi**: Ufafanuzi wa mfano ni polepole mno kwa mahitaji ya wakati halisi
- **Kupungua kwa Usahihi**: Uboreshaji unapunguza usahihi wa mfano kwa kiwango kisichokubalika
- **Ulinganifu wa Vifaa**: Mfano hauendani na vifaa lengwa

### Mbinu za Utafiti wa Matatizo
- **Uchunguzi wa Utendaji**: Tumia vipengele vya ufuatiliaji vya AI Toolkit kugundua vikwazo
- **Ufuatiliaji wa Rasilimali**: Fuata matumizi ya kumbukumbu na CPU wakati wa maendeleo
- **Upimaji wa Awamu**: Jaribu uboreshaji hatua kwa hatua ili kutambua matatizo
- **Uigaji wa Vifaa**: Tumia zana za maendeleo kughushi vifaa lengwa

### Suluhisho za Uboreshaji
- **Kiwango Zaidi cha Kuongeza Kasi**: Tumia mbinu kali zaidi za kiwango
- **Muundo wa Mfano**: Fikiria miundo tofauti ya mfano iliyoboreshwa kwa mwisho
- **Uboreshaji wa Awali**: Boresha uchakataji wa data kabla kwa vizingiti vya mwisho
- **Uboreshaji wa Ufafanuzi**: Tumia uboreshaji unaolenga vifaa maalum kwa ufafanuzi

## Rasilimali na Hatua Zijazo

### Nyaraka Rasmi
- [Nyaraka za Wasanidi Programu za AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Mwongozo wa Usakinishaji na Kuweka](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Nyaraka za Programu Mahiri za VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Hamia kutoka GitHub Models hadi Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endpointi za Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Ratiba ya kusitishwa kwa Microsoft Foundry model](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Hamia kutoka Azure AI Inference SDK hadi OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Anza kutumia Microsoft Foundry SDK](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Itifaki ya Muktadha wa Modeli (MCP) Nyaraka](https://modelcontextprotocol.io/)

### Jamii na Msaada
- [Hifadhi za AI Toolkit GitHub](https://github.com/microsoft/vscode-ai-toolkit)
- [Masuala ya GitHub na Maombi ya Sifa](https://aka.ms/AIToolkit/feedback)
- [Jamii ya Azure AI Foundry Discord](https://aka.ms/azureaifoundry/discord)
- [Soko la Viendeshaji vya VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Rasilimali za Kifundi
- [Nyaraka za ONNX Runtime](https://onnxruntime.ai/)
- [Nyaraka za Ollama](https://ollama.ai/)
- [Nyaraka za Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Nyaraka za Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Njia za Kujifunza
- [Kozi ya Msingi ya Edge AI](../Module01/README.md)
- [Mwongozo wa Mifano Midogo ya Lugha](../Module02/README.md)
- [Mbinu za Usambazaji wa Mwisho](../Module03/README.md)
- [Maendeleo ya AI ya Mwisho ya Windows](./windowdeveloper.md)

### Rasilimali Zaidi
- **Takwimu za Hifadhi**: Nyota 1.8k+, matawi 150+, wachangiaji 18+
- **Leseni**: Leseni ya MIT
- **Usalama**: Sera za usalama za Microsoft zinaotumika
- **Telemetry**: Inaheshimu mipangilio ya telemetry ya VS Code

## Hitimisho

AI Toolkit for Visual Studio Code ni jukwaa kamili la uundaji wa AI wa kisasa, linalotoa uwezo uliorahisishwa wa kutengeneza mawakala ambao ni muhimu hasa kwa programu za AI ya Edge. Ikiwa na katalogi ya modeli zinazotumia watoa huduma kama Microsoft Foundry Models, Anthropic, OpenAI na Google, pamoja na utekelezaji wa ndani kupitia ONNX na Ollama, zana hii inatoa unyumbufu unaohitajika kwa hali mbalimbali za usambazaji wa Edge.

Nguvu ya zana hii iko katika mbinu yake iliyojumuishwa—kuanzia ugunduzi wa mfano na majaribio kwenye Playground hadi maendeleo ya wakala wa hali ya juu kwa Prompt Builder, uwezo wa tathmini kamili, na ushirikiano usio na mshono na zana ya MCP. Kwa watengenezaji wa AI wa Mwisho, hii ina maana ya kuunda haraka na kujaribu mawakala wa AI kabla ya usambazaji wa mwisho, kwa uwezo wa kurudia haraka na kuboresha kwa mazingira yenye vikwazo vya rasilimali.

Faida kuu kwa maendeleo ya AI ya Mwisho ni pamoja na:
- **Majaribio ya Haraka**: Jaribu mifano na mawakala kwa haraka kabla ya kuhamia mwisho
- **Kubadilika kwa Watoa Huduma Wengi**: Pata mifano kutoka vyanzo mbalimbali kupata suluhisho bora la mwisho
- **Maendeleo ya Ndani**: Jaribu na ONNX na Ollama kwa maendeleo ya mbali na ya kuhifadhi faragha
- **Tayari kwa Uzalishaji**: Tengeneza msimbo tayari kwa uzalishaji na uunganisho na zana za nje kupitia MCP
- **Tathmini Kamili**: Tumia vipimo vilivyojengwa na vya kawaida kuthibitisha utendaji wa AI ya Mwisho

Wakati AI inaendelea kuelekea matukio ya usambazaji wa mwisho, AI Toolkit kwa VS Code hutoa mazingira ya maendeleo na mtiririko wa kazi unaohitajika kujenga, kujaribu, na kuboresha programu za akili kwa mazingira yenye vikwazo vya rasilimali. Ikiwa unaunda suluhisho za IoT, programu za AI za simu, au mifumo ya akili iliyojumuishwa, mkusanyiko kamili wa sifa na mtiririko wa kazi wa zana hii unaunga mkono mzunguko mzima wa maendeleo ya AI ya Mwisho.

Kwa maendeleo yanayoendelea na jamii yenye nguvu (nyota 1.8k+ GitHub), AI Toolkit bado iko mstari wa mbele wa zana za maendeleo ya AI, ikiendelea kubadilika kukidhi mahitaji ya watengenezaji wa AI wa kisasa wanaounda kwa matukio ya usambazaji wa mwisho.

[Next Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->