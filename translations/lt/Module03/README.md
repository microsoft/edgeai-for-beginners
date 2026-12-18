# 03 skyrius: Mažųjų kalbos modelių diegimas (SLM)

Šiame išsamiame skyriuje nagrinėjamas visas mažųjų kalbos modelių gyvavimo ciklas (SLM) diegimas: aptariami teoriniai pagrindai, praktinės įgyvendinimo strategijos ir gamybai parengti konteinerizuoti sprendimai. Skyrių sudaro trys nuoseklios dalys, vedančios skaitytojus nuo pagrindinių sąvokų iki pažangių diegimo scenarijų.

## Skyriaus struktūra ir mokymosi eiga

### **[1 dalis. Pažangus SLM mokymasis – pagrindai ir optimizavimas](./01.SLMAdvancedLearning.md)**
Pradžioje pateikiami teoriniai pagrindai, padedantys suprasti mažuosius kalbos modelius ir jų strateginę reikšmę dirbtinio intelekto diegimui įrenginiuose. Šioje dalyje aptariama:

- **Parametrų klasifikavimo sistema**: Išsamiai nagrinėjamos SLM kategorijos – nuo mikro SLM (100 mln.–1,4 mlrd. parametrų) iki vidutinio dydžio SLM (14–30 mlrd. parametrų), ypatingą dėmesį skiriant tokiems modeliams kaip Phi-4-mini-3.8B, Qwen3 serija ir Google Gemma3, taip pat kiekvieno modelių lygio aparatūros reikalavimams ir atminties poreikiams
- **Pažangūs optimizavimo metodai**: Išsamiai aptariami kvantavimo metodai, naudojant Llama.cpp, Microsoft Olive ir Apple MLX sistemas, įskaitant pažangiausią 1 bito BitNET kvantavimą, pateikiant praktinių kodo pavyzdžių, rodančių kvantavimo procesus ir našumo palyginimo rezultatus
- **Modelių gavimo strategijos**: Išsamiai analizuojamos Hugging Face ekosistemos ir Azure AI Foundry Model Catalog galimybės įmonėms skirtam SLM diegimui; pateikiami kodo pavyzdžiai, kaip programiškai atsisiųsti, patikrinti ir konvertuoti modelius
- **Kūrėjų API**: Kodo pavyzdžiai Python, C++ ir C kalbomis# parodo, kaip įkelti modelius, atlikti išvadas ir integruoti juos su populiariomis sistemomis, tokiomis kaip PyTorch, TensorFlow ir ONNX Runtime

Šioje pagrindinėje dalyje pabrėžiama pusiausvyra tarp veiklos efektyvumo, diegimo lankstumo ir ekonomiškumo, dėl kurios SLM puikiai tinka kraštinio skaičiavimo scenarijams; pateikiami praktiniai kodo pavyzdžiai, kuriuos kūrėjai gali tiesiogiai pritaikyti savo projektuose.

### **[2 dalis. Diegimas vietinėje aplinkoje – privatumą pirmiausia užtikrinantys sprendimai](./02.DeployingSLMinLocalEnv.md)**
Antroje dalyje nuo teorijos pereinama prie praktinio įgyvendinimo, daugiausia dėmesio skiriant vietinio diegimo strategijoms, kurios teikia pirmenybę duomenų suverenumui ir veiklos nepriklausomybei. Pagrindinės temos:

- **Universali Ollama platforma**: Išsamiai nagrinėjamas įvairių platformų diegimas, daugiausia dėmesio skiriant kūrėjams patogioms darbo eigoms, modelių gyvavimo ciklo valdymui ir pritaikymui naudojant Modelfiles; pateikiami išsamūs REST API integravimo pavyzdžiai ir CLI automatizavimo scenarijai
- **Microsoft Foundry Local**: Įmonėms skirti diegimo sprendimai su ONNX pagrįstu optimizavimu, Windows ML integracija ir išsamiomis saugumo funkcijomis, pateikiant C# ir Python kodo pavyzdžių, skirtų integruoti su savosiomis programomis
- **Lyginamoji analizė**: Išsamus sistemų palyginimas, apimantis techninę architektūrą, našumo charakteristikas ir naudojimo atvejų optimizavimo gaires; pateikiamas etaloninio testavimo kodas, skirtas įvertinti išvadų spartą ir atminties naudojimą skirtingoje aparatinėje įrangoje
- **API integravimas**: Pavyzdinės programos parodo, kaip kurti žiniatinklio paslaugas, pokalbių programas ir duomenų apdorojimo konvejerius naudojant vietinius SLM diegimus; pateikiami kodo pavyzdžiai su Node.js, Python Flask/FastAPI ir ASP.NET Core
- **Testavimo sistemos**: Automatizuoti modelių kokybės užtikrinimo metodai, įskaitant SLM realizacijų vienetų ir integravimo testų pavyzdžius

Šioje dalyje pateikiamos praktinės gairės organizacijoms, norinčioms įgyvendinti privatumą užtikrinančius dirbtinio intelekto sprendimus ir kartu visiškai kontroliuoti savo diegimo aplinką; taip pat pateikiami parengti naudoti kodo pavyzdžiai, kuriuos kūrėjai gali pritaikyti savo poreikiams.

