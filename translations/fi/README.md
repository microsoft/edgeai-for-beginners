# EdgeAI aloittelijoille 


![Kurssin kansikuva](../../translated_images/fi/cover.eb18d1b9605d754b.webp)

[![GitHub-avustajat](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub-ongelmat](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub-pull-pyynnöt](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![PR:t tervetulleita](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![GitHub-haarat](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Aloita näiden resurssien käyttö seuraavasti:

1. **Haarauta tietovarasto**: Napsauta [![GitHub-haarat](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Kloonaa tietovarasto**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Liity Azure AI Foundry Discordiin ja tapaa asiantuntijoita sekä muita kehittäjiä**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Monikielinen tuki

#### Käännöksiä ylläpitää [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerianpidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Haluatko mieluummin kloonata paikallisesti??**
>
> Tämä tietovarasto sisältää yli 50 käännöstä, mikä kasvattaa ladattavan sisällön kokoa huomattavasti. Voit kloonata sen ilman käännöksiä käyttämällä osittaista uloskuittausta:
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
> Näin saat kaiken kurssin suorittamiseen tarvittavan paljon nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Jos tarvitset lisäkäännöksiä, tuetut kielet on lueteltu [täällä](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Johdanto

Tervetuloa kurssille **EdgeAI aloittelijoille** – kattava johdatus reunalaskennan tekoälyn mullistavaan maailmaan. Kurssi yhdistää tekoälyn tehokkaat ominaisuudet käytännön käyttöönottoon todellisissa reunalaitteissa ja antaa sinulle valmiudet hyödyntää tekoälyn potentiaalia siellä, missä dataa tuotetaan ja päätöksiä on tehtävä.

### Mitä opit

Kurssi vie sinut peruskäsitteistä tuotantovalmiisiin toteutuksiin ja käsittelee seuraavia aiheita:
- **Pienet kielimallit (SLM:t)** reunalaitteisiin optimoituina
- **Laitteistotietoinen optimointi** erilaisilla alustoilla
- **Reaaliaikainen päättely** yksityisyyttä suojaavin ominaisuuksin
- **Tuotantokäyttöönotto** yrityssovellusten strategiat

### Miksi EdgeAI on tärkeä

Reunaäly on paradigman muutos, joka vastaa keskeisiin nykyajan haasteisiin:
- **Tietosuoja ja tietoturva**: Käsittele arkaluonteiset tiedot paikallisesti ilman pilvipalveluun siirtämistä
- **Reaaliaikainen suorituskyky**: Poista verkkoviive aikakriittisistä sovelluksista
- **Kustannustehokkuus**: Vähennä kaistanleveys- ja pilvilaskentakustannuksia
- **Toimintavarmuus**: Säilytä toiminnallisuus verkkokatkosten aikana
- **Säädösten noudattaminen**: Täytä tietojen sijaintia koskevat vaatimukset

### Reunaäly

Reunaälyllä tarkoitetaan tekoälyalgoritmien ja kielimallien suorittamista paikallisesti laitteistossa, lähellä datan syntypaikkaa, ilman pilviresurssien käyttöä päättelyyn. Se vähentää viivettä, parantaa tietosuojaa ja mahdollistaa reaaliaikaisen päätöksenteon.

### Keskeiset periaatteet:
- **Päättely laitteessa**: Tekoälymallit toimivat reunalaitteissa (puhelimissa, reitittimissä, mikrokontrollereissa ja teollisuustietokoneissa)
- **Offline-toiminta**: Toimii ilman jatkuvaa internetyhteyttä
- **Pieni viive**: Välittömät vastaukset sopivat reaaliaikaisiin järjestelmiin
- **Tietojen paikallisuus**: Säilyttää arkaluonteiset tiedot paikallisesti ja parantaa tietoturvaa sekä vaatimustenmukaisuutta

### Pienet kielimallit (SLM:t)

Phi-4:n, Mistral-7B:n ja Gemman kaltaiset SLM:t ovat suurempien LLM-mallien optimoituja versioita, jotka on koulutettu tai tislaamalla kehitetty seuraavia tavoitteita varten:
- **Pienempi muistijalanjälki**: Reunalaitteiden rajallisen muistin tehokas käyttö
- **Pienempi laskentatehon tarve**: Optimoitu suorittimien ja reunalaitteiden grafiikkasuorittimien suorituskykyyn
- **Nopeampi käynnistys**: Nopea alustus reagointikykyisiä sovelluksia varten

Ne mahdollistavat tehokkaat NLP-ominaisuudet seuraavien ympäristöjen rajoitteet huomioiden:
- **Sulautetut järjestelmät**: IoT-laitteet ja teollisuusohjaimet
- **Mobiililaitteet**: Älypuhelimet ja tabletit, joissa on offline-ominaisuuksia
- **IoT-laitteet**: Anturit ja älylaitteet, joiden resurssit ovat rajalliset
- **Reunapalvelimet**: Paikalliset käsittely-yksiköt, joiden grafiikkasuorittimen resurssit ovat rajalliset
- **Henkilökohtaiset tietokoneet**: Käyttöönotto pöytätietokoneissa ja kannettavissa tietokoneissa

## Kurssin moduulit ja navigointi

| Moduuli | Aihe | Painopistealue | Keskeinen sisältö | Taso | Kesto |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Johdatus EdgeAI:hin](./introduction.md) | Perusta ja tausta | EdgeAI:n yleiskatsaus • Teollisuuden sovellukset • SLM-esittely • Oppimistavoitteet | Aloittelija | 1–2 tuntia |
| [📚 01](../../Module01) | [EdgeAI:n perusteet](./Module01/README.md) | Pilvi- ja reunaälyn vertailu | EdgeAI:n perusteet • Tosielämän tapaustutkimukset • Käyttöönotto-opas • Reunalaitekäyttöönotto | Aloittelija | 3–4 tuntia |
| [🧠 02](../../Module02) | [SLM-mallien perusteet](./Module02/README.md) | Malliperheet ja arkkitehtuuri | Phi-perhe • Qwen-perhe • Gemma-perhe • BitNET • μModel • Phi-Silica | Aloittelija | 4–5 tuntia |
| [🚀 03](../../Module03) | [SLM-käyttöönoton harjoittelu](./Module03/README.md) | Paikallinen ja pilvipohjainen käyttöönotto | Syventävä oppiminen • Paikallinen ympäristö • Pilvikäyttöönotto | Keskitaso | 4–5 tuntia |
| [⚙️ 04](../../Module04) | [Mallien optimointityökalut](./Module04/README.md) | Monialustainen optimointi | Johdanto • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Työnkulun koostaminen | Keskitaso | 5–6 tuntia |
| [🔧 05](../../Module05) | [SLMOps-tuotantokäyttö](./Module05/README.md) | Tuotantotoiminnot | SLMOps-johdanto • Mallin tislaus • Hienosäätö • Tuotantokäyttöönotto | Edistynyt | 5–6 tuntia |
| [🤖 06](../../Module06) | [Tekoälyagentit ja funktiokutsut](./Module06/README.md) | Agenttikehykset ja MCP | Agenttien esittely • Funktiokutsut • Model Context Protocol | Edistynyt | 4–5 tuntia |
| [💻 07](../../Module07) | [Alustatoteutukset](./Module07/README.md) | Monialustaiset esimerkit | AI Toolkit • Foundry Local • Windows-kehitys | Edistynyt | 3–4 tuntia |
| [🏭 08](../../Module08) | [Foundry Local -työkalupakki](./Module08/README.md) | Tuotantovalmiit esimerkit | Esimerkkisovellukset (katso lisätiedot alta) | Asiantuntija | Vaihtelee; katso osioiden arviot |

### 🏭 **Moduuli 08: Esimerkkisovellukset**

- [01: REST-chatin pika-aloitus](./Module08/samples/01/README.md)
- [02: OpenAI SDK -integrointi](./Module08/samples/02/README.md)
- [03: Mallien etsintä ja vertailuanalyysi](./Module08/samples/03/README.md)
- [04: Chainlit RAG -sovellus](./Module08/samples/04/README.md)
- [05: Moniagenttinen orkestrointi](./Module08/samples/05/README.md)
- [06: Models-as-Tools-reititin](./Module08/samples/06/README.md)
- [07: Suora API-asiakas](./Module08/samples/07/README.md)
- [08: Windows 11 -chat-sovellus](./Module08/samples/08/README.md)
- [09: Edistynyt moniagenttijärjestelmä](./Module08/samples/09/README.md)
- [10: Foundry Tools -kehys](./Module08/samples/10/README.md)

### 🎓 **Työpaja: käytännönläheinen oppimispolku**

Kattavat käytännön työpajamateriaalit ja tuotantovalmiit toteutukset:

- **[Työpajaopas](./Workshop/Readme.md)** - Täydelliset oppimistavoitteet, tulokset ja resurssien navigointi
- **Python-esimerkit** (6 osiota) - Päivitetty parhailla käytännöillä, virheenkäsittelyllä ja kattavalla dokumentaatiolla
- **Jupyter-muistikirjat** (8 vuorovaikutteista) - Vaiheittaiset opetusohjelmat, joissa on vertailutestejä ja suorituskyvyn seurantaa
- **Osio-oppaat** - Yksityiskohtaiset Markdown-oppaat jokaiselle työpajaosiolle
- **Validointityökalut** - Komentosarjat koodin laadun tarkistamiseen ja savutestien suorittamiseen

**Mitä rakennat:**
- Paikallisia tekoälychat-sovelluksia, jotka tukevat suoratoistoa
- RAG-putkia laadunarvioinnilla (RAGAS)
- Monimallien vertailutyökaluja ja vertailuanalyysejä
- Moniagenttisia orkestrointijärjestelmiä
- Älykästä mallien reititystä tehtäväkohtaisen valinnan avulla

### 🎙️ **Agenttityöpaja: käytännön toteutus – AI Podcast Studio**

Rakenna alusta alkaen tekoälyllä toimiva podcast-tuotantoputki! Tämä mukaansatempaava työpaja opettaa sinua luomaan täydellisen moniagenttijärjestelmän, joka muuttaa ideat ammattimaisiksi podcast-jaksoiksi.

**[🎬 Aloita AI Podcast Studio -työpaja](./WorkshopForAgentic/README.md)**

**Tehtäväsi**: Käynnistä ”Future Bytes” – teknologiapodcast, jonka toteuttavat kokonaan itse rakentamasi tekoälyagentit. Ei pilviriippuvuuksia eikä API-kustannuksia – kaikki toimii paikallisesti tietokoneellasi.

**Mikä tekee tästä ainutlaatuisen:**
- **🤖 Aito moniagenttiorkestrointi** - Rakenna erikoistuneita tekoälyagentteja tutkimaan, kirjoittamaan ja tuottamaan ääntä
- **🎯 Kokonainen tuotantoputki** - Aiheen valinnasta podcastin lopulliseen äänitulosteeseen
- **💻 100 % paikallinen käyttöönotto** - Käyttää Ollamaa ja paikallisia malleja (Qwen-3-8B) täyden yksityisyyden ja hallinnan takaamiseksi
- **🎤 Teksti puheeksi -integraatio** - Muunna käsikirjoitukset luonnolliselta kuulostaviksi usean puhujan keskusteluiksi
- **✋ Ihminen mukana -työnkulut** - Hyväksyntävaiheet varmistavat laadun automaation säilyessä

**Kolminäytöksinen oppimispolku:**

| Näytös | Painopiste | Keskeiset taidot | Kesto |
|-----|-------|------------|----------|
| **[Näytös 1: Tutustu tekoälyavustajiisi](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Rakenna ensimmäinen tekoälyagenttisi | Työkalujen integrointi • Verkkohaku • Ongelmanratkaisu • Agenttinen päättely | 2–3 tuntia |
| **[Näytös 2: Kokoa tuotantotiimisi](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestroi useita agentteja | Tiimin koordinointi • Hyväksyntätyönkulut • DevUI-käyttöliittymä • Ihmisen valvonta | 3–4 tuntia |
| **[Näytös 3: Herätä podcastisi eloon](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Luo podcast-ääntä | Teksti puheeksi • Usean puhujan synteesi • Pitkäkestoinen ääni • Täysi automaatio | 2–3 tuntia |

**Käytetyt teknologiat:**
- **Microsoft Agent Framework** - Usean agentin orkestrointi ja koordinointi
- **Ollama** - Paikallinen tekoälymallien suoritusympäristö (pilvipalvelua ei tarvita)
- **Qwen-3-8B** - Avoimen lähdekoodin kielimalli, joka on optimoitu agenttisiin tehtäviin
- **Teksti puheeksi -rajapinnat** - Luonnollinen puhesynteesi podcastien luontiin

**Laitteistotuki:**
- ✅ **Suoritin-tila** - Toimii kaikilla nykyaikaisilla tietokoneilla (Suosituksena vähintään 8 Gt RAM-muistia)
- 🚀 **Grafiikkasuoritinkiihdytys** - Huomattavasti nopeampi päättely NVIDIA- ja/AMD-grafiikkasuorittimilla
- ⚡ **NPU-tuki** - Seuraavan sukupolven neuroverkkoprosessorin kiihdytys

**Sopii erityisesti:**
- Kehittäjille, jotka opettelevat usean agentin tekoälyjärjestelmiä
- Kaikille, joita kiinnostavat tekoälyn automaatio ja työnkulut
- Sisällöntuottajille, jotka tutustuvat tekoälyavusteiseen tuotantoon
- Opiskelijoille, jotka perehtyvät tekoälyn orkestrointimalleihin käytännössä

**Aloita rakentaminen**: [🎙️ Tekoälypodcast-studion työpaja →](./WorkshopForAgentic/README.md)

### 📊 **Oppimispolun yhteenveto**
- **Aloittelijan polku**: Moduulit 01–02: Edge AI:n perusteet ja SLM-malliperheet
- **Keskitason polku**: Moduulit 03–04: paikallinen ja pilvikäyttöönotto sekä mallien optimointi
- **Edistynyt polku**: Moduulit 05–07: SLMOps, tekoälyagentit ja alustan toteutus
- **Asiantuntijapolku**: Moduuli 08 ja kymmenen Foundry Local -esimerkkiä

## Mitä rakennat

### 🎯 Keskeiset osaamisalueet
- **Edge AI -arkkitehtuuri**: Suunnittele paikallisuutta suosivia tekoälyjärjestelmiä, joissa on pilvi-integraatio
- **Mallien optimointi**: Kvantisoi ja pakkaa mallit reunalaitteille käyttöönottoa varten ja mittaa sitten niiden laatua ja suorituskykyä kohdelaitteella
- **Monialustainen käyttöönotto**: Windows-, mobiili-, sulautetut ja pilven sekä reunalaitteiden hybridi järjestelmät
- **Tuotantokäyttö**: Reunatason tekoälyn valvonta, skaalaus ja ylläpito tuotantokäytössä

### 🏗️ Käytännön projektit
- **Foundry Local -chat-sovellukset**: Windows 11:n natiivisovellus, jossa voi vaihtaa mallia
- **Usean agentin järjestelmät**: Koordinaattori ja erikoistuneet agentit monimutkaisiin työnkulkuihin  
- **RAG-sovellukset**: Paikallinen dokumenttien käsittely vektorihakua hyödyntäen
- **Mallireitittimet**: Älykäs mallin valinta tehtävän analyysin perusteella
- **API-kehykset**: Tuotantovalmiit asiakkaat, joissa on suoratoisto ja kunnonvalvonta
- **Monialustaiset työkalut**: LangChain/Semantic Kernel -integraatiomallit

### 🏢 Sovellukset eri toimialoilla
**Valmistus** • **Terveydenhuolto** • **Itseohjautuvat ajoneuvot** • **Älykkäät kaupungit** • **Mobiilisovellukset**

## Pika-aloitus

**Suositeltu oppimispolku** (aika riippuu valitsemistasi moduuleista, esimerkeistä ja harjoituksista):

0. **📖 Johdanto** ([Introduction.md](./introduction.md)): Edge AI:n perusteet + toimialakonteksti + oppimiskehys
1. **📚 Perusteet** (Moduulit 01–02): Edge AI -käsitteet + SLM-malliperheet
2. **⚙️ Optimointi** (Moduulit 03–04): käyttöönotto + kvantisointikehykset  
3. **🚀 Tuotanto** (Moduulit 05–06): SLMOps + tekoälyagentit + funktiokutsut
4. **💻 Toteutus** (Moduulit 07–08): alustatason esimerkit + Foundry Local -työkalupakki

Jokainen moduuli sisältää teoriaa, käytännön harjoituksia ja tuotantovalmiita koodiesimerkkejä.

## Vaikutus uraan

**Tekniset tehtävät**: Edge AI -ratkaisuarkkitehti • Koneoppimisinsinööri (Edge) • IoT-tekoälykehittäjä • Mobiilitekoälykehittäjä

**Toimialat**: Teollisuus 4.0 • Terveysteknologia • Itseohjautuvat järjestelmät • FinTech • Kulutuselektroniikka

**Portfolio-projektit**: Usean agentin järjestelmät • Tuotantokäyttöön tarkoitetut RAG-sovellukset • Monialustainen käyttöönotto • Suorituskyvyn optimointi

## Tietovaraston rakenne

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

## Kurssin kohokohdat

✅ **Etenevä oppiminen**: Teoria → käytäntö → käyttöönotto tuotannossa  
✅ **Todellisiin tapauksiin perustuvat esimerkit**: Microsoft, Japan Airlines ja yritystoteutukset  
✅ **Käytännön esimerkit**: 10 Foundry Local -esimerkkiä, 6 Workshop Python -osiota ja 8 muistikirjaa
✅ **Suorituskykyyn keskittyminen**: Mittaa mallin laatua, viivettä ja resurssien käyttöä kohdelaitteellasi
✅ **Monialustaisuus**: Windows, mobiililaitteet, sulautetut järjestelmät sekä pilven ja reunalaitteiden hybriditoteutukset  
✅ **Tuotantovalmis**: Valvonta, skaalaus, tietoturva ja vaatimustenmukaisuuskehykset

📖 **[Opiskeluopas saatavilla](STUDY_GUIDE.md)**: Jäsennellyt oppimispolut ja itsearviointityökalut; valitse toimintoja käytettävissä olevan aikasi mukaan.

---

**Edge AI edustaa tekoälyn käyttöönoton tulevaisuutta**: paikallisuutta suosiva, yksityisyyttä suojaava ja tehokas. Hallitse nämä taidot ja rakenna seuraavan sukupolven älykkäitä sovelluksia.

## Muut kurssit

Tiimimme tuottaa muitakin kursseja! Tutustu:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j aloittelijoille](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js aloittelijoille](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain aloittelijoille](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentit
[![AZD aloittelijoille](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Oppimisen perusteet
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyavusteiseen pariohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C:lle#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Ohjeita

Jos jäät jumiin tai sinulla on kysyttävää tekoälysovellusten rakentamisesta, liity mukaan:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Jos haluat antaa palautetta tuotteesta tai ilmoittaa virheistä rakentamisen aikana, käy osoitteessa:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->