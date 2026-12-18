# Sura ya 03: Kupeleka Miundo Midogo ya Lugha (SLM)

Sura hii ya kina inachunguza mzunguko mzima wa maisha wa Miundo Midogo ya Lugha (SLM) na kuieleza kwa upana, ikijumuisha misingi ya kinadharia, mikakati ya utekelezaji wa vitendo, na suluhisho za kontena zilizo tayari kwa matumizi ya uzalishaji. Sura imepangwa katika sehemu tatu zinazoendelea hatua kwa hatua, zikimwongoza msomaji kutoka dhana za msingi hadi hali za juu za upelekwaji.

## Muundo wa Sura na Mchakato wa Kujifunza

### **[Sehemu ya 1: Mafunzo ya Kina ya SLM - Misingi na Uboreshaji](./01.SLMAdvancedLearning.md)**
Sehemu ya kwanza inaweka msingi wa kinadharia wa kuelewa Miundo Midogo ya Lugha na umuhimu wake wa kimkakati katika upelekwaji wa AI kwenye vifaa vya pembeni. Sehemu hii inashughulikia:

- **Mfumo wa Uainishaji wa Vigezo**: Uchunguzi wa kina wa aina za SLM, kuanzia SLM Ndogo Sana (vigezo milioni 100–bilioni 1.4) hadi SLM za Kati (vigezo bilioni 14–30), kwa kuzingatia hasa miundo kama Phi-4-mini-3.8B, mfululizo wa Qwen3, na Google Gemma3, pamoja na mahitaji ya maunzi na uchanganuzi wa matumizi ya kumbukumbu kwa kila kiwango cha modeli
- **Mbinu za Juu za Uboreshaji**: Ufafanuzi wa kina wa mbinu za upunguzaji wa usahihi kwa kutumia mifumo ya Llama.cpp, Microsoft Olive, na Apple MLX, ikijumuisha upunguzaji wa usahihi wa hali ya juu wa BitNET wa biti 1, pamoja na mifano ya vitendo ya msimbo inayoonyesha mifumo ya upunguzaji wa usahihi na matokeo ya upimaji wa utendaji
- **Mikakati ya Upatikanaji wa Modeli**: Uchambuzi wa kina wa mfumo ikolojia wa Hugging Face na Katalogi ya Modeli ya Azure AI Foundry kwa upelekwaji wa SLM wa kiwango cha biashara, pamoja na sampuli za msimbo za kupakua modeli kwa programu, kuzithibitisha na kubadilisha fomati zake
- **API za Wasanidi Programu**: Mifano ya msimbo katika Python, C++, na C# inayoonyesha jinsi ya kupakia modeli, kutekeleza uelekezaji wa modeli na kuiunganisha na mifumo maarufu kama PyTorch, TensorFlow, na ONNX Runtime

Sehemu hii ya msingi inasisitiza uwiano kati ya ufanisi wa kiutendaji, unyumbufu wa upelekwaji, na udhibiti wa gharama unaofanya SLM zifae kwa matumizi ya kompyuta kwenye vifaa vya pembeni, ikiwa na mifano ya vitendo ya msimbo ambayo wasanidi programu wanaweza kutekeleza moja kwa moja katika miradi yao.

### **[Sehemu ya 2: Upelekwaji katika Mazingira ya Ndani - Suluhisho Zinazotanguliza Faragha](./02.DeployingSLMinLocalEnv.md)**
Sehemu ya pili inahama kutoka nadharia kwenda kwenye utekelezaji wa vitendo, ikilenga mikakati ya upelekwaji wa ndani inayotanguliza mamlaka ya data na uhuru wa kiutendaji. Maeneo muhimu ni pamoja na:

