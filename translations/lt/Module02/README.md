# 02 skyrius. Mažųjų kalbos modelių pagrindai 

Šiame išsamiame įvadiniame skyriuje nuodugniai nagrinėjami mažieji kalbos modeliai (SLM), aptariami teoriniai principai, praktinio įgyvendinimo strategijos ir parengti diegimo į gamybinę aplinką sprendimai. Skyriuje pateikiamos esminės žinios, padedančios suprasti šiuolaikines efektyvias DI architektūras ir jų strateginį diegimą įvairiose skaičiavimo aplinkose.

## Skyriaus struktūra ir nuoseklaus mokymosi sistema

### **[1 skyrius. „Microsoft Phi“ modelių šeimos pagrindai](./01.PhiFamily.md)**
Pradiniame skyriuje pristatoma novatoriška „Microsoft“ modelių šeima „Phi“ ir parodoma, kaip kompaktiški, efektyvūs modeliai pasiekia įspūdingų rezultatų, kartu gerokai sumažindami skaičiavimo poreikius. Šiame įvadiniame skyriuje aptariama:

- **Dizaino filosofijos raida**: Išsami „Microsoft“ modelių šeimos „Phi“ raidos nuo „Phi-1“ iki „Phi-4“ apžvalga, pabrėžiant novatorišką mokymo metodiką, pagrįstą „vadovėlio kokybės“ duomenimis, ir išvadų generavimo mastelio didinimą
- **Efektyvumas – svarbiausias prioritetas**: Išsami parametrų efektyvumo optimizavimo, multimodalinės integracijos galimybių ir procesoriams, grafinėms plokštėms bei kraštiniams įrenginiams skirtų optimizacijų analizė
- **Specializuotos galimybės**: Nuodugni „Phi“ modelių variantų apžvalga ir atskiras „Phi Silica“ bei jos palaikomos „Windows“ API pristatymas

Šiame skyriuje įtvirtinamas esminis principas: dėl novatoriškų mokymo metodikų ir architektūros optimizavimo modelių efektyvumas gali derėti su jų galimybėmis.

### **[2 skyrius. „Qwen“ modelių šeimos pagrindai](./02.QwenFamily.md)**
Antrajame skyriuje pristatoma „Alibaba“ modelių šeima „Qwen“ ir įvairūs galimi jos svoriai. Prieš naudodami ar platindami konkretų modelio variantą, patikrinkite jo licenciją. Pagrindinės temos:

- **Modelių šeimos apžvalga**: Pasirinktų „Qwen“ kartų ir dokumentuotų jų galimybių pristatymas
- **Pažangi samprotavimo architektūra**: Išsamiai aptariamos novatoriškos „Qwen3“ „mąstymo režimo“ galimybės, mišriųjų ekspertų modelio realizacijos ir specializuoti programavimo variantai („Qwen-Coder“) ir matematika („Qwen-Math“)
- **Lankstūs diegimo pasirinkimai**: Nuodugni parametrų diapazono nuo 0.5B iki 235B analizė, apimanti diegimo scenarijus nuo mobiliųjų įrenginių iki įmonių klasterių

Šiame skyriuje pabrėžiama modelio pasirinkimo ir diegimo galimybių svarba, taip pat būtinybė patikrinti kiekvieno varianto modelio kortelę ir licenciją.

### **[3 skyrius. „Gemma“ modelių šeimos pagrindai](./03.GemmaFamily.md)**
Trečiajame skyriuje pristatomi „Google“ atviro svorių modeliai „Gemma“, kuriems taikomos „Google Gemma“ sąlygos. Skyriuje aptariama:

- **Moksliniais tyrimais grįstos inovacijos**: Išsami „Gemma 3“ ir „Gemma 3n“ architektūrų apžvalga, pristatanti proveržį žyminčius kiekvieno sluoksnio įterpinius (PLE) technologija ir optimizavimo strategijos, kurių pagrindinis prioritetas – mobilieji įrenginiai
- **Multimodalinės galimybės**: Išsamiai nagrinėjama vaizdo ir kalbos integracija, garso apdorojimo galimybės bei funkcijų iškvietimo funkcijos, leidžiančios kurti visapusiškus DI sprendimus
- **Mobiliesiems įrenginiams skirti modeliai**: „Gemma 3n“ variantų apžvalga ir priminimas patikrinti konkrečiai vykdymo aplinkai taikomus atminties reikalavimus

