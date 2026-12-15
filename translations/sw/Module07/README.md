# Sura ya 07: Sampuli za EdgeAI

Edge AI inawakilisha muunganiko wa akili bandia na kompyuta za ukingoni, unaowezesha uchakataji mahiri moja kwa moja kwenye vifaa bila kutegemea muunganisho wa wingu. Sura hii inachunguza utekelezaji tano tofauti wa EdgeAI katika mifumo na mifumo ya kazi mbalimbali, ikionyesha unyumbufu na uwezo wa kuendesha modeli za AI ukingoni.

## 1. EdgeAI katika NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano inawakilisha hatua kubwa katika kompyuta za AI za ukingoni zinazopatikana kwa urahisi, ikitoa hadi TOPS 67 za utendaji wa AI katika kifaa kidogo chenye ukubwa wa kadi ya benki. Mfumo huu wenye nguvu wa AI ya ukingoni unafanya uundaji wa AI zalishi upatikane kwa wapenda teknolojia, wanafunzi na wasanidi programu wa kitaalamu.

### Vipengele Muhimu
- Hutoa hadi TOPS 67 za utendaji wa AI—maboresho ya mara 1.7 ikilinganishwa na mtangulizi wake
- Kiini 1024 vya CUDA na hadi viini 32 vya Tensor kwa uchakataji wa AI
- CPU ya Arm Cortex-A78AE v8.2 ya biti 64 yenye viini 6 na masafa ya juu kabisa ya GHz 1.5
- Bei yake ni $249 tu, ikiwapa wasanidi programu, wanafunzi na wabunifu mfumo unaopatikana kwa urahisi na kwa gharama nafuu zaidi

### Matumizi
Jetson Orin Nano hufanya vizuri katika kuendesha modeli za kisasa za AI zalishi, ikiwemo vision transformers, large language models na vision-language models. Imeundwa mahsusi kwa matumizi ya GenAI, na sasa unaweza kuendesha LLM kadhaa kwenye kifaa cha kiganjani. Matumizi maarufu ni pamoja na roboti zinazotumia AI, droni mahiri, kamera zenye akili na vifaa huru vya ukingoni.

