# EdgeAI algajatele: õpiteed ja õppekava

Kursus sisaldab sissejuhatust ja mooduleid 01–08. Kasuta allpool toodud õpiteid, et
valida eesmärkidega sobiv järjestus, seejärel vali seotud harjutused ja
näidised.

Repositoorium ei määra üht kontrollitud kogukestust. Moodulis 08 on loetletud
jaotiste hinnangulised ajad, kuid mõnes jaotises kasutatakse samu näidiseid uuesti. Käsitle neid
hinnanguid juhisena iga jaotise kohta, mitte ainulaadse, algusest lõpuni läbitava
kursuse läbimiseks vajaliku ajana.

## Sissejuhatus

Tere tulemast EdgeAI algajate õppejuhendisse! See dokument aitab sul kursuse materjalides tõhusalt orienteeruda ja õppimiskogemusest maksimumi võtta. See sisaldab struktureeritud õpiteid, soovituslikke õppekavasid, peamiste mõistete kokkuvõtteid ja täiendavaid materjale, mis aitavad sul Edge AI tehnoloogiatest paremini aru saada.

Kasuta seda juhendit õpingute kavandamiseks, mitte kindla kestusega kursusena. Vajalik
aeg sõltub sellest, millised moodulid, valikulised näidised ja harjutused sa
läbid.

## Kursuse ülevaade

Kursus algab sissejuhatusega, millele järgneb kaheksa moodulit:

0. **EdgeAI sissejuhatus** - Alused ja konteksti loomine, valdkonna rakendused ning õpieesmärgid
1. **EdgeAI alused ja ümberkujundamine** - Põhimõistete ja tehnoloogilise ülemineku mõistmine
2. **Väikeste keelemudelite alused** - Tutvumine eri SLM-perekondade ja nende arhitektuuridega
3. **Väikeste keelemudelite juurutamine** - Praktiliste juurutusstrateegiate rakendamine
4. **Mudelivormingu teisendamine ja kvantimine** - Täiustatud optimeerimine kuue raamistikuga, sealhulgas OpenVINO
5. **SLMOps – väikeste keelemudelite haldus** - Tootmistsükli haldamine ja juurutamine
6. **SLM-agentpõhised süsteemid** - Tehisintellekti agendid, funktsioonikutse ja Model Context Protocol
7. **EdgeAI rakendusnäited** - AI Toolkit, Windowsi arendus ja platvormipõhised teostused
8. **Microsoft Foundry Local – terviklik arendaja tööriistakomplekt** - Kohalik arendus hübriidse Azure’i integratsiooniga (Moodul 08)

## Kuidas seda õppejuhendit kasutada

- **Järkjärguline õppimine**: Kõige sidusama õpikogemuse saamiseks läbi moodulid järjest
- **Teadmiste kontrollpunktid**: Kasuta pärast iga jaotist enesehindamise küsimusi
- **Praktiline harjutamine**: Teoreetiliste mõistete kinnistamiseks tee soovitatud harjutused
- **Täiendavad materjalid**: Tutvu lisamaterjalidega teemadel, mis sind kõige rohkem huvitavad

## Soovitused õppekava koostamiseks

### Intensiivne õpitee

Läbi sissejuhatus ja moodulid 01–08 järjest. Keskendu iga mooduli
õpieesmärkidele, seejärel vali oma
kogemuse ja olemasoleva keskkonnaga sobivad harjutused.

### Osakoormusega õpitee

| Õppeplokk | Fookus |
|-------------|-------|
| 1 | Moodulid 01–02: Edge AI alused ja SLM-mudeliperekonnad |
| 2 | Moodulid 03–04: kohalik ja pilvepõhine juurutamine ning mudelite optimeerimine |
| 3 | Moodulid 05–07: SLMOps, tehisintellekti agendid ja platvormide rakendamine |
| 4 | Moodul 08: Foundry Locali näidised ja valikulised edasijõudnute teemad |

## Moodul 0: EdgeAI sissejuhatus

### Peamised õpieesmärgid

- Mõista, mis on Edge AI ja miks see on tänapäeva tehnoloogiamaastikul oluline
- Tuvasta peamised valdkonnad, mida Edge AI muudab, ja nende konkreetsed kasutusjuhtumid
- Mõista väikeste keelemudelite eeliseid (SLM-id) servas juurutamisel
- Sea kogu kursuse jaoks selged õpieesmärgid ja oodatavad tulemused
- Tunne Edge AI valdkonna karjäärivõimalusi ja oskuste nõudeid

### Õppe fookusvaldkonnad

#### Jaotis 1: Edge AI paradigma ja määratlus
- **Olulised mõisted**: 
  - Edge AI ja traditsiooniline pilvepõhine tehisintellekti töötlemine
  - Riistvara, mudelite optimeerimise ja ärivajaduste koondumine
  - Tehisintellekti reaalajas, privaatsust tagav ja kulutõhus juurutamine

#### Jaotis 2: Valdkondlikud rakendused
- **Olulised mõisted**: 
  - Tootmine ja tööstus 4.0: ennustav hooldus ja kvaliteedikontroll
  - Tervishoid: diagnostiline kuvamine ja patsientide jälgimine
  - Autonoomsed süsteemid: isejuhtivad sõidukid ja transport
  - Nutikad linnad: liikluskorraldus ja avalik turvalisus
  - Tarbijatehnoloogia: nutitelefonid, kantavad seadmed ja nutikodud

