# 07 skyrius: EdgeAI pavyzdžiai

Kraštinis dirbtinis intelektas (Edge AI) – tai dirbtinio intelekto ir kraštinių skaičiavimų sintezė, leidžianti išmaniai apdoroti duomenis tiesiogiai įrenginiuose, nepriklausant nuo ryšio su debesija. Šiame skyriuje aptariami penki skirtingi EdgeAI sprendimai, įgyvendinti naudojant skirtingas platformas ir sistemas, ir parodomas dirbtinio intelekto modelių vykdymo kraštiniuose įrenginiuose universalumas bei galimybės.

## 1. EdgeAI sistemoje NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano yra prieinamo kraštinio DI skaičiavimo proveržis: kompaktiškame, kreditinės kortelės dydžio įrenginyje pasiekiama iki 67 TOPS DI sparta. Ši galinga kraštinio DI platforma suteikia galimybę kurti generatyviojo DI sprendimus mėgėjams, studentams ir profesionaliems kūrėjams.

### Pagrindinės funkcijos
- Užtikrina iki 67 TOPS DI spartą – 1,7 karto daugiau nei ankstesnės kartos įrenginys
- 1024 CUDA branduoliai ir iki 32 Tensor branduolių DI apdorojimui
- 6 branduolių 64 bitų Arm Cortex-A78AE v8.2 procesorius, kurio didžiausias dažnis – 1,5 GHz
- Kaina – vos $249, todėl tai prieinamiausia platforma kūrėjams, studentams ir konstruktoriams

### Pritaikymas
Jetson Orin Nano puikiai tinka šiuolaikiniams generatyviojo DI modeliams, įskaitant regos transformerius, didžiuosius kalbos modelius ir regos bei kalbos modelius, vykdyti. Jis specialiai sukurtas generatyviojo DI taikymams, o dabar delno dydžio įrenginyje galima vykdyti ir kelis LLM. Dažniausi naudojimo atvejai – DI valdomi robotai, išmanieji dronai, išmaniosios kameros ir autonominiai kraštiniai įrenginiai.

