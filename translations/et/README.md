# EdgeAI algajatele 


![Kursuse kaanepilt](../../translated_images/et/cover.eb18d1b9605d754b.webp)

[![GitHubi kaastöölised](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHubi probleemid](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHubi tõmbetaotlused](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Ootame tõmbetaotlusi](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHubi forgid](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Alustamiseks järgige neid samme:

1. **Tee hoidlast fork**: Klõpsake [![GitHubi forkide arv](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klooni hoidla**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Liitu Azure AI Foundry Discordi serveriga, et kohtuda ekspertide ja teiste arendajatega**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Mitmekeelne tugi

#### Tõlkeid haldab [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Araabia](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaaria](../bg/README.md) | [Birma (Myanmar)](../my/README.md) | [Hiina (lihtsustatud)](../zh-CN/README.md) | [Hiina (traditsiooniline, Hongkong)](../zh-HK/README.md) | [Hiina (traditsiooniline, Macau)](../zh-MO/README.md) | [Hiina (traditsiooniline, Taiwan)](../zh-TW/README.md) | [Horvaatia](../hr/README.md) | [Tšehhi](../cs/README.md) | [Taani](../da/README.md) | [Hollandi](../nl/README.md) | [Eesti](./README.md) | [Soome](../fi/README.md) | [Prantsuse](../fr/README.md) | [Saksa](../de/README.md) | [Kreeka](../el/README.md) | [Heebrea](../he/README.md) | [Hindi](../hi/README.md) | [Ungari](../hu/README.md) | [Indoneesia](../id/README.md) | [Itaalia](../it/README.md) | [Jaapani](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeeri](../km/README.md) | [Korea](../ko/README.md) | [Leedu](../lt/README.md) | [Malai](../ms/README.md) | [Malajalami](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeeria pidžin](../pcm/README.md) | [Norra](../no/README.md) | [Pärsia (Farsi)](../fa/README.md) | [Poola](../pl/README.md) | [Portugali (Brasiilia)](../pt-BR/README.md) | [Portugali (Portugal)](../pt-PT/README.md) | [Pandžabi (Gurmukhi)](../pa/README.md) | [Rumeenia](../ro/README.md) | [Vene](../ru/README.md) | [Serbia (kirillitsa)](../sr/README.md) | [Slovaki](../sk/README.md) | [Sloveenia](../sl/README.md) | [Hispaania](../es/README.md) | [Suahiili](../sw/README.md) | [Rootsi](../sv/README.md) | [Tagalogi (Filipiini)](../tl/README.md) | [Tamili](../ta/README.md) | [Telugu](../te/README.md) | [Tai](../th/README.md) | [Türgi](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnami](../vi/README.md)

> **Eelistad kloonida kohalikku arvutisse??**
>
> See hoidla sisaldab enam kui 50 keele tõlkeid, mis suurendavad märkimisväärselt allalaaditavate failide mahtu. Tõlgeteta kloonimiseks kasutage osalist väljavõtet:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Nii saate kõik kursuse läbimiseks vajaliku ning allalaadimine on palju kiirem.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Kui soovite kasutada täiendavaid tõlkeid, on toetatud keeled loetletud [siin](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Sissejuhatus

Tere tulemast kursusele **EdgeAI algajatele** – põhjalik teekond servtehisintellekti murrangulisse maailma. See kursus ühendab võimeka tehisintellekti võimalused praktilise kasutuselevõtuga päriselus servaseadmetes, aidates teil rakendada tehisintellekti potentsiaali seal, kus andmeid luuakse ja otsuseid tuleb teha.

### Mida õpid

Kursus viib teid põhimõistetest tootmiskõlblike lahendusteni ja käsitleb järgmist:
- **Väikesed keelemudelid (SLM-id)** servaseadmetes kasutamiseks optimeeritud
- **Riistvarateadlik optimeerimine** eri platvormidel
- **Reaalajas järeldamine** privaatsust säilitavate võimalustega
- **Tootmiskeskkonda juurutamine** strateegiad ettevõtterakenduste jaoks

### Miks EdgeAI on oluline

Servtehisintellekt tähistab uut lähenemist, mis aitab lahendada tänapäeva olulisi probleeme:
- **Privaatsus ja turvalisus**: Töötle tundlikke andmeid kohapeal, ilma neid pilve edastamata
- **Reaalajas jõudlus**: Kõrvalda ajakriitilistes rakendustes võrguviivitus
- **Kulutõhusus**: Vähenda ribalaiuse ja pilvandmetöötluse kulusid
- **Töökindlus**: Säilita funktsionaalsus võrgukatkestuste ajal
- **Õigusnormidele vastavus**: Täida andmete asukohaga seotud nõudeid

### Servtehisintellekt

Servtehisintellekt tähendab tehisintellekti algoritmide ja keelemudelite käitamist kohalikus riistvaras, andmete tekkekoha lähedal, ilma järeldamisel pilveressurssidele toetumata. See vähendab viivitust, suurendab privaatsust ja võimaldab teha otsuseid reaalajas.

### Põhiprintsiibid:
- **Järeldamine seadmes**: Tehisintellekti mudelid töötavad servaseadmetes (telefonid, ruuterid, mikrokontrollerid, tööstusarvutid)
- **Võrguühenduseta kasutamine**: Töötab ka ilma püsiva internetiühenduseta
- **Väike viivitus**: Reaalajasüsteemidele sobivad viivitamatud vastused
- **Andmete suveräänsus**: Hoiab tundlikud andmed kohapeal, parandades turvalisust ja nõuetele vastavust

### Väikesed keelemudelid (SLM-id)

SLM-id, nagu Phi-4, Mistral-7B ja Gemma, on suuremate LLM-ide optimeeritud versioonid, mida on treenitud või destilleeritud järgmiste omaduste saavutamiseks:
- **Väiksem mälumaht**: Servaseadme piiratud mälu tõhus kasutamine
- **Väiksem arvutusvajadus**: Optimeeritud protsessorite ja serva-GPU-de jõudluse jaoks
- **Kiirem käivitumine**: Kiire lähtestamine tagab rakenduste sujuva reageerimise

Need võimaldavad kasutada võimsaid NLP-võimalusi, arvestades samal ajal järgmiste seadmete piirangutega:
- **Manussüsteemid**: IoT-seadmed ja tööstuslikud kontrollerid
- **Mobiilseadmed**: Nutitelefonid ja tahvelarvutid, mida saab kasutada võrguühenduseta
- **IoT-seadmed**: Piiratud ressurssidega andurid ja nutiseadmed
- **Servserverid**: Piiratud GPU-ressurssidega kohalikud töötlusseadmed
- **Personaalarvutid**: Laua- ja sülearvutites kasutamise stsenaariumid

## Kursuse moodulid ja navigeerimine

| Moodul | Teema | Fookusvaldkond | Põhisisu | Tase | Kestus |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Sissejuhatus EdgeAI-sse](./introduction.md) | Alused ja taust | EdgeAI ülevaade • Valdkonna rakendused • SLM-ide tutvustus • Õpieesmärgid | Algaja | 1–2 tundi |
| [📚 01](../../Module01) | [EdgeAI alused](./Module01/README.md) | Pilve- ja servtehisintellekti võrdlus | EdgeAI alused • Reaalse maailma juhtumiuuringud • Rakendusjuhend • Servas juurutamine | Algaja | 3–4 tundi |
| [🧠 02](../../Module02) | [SLM-mudelite alused](./Module02/README.md) | Mudeliperekonnad ja arhitektuur | Phi perekond • Qwen perekond • Gemma perekond • BitNET • μModel • Phi-Silica | Algaja | 4–5 tundi |
| [🚀 03](../../Module03) | [SLM-ide juurutamise praktika](./Module03/README.md) | Kohalik ja pilvepõhine juurutamine | Edasijõudnute õpe • Kohalik keskkond • Pilvepõhine juurutamine | Kesktase | 4–5 tundi |
| [⚙️ 04](../../Module04) | [Mudelite optimeerimise tööriistakomplekt](./Module04/README.md) | Platvormideülene optimeerimine | Sissejuhatus • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Töövoo süntees | Kesktase | 5–6 tundi |
| [🔧 05](../../Module05) | [SLMOpsi tootmiskasutus](./Module05/README.md) | Tootmiskeskkonna toimingud | SLMOpsi sissejuhatus • Mudelite destilleerimine • Peenhäälestus • Tootmiskeskkonda juurutamine | Edasijõudnu | 5–6 tundi |
| [🤖 06](../../Module06) | [Tehisintellekti agendid ja funktsioonide kutsumine](./Module06/README.md) | Agentide raamistikud ja MCP | Agentide tutvustus • Funktsioonide kutsumine • Mudeli konteksti protokoll | Edasijõudnu | 4–5 tundi |
| [💻 07](../../Module07) | [Platvormi juurutamine](./Module07/README.md) | Platvormideülesed näited | AI Toolkit • Foundry Local • Windowsi arendus | Edasijõudnu | 3–4 tundi |
| [🏭 08](../../Module08) | [Foundry Locali tööriistakomplekt](./Module08/README.md) | Tootmiskõlblikud näited | Näidisrakendused (vt üksikasju allpool) | Ekspert | Muutuv; vaadake jaotiste hinnanguid |

### 🏭 **Moodul 08: näidisrakendused**

- [01: REST-vestluse kiirkäivitus](./Module08/samples/01/README.md)
- [02: OpenAI SDK integratsioon](./Module08/samples/02/README.md)
- [03: Mudelite avastamine ja võrdlustestimine](./Module08/samples/03/README.md)
- [04: Chainliti RAG-rakendus](./Module08/samples/04/README.md)
- [05: Mitme agendi orkestreerimine](./Module08/samples/05/README.md)
- [06: Mudelid-tööriistadena ruuter](./Module08/samples/06/README.md)
- [07: Otsene API klient](./Module08/samples/07/README.md)
- [08: Windows 11 vestlusrakendus](./Module08/samples/08/README.md)
- [09: Täiustatud mitme agendi süsteem](./Module08/samples/09/README.md)
- [10: Foundry tööriistade raamistik](./Module08/samples/10/README.md)

### 🎓 **Töötuba: praktiline õpitee**

Põhjalikud praktilise töötoa materjalid koos tootmiskõlblike lahendustega:

- **[Töötoa juhend](./Workshop/Readme.md)** - Täielikud õpieesmärgid, tulemused ja materjalide navigeerimine
- **Pythoni näited** (6 sessiooni) - Täiendatud parimate tavade, veakäsitluse ja põhjaliku dokumentatsiooniga
- **Jupyteri märkmikud** (8 interaktiivset) - Samm-sammult õpetused võrdlustestide ja jõudluse jälgimisega
- **Sessioonide juhendid** - Üksikasjalikud Markdown-juhendid iga töötoa sessiooni kohta
- **Valideerimistööriistad** - Skriptid koodi kvaliteedi kontrollimiseks ja suitsutestide käivitamiseks

**Mida ehitad:**
- Kohalikud tehisintellekti vestlusrakendused voogedastuse toega
- RAG-torud koos kvaliteedi hindamisega (RAGAS)
- Mitme mudeli võrdlustestimise ja võrdlemise tööriistad
- Mitme agendi orkestreerimissüsteemid
- Arukas mudelite suunamine ülesandepõhise valikuga

### 🎙️ **Agentide töötuba: praktiline õpe – AI Podcast Studio**

Loo algusest peale tehisintellektil põhinev taskuhäälingute tootmise töövoog! See kaasahaarav töötuba õpetab teid looma terviklikku mitme agendi süsteemi, mis muudab ideed professionaalseteks taskuhäälingusaadeteks.

**[🎬 Alusta AI Podcast Studio töötuba](./WorkshopForAgentic/README.md)**

**Sinu ülesanne**: Käivita „Future Bytes” — tehnoloogiateemaline taskuhääling, mille loovad täielikult sinu enda ehitatud tehisintellekti agendid. Pilvesõltuvusi ega API-kulusid pole — kõik töötab sinu arvutis kohapeal.

**Mille poolest see on eriline:**
- **🤖 Tegelik mitme agendi orkestreerimine** - Ehita spetsialiseerunud tehisintellekti agendid, mis uurivad, kirjutavad ja toodavad heli
- **🎯 Täielik tootmistöövoog** - Teemavalikust kuni taskuhäälingu lõpliku heliväljundini
- **💻 100% kohalik juurutamine** - Kasutab Ollamat ja kohalikke mudeleid (Qwen-3-8B) täieliku privaatsuse ja kontrolli tagamiseks
- **🎤 Kõneks teisendamise (Text-to-Speech) integratsioon** - Teisenda skriptid loomuliku kõlaga mitme kõnelejaga vestlusteks
- **✋ Inimese kaasamisega töövood** - Kinnitusetapid tagavad kvaliteedi, säilitades samal ajal automatiseerituse

**Kolme vaatuse pikkune õpiteekond:**

| Vaatlus | Fookus | Põhioskused | Kestus |
|-----|-------|------------|----------|
| **[1. vaatus: tutvu oma tehisintellektiabilistega](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Loo oma esimene AI-agent | Tööriistade integreerimine • Veebiotsing • Probleemide lahendamine • Agentne arutlus | 2–3 tundi |
| **[2. vaatus: pane kokku oma tootmismeeskond](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestreeri mitu agenti | Meeskonna koordineerimine • Kinnitamise töövood • DevUI-liides • Inimese järelevalve | 3–4 tundi |
| **[3. vaatus: ärata oma taskuhääling ellu](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Loo taskuhäälingu heli | Tekst kõneks • Mitme kõneleja süntees • Pika vormiga heli • Täielik automatiseerimine | 2–3 tundi |

**Kasutatud tehnoloogiad:**
- **Microsoft Agent Framework** - Mitme agendi orkestreerimine ja koordineerimine
- **Ollama** - Kohalik tehisintellektimudelite käituskeskkond (pilveteenust pole vaja)
- **Qwen-3-8B** - Avatud lähtekoodiga keelemudel, mis on optimeeritud agentsete ülesannete jaoks
- **Tekst kõneks teisendamise API-d** - Loomulik häälesüntees taskuhäälingute loomiseks

**Riistvara tugi:**
- ✅ **Protsessorirežiim** - Töötab igas tänapäevases arvutis (Soovitatav on vähemalt 8 GB muutmälu)
- 🚀 **GPU-kiirendus** - Märkimisväärselt kiirem järeldamine NVIDIA ja/AMD GPU-dega
- ⚡ **NPU tugi** - Järgmise põlvkonna närviprotsessoriga kiirendus

**Sobib suurepäraselt:**
- Arendajatele, kes õpivad tundma mitme agendiga AI-süsteeme
- Kõigile, keda huvitavad AI-põhine automatiseerimine ja töövood
- Sisuloojatele, kes uurivad AI abil tootmist
- Tudengitele, kes õpivad praktilisi AI-orkestreerimise mustreid

**Alusta loomist**: [🎙️ AI Podcast Studio töötuba →](./WorkshopForAgentic/README.md)

### 📊 **Õpiteekonna kokkuvõte**
- **Algaja õpitee**: Moodulid 01–02, mis käsitlevad Edge AI põhialuseid ja SLM-mudelite perekondi
- **Kesktaseme õpitee**: Moodulid 03–04, mis käsitlevad kohalikku ja pilvepõhist juurutamist ning mudelite optimeerimist
- **Edasijõudnu õpitee**: Moodulid 05–07, mis käsitlevad SLMOpsi, AI-agente ja platvormi rakendamist
- **Eksperdi õpitee**: Moodul 08 kümne Foundry Locali näitega

## Mida sa lood

### 🎯 Põhipädevused
- **Edge AI arhitektuur**: Kujunda esmalt kohalikul töötlusel põhinevaid AI-süsteeme koos pilveintegratsiooniga
- **Mudelite optimeerimine**: Kvantiseeri ja tihenda mudeleid servseadmetes juurutamiseks ning seejärel mõõda sihtseadmes nende kvaliteeti ja jõudlust
- **Mitme platvormi juurutamine**: Windowsi, mobiili-, manussüsteemide ja pilve ning servseadmete hübriidsüsteemid
- **Tootmiskeskkonna toimingud**: Servseadmete AI jälgimine, skaleerimine ja hooldamine tootmiskeskkonnas

### 🏗️ Praktilised projektid
- **Foundry Locali vestlusrakendused**: Windows 11 natiivrakendus mudelite vahetamise võimalusega
- **Mitme agendiga süsteemid**: Koordinaator koos spetsialistidest agentidega keerukate töövoogude jaoks  
- **RAG-rakendused**: Kohalik dokumenditöötlus vektorotsinguga
- **Mudelite suunajad**: Arukas mudeli valimine ülesande analüüsi põhjal
- **API raamistikud**: Tootmiskõlblikud kliendid voogedastuse ja seisundi jälgimisega
- **Platvormideülesed tööriistad**: LangChain/Semantic Kerneli integratsioonimustrid

### 🏢 Valdkondlikud rakendused
**Tootmine** • **Tervishoid** • **Autonoomsed sõidukid** • **Nutikad linnad** • **Mobiilirakendused**

## Kiirstart

**Soovitatav õpitee** (Aeg sõltub sinu valitud moodulitest, näidetest ja harjutustest):

0. **📖 Sissejuhatus** ([Introduction.md](./introduction.md)): EdgeAI põhialused + valdkonna kontekst + õpiraamistik
1. **📚 Vundament** (Moodulid 01–02): EdgeAI mõisted + SLM-mudelite perekonnad
2. **⚙️ Optimeerimine** (Moodulid 03–04): Juurutamine + kvantimise raamistikud  
3. **🚀 Tootmiskeskkond** (Moodulid 05–06): SLMOps + AI-agendid + funktsioonikutse
4. **💻 Rakendamine** (Moodulid 07–08): Platvorminäited + Foundry Locali tööriistakomplekt

Iga moodul sisaldab teooriat, praktilisi harjutusi ja tootmiskõlblikke koodinäiteid.

## Mõju karjäärile

**Tehnilised ametikohad**: EdgeAI lahenduste arhitekt • ML-insener (Edge) • IoT AI-arendaja • mobiilse AI arendaja

**Valdkonnad**: Tootmine 4.0 • tervishoiutehnoloogia • autonoomsed süsteemid • FinTech • tarbeelektroonika

**Portfoolio projektid**: Mitme agendiga süsteemid • tootmiskõlblikud RAG-rakendused • platvormideülene juurutamine • jõudluse optimeerimine

## Andmehoidla struktuur

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Kursuse esiletõstetud omadused

✅ **Järkjärguline õpe**: Teooria → praktika → juurutamine tootmiskeskkonda  
✅ **Tõsielulised juhtumiuuringud**: Microsofti, Japan Airlinesi ja ettevõtete juurutused  
✅ **Praktilised näited**: 10 Foundry Locali näidet, 6 Pythoni töötuba ja 8 märkmikku
✅ **Fookus jõudlusel**: Mõõda mudeli kvaliteeti, latentsust ja ressursikasutust sihtseadmes
✅ **Mitme platvormi tugi**: Windows, mobiilseadmed, manussüsteemid ja pilve-serva hübriidlahendused  
✅ **Tootmiskõlblik**: Jälgimine, skaleerimine, turvalisus ja vastavusraamistikud

📖 **[Õppejuhend on saadaval](STUDY_GUIDE.md)**: Struktureeritud õpiteed ja enesehindamise tööriistad; vali tegevused vastavalt sellele, kui palju aega sul on.

---

**EdgeAI esindab tehisintellekti juurutamise tulevikku**: Esmalt kohalik töötlus, privaatsuse kaitse ja tõhusus. Omanda need oskused, et luua järgmise põlvkonna nutikaid rakendusi.

## Teised kursused

Meie meeskond koostab ka teisi kursusi! Vaata:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j algajatele](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js algajatele](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain algajatele](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agendid
[![AZD algajatele](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI algajatele](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP algajatele](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI-agendid algajatele](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivse AI kursuste sari
[![Generatiivne AI algajatele](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivne AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Põhiõpe
[![Masinõpe algajatele](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Andmeteadus algajatele](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI algajatele](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Küberturvalisus algajatele](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Veebiarendus algajatele](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT algajatele](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-arendus algajatele](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copiloti kursuste sari
[![Copilot AI-põhise paarisprogrammeerimise jaoks](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C jaoks#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copiloti seiklus](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Abi saamine

Kui jääd hätta või sul tekib AI-rakenduste loomise kohta küsimusi, liitu:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Kui soovid anda toote kohta tagasisidet või leiad selle loomisel vigu, külasta:

[![Microsoft Foundry arendajate foorum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->