#### Jaotis 3: Väikeste keelemudelite alused
- **Olulised mõisted**: 
  - SLM-ide omadused ja jõudluse võrdlus
  - Parameetritõhususe ja võimekuse kompromissid
  - Servas juurutamise piirangud ja optimeerimisstrateegiad

#### Jaotis 4: Õppimise raamistik ja karjääritee
- **Olulised mõisted**: 
  - Kursuse ülesehitus ja järkjärgulise meisterlikkuse saavutamise lähenemine
  - Tehnilised oskused ja praktilise rakendamise eesmärgid
  - Karjääri edendamise võimalused ja valdkondlikud rakendused

### Enesehindamise küsimused

1. Millised kolm peamist tehnoloogiasuundumust on Edge AI võimalikuks teinud?
2. Võrdle Edge AI eeliseid ja probleeme pilvepõhise tehisintellektiga.
3. Nimeta kolm valdkonda, kus Edge AI loob olulist ärilist väärtust, ja selgita, miks.
4. Kuidas muudavad väikesed keelemudelid Edge AI praktiliseks lahenduseks päriselus juurutamisel?
5. Milliseid olulisi tehnilisi oskusi selle kursuse jooksul omandad?
6. Kirjelda kursusel kasutatavat neljaetapilist õppimisviisi.

### Praktilised harjutused

1. **Valdkonna uurimine**: Vali üks valdkondlik rakendus ja uuri Edge AI tegelikku rakendust (30 minutit)
2. **Mudelitega tutvumine**: Sirvi Hugging Face’is saadaolevaid väikeseid keelemudeleid ning võrdle nende parameetrite arvu ja võimekust (30 minutit)
3. **Õppimise kavandamine**: Vaata üle kursuse täielik ülesehitus ja koosta endale õppekava (15 minutit)

### Lisamaterjalid