**Sužinokite daugiau**: [NVIDIA Jetson Orin Nano superkompiuteris: kitas didelis proveržis EdgeAI srityje](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI mobiliosiose programėlėse su .NET MAUI ir ONNX Runtime GenAI

Šis sprendimas parodo, kaip integruoti generatyvųjį DI ir didžiuosius kalbos modelius (LLM) į kelioms platformoms skirtas mobiliąsias programėles, naudojant .NET MAUI (Multi-platform App UI) ir ONNX Runtime GenAI. Taikant šį metodą, .NET kūrėjai gali kurti pažangias DI valdomas mobiliąsias programėles, kurios veikia tiesiogiai Android ir iOS įrenginiuose.

### Pagrindinės funkcijos
- Sukurta naudojant .NET MAUI sistemą, todėl Android ir iOS programėlėms pakanka vienos kodų bazės
- ONNX Runtime GenAI integracija leidžia generatyviojo DI modelius vykdyti tiesiogiai mobiliuosiuose įrenginiuose
- Palaikomi įvairūs mobiliesiems įrenginiams pritaikyti spartintuvai, įskaitant CPU, GPU ir specializuotus mobiliųjų įrenginių DI procesorius
- ONNX Runtime teikia konkrečioms platformoms skirtas optimizacijas, pavyzdžiui, CoreML, skirtą iOS, ir NNAPI, skirtą Android
- Įgyvendinamas visas generatyviojo DI ciklas, įskaitant išankstinį ir paskesnį apdorojimą, išvadų generavimą, logits apdorojimą, paiešką ir atranką bei KV talpyklos valdymą

### Kūrimo privalumai
Taikant .NET MAUI metodą, kūrėjai gali pasitelkti jau turimus C# # ir .NET įgūdžius bei kurti kelioms platformoms skirtas DI programėles. ONNX Runtime GenAI sistema palaiko įvairias modelių architektūras, įskaitant Llama, Mistral, Phi, Gemma ir daugelį kitų. Optimizuoti ARM64 branduoliai spartina INT4 kvantizuotą matricų daugybą, todėl mobiliojoje aparatinėje įrangoje užtikrinamas efektyvus veikimas ir išsaugoma įprasta .NET kūrimo aplinka.

### Naudojimo atvejai
Šis sprendimas puikiai tinka kūrėjams, norintiems .NET technologijomis kurti DI valdomas mobiliąsias programėles, pavyzdžiui, išmaniuosius pokalbių robotus, vaizdų atpažinimo programėles, kalbų vertimo įrankius ir suasmenintų rekomendacijų sistemas. Jos veikia tik įrenginyje, todėl užtikrinamas didesnis privatumas ir galimybė dirbti neprisijungus.

**Sužinokite daugiau**: [.NET MAUI ONNX Runtime GenAI pavyzdys](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI Azure aplinkoje su mažųjų kalbos modelių varikliu

Microsoft Azure pagrįstas EdgeAI sprendimas skirtas efektyviam mažųjų kalbos modelių (SLM) diegimui mišriose debesijos ir kraštinių įrenginių aplinkose. Šis metodas sujungia debesijos DI paslaugų mastelio galimybes su kraštinių įrenginių diegimo poreikiais.

### Architektūros privalumai
- Sklandi integracija su Azure DI paslaugomis
- Vykdykite SLM,/LLM ir multimodalinius modelius įrenginyje bei debesijoje naudodami ONNX Runtime
- Optimizuota diegimui įmonės mastu
- Palaikomi nuolatiniai modelių naujinimai ir valdymas

### Naudojimo atvejai
Azure EdgeAI sprendimas puikiai tinka atvejams, kai reikia įmonės lygio DI diegimo ir debesija pagrįsto valdymo. Tai apima išmanųjį dokumentų apdorojimą, analizę realiuoju laiku ir mišrias DI darbo eigas, kuriose naudojami debesijos ir kraštinių įrenginių skaičiavimo ištekliai.

**Sužinokite daugiau**: [Azure EdgeAI SLM variklis](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI su Windows ML](./windowdeveloper.md)

Windows ML – pažangiausia Microsoft vykdymo aplinka, optimizuota našiam modelių išvadų generavimui įrenginyje ir paprastesniam diegimui. Ji yra Windows AI Foundry pagrindas. Ši platforma leidžia kūrėjams kurti DI valdomas Windows programėles, išnaudojančias visas kompiuterio aparatinės įrangos galimybes.

### Platformos galimybės
- Veikia visuose Windows 11 kompiuteriuose, kuriuose naudojama 24H2 versija (26100 komponavimo versija) arba naujesnė
- Veikia visoje x64 ir ARM64 kompiuterių aparatinėje įrangoje, net ir kompiuteriuose be NPU ar GPU
- Leidžia kūrėjams naudoti savo modelius ir efektyviai juos diegti įvairių lustų gamintojų – AMD, Intel, NVIDIA ir Qualcomm – aparatinėje įrangoje, apimančioje CPU, GPU ir NPU
- Naudojant infrastruktūros API, kūrėjams nebereikia kurti kelių programėlės versijų, skirtų skirtingiems lustams

### Privalumai kūrėjams
Windows ML paslepia aparatinės įrangos ir vykdymo teikėjų sudėtingumą, todėl galite susitelkti į kodo rašymą. Be to, Windows ML automatiškai atnaujinama, kad palaikytų naujausius NPU, GPU ir CPU jiems pasirodžius. Platforma suteikia bendrą DI kūrimo sistemą, skirtą įvairiai Windows aparatinės įrangos ekosistemai.

**Sužinokite daugiau**: 
- [Windows ML apžvalga](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI kūrimo vadovas](./windowdeveloper.md) – išsamus Windows Edge AI kūrimo vadovas

## [5. EdgeAI su Foundry Local programomis](./foundrylocal.md)

Foundry Local leidžia Windows ir Mac kūrėjams kurti papildytu generavimu iš paieškos (RAG) pagrįstas programėles, naudojančias vietinius išteklius ir .NET, derinant vietinius kalbos modelius su semantinės paieškos galimybėmis. Taip sukuriami privatumą užtikrinantys DI sprendimai, veikiantys vien vietinėje infrastruktūroje.

### Techninė architektūra
- Derina Phi kalbos modelį, vietinius įterpinius ir Semantic Kernel, kad būtų sukurtas RAG scenarijus
- Naudoja įterpinius kaip vektorių (masyvus) iš slankiojo kablelio skaičių, kurie apibūdina turinį ir jo semantinę reikšmę
- Semantic Kernel veikia kaip pagrindinis orkestratorius, integruojantis Phi ir Smart Components į vientisą RAG konvejerį
- Palaikomos vietinės vektorių duomenų bazės, įskaitant SQLite ir Qdrant

### Įgyvendinimo privalumai
RAG, arba papildytas generavimas iš paieškos, tėra įmantrus būdas pasakyti „suraskite reikiamą informaciją ir įtraukite ją į užklausą“. Šis vietinis sprendimas užtikrina duomenų privatumą ir pateikia išmanius atsakymus, pagrįstus pasirinktomis žinių bazėmis. Šis metodas ypač naudingas įmonėms, kurioms svarbus duomenų suverenumas ir galimybė dirbti neprisijungus.

**Sužinokite daugiau**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local RAG pavyzdžiai](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local teikia su OpenAI suderinamą REST serverį, veikiantį ONNX Runtime pagrindu ir skirtą modeliams vykdyti vietinėje Windows aplinkoje. Toliau pateikiama trumpa, patikrinta santrauka; išsamesnės informacijos ieškokite oficialioje dokumentacijoje.

- Pradžia: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektūra: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI nuoroda: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Visas Windows vadovas šioje saugykloje: [foundrylocal.md](./foundrylocal.md)

Diegimas arba naujinimas Windows sistemoje (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLI kategorijų peržiūra:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Modelio paleidimas ir dinaminio galinio punkto radimas:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windows Foundry Local v2.5.0 pavyzdyje `qwen3-0.6b` yra CLI pseudonimas. Modelių ir jų variantų prieinamumas gali priklausyti nuo tikslinio įrenginio; katalogo informacijos ieškokite [Foundry Local vadove](./foundrylocal.md) .

Greitas REST patikrinimas modelių sąrašui gauti (PORT reikšmę pakeiskite status komandos rezultatu):
```cmd
curl -s http://localhost:PORT/v1/models
```

Patarimai:
- SDK integravimas: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Naudokite savo modelį (kompiliuoti): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI kūrimo ištekliai

Kūrėjams, kuriantiems būtent Windows platformai, parengėme išsamų vadovą, apimantį visą Windows EdgeAI ekosistemą. Jame pateikiama išsami informacija apie Windows AI Foundry, įskaitant API, įrankius ir geriausią EdgeAI kūrimo Windows sistemoje praktiką.

### Windows AI Foundry platforma
Windows AI Foundry platformoje pateikiamas išsamus įrankių ir API rinkinys, specialiai skirtas Edge AI kurti Windows įrenginiuose. Jame numatyta speciali NPU spartinamos aparatinės įrangos palaikymo funkcija, Windows ML integracija ir platformai būdingi optimizavimo metodai.

**Išsamus vadovas**: [Windows EdgeAI kūrimo vadovas](./windowdeveloper.md)

Šiame vadove aptariama:
- Windows AI Foundry platformos apžvalga ir komponentai
- Phi Silica API, skirta efektyviam išvadų generavimui NPU aparatinėje įrangoje
- Kompiuterinės regos API, skirtos vaizdams apdoroti ir OCR
- Windows ML vykdymo aplinkos integravimas ir optimizavimas
- Foundry Local CLI vietiniam kūrimui ir testavimui
- Windows įrenginių aparatinės įrangos optimizavimo strategijos
- Praktiniai įgyvendinimo pavyzdžiai ir geriausia praktika

### [AI Toolkit, skirtas Edge AI kurti](./aitoolkit.md)
Visual Studio Code naudojantiems kūrėjams AI Toolkit plėtinys suteikia išsamią kūrimo aplinką, skirtą Edge AI programėlėms kurti, testuoti ir diegti. Šis įrankių rinkinys supaprastina visą Edge AI kūrimo eigą VS Code aplinkoje.

**Kūrimo vadovas**: [AI Toolkit, skirtas Edge AI kurti](./aitoolkit.md)

AI Toolkit vadove aptariama:
- Modelių paieška ir pasirinkimas diegimui kraštiniuose įrenginiuose
- Vietinio testavimo ir optimizavimo darbo eigos
- ONNX ir Ollama integravimas su kraštinių įrenginių modeliais
- Modelių konvertavimo ir kvantavimo metodai
- Agentų kūrimas kraštinių įrenginių scenarijams
- Našumo vertinimas ir stebėsena
- Pasirengimas diegti ir geriausia praktika

## Išvada

Šie penki EdgeAI sprendimai rodo, kokie brandūs ir įvairūs šiandien prieinami kraštinio DI sprendimai. Nuo aparatine įranga spartinamų kraštinių įrenginių, tokių kaip Jetson Orin Nano, iki programinės įrangos sistemų, tokių kaip ONNX Runtime GenAI ir Windows ML, kūrėjai turi daugiau galimybių nei bet kada diegti išmaniąsias programėles kraštiniuose įrenginiuose. 

Visoms šioms platformoms bendra tai, kad jos suteikia DI galimybes visiems ir leidžia įvairaus lygio įgūdžių bei skirtingų poreikių kūrėjams naudotis pažangiuoju mašininiu mokymusi. Nesvarbu, ar kuriate mobiliąsias programėles, darbalaukio programinę įrangą, ar įterptines sistemas, šie EdgeAI sprendimai yra pagrindas naujos kartos išmaniosioms programėlėms, efektyviai ir saugiai veikiančioms kraštiniuose įrenginiuose.

Kiekviena platforma turi savų privalumų: Jetson Orin Nano skirtas aparatine įranga spartinamiems kraštiniams skaičiavimams, ONNX Runtime GenAI – kelioms platformoms skirtoms mobiliosioms programėlėms kurti, Azure EdgeAI – įmonių debesijos ir kraštinių įrenginių integracijai, Windows ML – savosioms Windows programėlėms, o Foundry Local – privatumą užtikrinantiems RAG sprendimams. Kartu jos sudaro išsamią EdgeAI kūrimo ekosistemą.

[Kitas: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->