- **Jukwaa la Ollama la Matumizi Yote**: Uchunguzi wa kina wa upelekwaji unaofanya kazi kwenye majukwaa mbalimbali, ukisisitiza mtiririko wa kazi unaomfaa msanidi programu, usimamizi wa mzunguko wa maisha wa modeli, na ubinafsishaji kupitia Modelfiles, pamoja na mifano kamili ya muunganisho wa REST API na hati za uendeshaji otomatiki za CLI
- **Microsoft Foundry Local**: Suluhisho za upelekwaji za kiwango cha biashara zenye uboreshaji unaotegemea ONNX, muunganisho wa Windows ML, na vipengele kamili vya usalama, pamoja na mifano ya msimbo wa C# na Python kwa ajili ya muunganisho wa programu asilia
- **Uchanganuzi Linganishi**: Ulinganisho wa kina wa mifumo unaojumuisha usanifu wa kiufundi, sifa za utendaji, na miongozo ya uboreshaji wa matumizi, pamoja na msimbo wa upimaji wa utendaji wa kutathmini kasi ya uelekezaji wa modeli na matumizi ya kumbukumbu kwenye maunzi tofauti
- **Muunganisho wa API**: Programu za sampuli zinazoonyesha jinsi ya kuunda huduma za wavuti, programu za gumzo, na mifumo ya kuchakata data kwa kutumia upelekwaji wa SLM za ndani, pamoja na mifano ya msimbo katika Node.js, Python Flask/FastAPI, na ASP.NET Core
- **Mifumo ya Upimaji**: Mbinu za upimaji otomatiki za kuhakikisha ubora wa modeli, ikijumuisha mifano ya majaribio ya vipengele na ya muunganisho kwa utekelezaji wa SLM

Sehemu hii inatoa mwongozo wa vitendo kwa mashirika yanayotaka kutekeleza suluhisho za AI zinazolinda faragha huku yakidumisha udhibiti kamili wa mazingira yao ya upelekwaji, ikiwa na sampuli za msimbo zilizo tayari kutumiwa ambazo wasanidi programu wanaweza kurekebisha kulingana na mahitaji yao mahususi.

### **[Sehemu ya 3: Upelekwaji wa Wingu kwa Kontena - Suluhisho za Kiwango cha Uzalishaji](./03.DeployingSLMinCloud.md)**
Sehemu ya mwisho inahitimisha sura kwa mikakati ya hali ya juu ya upelekwaji wa kontena, ikitumia Phi-4-mini-instruct ya Microsoft kama kisa kikuu cha uchunguzi. Sehemu hii inashughulikia:

- **Upelekwaji wa vLLM**: Uboreshaji wa uelekezaji wa modeli wenye utendaji wa juu kupitia API zinazooana na OpenAI, uharakishaji wa hali ya juu wa GPU, na usanidi wa kiwango cha uzalishaji, ikijumuisha Dockerfiles kamili, manifesti za Kubernetes, na vigezo vya kurekebisha utendaji
- **Upangaji wa Kontena za Ollama**: Mtiririko rahisi wa kazi wa upelekwaji kwa Docker Compose, vibadala vya uboreshaji wa modeli, na muunganisho wa kiolesura cha wavuti, pamoja na mifano ya mifumo ya CI/CD ya upelekwaji na upimaji otomatiki
- **Utekelezaji wa ONNX Runtime**: Upelekwaji ulioboreshwa kwa vifaa vya pembeni, ukiwa na ubadilishaji kamili wa modeli, mikakati ya upunguzaji wa usahihi, na uoanifu wa majukwaa mbalimbali, pamoja na sampuli za kina za msimbo kwa ajili ya uboreshaji na upelekwaji wa modeli
- **Ufuatiliaji na Uangalizi**: Utekelezaji wa Prometheus/dashibodi za Grafana zilizo na vipimo maalum vya kufuatilia utendaji wa SLM, pamoja na usanidi wa arifa na ukusanyaji wa kumbukumbu za matukio
- **Usawazishaji wa Mizigo na Upanuzi**: Mifano ya vitendo ya mikakati ya upanuzi mlalo na wima yenye usanidi wa upanuzi otomatiki unaotegemea matumizi ya CPU/matumizi ya GPU na mifumo ya maombi
- **Kuimarisha Usalama**: Mbinu bora za usalama wa kontena, ikijumuisha kupunguza ruhusa, sera za mtandao, na usimamizi wa siri za funguo za API na vitambulisho vya kufikia modeli