Šiame skyriuje parodoma, kaip pažangiausių mokslinių tyrimų rezultatus galima paversti praktiškais ir prieinamais DI sprendimais, leidžiančiais kurti naujų kategorijų programas.

### **[4 skyrius. „BitNET“ modelių šeimos pagrindai](./04.BitNETFamily.md)**
Ketvirtajame skyriuje pristatomas revoliucinis „Microsoft“ požiūris į 1 bito kvantavimą, žymintis itin efektyvaus DI diegimo priešakines pozicijas. Šiame pažangiame skyriuje aptariama:

- **Revoliucinis kvantavimas**: Išsami 1,58 bito kvantavimo, naudojant trijų reikšmių svorius, apžvalga {-1, 0, +1}, leidžianti pasiekti nuo 1,37 iki 6,17 karto didesnę spartą ir 55–82 % sumažinti energijos sąnaudas
- **Optimizuota išvadų generavimo sistema**: Išsamiai aptariamas „bitnet.cpp“ įgyvendinimas, įskaitant [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), specializuotus branduolius ir įvairioms platformoms skirtas optimizacijas, užtikrinančias precedento neturintį efektyvumo padidėjimą
- **Tvaraus DI lyderystė**: Nuodugni aplinkosauginės naudos, prieinamesnio diegimo galimybių ir dėl itin didelio efektyvumo atsirandančių naujų taikymo scenarijų analizė

Šiame skyriuje parodoma, kaip revoliuciniai kvantavimo metodai gali smarkiai padidinti DI efektyvumą, išlaikant konkurencingą našumą.

### **[5 skyrius. „Microsoft Mu“ modelio pagrindai](./05.mumodel.md)**
Penktajame skyriuje nagrinėjamas novatoriškas „Microsoft“ modelis „Mu“, specialiai sukurtas diegti „Windows“ įrenginiuose. Šiame specializuotame skyriuje aptariama:

- **Architektūra, kurios prioritetas – įrenginys**: Išsami specializuoto „Microsoft“ modelio, integruoto į „Windows 11“ įrenginius ir veikiančio pačiame įrenginyje, apžvalga
- **Sistemos integracija**: Išsami giliosios integracijos į „Windows 11“ analizė, parodanti, kaip DI gali pagerinti sistemos funkcijas, kai įgyvendinamas kaip savoji funkcija
- **Privatumą saugantis dizainas**: Nuodugni veikimo neprisijungus, vietinio apdorojimo ir privatumą pirmiausia užtikrinančios architektūros, saugančios naudotojų duomenis įrenginyje, apžvalga

Šiame skyriuje pristatomas „Phi Silica“ kūrimas „Windows“ aplinkai. Prieinamumas ir spartinimas priklauso nuo palaikomos „Windows“ versijos ir įrenginio; prieš pasirinkdami diegimo aplinką, susipažinkite su oficialia dokumentacija.

### **[6 skyrius. „Phi Silica“ pagrindai](./06.phisilica.md)**
Baigiamajame skyriuje pristatomas „Microsoft Phi Silica“ – modelis, veikiantis palaikomuose įrenginiuose ir pasiekiamas per „Windows AI“ API. Skyriuje aptariama:

- **Įrenginių palaikymas**: Kaip patikrinti dabartinius „Windows“ ir aparatinės įrangos reikalavimus
- **Našumas**: Kodėl matavimų rezultatai priklauso nuo įrenginio, užduoties ir to, ar išvadoms generuoti naudojamas NPU, ar GPU
- **Integracija kūrėjams**: Nuorodos į palaikomą „Windows AI“ API ir naujausius jos pavyzdžius

Šiame skyriuje pateikiamos nuorodos į aktualią „Windows“ dokumentaciją, o ne daroma prielaida, kad sparta, energijos sąnaudos ar API galimybės yra nekintamos.

## Išsamūs mokymosi rezultatai

Baigę šį įvadinį skyrių, skaitytojai puikiai išmanys:

