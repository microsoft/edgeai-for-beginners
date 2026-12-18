# Peatükk 04: mudelivormingu teisendamine ja kvantimine – peatüki ülevaade

EdgeAI esiletõus on muutnud mudelivormingu teisendamise ja kvantimise hädavajalikuks tehnoloogiaks, mis võimaldab ressursipiirangutega seadmetes kasutada keerukaid masinõppevõimalusi. See põhjalik peatükk annab täieliku juhendi servseadmetes juurutatavate mudelite mõistmiseks, rakendamiseks ja optimeerimiseks.

## 📚 Peatüki ülesehitus ja õpiteekond

Peatükk on jaotatud seitsmeks järk-järguliseks osaks, millest igaüks tugineb eelnevale ning loob tervikliku arusaama servandmetöötluse mudelite optimeerimisest:

---

## [1. jaotis: mudelivormingu teisendamise ja kvantimise alused](./01.Introduce.md)

### 🎯 Ülevaade
Selles sissejuhatavas jaotises luuakse teoreetiline raamistik mudelite optimeerimiseks servandmetöötluse keskkondades. Käsitletakse kvantimise täpsusastmeid 1-bitist 8-bitiseni ning peamisi vormingu teisendamise strateegiaid.

**Põhiteemad:**
- Täpsusastmete klassifitseerimise raamistik (üliväike, väike ja keskmine täpsus)
- GGUF- ja ONNX-vormingu eelised ja kasutusjuhud
- Kvantimise eelised töö tõhususe ja juurutamise paindlikkuse jaoks
- Jõudlusnäitajad ja mälukasutuse võrdlused

**Õpiväljundid:**
- Kvantimise täpsusastmete ja klassifikatsioonide mõistmine
- Sobivate vormingu teisendamise meetodite valimine
- Servseadmetes juurutamise täiustatud optimeerimisstrateegiate tundmaõppimine

---

## [2. jaotis: Llama.cpp rakendamise juhend](./02.Llamacpp.md)

### 🎯 Ülevaade
Põhjalik juhend Llama.cpp rakendamiseks. See võimas C++ raamistik võimaldab suuri keelemudeleid tõhusalt järeldada ning seda saab vähese seadistusega kasutada mitmesugustes riistvarakonfiguratsioonides.

**Põhiteemad:**
- Paigaldamine Windowsi, macOS-i ja Linuxi platvormidele
- GGUF-vormingusse teisendamine ja eri kvantimistasemed (Q2_K kuni Q8_0)
- Riistvarakiirendus CUDA, Metali, OpenCL-i ja Vulkaniga
- Pythoni integratsioon ja tootmiskeskkonnas juurutamise strateegiad

**Õpiväljundid:**
- Platvormideülese paigalduse ja lähtekoodist ehitamise valdamine
- Mudelite kvantimise ja optimeerimise meetodite rakendamine
- Mudelite juurutamine serverirežiimis koos REST API integratsiooniga

---

## [3. jaotis: Microsoft Olive'i optimeerimiskomplekt](./03.MicrosoftOlive.md)

### 🎯 Ülevaade
Tutvumine Microsoft Olive'iga – riistvarateadliku mudelite optimeerimise tööriistakomplektiga, milles on üle 40 sisseehitatud optimeerimiskomponendi ning mis on loodud mudelite ettevõttekeskkonna tasemel juurutamiseks mitmesugustel riistvaraplatvormidel.

**Põhiteemad:**
- Automaatse optimeerimise funktsioonid dünaamilise ja staatilise kvantimisega
- Riistvarateadlik optimeerimine juurutamiseks CPU-le, GPU-le ja NPU-le
- Populaarsete mudelite tugi (Llama, Phi, Qwen, Gemma) kohe kasutusvalmis
- Ettevõttelahenduste integreerimine Azure ML-i ja tootmistöövoogudega

**Õpiväljundid:**
- Automaatse optimeerimise rakendamine eri mudeliarhitektuuridele
- Platvormideüleste juurutusstrateegiate rakendamine
- Ettevõttekasutuseks sobivate optimeerimistorustike loomine

---

## [4. jaotis: OpenVINO tööriistakomplekti optimeerimiskomplekt](./04.openvino.md)

### 🎯 Ülevaade
Põhjalik tutvustus Inteli OpenVINO tööriistakomplektiga – avatud lähtekoodiga platvormiga, mille abil saab juurutada suure jõudlusega tehisintellektilahendusi pilves, kohapeal ja servseadmetes ning kasutada täiustatud närvivõrkude tihendamise raamistikku (NNCF) võimalustega.

**Põhiteemad:**
- Platvormideülene juurutamine riistvarakiirendusega (CPU, GPU, VPU, tehisintellekti kiirendid)
- Närvivõrkude tihendamise raamistik (NNCF) täiustatud kvantimiseks ja kärpimiseks
- OpenVINO GenAI suurte keelemudelite optimeerimiseks ja juurutamiseks
- Ettevõttetaseme mudeliserveri võimalused ja skaleeritavad juurutusstrateegiad

**Õpiväljundid:**
- OpenVINO mudelite teisendamise ja optimeerimise töövoogude valdamine
- Täiustatud kvantimismeetodite rakendamine NNCF-iga
- Optimeeritud mudelite juurutamine eri riistvaraplatvormidel Model Serveriga

---

## [5. jaotis: põhjalik tutvumine Apple MLX-i raamistikuga](./05.AppleMLX.md)

### 🎯 Ülevaade
Põhjalik ülevaade Apple MLX-ist – uuenduslikust raamistikust, mis on loodud spetsiaalselt tõhusaks masinõppeks Apple Siliconil, keskendudes suurte keelemudelite võimalustele ja kohalikule juurutamisele.