### **[3 dalis. Diegimas debesijoje naudojant konteinerius – gamybinio masto sprendimai](./03.DeployingSLMinCloud.md)**
Paskutinėje dalyje pateikiamos pažangios konteinerizuoto diegimo strategijos; pagrindinis pavyzdys – Microsoft Phi-4-mini-instruct. Šioje dalyje aptariama:

- **vLLM diegimas**: Didelio našumo išvadų optimizavimas naudojant su OpenAI suderinamas API, pažangų GPU spartinimą ir gamybai skirtą konfigūraciją; pateikiami išsamūs Dockerfiles, Kubernetes manifestai ir našumo derinimo parametrai
- **Ollama konteinerių orkestravimas**: Supaprastintos diegimo darbo eigos naudojant Docker Compose, optimizuoti modelių variantai ir žiniatinklio sąsajos integravimas, taip pat CI/CD konvejerių pavyzdžiai automatizuotam diegimui ir testavimui
- **ONNX Runtime įgyvendinimas**: Kraštiniams įrenginiams optimizuotas diegimas, apimantis išsamų modelių konvertavimą, kvantavimo strategijas ir suderinamumą su įvairiomis platformomis; pateikiami išsamūs modelių optimizavimo ir diegimo kodo pavyzdžiai
- **Stebėsena ir stebimumas**: Prometheus/ir Grafana skydelių su pritaikytais SLM našumo stebėjimo rodikliais įgyvendinimas, įskaitant įspėjimų konfigūracijas ir žurnalų agregavimą
- **Apkrovos balansavimas ir mastelio keitimas**: Praktiniai horizontalaus ir vertikalaus mastelio keitimo strategijų pavyzdžiai, naudojant automatinio mastelio keitimo konfigūracijas, pagrįstas CPU/ir GPU naudojimu bei užklausų šablonais
- **Saugumo stiprinimas**: Geriausios konteinerių saugumo praktikos, įskaitant privilegijų mažinimą, tinklo politikas ir API raktų bei prieigos prie modelių kredencialų paslapčių valdymą

Kiekvienas diegimo būdas pateikiamas su išsamiais konfigūracijos pavyzdžiais, testavimo procedūromis, pasirengimo produkcinei aplinkai kontroliniais sąrašais ir infrastruktūros kaip kodo šablonais, kuriuos kūrėjai gali tiesiogiai pritaikyti savo diegimo darbo eigose.

## Svarbiausi mokymosi rezultatai

Baigę šį skyrių, skaitytojai gebės:

1. **Strategiškai pasirinkti modelį**: Suprasti parametrų ribas ir pasirinkti tinkamus SLM pagal išteklių apribojimus bei našumo reikalavimus
2. **Puikiai išmanyti optimizavimą**: Taikyti pažangius kvantavimo metodus skirtingose sistemose, kad būtų pasiekta optimali našumo ir efektyvumo pusiausvyra
3. **Lanksčiai diegti**: Atsižvelgiant į organizacijos poreikius, rinktis vietinius, privatumą užtikrinančius sprendimus arba keičiamo mastelio konteinerizuotą diegimą
4. **Užtikrinti parengtį produkcinei aplinkai**: Konfigūruoti stebėsenos, saugumo ir mastelio keitimo sistemas, skirtas įmonės lygio SLM diegimui

## Praktinis dėmesys ir realaus pasaulio taikymas

Visame skyriuje nuosekliai pabrėžiama praktinė taikymo kryptis, pateikiant:

- **Praktinius pavyzdžius**: Išsamius konfigūracijos failus, API testavimo procedūras ir diegimo scenarijus
- **Našumo palyginimą**: Išsamius išvadų spartos, atminties naudojimo ir išteklių poreikių palyginimus
- **Saugumo aspektus**: Įmonės lygio saugumo praktikas, atitikties sistemas ir duomenų apsaugos strategijas
- **Geriausią praktiką**: Gamybinėje aplinkoje patikrintas stebėsenos, mastelio keitimo ir priežiūros gaires

## Žvilgsnis į ateitį

Skyrius baigiamas įžvalgomis apie ateities tendencijas, įskaitant:

- Pažangias modelių architektūras, pasižyminčias geresniu efektyvumu
- Glaudesnę integraciją su specializuotais dirbtinio intelekto spartintuvais
- Ekosistemos raidą standartizavimo ir sąveikumo link
- Įmonių diegimo tendencijas, kurias lemia privatumo ir atitikties reikalavimai

Šis išsamus požiūris užtikrina, kad skaitytojai bus gerai pasirengę spręsti tiek dabartinius SLM diegimo iššūkius, tiek ateities technologinius pokyčius ir priimti pagrįstus sprendimus, atitinkančius konkrečius organizacijos poreikius bei apribojimus.

Skyrius yra ir praktinis vadovas, padedantis nedelsiant pradėti diegti sprendimus, ir strateginis šaltinis, skirtas ilgalaikiam dirbtinio intelekto diegimo planavimui. Jame pabrėžiama esminė pajėgumų, efektyvumo ir veiklos kokybės pusiausvyra, lemianti sėkmingą SLM diegimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->