1. **Architektūros supratimas**: Išsamiai supras skirtingas SLM dizaino filosofijas ir jų reikšmę diegimo scenarijams
2. **Našumo ir efektyvumo pusiausvyra**: Gebės strategiškai pasirinkti tinkamas modelių architektūras, atsižvelgdami į skaičiavimo apribojimus ir našumo reikalavimus
3. **Diegimo lankstumas**: Gebės palyginti „Phi“, „Qwen“, „Gemma“, „BitNet“ ir „μModel“ modelių šeimų galimybes, aparatinės įrangos reikalavimus ir licencijų sąlygas
4. **Pasirengimas ateičiai**: Įžvalgos apie naujas efektyvių DI architektūrų tendencijas ir jų reikšmę naujos kartos diegimo strategijoms

## Praktinio įgyvendinimo akcentai

Visame skyriuje daug dėmesio skiriama praktiniams aspektams, pateikiant:

- **Išsamius kodo pavyzdžius**: Kiekvienos modelių šeimos paruoštus diegti gamybinėje aplinkoje pavyzdžius, įskaitant koregavimo procedūras, optimizavimo strategijas ir diegimo konfigūracijas
- **Išsamų lyginamąjį našumo vertinimą**: Išsamius skirtingų modelių architektūrų našumo palyginimus, įskaitant efektyvumo rodiklius, galimybių vertinimus ir naudojimo atvejų optimizavimą
- **Įmonių saugumas**: Gamybinei aplinkai skirti saugumo sprendimai, stebėsenos strategijos ir patikimo diegimo geriausios praktikos
- **Integracija su sistemomis**: Praktinės integravimo su populiariomis sistemomis, įskaitant „Hugging Face Transformers“, „vLLM“, „ONNX Runtime“ ir specializuotus optimizavimo įrankius, gairės

## Strateginis technologijų veiksmų planas

Skyrius baigiamas perspektyvine šių sričių analize:

- **Architektūros raida**: Naujos efektyvaus modelių projektavimo ir optimizavimo tendencijos
- **Aparatinės įrangos integracija**: Specializuotų DI spartintuvų pažanga ir jos poveikis diegimo strategijoms
- **Ekosistemos plėtra**: Standartizavimo pastangos ir skirtingų modelių šeimų sąveikumo tobulinimas
- **Diegimas įmonėse**: Strateginiai aspektai, į kuriuos reikia atsižvelgti planuojant organizacijos DI diegimą

## Realaus pasaulio taikymo scenarijai

Kiekviename skyriuje išsamiai aptariami praktiniai taikymo būdai:

- **Mobilieji ir kraštiniai skaičiavimai**: Optimizuotos diegimo strategijos ribotų išteklių aplinkoms
- **Įmonių taikomosios programos**: Keičiami verslo analitikos, automatizavimo ir klientų aptarnavimo sprendimai
- **Švietimo technologijos**: Prieinamas DI personalizuotam mokymuisi ir turinio generavimui
- **Diegimas visame pasaulyje**: Daugiakalbės ir tarpkultūrinės DI taikomosios programos

## Techninės kompetencijos standartai

Skyriuje pabrėžiamas įgyvendinimas, parengtas naudoti gamybinėje aplinkoje, pasitelkiant:

- **Optimizavimo įvaldymas**: Pažangūs kvantavimo metodai, išvadų generavimo optimizavimas ir išteklių valdymas
- **Našumo stebėsena**: Išsamus rodiklių rinkimas, perspėjimo sistemos ir našumo analizė
- **Saugumo įgyvendinimas**: Įmonės lygio saugumo priemonės, privatumo apsauga ir atitikties sistemos
- **Mastelio planavimas**: Horizontaliojo ir vertikaliojo mastelio didinimo strategijos augantiems skaičiavimo poreikiams patenkinti

Šis įvadinis skyrius yra būtina sąlyga norint išmokti pažangių SLM diegimo strategijų; jame suteikiamos sėkmingam įgyvendinimui reikalingos teorinės žinios ir praktiniai gebėjimai. Išsamiai aptarus temas, skaitytojai galės pagrįstai priimti architektūrinius sprendimus ir įgyvendinti patikimus, efektyvius DI sprendimus, atitinkančius konkrečius organizacijos poreikius ir padedančius pasirengti būsimiems technologijų pokyčiams.

Šiame skyriuje sujungiami pažangiausi DI tyrimai ir praktinio diegimo realijos, pabrėžiant, kad šiuolaikinės SLM architektūros gali užtikrinti išskirtinį našumą, kartu išlaikydamos veiklos efektyvumą, ekonomiškumą ir aplinkos tvarumą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->