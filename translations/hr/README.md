# EdgeAI za početnike 


![Naslovna slika tečaja](../../translated_images/hr/cover.eb18d1b9605d754b.webp)

[![Suradnici na GitHubu](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![GitHub problemi](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![GitHub zahtjevi za povlačenje](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Dobrodošli su zahtjevi za povlačenje](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Račvanja na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Slijedite ove korake da biste počeli koristiti ove resurse:

1. **Stvorite račvanje repozitorija**: Kliknite [![Račvanja na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Klonirajte repozitorij**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Pridružite se Discordu Azure AI Foundryja i upoznajte stručnjake i druge razvojne inženjere**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Podrška za više jezika

#### Prijevode održava [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arapski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bugarski](../bg/README.md) | [Burmanski (Mjanmar)](../my/README.md) | [Kineski (Pojednostavljeni)](../zh-CN/README.md) | [Kineski (Tradicionalni, Hong Kong)](../zh-HK/README.md) | [Kineski (Tradicionalni, Makao)](../zh-MO/README.md) | [Kineski (Tradicionalni, Tajvan)](../zh-TW/README.md) | [Hrvatski](./README.md) | [Češki](../cs/README.md) | [Danski](../da/README.md) | [Nizozemski](../nl/README.md) | [Estonski](../et/README.md) | [Finski](../fi/README.md) | [Francuski](../fr/README.md) | [Njemački](../de/README.md) | [Grčki](../el/README.md) | [Hebrejski](../he/README.md) | [Hindski](../hi/README.md) | [Mađarski](../hu/README.md) | [Indonezijski](../id/README.md) | [Talijanski](../it/README.md) | [Japanski](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerski](../km/README.md) | [Korejski](../ko/README.md) | [Litavski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalamski](../ml/README.md) | [Maratski](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigerijski pidžin](../pcm/README.md) | [Norveški](../no/README.md) | [Perzijski (Farsi)](../fa/README.md) | [Poljski](../pl/README.md) | [Portugalski (Brazil)](../pt-BR/README.md) | [Portugalski (Portugal)](../pt-PT/README.md) | [Pandžapski (Gurmuki)](../pa/README.md) | [Rumunjski](../ro/README.md) | [Ruski](../ru/README.md) | [Srpski (Ćirilica)](../sr/README.md) | [Slovački](../sk/README.md) | [Slovenski](../sl/README.md) | [Španjolski](../es/README.md) | [Svahili](../sw/README.md) | [Švedski](../sv/README.md) | [Tagalog (Filipinski)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajlandski](../th/README.md) | [Turski](../tr/README.md) | [Ukrajinski](../uk/README.md) | [Urdu](../ur/README.md) | [Vijetnamski](../vi/README.md)

> **Želite li klonirati lokalno?**
>
> Ovaj repozitorij sadrži prijevode na više od 50 jezika, što znatno povećava veličinu preuzimanja. Da biste klonirali repozitorij bez prijevoda, upotrijebite rijetku odjavu (sparse checkout):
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
> Tako ćete dobiti sve što vam je potrebno za dovršetak tečaja, uz mnogo brže preuzimanje.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Ako želite dodatne prijevode, podržani jezici navedeni su [ovdje](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Uvod

Dobro došli na **EdgeAI za početnike** – sveobuhvatno putovanje u transformativni svijet rubne umjetne inteligencije. Ovaj tečaj premošćuje jaz između moćnih mogućnosti umjetne inteligencije i praktične primjene u stvarnom svijetu na rubnim uređajima te vam omogućuje da iskoristite potencijal umjetne inteligencije ondje gdje se podaci generiraju i gdje se moraju donositi odluke.

### Što ćete naučiti

Ovaj tečaj vodi vas od temeljnih koncepata do implementacija spremnih za produkciju, obuhvaćajući:
- **Male jezične modele (SLM-ove)** optimizirane za implementaciju na rubnim uređajima
- **Optimizaciju prilagođenu hardveru** na različitim platformama
- **Zaključivanje u stvarnom vremenu** uz mogućnosti očuvanja privatnosti
- **Implementaciju u produkciji** strategije za poslovne aplikacije

### Zašto je rubni AI važan

Rubna umjetna inteligencija predstavlja promjenu paradigme kojom se rješavaju ključni suvremeni izazovi:
- **Privatnost i sigurnost**: Lokalno obrađujte osjetljive podatke bez izlaganja oblaku
- **Performanse u stvarnom vremenu**: Uklonite latenciju mreže za aplikacije osjetljive na vrijeme
- **Isplativost**: Smanjite troškove propusnosti i računalstva u oblaku
- **Otporan rad**: Očuvajte funkcionalnost tijekom prekida mrežne veze
- **Usklađenost s propisima**: Ispunite zahtjeve za suverenitet podataka

### Rubni AI

Rubni AI odnosi se na lokalno pokretanje algoritama umjetne inteligencije i jezičnih modela na hardveru, blizu mjesta na kojem se podaci generiraju, bez oslanjanja na resurse oblaka za zaključivanje. Time se smanjuje latencija, poboljšava privatnost i omogućuje donošenje odluka u stvarnom vremenu.

### Temeljna načela:
- **Zaključivanje na uređaju**: Modeli umjetne inteligencije pokreću se na rubnim uređajima (telefonima, usmjerivačima, mikrokontrolerima i industrijskim računalima)
- **Mogućnost rada izvan mreže**: Funkcionira bez stalne internetske veze
- **Niska latencija**: Trenutačni odgovori prikladni za sustave u stvarnom vremenu
- **Suverenitet podataka**: Osjetljivi podaci ostaju lokalni, čime se poboljšavaju sigurnost i usklađenost

### Mali jezični modeli (SLM-ovi)

SLM-ovi poput modela Phi-4, Mistral-7B i Gemma optimizirane su inačice većih LLM-ova, trenirane ili destilirane za:
- **Smanjenu memorijsku zauzetost**: Učinkovito korištenje ograničene memorije rubnih uređaja
- **Manje računalnih zahtjeva**: Optimizirani za performanse CPU-a i rubnog GPU-a
- **Brže pokretanje**: Brza inicijalizacija za responzivne aplikacije

Omogućuju napredne mogućnosti NLP-a uz zadovoljavanje ograničenja:
- **Ugrađenih sustava**: IoT uređaja i industrijskih kontrolera
- **Mobilnih uređaja**: Pametnih telefona i tableta s mogućnošću rada izvan mreže
- **IoT uređaja**: Senzora i pametnih uređaja s ograničenim resursima
- **Rubnih poslužitelja**: Lokalnih jedinica za obradu s ograničenim GPU resursima
- **Osobnih računala**: Scenarija implementacije na stolnim i prijenosnim računalima

## Moduli tečaja i navigacija

| Modul | Tema | Područje fokusa | Ključni sadržaj | Razina | Trajanje |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Uvod u EdgeAI](./introduction.md) | Temelji i kontekst | Pregled EdgeAI-ja • Primjena u industriji • Uvod u SLM-ove • Ciljevi učenja | Početna | 1–2 h |
| [📚 01](../../Module01) | [Osnove EdgeAI-ja](./Module01/README.md) | Usporedba umjetne inteligencije u oblaku i na rubu | Osnove EdgeAI-ja • Studije slučaja iz stvarnog svijeta • Vodič za implementaciju • Implementacija na rubnim uređajima | Početna | 3–4 h |
| [🧠 02](../../Module02) | [Temelji SLM modela](./Module02/README.md) | Obitelji modela i arhitektura | Obitelj Phi • Obitelj Qwen • Obitelj Gemma • BitNET • μModel • Phi-Silica | Početna | 4–5 h |
| [🚀 03](../../Module03) | [Praktična implementacija SLM-ova](./Module03/README.md) | Lokalna implementacija i implementacija u oblaku | Napredno učenje • Lokalno okruženje • Implementacija u oblaku | Srednja | 4–5 h |
| [⚙️ 04](../../Module04) | [Alati za optimizaciju modela](./Module04/README.md) | Optimizacija na više platformi | Uvod • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Sinteza tijeka rada | Srednja | 5–6 h |
| [🔧 05](../../Module05) | [SLMOps u produkciji](./Module05/README.md) | Operacije u produkciji | Uvod u SLMOps • Destilacija modela • Fino ugađanje • Implementacija u produkciji | Napredna | 5–6 h |
| [🤖 06](../../Module06) | [Agenti umjetne inteligencije i pozivanje funkcija](./Module06/README.md) | Okviri za agente i MCP | Uvod u agente • Pozivanje funkcija • Model Context Protocol | Napredna | 4–5 h |
| [💻 07](../../Module07) | [Implementacija na platformama](./Module07/README.md) | Primjeri za više platformi | AI Toolkit • Foundry Local • Razvoj za Windows | Napredna | 3–4 h |
| [🏭 08](../../Module08) | [Alatni skup Foundry Local](./Module08/README.md) | Primjeri spremni za produkciju | Primjerene aplikacije (pojedinosti u nastavku) | Stručna | Različito; pogledajte procjene u odjeljcima |

### 🏭 **Modul 08: Primjerene aplikacije**

- [01: Brzi početak za REST Chat](./Module08/samples/01/README.md)
- [02: Integracija OpenAI SDK-a](./Module08/samples/02/README.md)
- [03: Otkrivanje modela i usporedno testiranje](./Module08/samples/03/README.md)
- [04: RAG aplikacija Chainlit](./Module08/samples/04/README.md)
- [05: Orkestracija više agenata](./Module08/samples/05/README.md)
- [06: Usmjerivač modela kao alata](./Module08/samples/06/README.md)
- [07: Izravni API klijent](./Module08/samples/07/README.md)
- [08: Aplikacija za razgovor u sustavu Windows 11](./Module08/samples/08/README.md)
- [09: Napredni sustav s više agenata](./Module08/samples/09/README.md)
- [10: Okvir Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Radionica: praktični put učenja**

Sveobuhvatni praktični materijali za radionicu s implementacijama spremnima za produkciju:

- **[Vodič za radionicu](./Workshop/Readme.md)** - Potpuni ciljevi i ishodi učenja te navigacija resursima
- **Primjeri u Pythonu** (6 sesija) - Ažurirano najboljim praksama, obradom pogrešaka i sveobuhvatnom dokumentacijom
- **Jupyter bilježnice** (8 interaktivnih) - Vodiči korak po korak s usporednim testovima i nadzorom performansi
- **Vodiči za sesije** - Detaljni vodiči u Markdownu za svaku sesiju radionice
- **Alati za provjeru** - Skripte za provjeru kvalitete koda i pokretanje osnovnih testova

**Što ćete izraditi:**
- Lokalne aplikacije za razgovor s umjetnom inteligencijom koje podržavaju strujanje
- RAG cjevovode s procjenom kvalitete (RAGAS)
- Alate za usporedno testiranje i usporedbu više modela
- Sustave za orkestraciju više agenata
- Inteligentno usmjeravanje modela uz odabir na temelju zadatka

### 🎙️ **Radionica za agente: praktični rad – AI Podcast Studio**

Izradite od temelja cjevovod za produkciju podcasta uz pomoć umjetne inteligencije! U ovoj zanimljivoj radionici naučit ćete izraditi cjelovit sustav s više agenata koji ideje pretvara u profesionalne epizode podcasta.

**[🎬 Započnite radionicu AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Vaša misija**: Pokrenite „Future Bytes” — tehnološki podcast koji u potpunosti pokreću agenti umjetne inteligencije koje ćete sami izraditi. Bez ovisnosti o oblaku i troškova API-ja — sve se pokreće lokalno na vašem računalu.

**Po čemu je ovo posebno:**
- **🤖 Prava orkestracija više agenata** - Izradite specijalizirane agente umjetne inteligencije koji istražuju, pišu i stvaraju zvuk
- **🎯 Cjelovit produkcijski cjevovod** - Od odabira teme do konačnog zvučnog zapisa podcasta
- **💻 100 % lokalna implementacija** - Koristi Ollamu i lokalne modele (Qwen-3-8B) za potpunu privatnost i kontrolu
- **🎤 Integracija pretvorbe teksta u govor** - Pretvorite skripte u prirodne razgovore s više govornika
- **✋ Tijekovi rada s čovjekom u petlji** - Kontrolne točke odobravanja osiguravaju kvalitetu uz zadržavanje automatizacije

**Put učenja u tri čina:**

| Čin | Fokus | Ključne vještine | Trajanje |
|-----|-------|------------|----------|
| **[Čin 1: Upoznajte svoje AI pomoćnike](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Izradite svojeg prvog AI agenta | Integracija alata • Pretraživanje weba • Rješavanje problema • Agentsko zaključivanje | 2–3 sata |
| **[Čin 2: Okupite svoj produkcijski tim](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orkestrirajte više agenata | Koordinacija tima • Tijekovi rada odobravanja • Sučelje DevUI • Ljudski nadzor | 3–4 sata |
| **[Čin 3: Oživite svoj podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generirajte zvuk podcasta | Pretvorba teksta u govor • Sinteza govora s više govornika • Dugi zvučni zapisi • Potpuna automatizacija | 2–3 sata |

**Korištene tehnologije:**
- **Microsoft Agent Framework** - Orkestracija i koordinacija više agenata
- **Ollama** - Lokalno okruženje za izvođenje AI modela (nije potreban oblak)
- **Qwen-3-8B** - Jezični model otvorenog koda optimiziran za agentske zadatke
- **API-ji za pretvorbu teksta u govor** - Sinteza prirodnog govora za generiranje podcasta

**Podrška za hardver:**
- ✅ **Način rada s procesorom** - Radi na svakom suvremenom računalu (Preporučuje se najmanje 8 GB RAM-a)
- 🚀 **Ubrzanje GPU-om** - Znatno brže izvođenje zaključivanja uz NVIDIA/i AMD GPU-ove
- ⚡ **Podrška za NPU** - Ubrzanje pomoću neuralne procesorske jedinice sljedeće generacije

**Idealno za:**
- Razvojne inženjere koji uče o sustavima umjetne inteligencije s više agenata
- Sve koje zanima automatizacija i tijekovi rada uz umjetnu inteligenciju
- Kreatore sadržaja koji istražuju produkciju uz pomoć umjetne inteligencije
- Studente koji proučavaju praktične obrasce orkestracije umjetne inteligencije

**Započnite s izradom**: [🎙️ Radionica AI Podcast Studija →](./WorkshopForAgentic/README.md)

### 📊 **Sažetak puta učenja**
- **Početnički put**: Moduli 01–02 obuhvaćaju osnove Edge AI-ja i obitelji SLM modela
- **Srednji put**: Moduli 03–04 obuhvaćaju lokalnu implementaciju i implementaciju u oblaku te optimizaciju modela
- **Napredni put**: Moduli 05–07 obuhvaćaju SLMOps, AI agente i implementaciju platforme
- **Ekspertni put**: Modul 08 s deset uzoraka Foundry Local

## Što ćete izraditi

### 🎯 Temeljne kompetencije
- **Arhitektura Edge AI-ja**: Osmislite sustave koji prvenstveno rade lokalno, uz integraciju s oblakom
- **Optimizacija modela**: Kvantizirajte i komprimirajte modele za implementaciju na rubu mreže, a zatim izmjerite kvalitetu i performanse na ciljnom uređaju
- **Implementacija na više platformi**: Windows, mobilni uređaji, ugrađeni sustavi i hibridni sustavi oblaka i rubne mreže
- **Operacije u produkciji**: Praćenje, skaliranje i održavanje Edge AI-ja u produkciji

### 🏗️ Praktični projekti
- **Aplikacije za čavrljanje uz Foundry Local**: Izvorna aplikacija za Windows 11 s mogućnošću zamjene modela
- **Sustavi s više agenata**: Koordinator sa specijaliziranim agentima za složene tijekove rada  
- **RAG aplikacije**: Lokalna obrada dokumenata s vektorskim pretraživanjem
- **Usmjerivači modela**: Inteligentan odabir modela na temelju analize zadatka
- **API okviri**: Klijenti spremni za produkciju s praćenjem prijenosa podataka i stanja sustava
- **Višeplatformski alati**: LangChain/obrasci integracije za Semantic Kernel

### 🏢 Primjene u industriji
**Proizvodnja** • **Zdravstvo** • **Autonomna vozila** • **Pametni gradovi** • **Mobilne aplikacije**

## Brzi početak

**Preporučeni put učenja** (trajanje ovisi o odabranim modulima, uzorcima i vježbama):

0. **📖 Uvod** ([Introduction.md](./introduction.md)): Osnove EdgeAI-ja + kontekst industrije + okvir za učenje
1. **📚 Temelji** (Moduli 01–02): Koncepti EdgeAI-ja + obitelji SLM modela
2. **⚙️ Optimizacija** (Moduli 03–04): Okviri za implementaciju + kvantizaciju  
3. **🚀 Produkcija** (Moduli 05–06): SLMOps + AI agenti + pozivanje funkcija
4. **💻 Implementacija** (Moduli 07–08): Uzorci platforme + skup alata Foundry Local

Svaki modul obuhvaća teoriju, praktične vježbe i uzorke koda spremne za produkciju.

## Utjecaj na karijeru

**Tehničke uloge**: Arhitekt rješenja za EdgeAI • Inženjer strojnog učenja (Edge) • Razvojni inženjer za AI u IoT-u • Razvojni inženjer za mobilni AI

**Industrijski sektori**: Proizvodnja 4.0 • Zdravstvena tehnologija • Autonomni sustavi • Financijska tehnologija • Potrošačka elektronika

**Projekti za portfelj**: Sustavi s više agenata • Produkcijske RAG aplikacije • Implementacija na više platformi • Optimizacija performansi

## Struktura repozitorija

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

## Izdvojene značajke tečaja

✅ **Postupno učenje**: Teorija → Praksa → Implementacija u produkciji  
✅ **Studije slučaja iz stvarnog svijeta**: Microsoft, Japan Airlines, implementacije u poduzećima  
✅ **Praktični uzorci**: 10 uzoraka Foundry Local, 6 radionica s Python sesijama i 8 bilježnica
✅ **Usmjerenost na performanse**: Izmjerite kvalitetu modela, latenciju i potrošnju resursa na ciljnom uređaju
✅ **Više platformi**: Windows, mobilni uređaji, ugrađeni sustavi, hibridno okruženje oblaka i rubne mreže  
✅ **Spremno za produkciju**: Praćenje, skaliranje, sigurnost i okviri usklađenosti

📖 **[Dostupan vodič za učenje](STUDY_GUIDE.md)**: Strukturirani putovi učenja i alati za samoprocjenu; odaberite aktivnosti koje odgovaraju vremenu koje vam je na raspolaganju.

---

**EdgeAI je budućnost implementacije umjetne inteligencije**: pristup koji daje prednost lokalnom izvođenju, štiti privatnost i učinkovito koristi resurse. Ovladate li tim vještinama, moći ćete izrađivati novu generaciju inteligentnih aplikacija.

## Ostali tečajevi

Naš tim izrađuje i druge tečajeve! Pogledajte:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za početnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za početnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za početnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za početnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI za početnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za početnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI agenti za početnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativnoj umjetnoj inteligenciji
[![Generativna umjetna inteligencija za početnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umjetna inteligencija (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Osnove učenja
[![Strojno učenje za početnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Znanost o podacima za početnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umjetna inteligencija za početnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetička sigurnost za početnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Izrada web-aplikacija za početnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za početnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR-a za početnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o Copilotu
[![Copilot za programiranje uz pomoć umjetne inteligencije](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot avantura](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Zatražite pomoć

Ako zapnete ili imate pitanja o izradi aplikacija s umjetnom inteligencijom, pridružite se:

[![Discord poslužitelju Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ako imate povratne informacije o proizvodu ili naiđete na pogreške tijekom izrade, posjetite:

[![Forum za razvojne inženjere Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->