**Pata maelezo zaidi**: [Kompyuta Kuu ya Jetson Orin Nano ya NVIDIA: Hatua Kubwa Inayofuata katika EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI katika Programu za Simu kwa .NET MAUI na ONNX Runtime GenAI

Suluhisho hili linaonyesha jinsi ya kuunganisha AI Zalishi na Large Language Models (LLM) katika programu za simu za mifumo mbalimbali kwa kutumia .NET MAUI (Kiolesura cha Programu za Mifumo Mbalimbali) na ONNX Runtime GenAI. Mbinu hii huwawezesha wasanidi programu wa .NET kuunda programu za simu za kisasa zinazotumia AI, ambazo huendeshwa moja kwa moja kwenye vifaa vya Android na iOS.

### Vipengele Muhimu
- Imejengwa kwa mfumo wa .NET MAUI, ikitoa msingi mmoja wa msimbo kwa programu za Android na iOS
- Muunganisho wa ONNX Runtime GenAI huwezesha kuendesha modeli za AI zalishi moja kwa moja kwenye vifaa vya simu
- Husaidia vichapuzi mbalimbali vya maunzi vilivyoundwa kwa ajili ya vifaa vya simu, vikiwemo CPU, GPU na vichakataji maalumu vya AI vya simu
- Maboresho mahususi kwa kila mfumo kama vile CoreML kwa iOS na NNAPI kwa Android kupitia ONNX Runtime
- Hutekeleza mzunguko mzima wa AI zalishi, ukiwemo uchakataji wa kabla na baada, inference, uchakataji wa logits, utafutaji na sampuli, pamoja na usimamizi wa akiba ya KV

### Faida za Uendelezaji
Mbinu ya .NET MAUI huwawezesha wasanidi programu kutumia ujuzi wao uliopo wa C# na .NET wanapounda programu za AI za mifumo mbalimbali. Mfumo wa ONNX Runtime GenAI husaidia usanifu mwingi wa modeli, ikiwemo Llama, Mistral, Phi, Gemma na mingine mingi. Kernel zilizoboreshwa za ARM64 huharakisha uzidishaji wa matriki zilizokwantishwa za INT4, na kuhakikisha utendaji bora kwenye maunzi ya simu huku zikiendeleza uzoefu unaofahamika wa uendelezaji wa .NET.

### Matumizi
Suluhisho hili linafaa kwa wasanidi programu wanaotaka kuunda programu za simu zinazotumia AI kwa kutumia teknolojia za .NET, zikiwemo chatbot mahiri, programu za utambuzi wa picha, zana za kutafsiri lugha na mifumo ya mapendekezo yaliyobinafsishwa. Programu hizi huendeshwa kikamilifu kwenye kifaa ili kuimarisha faragha na uwezo wa kufanya kazi bila mtandao.

**Pata maelezo zaidi**: [Mfano wa .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI katika Azure kwa kutumia Injini ya Small Language Models

Suluhisho la EdgeAI la Microsoft linalotegemea Azure hulenga kusambaza Small Language Models (SLM) kwa ufanisi katika mazingira mseto ya wingu na ukingo. Mbinu hii huunganisha huduma za AI za kiwango cha wingu na mahitaji ya usambazaji ukingoni.

### Faida za Muundo
- Muunganisho usio na mshono na huduma za Azure AI
- Kuendesha SLM/LLM na modeli za aina nyingi kwenye kifaa na kwenye wingu kwa kutumia ONNX Runtime
- Imeboreshwa kwa usambazaji wa kiwango cha biashara
- Husaidia masasisho na usimamizi endelevu wa modeli

### Matumizi
Utekelezaji wa Azure EdgeAI hufanya vizuri katika hali zinazohitaji usambazaji wa AI wa kiwango cha biashara wenye uwezo wa usimamizi wa wingu. Hii inajumuisha uchakataji mahiri wa hati, uchanganuzi wa wakati halisi na mtiririko mseto wa kazi za AI unaotumia rasilimali za kompyuta za wingu na za ukingoni.

**Pata maelezo zaidi**: [Injini ya Azure EdgeAI SLM](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI kwa kutumia Windows ML](./windowdeveloper.md)

Windows ML ni runtime ya kisasa ya Microsoft iliyoboreshwa kwa inference yenye utendaji mzuri wa modeli kwenye kifaa na usambazaji ulio rahisi; ndiyo msingi wa Windows AI Foundry. Mfumo huu huwawezesha wasanidi programu kuunda programu za Windows zinazotumia AI na kutumia kikamilifu aina zote za maunzi ya Kompyuta.

### Uwezo wa Mfumo
- Hufanya kazi kwenye Kompyuta zote za Windows 11 zinazotumia toleo la 24H2 (muundo 26100) au wa juu zaidi
- Hufanya kazi kwenye maunzi yote ya Kompyuta ya x64 na ARM64, hata Kompyuta zisizo na NPU au GPU
- Huwawezesha wasanidi programu kuleta modeli zao na kuzisambaza kwa ufanisi katika mfumo mzima wa washirika wa silicon, wakiwemo AMD, Intel, NVIDIA na Qualcomm, kwenye CPU, GPU na NPU
- Kwa kutumia API za miundombinu, wasanidi programu hawahitaji tena kuunda matoleo mengi ya programu yao ili yalenge silicon tofauti

### Faida kwa Wasanidi Programu
Windows ML huficha ugumu wa maunzi na watoa huduma wa utekelezaji, ili uweze kulenga kuandika msimbo wako. Zaidi ya hayo, Windows ML husasishwa kiotomatiki ili kusaidia NPU, GPU na CPU za hivi karibuni zinapotolewa. Mfumo huu hutoa mfumo mmoja wa uendelezaji wa AI katika mfumo mpana wa maunzi mbalimbali ya Windows.

**Pata maelezo zaidi**: 
- [Muhtasari wa Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Mwongozo wa Uendelezaji wa Windows EdgeAI](./windowdeveloper.md) - Mwongozo wa kina wa uendelezaji wa Windows Edge AI

## [5. EdgeAI kwa kutumia Programu za Foundry Local](./foundrylocal.md)

Foundry Local huwawezesha wasanidi programu wa Windows na Mac kuunda programu za Retrieval Augmented Generation (RAG) kwa kutumia rasilimali za ndani katika .NET, kwa kuunganisha modeli za lugha za ndani na uwezo wa utafutaji wa kisemantiki. Mbinu hii hutoa suluhisho za AI zinazolinda faragha na kufanya kazi kikamilifu kwenye miundombinu ya ndani.

### Muundo wa Kiufundi
- Huchanganya modeli ya lugha ya Phi, Local Embeddings na Semantic Kernel ili kuunda hali ya RAG
- Hutumia embeddings kama vekta (mikusanyiko) ya thamani za nukta zinazoelea zinazowakilisha maudhui na maana yake ya kisemantiki
- Semantic Kernel hufanya kazi kama mratibu mkuu, ikiunganisha Phi na Smart Components ili kuunda mtiririko wa kazi wa RAG usio na mshono
- Husaidia hifadhidata za vekta za ndani, zikiwemo SQLite na Qdrant

### Faida za Utekelezaji
RAG, au Retrieval Augmented Generation, ni njia ya kitaalamu tu ya kusema “tafuta baadhi ya taarifa na uziweke kwenye prompt”. Utekelezaji huu wa ndani huhakikisha faragha ya data huku ukitoa majibu mahiri yanayotegemea misingi maalumu ya maarifa. Mbinu hii ni muhimu hasa kwa matumizi ya biashara yanayohitaji udhibiti wa data na uwezo wa kufanya kazi bila mtandao.

**Pata maelezo zaidi**: 
- [Foundry Local](./foundrylocal.md)
- [Sampuli za Foundry Local RAG](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local hutoa seva ya REST inayooana na OpenAI na inayotumia ONNX Runtime kuendesha modeli ndani ya Windows. Hapa chini kuna muhtasari mfupi uliothibitishwa; angalia nyaraka rasmi kwa maelezo kamili.

- Anza hapa: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Muundo: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Marejeo ya CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Mwongozo kamili wa Windows katika repo hii: [foundrylocal.md](./foundrylocal.md)

Sakinisha au sasisha kwenye Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Chunguza kategoria za CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Endesha modeli na ugundue endpoint inayobadilika:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Kwa mfano wa Windows Foundry Local v2.5.0, `qwen3-0.6b` ndilo jina la CLI la mkato. Upatikanaji wa modeli na vibadala unaweza kutegemea kifaa lengwa; angalia [mwongozo wa Foundry Local](./foundrylocal.md) kwa maelezo ya katalogi.

Jaribio la haraka la REST kuorodhesha modeli (badilisha PORT kwa thamani kutoka status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Vidokezo:
- Muunganisho wa SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Leta modeli yako mwenyewe (compile): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Rasilimali za Uendelezaji wa Windows EdgeAI

Kwa wasanidi programu wanaolenga mfumo wa Windows pekee, tumeunda mwongozo wa kina unaojumuisha mfumo mzima wa Windows EdgeAI. Rasilimali hii hutoa maelezo ya kina kuhusu Windows AI Foundry, ikiwemo API, zana na mbinu bora za uendelezaji wa EdgeAI kwenye Windows.

### Mfumo wa Windows AI Foundry
Mfumo wa Windows AI Foundry hutoa mkusanyiko kamili wa zana na API zilizoundwa mahsusi kwa uendelezaji wa Edge AI kwenye vifaa vya Windows. Hii inajumuisha usaidizi maalumu kwa maunzi yanayoharakishwa na NPU, muunganisho wa Windows ML na mbinu za uboreshaji mahususi kwa mfumo.

**Mwongozo wa Kina**: [Mwongozo wa Uendelezaji wa Windows EdgeAI](./windowdeveloper.md)

Mwongozo huu unajumuisha:
- Muhtasari wa mfumo wa Windows AI Foundry na vipengele vyake
- API ya Phi Silica kwa inference bora kwenye maunzi ya NPU
- API za Computer Vision kwa uchakataji wa picha na OCR
- Muunganisho na uboreshaji wa runtime ya Windows ML
- CLI ya Foundry Local kwa uendelezaji na majaribio ya ndani
- Mikakati ya kuboresha maunzi ya vifaa vya Windows
- Mifano ya vitendo ya utekelezaji na mbinu bora

### [AI Toolkit kwa Uendelezaji wa Edge AI](./aitoolkit.md)
Kwa wasanidi programu wanaotumia Visual Studio Code, kiendelezi cha AI Toolkit hutoa mazingira kamili ya uendelezaji yaliyoundwa mahsusi kwa ajili ya kujenga, kujaribu na kusambaza programu za Edge AI. Zana hii hurahisisha mtiririko mzima wa kazi za uendelezaji wa Edge AI ndani ya VS Code.

**Mwongozo wa Uendelezaji**: [AI Toolkit kwa Uendelezaji wa Edge AI](./aitoolkit.md)

Mwongozo wa AI Toolkit unajumuisha:
- Ugunduzi na uteuzi wa modeli kwa ajili ya usambazaji ukingoni
- Mtiririko wa kazi wa majaribio na uboreshaji wa ndani
- Muunganisho wa ONNX na Ollama kwa modeli za ukingoni
- Mbinu za ubadilishaji na ukwantishaji wa modeli
- Uendelezaji wa mawakala kwa hali za ukingoni
- Tathmini na ufuatiliaji wa utendaji
- Maandalizi ya usambazaji na mbinu bora

## Hitimisho

Utekelezaji huu mitano wa EdgeAI unaonyesha ukomavu na utofauti wa suluhisho za AI ya ukingoni zinazopatikana leo. Kuanzia vifaa vya ukingoni vinavyoharakishwa na maunzi kama Jetson Orin Nano hadi mifumo ya programu kama ONNX Runtime GenAI na Windows ML, wasanidi programu wana chaguo nyingi zaidi kuliko hapo awali za kusambaza programu mahiri ukingoni. 

Jambo linalounganisha mifumo hii yote ni kuwezesha watu wengi kutumia uwezo wa AI, na kufanya ujifunzaji wa mashine wa kisasa upatikane kwa wasanidi programu wenye viwango tofauti vya ujuzi na matumizi mbalimbali. Iwe ni kujenga programu za simu, programu za kompyuta au mifumo iliyopachikwa, suluhisho hizi za EdgeAI hutoa msingi wa kizazi kijacho cha programu mahiri zinazofanya kazi kwa ufanisi na kwa faragha ukingoni.

Kila mfumo una faida zake za kipekee: Jetson Orin Nano kwa kompyuta ya ukingoni inayoharakishwa na maunzi, ONNX Runtime GenAI kwa uendelezaji wa simu za mifumo mbalimbali, Azure EdgeAI kwa muunganisho wa biashara kati ya wingu na ukingo, Windows ML kwa programu asilia za Windows, na Foundry Local kwa utekelezaji wa RAG unaolenga faragha. Kwa pamoja, zinawakilisha mfumo kamili wa uendelezaji wa EdgeAI.

[Inayofuata: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->