**Põhiteemad:**
- Ühtse mälustruktuuri eelised ja Metal Performance Shaders
- LLaMA, Mistrali, Phi-3, Qweni ja Code Llama mudelite tugi
- LoRA peenhäälestus mudelite tõhusaks kohandamiseks
- Hugging Face'i integratsioon ja kvantimise tugi (4- ja 8-bitine)

**Õpiväljundid:**
- Apple Siliconi optimeerimise valdamine suurte keelemudelite juurutamiseks
- Peenhäälestuse ja mudelite kohandamise meetodite rakendamine
- Täiustatud privaatsusfunktsioonidega ettevõtete tehisintellektirakenduste loomine

---

## [6. jaotis: servatehisintellekti arendustöövoo süntees](./06.workflow-synthesis.md)

### 🎯 Ülevaade
Kõigi optimeerimisraamistike põhjalik süntees ühtseteks töövoogudeks, otsustusmaatriksiteks ja headeks tavadeks, et juurutada tootmisvalmis servatehisintellekti eri platvormidel ja kasutusjuhtudel, sealhulgas mobiilis, lauaarvutites ja pilves.

**Põhiteemad:**
- Ühtne töövooarhitektuur, mis ühendab mitu optimeerimisraamistikku
- Raamistiku valimise otsustuspuud ja jõudluse kompromisside analüüs
- Tootmiskasutuseks valmisoleku valideerimine ja terviklikud juurutusstrateegiad
- Tulevikukindluse tagamise strateegiad uue riistvara ja mudeliarhitektuuride jaoks

**Õpiväljundid:**
- Nõuetest ja piirangutest lähtuva süsteemse raamistikuvaliku valdamine
- Tootmistasemel servatehisintellekti torustike rakendamine koos tervikliku seirega
- Kohandatavate töövoogude kavandamine, mis arenevad koos uute tehnoloogiate ja nõuetega

---

## [7. jaotis: Qualcomm QNN-i optimeerimiskomplekt](./07.QualcommQNN.md)

### 🎯 Ülevaade
Põhjalik tutvumine Qualcomm QNN-iga (Qualcommi närvivõrk), ühtne tehisintellekti järeldusraamistik, mis kasutab Qualcommi heterogeenset arvutusarhitektuuri, sealhulgas Hexagon NPU-d, Adreno GPU-d ja Kryo CPU-d, et tagada mobiili- ja servaseadmetes suur jõudlus ning energiatõhusus.

**Põhiteemad:**
- Heterogeenne arvutus, mis võimaldab ühtset juurdepääsu NPU-le, GPU-le ja CPU-le
- Snapdragoni platvormide riistvarateadlik optimeerimine koos nutika töökoormuse jaotamisega
- Täiustatud kvantimismeetodid (INT8, INT16, segatäpsus) mobiilseadmetes juurutamiseks
- Energiasäästlik järeldamine, mis on optimeeritud akutoitel seadmetele ja reaalajas rakendustele

**Õpiväljundid:**
- Qualcommi riistvarakiirenduse valdamine tehisintellekti mobiilseks juurutamiseks
- Servandmetöötluse energiasäästlike optimeerimisstrateegiate rakendamine
- Tootmisvalmis mudelite juurutamine kogu Qualcommi ökosüsteemis optimaalse jõudlusega

---

## 🎯 Peatüki õpiväljundid

Selle põhjaliku peatüki läbimise järel omandavad lugejad järgmised teadmised ja oskused:

### **Tehniline meisterlikkus**
- Kvantimise täpsusastmete ja praktiliste rakenduste põhjalik mõistmine
- Praktiline kogemus mitme optimeerimisraamistikuga
- Servandmetöötluse keskkondades juurutamise oskused

### **Strateegiline arusaam**
- Oskus valida riistvarateadlikke optimeerimisvõimalusi
- Teadlik otsustamine jõudlusega seotud kompromisside üle
- Ettevõttekasutuseks sobivad juurutus- ja seirestrateegiad

### **Jõudlusnäitajad**

| Raamistik | Kvantimine | Mälukasutus | Kiiruse kasv | Kasutusjuht |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Platvormideülene juurutamine |
| Olive | INT4 | 60–75% vähenemine | 2–6x | Ettevõtte töövood |
| OpenVINO | INT8/INT4 | 50–75% vähenemine | 2–5x | Inteli riistvara optimeerimine |
| QNN | INT8/INT4 | 50–80% vähenemine | 5–15x | Qualcommi mobiilseadmed/servseadmed |
| MLX | 4-bitine | ~4 GB | 2–4x | Apple Siliconi optimeerimine |

## 🚀 Järgmised sammud ja täiustatud rakendused

- [Valikuline praktikum: käivitage kvanditud keelemudeleid seadmel NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Käivitage llama.cpp abil ARM64 CPU-l kvanditud GGUF-mudel ja proovige
  eraldi ONNX-i võrdlustesti CPU ja Neutroni teenusepakkuja sätetega.

See peatükk annab täieliku aluse järgmisteks tegevusteks:
- Kohandatud mudelite arendamine kindlate valdkondade jaoks
- Servatehisintellekti optimeerimise uurimine
- Äriliste tehisintellektirakenduste arendamine
- Suuremahuliste servatehisintellekti lahenduste juurutamine ettevõtetes

Nendes seitsmes jaotises omandatud teadmised annavad tervikliku tööriistakomplekti servatehisintellekti mudelite optimeerimise ja juurutamise kiiresti areneval maastikul orienteerumiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->