Kila mbinu ya upelekwaji imewasilishwa pamoja na mifano kamili ya usanidi, taratibu za upimaji, orodha za ukaguzi wa utayari wa uzalishaji, na violezo vya miundombinu kama msimbo ambavyo wasanidi programu wanaweza kutumia moja kwa moja katika mtiririko wao wa kazi wa upelekwaji.

## Matokeo Muhimu ya Kujifunza

Baada ya kukamilisha sura hii, wasomaji wataweza:

1. **Uteuzi wa Kimkakati wa Modeli**: Kuelewa mipaka ya idadi ya vigezo na kuchagua SLM zinazofaa kulingana na vikwazo vya rasilimali na mahitaji ya utendaji
2. **Umahiri wa Uboreshaji**: Kutumia mbinu za hali ya juu za upunguzaji wa usahihi katika mifumo mbalimbali ili kufikia uwiano bora kati ya utendaji na ufanisi
3. **Unyumbufu wa Upelekwaji**: Kuchagua kati ya suluhisho za ndani zinazolenga faragha na upelekwaji wa kontena unaoweza kupanuliwa, kulingana na mahitaji ya shirika
4. **Utayari wa Uzalishaji**: Kusanidi mifumo ya ufuatiliaji, usalama, na upanuzi kwa ajili ya upelekwaji wa SLM wa kiwango cha biashara

## Mwelekeo wa Vitendo na Matumizi Halisi

Sura hii inadumisha mwelekeo thabiti wa vitendo kuanzia mwanzo hadi mwisho, ikiwa na:

- **Mifano ya Vitendo**: Faili kamili za usanidi, taratibu za kupima API, na hati za upelekwaji
- **Upimaji Linganishi wa Utendaji**: Ulinganisho wa kina wa kasi ya uelekezaji wa modeli, matumizi ya kumbukumbu, na mahitaji ya rasilimali
- **Mazingatio ya Usalama**: Mbinu za usalama za kiwango cha biashara, mifumo ya uzingatiaji wa kanuni, na mikakati ya ulinzi wa data
- **Mbinu Bora**: Miongozo iliyothibitishwa katika mazingira ya uzalishaji ya ufuatiliaji, upanuzi, na matengenezo

## Mtazamo Ulio Tayari kwa Mustakabali

Sura inahitimisha kwa maarifa ya kutazama mbele kuhusu mitindo inayoibuka, ikijumuisha:

- Miundo ya hali ya juu ya usanifu wa modeli yenye uwiano bora wa ufanisi
- Muunganisho wa kina zaidi na maunzi kupitia vichapuzi maalum vya AI
- Mabadiliko ya mfumo ikolojia kuelekea usanifishaji na uwezo wa mifumo mbalimbali kufanya kazi pamoja
- Mifumo ya kupitishwa kwa teknolojia na biashara inayochochewa na mahitaji ya faragha na uzingatiaji wa kanuni

Mbinu hii ya kina inahakikisha kuwa wasomaji wamejiandaa vyema kukabiliana na changamoto za sasa za upelekwaji wa SLM na maendeleo ya kiteknolojia yajayo, huku wakifanya maamuzi sahihi yanayolingana na mahitaji na vikwazo mahususi vya mashirika yao.

Sura hii ni mwongozo wa vitendo wa utekelezaji wa mara moja na pia nyenzo ya kimkakati ya kupanga upelekwaji wa AI wa muda mrefu. Inasisitiza uwiano muhimu kati ya uwezo, ufanisi, na ubora wa kiutendaji unaobainisha upelekwaji wa SLM wenye mafanikio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->