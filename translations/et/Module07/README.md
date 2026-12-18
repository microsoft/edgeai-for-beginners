# Peatükk 07: EdgeAI näited

Ääretehisintellekt ühendab tehisintellekti servandmetöötlusega, võimaldades andmeid arukalt töödelda otse seadmetes, ilma et oleks vaja pilveühendust. Selles peatükis tutvustatakse viit erinevat EdgeAI lahendust eri platvormidel ja raamistikes, näidates tehisintellekti mudelite servas käitamise mitmekülgsust ja võimekust.

## 1. EdgeAI seadmes NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano on läbimurre kättesaadavas servatehisintellekti andmetöötluses, pakkudes kuni 67 TOPS-i tehisintellekti jõudlust kompaktses, krediitkaardi suuruses vormingus. See võimas servatehisintellekti platvorm muudab generatiivse tehisintellekti arenduse kättesaadavaks nii harrastajatele, õpilastele kui ka professionaalsetele arendajatele.

### Põhifunktsioonid
- Pakub kuni 67 TOPS-i tehisintellekti jõudlust – 1,7 korda rohkem kui eelkäija
- Tehisintellekti töötlemiseks 1024 CUDA-tuuma ja kuni 32 Tensor-tuuma
- 6-tuumaline Arm Cortex-A78AE v8.2 64-bitine protsessor, mille maksimaalne sagedus on 1,5 GHz
- Hind vaid $249, pakkudes arendajatele, õpilastele ja tegijatele kõige taskukohasemat ja kättesaadavamat platvormi

### Rakendused
Jetson Orin Nano sobib suurepäraselt tänapäevaste generatiivse tehisintellekti mudelite, sealhulgas nägemistrafode, suurte keelemudelite ja nägemis-keelemudelite käitamiseks. See on loodud spetsiaalselt GenAI kasutusjuhtudeks ning nüüd saab käitada mitut LLM-i peopessa mahtuvas seadmes. Levinud kasutusjuhtude hulka kuuluvad tehisintellektil põhinev robootika, nutidroonid, intelligentsed kaamerad ja autonoomsed servaseadmed.