- [Edge AI turu ülevaade – McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [Väikeste keelemudelite ülevaade – Hugging Face](https://huggingface.co/blog/small-language-models)
- [Edge Computing Foundation](https://www.edgecomputing.org/)

## Moodul 1: EdgeAI alused ja ümberkujundamine

### Peamised õpieesmärgid

- Mõista pilvepõhise ja servapõhise tehisintellekti erinevusi
- Omanda piiratud ressurssidega keskkondade peamised optimeerimistehnikad
- Analüüsi EdgeAI tehnoloogiate tegelikke rakendusi
- Seadista EdgeAI projektide arenduskeskkond

### Õppe fookusvaldkonnad

#### Jaotis 1: EdgeAI alused
- **Olulised mõisted**: 
  - Serv- ja pilvandmetöötluse paradigmad
  - Mudelite kvantimistehnikad
  - Riistvaralise kiirenduse võimalused (NPU-d, GPU-d, CPU-d)
  - Privaatsuse ja turvalisuse eelised

- **Lisamaterjalid**:
  - [TensorFlow Lite’i dokumentatsioon](https://www.tensorflow.org/lite)
  - [ONNX Runtime’i GitHub](https://github.com/microsoft/onnxruntime)
  - [Edge Impulse’i dokumentatsioon](https://docs.edgeimpulse.com)

#### Jaotis 2: Tegeliku elu juhtumiuuringud
- **Olulised mõisted**: 
  - Microsoft Phi ja Mu mudelite ökosüsteem
  - Praktilised rakendused eri valdkondades
  - Juurutamisega seotud kaalutlused

#### Jaotis 3: Praktilise rakendamise juhend
- **Olulised mõisted**: 
  - Arenduskeskkonna seadistamine
  - Kvantimis- ja optimeerimistööriistad
  - EdgeAI rakenduste hindamismeetodid

#### Jaotis 4: Servajuurutuse riistvara
- **Olulised mõisted**: 
  - Riistvaraplatvormide võrdlus
  - Konkreetse riistvara optimeerimisstrateegiad
  - Juurutamisega seotud kaalutlused

### Enesehindamise küsimused

1. Võrdle pilvepõhist ja servapõhist tehisintellekti ning too välja nende erinevused.
2. Selgita kolme peamist tehnikat mudelite servas juurutamiseks optimeerimisel.
3. Millised on tehisintellekti mudelite servas käitamise peamised eelised?
4. Kirjelda mudeli kvantimise protsessi ja selle mõju jõudlusele.
5. Selgita, kuidas erinevad riistvarakiirendid (NPU-d, GPU-d, CPU-d) mõjutavad EdgeAI juurutamist.

### Praktilised harjutused

1. **Kiire keskkonna seadistamine**: Seadista minimaalne arenduskeskkond vajalike pakettidega (30 minutit)
2. **Mudelitega tutvumine**: Laadi alla eeltreenitud väike keelemudel ja tutvu sellega (1 tund)
3. **Põhiline kvantimine**: Proovi väikese mudeli lihtsat kvantimist (1 tund)

## Moodul 2: Väikeste keelemudelite alused

### Peamised õpieesmärgid

- Mõista eri SLM-perekondade arhitektuuripõhimõtteid
- Võrdle mudelite võimekust eri parameetriskaaladel
- Hinda mudeleid tõhususe, võimekuse ja juurutusnõuete alusel
- Tunne eri mudeliperekondade sobivaid kasutusjuhtumeid

### Õppe fookusvaldkonnad

#### Jaotis 1: Microsoft Phi mudeliperekond
- **Olulised mõisted**: 
  - Disainifilosoofia areng
  - Tõhususele keskenduv arhitektuur
  - Spetsialiseeritud võimekused

#### Jaotis 2: Qweni mudeliperekond
- **Olulised mõisted**: 
  - Avatud lähtekoodiga panused
  - Skaleeritavad juurutusvõimalused
  - Täiustatud arutlusarhitektuur

#### Jaotis 3: Gemma mudeliperekond
- **Olulised mõisted**: 
  - Teaduspõhine innovatsioon
  - Multimodaalsed võimekused
  - Optimeerimine mobiilseadmetele

#### Jaotis 4: BitNETi mudeliperekond
- **Olulised mõisted**: 
  - 1-bitine kvantimistehnoloogia
  - Järeldamise optimeerimise raamistik
  - Jätkusuutlikkusega seotud kaalutlused

#### Jaotis 5: Microsoft Mu mudel
- **Olulised mõisted**: 
  - Seadmekeskne arhitektuur
  - Süsteemi integreerimine Windowsiga
  - Privaatsust säilitav töö

#### Jaotis 6: Phi-Silica
- **Olulised mõisted**: 
  - NPU jaoks optimeeritud arhitektuur
  - Jõudlusnäitajad
  - Arendajate integratsioon

### Enesehindamise küsimused

1. Võrdle Phi ja Qweni mudeliperekondade arhitektuurseid lähenemisi.
2. Selgita, mille poolest erineb BitNETi kvantimistehnoloogia traditsioonilisest kvantimisest.
3. Millised on Mu mudeli ainulaadsed eelised Windowsiga integreerimisel?
4. Kirjelda, kuidas Phi-Silica kasutab jõudluse optimeerimiseks NPU-riistvara.
5. Milline mudeliperekond sobiks kõige paremini piiratud ühenduvusega mobiilirakendusele ja miks?

### Praktilised harjutused

1. **Mudelite võrdlus**: Kahe erineva SLM-mudeli kiire võrdlustest (1 tund)
2. **Lihtne teksti genereerimine**: Teksti genereerimise lihtne rakendamine väikese mudeliga (1 tund)
3. **Kiire optimeerimine**: Rakenda üht optimeerimistehnikat järeldamise kiiruse parandamiseks (1 tund)

## Moodul 3: Väikese keelemudeli juurutamine

### Peamised õpieesmärgid

- Vali sobivad mudelid juurutuspiirangute alusel
- Omanda eri juurutusstsenaariumide optimeerimistehnikad
- Rakenda SLM-e nii kohalikus kui ka pilvekeskkonnas
- Kujunda EdgeAI rakenduste jaoks tootmiskõlblikud konfiguratsioonid

### Õppe fookusvaldkonnad

#### Jaotis 1: SLM-ide süvaõpe
- **Olulised mõisted**: 
  - Parameetrite klassifitseerimise raamistik
  - Täiustatud optimeerimistehnikad
  - Mudelite hankimise strateegiad

#### Jaotis 2: Juurutamine kohalikus keskkonnas
- **Olulised mõisted**: 
  - Juurutamine Ollama platvormil
  - Microsoft Foundry kohalikud lahendused
  - Raamistike võrdlev analüüs

#### Jaotis 3: Juurutamine konteineriseeritud pilves
- **Olulised mõisted**: 
  - Suure jõudlusega vLLM-i järeldamine
  - Konteinerite orkestreerimine
  - ONNX Runtime’i rakendamine

### Enesehindamise küsimused

1. Milliseid tegureid tuleb arvestada kohaliku ja pilvepõhise juurutamise vahel valides?
2. Võrdle Ollamat ja Microsoft Foundry Localit juurutusvõimalustena.
3. Selgita konteineriseerimise eeliseid SLM-i juurutamisel.
4. Milliseid peamisi jõudlusnäitajaid tuleks servas juurutatud SLM-i puhul jälgida?
5. Kirjelda kogu juurutuse töövoogu mudeli valikust tootmiskeskkonnas rakendamiseni.

### Praktilised harjutused

1. **Lihtne kohalik juurutamine**: Juuruta lihtne SLM Ollama abil (1 tund)
2. **Jõudluse kontroll**: Tee juurutatud mudeliga kiire võrdlustest (30 minutit)
3. **Lihtne integratsioon**: Loo minimaalne rakendus, mis kasutab juurutatud mudelit (1 tund)

## Moodul 4: Mudelivormingu teisendamine ja kvantimine

### Peamised õpieesmärgid

- Omanda täiustatud kvantimistehnikad 1-bitisest kuni 8-bitise täpsuseni
- Mõista vormingute teisendamise strateegiaid (GGUF, ONNX)
- Rakenda optimeerimist kuues raamistikus (Llama.cpp, Olive, OpenVINO, MLX, töövoogude süntees)
- Juuruta optimeeritud mudelid tootmiskeskkonna servaseadmetes Intelil, Apple’il ja platvormideülesel riistvaral

### Õppe fookusvaldkonnad

#### Jaotis 1: Kvantimise alused
- **Olulised mõisted**: 
  - Täpsuse klassifitseerimise raamistik
  - Jõudluse ja täpsuse kompromissid
  - Mälumahu optimeerimine

#### Jaotis 2: Llama.cpp rakendamine
- **Olulised mõisted**: 
  - Platvormideülene juurutamine
  - GGUF-vormingu optimeerimine
  - Riistvaralise kiirenduse tehnikad

#### Jaotis 3: Microsoft Olive’i komplekt
- **Olulised mõisted**: 
  - Riistvarateadlik optimeerimine
  - Ettevõtteklassile sobiv juurutamine
  - Automatiseeritud optimeerimistöövood

#### Jaotis 4: OpenVINO tööriistakomplekt
- **Olulised mõisted**: 
  - Inteli riistvara optimeerimine
  - Närvivõrkude tihendamise raamistik (NNCF)
  - Platvormideülene järeldamise juurutamine
  - OpenVINO GenAI LLM-ide juurutamiseks

#### Jaotis 5: Apple MLX-i raamistik
- **Olulised mõisted**: 
  - Apple Siliconi optimeerimine
  - Ühtse mälu arhitektuur
  - LoRA peenhäälestuse võimalused

#### Jaotis 6: Edge AI arendustöövoogude süntees
- **Olulised mõisted**: 
  - Ühtne töövooarhitektuur
  - Raamistiku valiku otsustuspuud
  - Tootmiskõlblikkuse valideerimine
  - Tulevikukindluse strateegiad

### Enesehindamise küsimused

1. Võrdle eri täpsustasemete kvantimisstrateegiaid (1-bitine kuni 8-bitine).
2. Selgita GGUF-vormingu eeliseid servas juurutamisel.
3. Kuidas parandab Microsoft Olive’i riistvarateadlik optimeerimine juurutamise tõhusust?
4. Millised on OpenVINO NNCF-i peamised eelised mudelite tihendamisel?
5. Kirjelda, kuidas Apple MLX kasutab optimeerimiseks ühtse mälu arhitektuuri.
6. Kuidas aitab töövoogude süntees valida optimaalseid optimeerimisraamistikke?

### Praktilised harjutused

1. **Mudeli kvantimine**: Rakenda mudelile eri kvantimistasemeid ja võrdle tulemusi (1 tund)
2. **OpenVINO optimeerimine**: Kasuta NNCF-i mudeli tihendamiseks Inteli riistvara jaoks (1 tund)
3. **Raamistike võrdlus**: Testige sama mudelit kolme erineva optimeerimisraamistikuga (1 tund)
4. **Jõudluse võrdlus**: Mõõtke optimeerimise mõju järeldamise kiirusele ja mälukasutusele (1 tund)

## Moodul 5&#58; SLMOps – väikeste keelemudelite operatsioonid

### Peamised õpieesmärgid

- Mõistke SLMOps&#45;i elutsükli haldamise põhimõtteid
- Omandage servajuurutuseks teadmiste destilleerimise ja peenhäälestuse tehnikad
- Rakendage seirega tootmiskeskkonda juurutamise strateegiaid
- Looge ettevõtte tasemel SLM&#45;i toimingute ja hoolduse töövood

### Õppimise põhiteemad

#### 1&#46; jaotis&#58; SLMOps&#45;i sissejuhatus
- **Olulised mõisted**: 
  - SLMOpsi paradigma muutus tehisintellekti operatsioonides
  - Kulutõhusus ja privaatsust esikohale seadev arhitektuur
  - Strateegiline mõju ettevõttele ja konkurentsieelised

#### 2&#46; jaotis&#58; Mudeli destilleerimine
- **Olulised mõisted**: 
  - Teadmussiirde tehnikad
  - Kaheetapilise destilleerimisprotsessi rakendamine
  - Azure ML&#45;i destilleerimise töövood

#### 3&#46; jaotis&#58; Peenhäälestuse strateegiad
- **Olulised mõisted**: 
  - Parameetritõhus peenhäälestus (PEFT)
  - LoRA ja QLoRA täiustatud meetodid
  - Mitme adapteriga treenimine ja hüperparameetrite optimeerimine

#### 4&#46; jaotis&#58; Tootmiskeskkonda juurutamine
- **Olulised mõisted**: 
  - Mudeli teisendamine ja kvantimine tootmiskeskkonna jaoks
  - Foundry Locali juurutuse konfigureerimine
  - Jõudluse võrdlemine ja kvaliteedi valideerimine

### Enesehindamise küsimused

1. Mille poolest erineb SLMOps traditsioonilisest MLOps&#45;ist?
2. Selgitage mudeli destilleerimise eeliseid servajuurutuse jaoks&#46;
3. Milliseid olulisi asjaolusid tuleb arvestada SLM&#45;ide peenhäälestamisel piiratud ressurssidega keskkonnas?
4. Kirjeldage serva tehisintellektirakenduse täielikku tootmiskeskkonda juurutamise töövoogu&#46;

### Praktilised harjutused

1. **Algeline destilleerimine**: Looge suuremast õpetajamudelist väiksem mudel (1 tund)
2. **Peenhäälestuse katse**: Häälestage mudel konkreetse valdkonna jaoks (1 tund)
3. **Juurutuse töövoog**: Seadistage lihtne CI/CD&#45;töövoog mudeli juurutamiseks (1 tund)

## Moodul 6&#58; SLM&#45;agentpõhised süsteemid – tehisintellektiagendid ja funktsioonide kutsumine

### Peamised õpieesmärgid

- Looge servakeskkondade jaoks väikeste keelemudelite abil intelligentseid tehisintellektiagente
- Rakendage funktsioonide kutsumise võimalusi struktureeritud töövoogudega
- Omandage Model Context Protocoli (MCP) integratsioon standardiseeritud tööriistade kasutamiseks
- Looge keerukaid agentpõhiseid süsteeme minimaalse inimsekkumisega

### Õppimise põhiteemad

#### 1&#46; jaotis&#58; tehisintellektiagendid ja SLM&#45;i alused
- **Olulised mõisted**: 
  - Agentide klassifitseerimise raamistik (refleks&#45;, mudelipõhised, eesmärgipõhised ja õppivad agendid)
  - SLM&#45;i ja LLM&#45;i kompromisside analüüs
  - Servakeskkondadele mõeldud agentide kujundusmustrid
  - Agentide ressursikasutuse optimeerimine

#### 2&#46; jaotis&#58; funktsioonide kutsumine väikestes keelemudelites
- **Olulised mõisted**: 
  - Struktureeritud töövoo rakendamine (kavatsuse tuvastamine, JSON&#45;väljund, väline täitmine)
  - Platvormipõhised teostused (Phi&#45;4&#45;mini, valitud Qweni mudelid, Microsoft Foundry Local)
  - Täiustatud näited (mitme agendi koostöö, dünaamiline tööriistade valimine)
  - Tootmiskeskkonnaga seotud kaalutlused (päringute piiramine, auditilogimine, turvameetmed)

#### 3&#46; jaotis&#58; Model Context Protocol (MCP) integratsioon
- **Olulised mõisted**: 
  - Protokolli arhitektuur ja kihiline süsteemikujundus
  - Mitme taustsüsteemi tugi (Ollama arenduseks, vLLM tootmiseks)
  - Ühendusprotokollid (STDIO&#45; ja SSE&#45;režiimid)
  - Praktilised rakendused (veebiautomaatika, andmetöötlus, API&#45;integratsioon)

### Enesehindamise küsimused

1. Milliseid olulisi arhitektuurilisi asjaolusid tuleb serva tehisintellektiagentide puhul arvestada?
2. Kuidas parandab funktsioonide kutsumine agentide võimekust?
3. Selgitage Model Context Protocoli rolli agentidevahelises suhtluses&#46;

### Praktilised harjutused

1. **Lihtne agent**: Looge funktsioonide kutsumise võimalusega lihtne tehisintellektiagent (1 tund)
2. **MCP&#45;integratsioon**: Rakendage MCP agendirakenduses (30 minutit)

## Töötuba&#58; praktiline õppimise teekond

### Peamised õpieesmärgid

- Looge tootmiseks valmis tehisintellektirakendusi, kasutades Foundry Local SDK&#45;d ja parimaid tavasid
- Rakendage põhjalikku veakäsitlust ja kasutaja tagasiside mustreid
- Looge kvaliteedi hindamise ja jõudluse seirega RAG&#45;töövooge
- Arendage koordinaatorimustriga mitme agendiga süsteeme
- Omandage intelligentne mudelite suunamine ülesandepõhiseks mudelivalikuks
- Juurutage privaatsust säilitava arhitektuuriga kohalikke tehisintellektilahendusi

### Õppimise põhiteemad

#### 1&#46; sessioon&#58; Foundry Localiga alustamine
- **Olulised mõisted**:
  - FoundryLocalManager SDK integreerimine ja automaatne teenuste tuvastamine
  - Lihtsad ja voogedastusega vestluslahendused
  - Veakäsitluse mustrid ja kasutaja tagasiside
  - Keskkonnapõhine konfigureerimine

#### 2&#46; sessioon&#58; tehisintellektilahenduste loomine RAG&#45;iga
- **Olulised mõisted**:
  - Mälus hoitavad vektormanused sentence&#45;transformersiga
  - RAG&#45;töövoo rakendamine (otsing → genereerimine)
  - Kvaliteedi hindamine RAGAS&#45;i mõõdikutega
  - Valikuliste sõltuvuste impordiohutus

#### 3&#46; sessioon&#58; avatud lähtekoodiga mudelid
- **Olulised mõisted**:
  - Mitme mudeli võrdlusstrateegiad
  - Latentsuse ja läbilaskevõime mõõtmine
  - Sujuv töö jätkumine piiratud võimalustega ja tõrgetest taastumine
  - Jõudluse võrdlus mudeliperede lõikes

#### 4&#46; sessioon&#58; tipptasemel mudelid
- **Olulised mõisted**:
  - SLM&#45;i ja LLM&#45;i võrdlemise metoodika
  - Tüübivihjed ja põhjalik väljundi vormindamine
  - Iga mudeli veakäsitlus
  - Analüüsiks struktureeritud tulemused

#### 5&#46; sessioon&#58; tehisintellektil põhinevad agendid
- **Olulised mõisted**:
  - Mitme agendi orkestreerimine koordinaatorimustriga
  - Agentide mälu haldamine ja oleku jälgimine
  - Töövoo veakäsitlus ja etappide logimine
  - Jõudluse seire ja statistika

#### 6&#46; sessioon&#58; mudelid tööriistadena
- **Olulised mõisted**:
  - Kavatsuse tuvastamine ja mustrite sobitamine
  - Märksõnapõhised mudelite suunamise algoritmid
  - Mitmeastmelised töövood (plaani koostamine → täitmine → täiustamine)
  - Funktsioonide põhjalik dokumentatsioon

### Enesehindamise küsimused

1. Kuidas lihtsustab FoundryLocalManager teenuste haldamist võrreldes käsitsi REST&#45;kutsetega?
2. Selgitage impordikontrollide olulisust valikuliste sõltuvuste, näiteks sentence&#45;transformersi puhul&#46;
3. Millised strateegiad tagavad mitme mudeli võrdlemisel sujuva töö jätkumise piiratud võimalustega?
4. Kuidas orkestreerib koordinaatorimuster mitme spetsialist&#45;agendi tööd?
5. Kirjeldage intelligentse mudelisuunaja komponente&#46;
6. Millised on tootmiskeskkonna veakäsitluse põhielemendid?

### Praktilised harjutused

1. **Vestlusrakendus**: Rakendage voogedastusega vestlus ja veakäsitlus (45 minutit)
2. **RAG&#45;töövoog**: Looge minimaalne RAG&#45;lahendus koos kvaliteedi hindamisega (1 tund)
3. **Mudelite võrdlus**: Võrrelge jõudluse põhjal vähemalt kolme mudelit (1 tund)
4. **Mitme agendiga süsteem**: Looge koordinaator kahe spetsialist&#45;agendiga (1,5 tundi)
5. **Intelligentne suunaja**: Looge ülesandepõhine mudelivalik (1 tund)
6. **Tootmiskeskkonda juurutamine**: Lisage seire ning põhjalik veakäsitlus (45 minutit)

### Aja jaotus

**Kontsentreeritud õpe (1 nädal)**:
- 1&#46; päev&#58; sessioonid 01–02 (Vestlus &#43; RAG) &#45; 3 tundi
- 2&#46; päev&#58; sessioonid 03–04 (Võrdlus &#43; analüüs) &#45; 3 tundi
- 3&#46; päev&#58; sessioonid 05–06 (Agendid &#43; suunamine) &#45; 3 tundi
- 4&#46; päev&#58; praktilised harjutused ja valideerimine – 2 tundi

**Osakoormusega õpe (2 nädalat)**:
- 1&#46; nädal&#58; sessioonid 01–03
- 2&#46; nädal&#58; sessioonid 04–06 ja valitud harjutused

## Moodul 7&#58; EdgeAI rakenduse näited

### Peamised õpieesmärgid

- Omandage Visual Studio Code’i AI Toolkiti kasutamine EdgeAI arenduse töövoogudes
- Omandage Windows AI Foundry platvormi ja NPU optimeerimise strateegiad
- Rakendage EdgeAI&#45;d mitmel riistvaraplatvormil ja eri juurutusolukordades
- Looge tootmiseks valmis EdgeAI&#45;rakendusi platvormipõhiste optimeeringutega

### Õppimise põhiteemad

#### 1&#46; jaotis&#58; Visual Studio Code’i AI Toolkit
- **Olulised mõisted**: 
  - Põhjalik Edge AI arenduskeskkond VS Code’is
  - Servajuurutuseks mõeldud mudelikataloog ja mudelite leidmine
  - Kohaliku testimise, optimeerimise ja agentide arendamise töövood
  - Servakeskkondade jõudluse seire ja hindamine

#### 2&#46; jaotis&#58; Windowsi EdgeAI arendusjuhend
- **Olulised mõisted**: 
  - Windows AI Foundry platvormi põhjalik ülevaade
  - Phi Silica API tõhusaks NPU&#45;järeldamiseks
  - Arvutinägemise API&#45;d pilditöötluseks ja OCR&#45;iks
  - Foundry Locali CLI kohalikuks arenduseks ja testimiseks

#### 3&#46; jaotis&#58; platvormipõhised teostused
- **Olulised mõisted**: 
  - Juurutamine platvormile NVIDIA Jetson Orin Nano (67 TOPS&#45;i tehisintellekti jõudlus)
  - Mobiilirakendused &#46;NET MAUI ja ONNX Runtime GenAI abil
  - Azure’i EdgeAI&#45;lahendused pilve ja serva hübriidarhitektuuriga
  - Windows ML&#45;i optimeerimine universaalse riistvaratoega
  - Foundry Locali rakendused privaatsusele keskenduva RAG&#45;lahendusega

### Enesehindamise küsimused

1. Kuidas muudab AI Toolkit EdgeAI arenduse töövoo tõhusamaks?
2. Võrrelge juurutusstrateegiaid eri riistvaraplatvormidel&#46;
3. Millised on Windows AI Foundry eelised servaarenduses?
4. Selgitage NPU optimeerimise rolli tänapäevastes serva tehisintellektirakendustes&#46;
5. Kuidas kasutab Phi Silica API jõudluse optimeerimiseks NPU riistvara?
6. Võrrelge kohaliku ja pilvepõhise juurutuse eeliseid privaatsustundlike rakenduste puhul&#46;

### Praktilised harjutused

1. **AI Toolkiti seadistamine**: Konfigureerige AI Toolkit ja optimeerige mudel (1 tund)
2. **Windows AI Foundry**: Looge Phi Silica API abil lihtne Windowsi tehisintellektirakendus (1 tund)
3. **Platvormideülene juurutus**: Juurutage sama mudel kahele eri platvormile (1 tund)
4. **NPU optimeerimine**: Testige NPU jõudlust Windows AI Foundry tööriistadega (30 minutit)

## Moodul 8&#58; Microsoft Foundry Local – täielik arendustööriistakomplekt (Uuendatud)

### Peamised õpieesmärgid

- Installige ja konfigureerige Foundry Local koos tänapäevase SDK&#45;integratsiooniga
- Rakendage koordinaatorimustriga täiustatud mitme agendiga süsteeme
- Looge intelligentseid mudelisuunajaid, mis valivad mudeleid automaatselt ülesande põhjal
- Juurutage tootmiseks valmis tehisintellektilahendusi põhjaliku seirega
- Integreerige Azure AI Foundryga hübriidjuurutuse olukordade jaoks
- Omandage tänapäevased SDK mustrid, kasutades FoundryLocalManagerit ja OpenAI klienti

### Õppimise põhiteemad

#### 1&#46; jaotis&#58; tänapäevane installimine ja konfigureerimine
- **Olulised mõisted**: 
  - FoundryLocalManager SDK integreerimine
  - Automaatne teenuste tuvastamine ja seisundi seire
  - Keskkonnapõhise konfigureerimise mustrid
  - Tootmiskeskkonda juurutamise kaalutlused

#### 2&#46; jaotis&#58; täiustatud mitme agendiga süsteemid
- **Olulised mõisted**: 
  - Koordinaatorimuster spetsialist&#45;agentidega
  - Otsingu&#45;, arutlus&#45; ja täitmisagentide spetsialiseerumine
  - Täiustamise tagasisideahela mehhanismid
  - Jõudluse seire ja statistika jälgimine

#### 3&#46; jaotis&#58; intelligentne mudelite suunamine
- **Olulised mõisted**: 
  - Märksõnapõhised mudelivaliku algoritmid
  - Mitme mudeli tugi (üldotstarbeline, arutlemine, kood, loominguline)
  - Paindlikkust võimaldav keskkonnamuutuja seadistus
  - Teenuste seisundi kontrollimine ja veakäsitlus

#### 4&#46; jaotis&#58; tootmiseks valmis teostus
- **Olulised mõisted**: 
  - Põhjalik veakäsitlus ja varumehhanismid
  - Päringute seire ja jõudluse jälgimine
  - Interaktiivsed Jupyteri märkmike näited koos võrdlustestidega
  - Integratsioonimustrid olemasolevate rakendustega

### Enesehindamise küsimused

1. Mille poolest erineb tänapäevane FoundryLocalManageri lähenemine käsitsi REST&#45;kutsetest?
2. Selgitage koordinaatorimustrit ja seda, kuidas see spetsialist&#45;agentide tööd orkestreerib&#46;
3. Kuidas valib intelligentne suunaja päringu sisu põhjal sobivad mudelid?
4. Millised on tootmiseks valmis tehisintellektiagendi süsteemi põhikomponendid?
5. Kuidas rakendada Foundry Locali teenuste põhjalikku seisundiseiret?
6. Võrrelge uuendatud lähenemise eeliseid traditsiooniliste teostusmustritega&#46;

### Praktilised harjutused

1. **Tänapäevase SDK seadistamine**: Konfigureerige FoundryLocalManager automaatse teenuste tuvastamisega (30 minutit)
2. **Mitme agendiga süsteem**: Käivitage spetsialist&#45;agentidega täiustatud koordinaator (30 minutit)
3. **Nutikas suunamine**: Testige mudelisuunajat eri tüüpi päringutega (30 minutit)
4. **Interaktiivne uurimine**: Tutvuge Jupyteri märkmike abil täiustatud funktsioonidega (45 minutit)
5. **Tootmiskeskkonda juurutamine**: Rakendage seire ja veakäsitluse mustreid (30 minutit)
6. **Hübriidintegratsioon**: Konfigureerige Azure AI Foundry varuvariandid (30 minutit)


## Aja planeerimise juhend

Planeerige aega valitud teemade ja praktiliste ülesannete järgi&#46; Hoidlas ei ole
kursuse ja töötoa kogukestust kinnitatud&#46;

| Tegevus | Soovitatav fookus |
|----------|-----------------|
| Põhimaterjalid | Lugege mooduleid, mis vastavad teie õpieesmärkidele&#46; |
| Praktilised harjutused | Valige harjutused teile kättesaadava käituskeskkonna ja riistvara põhjal&#46; |
| Enesehindamine | Kontrollige pärast iga jaotist küsimuste abil oma arusaamist&#46; |
| Miniprojekt | Rakendage üht või mitut kursuse mõistet väikeses praktilises projektis&#46; |

### Valige õppimise maht

**Lühikeseks sissejuhatuseks:**
- Lugege sissejuhatust ja valige moodulite 01–03 põhiteemad&#46;
- Tehke üks harjutus, mis töötab teile kättesaadavas keskkonnas&#46;

**Kursuse ülevaate saamiseks:**
- Tutvuge moodulite 01–08 õpieesmärkidega&#46;
- Valige oma huvide põhjal praktilised harjutused ja miniprojekt&#46;

**Põhjalikumaks harjutamiseks:**
- Tehke lisaks moodulite õppetundidele valikulised näidisülesanded ja märkmikud&#46;
- Lisage vajaduse korral töötuba või WorkshopForAgentic materjalid&#46;

## Olulised ressursid

Need hoolikalt valitud ressursid annavad piiratud õppeaja jooksul kõige rohkem väärtust&#58;

### Läbi tuleb lugeda dokumentatsioon
- [ONNX Runtime’i alustamisjuhend](https://onnxruntime.ai/docs/get-started/with-python.html) &#45; Kõige tõhusam mudeli optimeerimise tööriist
- [Ollama kiirkäivituse juhend](https://github.com/ollama/ollama#get-started) &#45; Kiireim viis SLM&#45;ide kohalikuks juurutamiseks
- [Microsofti Phi mudelid](https://ai.azure.com/explore/models?q=phi) - Sirvi praegust Phi mudelite kataloogi
- [OpenVINO dokumentatsioon](https://docs.openvino.ai/2025/index.html) - Inteli põhjalik optimeerimistööriistade komplekt
- [AI Toolkit for VS Code](https://code.visualstudio.com/docs/intelligentapps/overview) - Integreeritud EdgeAI arenduskeskkond
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - Windowsi-spetsiifiline EdgeAI arendusplatvorm

### Aega säästvad tööriistad
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - Kiire juurdepääs mudelitele ja nende juurutamine
- [Gradio](https://www.gradio.app/docs/interface) - AI demode kasutajaliideste kiire arendamine
- [Microsoft Olive](https://github.com/microsoft/Olive) - Mudelite lihtsustatud optimeerimine
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - Tõhus järeldamine protsessoriga
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - Närvivõrkude tihendamise raamistik
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - Suurte keelemudelite juurutamise tööriistakomplekt

## Edusammude jälgimise mall

Kasuta seda malli oma õpiedusammude jälgimiseks:

| Moodul | Lõpetamise kuupäev | Kulutatud tunnid | Peamised õppetunnid |
|--------|----------------|-------------|---------------|
| Moodul 0: EdgeAI sissejuhatus | | | |
| Moodul 1: EdgeAI alused | | | |
| Moodul 2: SLM-ide alused | | | |
| Moodul 3: SLM-ide juurutamine | | | |
| Moodul 4: Mudelite optimeerimine | | | |
| Moodul 5: SLMOps | | | |
| Moodul 6: AI-agendid | | | |
| Moodul 7: Arendustööriistad | | | |
| Töötuba: praktiline õpe | | | |
| Moodul 8: Foundry Locali tööriistakomplekt | | | |
| Praktilised harjutused | | | |
| Miniprojekt | | | |

## Miniprojekti ideed

EdgeAI põhimõtete harjutamiseks kaalu ühe neist projektidest läbimist (iga projekti kestus on 2–4 tundi):

### Algajate projektid (igaüks 2–3 tundi)
1. **Tekstiabiline Edge'is**: Loo väikese keelemudeli abil lihtne võrguühenduseta teksti jätkamise tööriist
2. **Mudelite võrdluse juhtpaneel**: Koosta eri SLM-ide jõudlusmõõdikute lihtne visualiseering
3. **Optimeerimiskatse**: Mõõda eri kvantimistasemete mõju samale baasmudelile

### Kesktaseme projektid (igaüks 3–4 tundi)
4. **AI Toolkiti töövoog**: Kasuta VS Code AI Toolkiti mudeli optimeerimiseks ja juurutamiseks algusest lõpuni
5. **Windows AI Foundry rakendus**: Loo Windowsi rakendus Phi Silica API ja NPU optimeerimise abil
6. **Platvormideülene juurutamine**: Juuruta sama optimeeritud mudel Windowsis (OpenVINO) ja mobiilis (.NET MAUI)
7. **Funktsioonikutseid kasutav agent**: Loo Edge'i kasutusjuhtude jaoks funktsioonikutsete võimalustega AI-agent

### Täiustatud integratsiooniprojektid (igaüks 4–5 tundi)
8. **OpenVINO optimeerimistorustik**: Rakenda täielik mudeli optimeerimine NNCF-i ja GenAI tööriistakomplekti abil
9. **SLMOpsi torustik**: Rakenda täielik mudeli elutsükkel alates treenimisest kuni Edge'is juurutamiseni
10. **Mitme mudeliga Edge'i süsteem**: Juuruta Edge'i riistvaral koos töötavad mitu eriotstarbelist mudelit
11. **MCP-integratsioonisüsteem**: Loo tööriistadega suhtlemiseks Model Context Protocoli kasutav agentne süsteem

## Viited

- Microsoft Learn (Foundry Local)
  - Ülevaade: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - Alustamine: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - CLI viide: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - Integreerimine järeldamise SDK-dega: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Open WebUI juhend: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - Hugging Face'i mudelite kompileerimine: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - Ülevaade: https://learn.microsoft.com/en-us/azure/ai-foundry/
  - Agendid (ülevaade): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- Optimeerimis- ja järeldamistööriistad
  - Microsoft Olive (dokumentatsioon): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (alustamine): https://onnxruntime.ai/docs/get-started/with-python.html
  - ONNX Runtime Olive'i integratsioon: https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (dokumentatsioon): https://docs.openvino.ai/2025/index.html
  - Apple MLX (dokumentatsioon): https://ml-explore.github.io/mlx/build/html/index.html
- Juurutusraamistikud ja mudelid
  - Llama.cpp: https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers: https://huggingface.co/docs/transformers/index
  - vLLM (dokumentatsioon): https://docs.vllm.ai/
  - Ollama (kiirstart): https://github.com/ollama/ollama#get-started
- Arendustööriistad (Windows ja VS Code)
  - AI Toolkit for VS Code: https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (ülevaade): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## Õpikogukond

Liitu aruteluga ja suhtle teiste õppijatega:
- GitHubi arutelud hoidlas [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## Kokkuvõte

EdgeAI toob tehisintellekti võimalused lähemale seadmetele ja teenustele, mis neid kasutavad. See juhend aitab sul luua tugeva aluse, harjutada valitud näidete abil ja uurida täpsemaid teemasid omas tempos.

Kursus on teadlikult lühike ja keskendub kõige olulisematele mõistetele, võimaldades sul kiiresti omandada väärtuslikke teadmisi ilma liigse ajakuluta. Pea meeles, et praktiline harjutamine, isegi lihtsate näidete abil, aitab õpitut kinnistada.

Head õppimist!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->