**Lisateave**: [NVIDIA Jetson Orin Nano superarvuti: EdgeAI järgmine suur asi](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI mobiilirakendustes .NET MAUI ja ONNX Runtime GenAI abil

See lahendus näitab, kuidas integreerida generatiivset tehisintellekti ja suuri keelemudeleid (LLM-e) platvormideülestesse mobiilirakendustesse .NET MAUI abil (mitmeplatvormilise rakenduse kasutajaliides) ja ONNX Runtime GenAI abil. See lähenemine võimaldab .NET-i arendajatel luua keerukaid tehisintellektil põhinevaid mobiilirakendusi, mis töötavad natiivselt Androidi ja iOS-i seadmetes.

### Põhifunktsioonid
- .NET MAUI raamistikul põhinev lahendus pakub üht koodibaasi nii Androidi kui ka iOS-i rakenduste jaoks
- ONNX Runtime GenAI integratsioon võimaldab käitada generatiivse tehisintellekti mudeleid otse mobiilseadmetes
- Toetab mitmesuguseid mobiilseadmetele kohandatud riistvarakiirendeid, sealhulgas protsessorit, graafikaprotsessorit ja spetsiaalseid mobiilseid tehisintellekti protsessoreid
- ONNX Runtime'i kaudu platvormipõhised optimeerimised, näiteks CoreML iOS-i jaoks ja NNAPI Androidi jaoks
- Rakendab kogu generatiivse tehisintellekti tsükli, sealhulgas eeltöötluse ja järeltöötluse, järeldamise, logits'ite töötlemise, otsingu ja valiku ning KV-vahemälu haldamise

### Arenduse eelised
.NET MAUI lähenemine võimaldab arendajatel kasutada oma olemasolevaid C# #- ja .NET-i oskusi platvormideüleste tehisintellektirakenduste loomisel. ONNX Runtime GenAI raamistik toetab mitut mudeliarhitektuuri, sealhulgas Llama, Mistral, Phi, Gemma ja paljusid teisi. Optimeeritud ARM64 tuumad kiirendavad INT4 kvantiseeritud maatrikskorrutamist, tagades mobiilse riistvara tõhusa jõudluse ja säilitades samal ajal tuttava .NET-i arenduskogemuse.

### Kasutusjuhud
See lahendus sobib arendajatele, kes soovivad luua .NET-i tehnoloogiate abil tehisintellektil põhinevaid mobiilirakendusi, sealhulgas intelligentseid juturoboteid, pildituvastusrakendusi, keeletõlketööriistu ja isikupärastatud soovitussüsteeme, mis töötavad täielikult seadmes ning tagavad suurema privaatsuse ja võrguühenduseta kasutamise võimaluse.

**Lisateave**: [.NET MAUI ONNX Runtime GenAI näide](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI Azure'is väikeste keelemudelite mootoriga

Microsofti Azure'il põhinev EdgeAI lahendus keskendub väikeste keelemudelite (SLM-ide) tõhusale juurutamisele pilve ja serva hübriidkeskkondades. See lähenemine ühendab pilvemahukate tehisintellektiteenuste ja servas juurutamise vajadused.

### Arhitektuuri eelised
- Sujuv integreerimine Azure AI teenustega
- Käivita SLM-e/LLM-e ja multimodaalseid mudeleid seadmes ning pilves ONNX Runtime'i abil
- Optimeeritud ettevõtte mastaabis juurutamiseks
- Pidevate mudeliuuenduste ja -halduse tugi

### Kasutusjuhud
Azure'i EdgeAI lahendus sobib suurepäraselt olukordadesse, kus on vaja ettevõtte tasemel tehisintellekti juurutamist koos pilvepõhiste haldusvõimalustega. Nende hulka kuuluvad intelligentne dokumenditöötlus, reaalajas analüütika ja hübriidsed tehisintellekti töövood, mis kasutavad nii pilve kui ka servandmetöötluse ressursse.

**Lisateave**: [Azure EdgeAI SLM-i mootor](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI Windows ML-iga](./windowdeveloper.md)

Windows ML on Microsofti tipptasemel käituskeskkond, mis on optimeeritud mudelite kiireks järeldamiseks seadmes ja lihtsustatud juurutamiseks ning on Windows AI Foundry alus. See platvorm võimaldab arendajatel luua tehisintellektil põhinevaid Windowsi rakendusi, mis kasutavad ära arvuti kogu riistvara potentsiaali.

### Platvormi võimalused
- Töötab kõigis Windows 11 arvutites, kus on versioon 24H2 (järk 26100) või uuem
- Töötab kõigil x64- ja ARM64-arvutitel, isegi neil, millel pole NPU-d ega GPU-d
- Võimaldab arendajatel tuua kaasa oma mudelid ja juurutada need tõhusalt kogu kiibitootjate ökosüsteemis, sh AMD, Intel, NVIDIA ja Qualcommi protsessorites, graafikaprotsessorites ning NPU-des
- Taristupõhiseid API-sid kasutades ei pea arendajad enam eri kiipidele suunamiseks oma rakendusest mitut versiooni looma

### Arendaja eelised
Windows ML võtab riistvara ja käituskeskkonna pakkujate abstraktsiooni enda peale, nii et saate keskenduda koodi kirjutamisele. Lisaks uuendatakse Windows ML-i automaatselt, et toetada uusimaid NPU-sid, GPU-sid ja protsessoreid kohe, kui need saadavale tulevad. Platvorm pakub ühtset raamistikku tehisintellekti arendamiseks mitmekesises Windowsi riistvaraökosüsteemis.

**Lisateave**: 
- [Windows ML-i ülevaade](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windowsi EdgeAI arendusjuhend](./windowdeveloper.md) – põhjalik juhend Windowsi servatehisintellekti arendamiseks

## [5. EdgeAI Foundry Locali rakendustega](./foundrylocal.md)

Foundry Local võimaldab Windowsi ja Maci arendajatel luua otsinguga täiendatud genereerimise (RAG) rakendusi, mis kasutavad .NET-is kohalikke ressursse ning ühendavad kohalikud keelemudelid semantilise otsingu võimalustega. See lähenemine pakub privaatsusele keskenduvaid tehisintellektilahendusi, mis töötavad täielikult kohalikus taristus.

### Tehniline arhitektuur
- Ühendab Phi keelemudeli, kohalikud vektorrepresentatsioonid ja Semantic Kerneli, et luua RAG-stsenaarium
- Kasutab vektorrepresentatsioonidena (massiive) ujukomaarvudest, mis esindavad sisu ja selle semantilist tähendust
- Semantic Kernel toimib peamise orkestreerijana, ühendades Phi ja Smart Componentsi sujuva RAG-konveieri loomiseks
- Kohalike vektorandmebaaside, sealhulgas SQLite'i ja Qdranti tugi

### Rakendamise eelised
RAG ehk otsinguga täiendatud genereerimine on lihtsalt keerukas viis öelda: „otsi midagi üles ja lisa see viipa“. See kohalik lahendus tagab andmete privaatsuse, pakkudes samal ajal intelligentseid vastuseid, mis põhinevad kohandatud teadmistebaasidel. See lähenemine on eriti kasulik ettevõtetes, kus on vaja tagada andmete suveräänsus ja töötada võrguühenduseta.

**Lisateave**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Locali RAG-näited](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local pakub ONNX Runtime'i toel OpenAI-ga ühilduvat REST-serverit mudelite kohalikuks käitamiseks Windowsis. Allpool on lühike kontrollitud kokkuvõte; täielikku teavet leiate ametlikust dokumentatsioonist.

- Alustamine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektuur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI viitedokumentatsioon: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Windowsi täielik juhend selles hoidlas: [foundrylocal.md](./foundrylocal.md)

Installimine või täiendamine Windowsis (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Tutvu CLI kategooriatega:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Käivita mudel ja leia dünaamiline lõpp-punkt:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Windowsi Foundry Local v2.5.0 näites `qwen3-0.6b` on CLI alias. Mudelite ja variantide saadavus võib sõltuda sihtseadmest; vaata [Foundry Locali juhendit](./foundrylocal.md) kataloogi üksikasjade kohta.

Kiire REST-kontroll mudelite loetlemiseks (asenda PORT olekuteabest saadud väärtusega):
```cmd
curl -s http://localhost:PORT/v1/models
```

Näpunäited:
- SDK integreerimine: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kasuta enda mudelit (kompileeri): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windowsi EdgeAI arendusressursid

Spetsiaalselt Windowsi platvormile suunatud arendajatele oleme koostanud põhjaliku juhendi, mis käsitleb kogu Windowsi EdgeAI ökosüsteemi. See ressurss annab üksikasjalikku teavet Windows AI Foundry kohta, sealhulgas API-de, tööriistade ja Windowsi EdgeAI arenduse parimate tavade kohta.

### Windows AI Foundry platvorm
Windows AI Foundry platvorm pakub põhjalikku tööriistade ja API-de komplekti, mis on loodud spetsiaalselt Windowsi seadmete servatehisintellekti arendamiseks. See hõlmab NPU-kiirendusega riistvara erituge, Windows ML-i integratsiooni ja platvormipõhiseid optimeerimisvõtteid.

**Põhjalik juhend**: [Windowsi EdgeAI arendusjuhend](./windowdeveloper.md)

Juhend käsitleb järgmist:
- Windows AI Foundry platvormi ülevaade ja komponendid
- Phi Silica API tõhusaks järeldamiseks NPU-riistvaral
- Arvutinägemise API-d pilditöötluseks ja OCR-iks
- Windows ML-i käituskeskkonna integreerimine ja optimeerimine
- Foundry Locali CLI kohalikuks arenduseks ja testimiseks
- Windowsi seadmete riistvara optimeerimise strateegiad
- Praktilised rakendusnäited ja parimad tavad

### [AI Toolkit servatehisintellekti arendamiseks](./aitoolkit.md)
Visual Studio Code'i kasutavatele arendajatele pakub AI Toolkiti laiendus terviklikku arenduskeskkonda, mis on loodud spetsiaalselt servatehisintellekti rakenduste loomiseks, testimiseks ja juurutamiseks. See tööriistakomplekt muudab kogu servatehisintellekti arenduse töövoo VS Code'is sujuvamaks.

**Arendusjuhend**: [AI Toolkit servatehisintellekti arendamiseks](./aitoolkit.md)

AI Toolkiti juhend käsitleb järgmist:
- Servas juurutatavate mudelite avastamine ja valimine
- Kohaliku testimise ja optimeerimise töövood
- ONNX-i ja Ollama integratsioon servamudelite jaoks
- Mudelite teisendamise ja kvantimise meetodid
- Agentide arendamine servastsenaariumide jaoks
- Jõudluse hindamine ja jälgimine
- Juurutamise ettevalmistamine ja parimad tavad

## Kokkuvõte

Need viis EdgeAI lahendust näitavad tänapäevaste servatehisintellekti lahenduste küpsust ja mitmekesisust. Riistvarakiirendusega servaseadmetest, nagu Jetson Orin Nano, kuni tarkvararaamistikeni, nagu ONNX Runtime GenAI ja Windows ML, on arendajatel intelligentsete rakenduste servas juurutamiseks enneolematult palju valikuvõimalusi. 

Kõiki neid platvorme ühendab tehisintellekti võimaluste kättesaadavamaks muutmine, mis võimaldab eri oskustasemega arendajatel kasutada keerukaid masinõppelahendusi väga erinevateks otstarveteks. Olgu tegemist mobiilirakenduste, töölauarakenduste või manussüsteemide loomisega – need EdgeAI lahendused pakuvad alust intelligentsete rakenduste järgmisele põlvkonnale, mis töötavad servas tõhusalt ja privaatselt.

Igal platvormil on oma eelised: Jetson Orin Nano riistvarakiirendusega servandmetöötluseks, ONNX Runtime GenAI platvormideüleseks mobiiliarenduseks, Azure EdgeAI ettevõtte pilve- ja servalahenduste integreerimiseks, Windows ML Windowsi natiivrakenduste jaoks ning Foundry Local privaatsusele keskenduvate RAG-rakenduste jaoks. Koos moodustavad need tervikliku EdgeAI arenduse ökosüsteemi.

[Järgmine: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->