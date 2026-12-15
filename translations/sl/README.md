# EdgeAI za začetnike 


![Slika naslovnice tečaja](../../translated_images/sl/cover.eb18d1b9605d754b.webp)

[![Sodelavci na GitHubu](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Težave na GitHubu](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Zahtevki za spajanje na GitHubu](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Prispevki dobrodošli](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Razvejitve na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Za začetek uporabe teh virov sledite tem korakom:

1. **Razveji repozitorij**: Kliknite [![razvejitve na GitHubu](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Kloniraj repozitorij**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Pridružite se strežniku Discord Azure AI Foundry ter spoznajte strokovnjake in druge razvijalce**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Podpora za več jezikov

#### Prevode vzdržuje [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabščina](../ar/README.md) | [Bengalščina](../bn/README.md) | [Bolgarščina](../bg/README.md) | [Burmanščina (Mjanmar)](../my/README.md) | [Kitajščina (poenostavljena)](../zh-CN/README.md) | [Kitajščina (tradicionalna, Hongkong)](../zh-HK/README.md) | [Kitajščina (tradicionalna, Makav)](../zh-MO/README.md) | [Kitajščina (tradicionalna, Tajvan)](../zh-TW/README.md) | [Hrvaščina](../hr/README.md) | [Češčina](../cs/README.md) | [Danščina](../da/README.md) | [Nizozemščina](../nl/README.md) | [Estonščina](../et/README.md) | [Finščina](../fi/README.md) | [Francoščina](../fr/README.md) | [Nemščina](../de/README.md) | [Grščina](../el/README.md) | [Hebrejščina](../he/README.md) | [Hindijščina](../hi/README.md) | [Madžarščina](../hu/README.md) | [Indonezijščina](../id/README.md) | [Italijanščina](../it/README.md) | [Japonščina](../ja/README.md) | [Kannada](../kn/README.md) | [Kmerščina](../km/README.md) | [Korejščina](../ko/README.md) | [Litovščina](../lt/README.md) | [Malajščina](../ms/README.md) | [Malajalščina](../ml/README.md) | [Maratščina](../mr/README.md) | [Nepalščina](../ne/README.md) | [Nigerijska pidginščina](../pcm/README.md) | [Norveščina](../no/README.md) | [Perzijščina (farsi)](../fa/README.md) | [Poljščina](../pl/README.md) | [Portugalščina (Brazilija)](../pt-BR/README.md) | [Portugalščina (Portugalska)](../pt-PT/README.md) | [Pandžabščina (gurmuki)](../pa/README.md) | [Romunščina](../ro/README.md) | [Ruščina](../ru/README.md) | [Srbščina (cirilica)](../sr/README.md) | [Slovaščina](../sk/README.md) | [Slovenščina](./README.md) | [Španščina](../es/README.md) | [Svahilščina](../sw/README.md) | [Švedščina](../sv/README.md) | [Tagalogščina (filipinščina)](../tl/README.md) | [Tamilščina](../ta/README.md) | [Telugu](../te/README.md) | [Tajščina](../th/README.md) | [Turščina](../tr/README.md) | [Ukrajinščina](../uk/README.md) | [Urdujščina](../ur/README.md) | [Vietnamščina](../vi/README.md)

> **Želite klonirati repozitorij lokalno??**
>
> Ta repozitorij vključuje prevode v več kot 50 jezikov, kar znatno poveča velikost prenosa. Če ga želite klonirati brez prevodov, uporabite delni prevzem:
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
> Tako boste dobili vse, kar potrebujete za dokončanje tečaja, prenos pa bo precej hitrejši.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Če želite, da so podprti dodatni prevodi, so navedeni [tukaj](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Uvod

Dobrodošli v tečaju **EdgeAI za začetnike** – vaši celoviti poti v preobrazbeni svet umetne inteligence na robu omrežja. Ta tečaj premošča vrzel med zmogljivostmi umetne inteligence in praktično uporabo v resničnem svetu na robnih napravah ter vam omogoča, da izkoristite potencial UI neposredno tam, kjer nastajajo podatki in je treba sprejemati odločitve.

### Kaj se boste naučili

Ta tečaj vas popelje od temeljnih konceptov do implementacij, pripravljenih za produkcijsko okolje, in zajema:
- **majhni jezikovni modeli (SLM-ji)** optimizirani za uporabo na robnih napravah
- **optimizacija glede na strojno opremo** na različnih platformah
- **sklepanje v realnem času** z zmogljivostmi za ohranjanje zasebnosti
- **uvajanje v produkcijsko okolje** strategije za poslovne aplikacije

### Zakaj je UI na robu omrežja pomembna

UI na robu omrežja predstavlja spremembo paradigme, ki naslavlja ključne sodobne izzive:
- **Zasebnost in varnost**: Občutljive podatke obdelujte lokalno, brez izpostavljanja oblaku
- **Učinkovitost v realnem času**: Odpravite zakasnitev omrežja pri časovno kritičnih aplikacijah
- **Stroškovna učinkovitost**: Zmanjšajte stroške pasovne širine in računalništva v oblaku
- **Zanesljivo delovanje**: Ohranite delovanje tudi med izpadi omrežja
- **Skladnost s predpisi**: Izpolnite zahteve glede suverenosti podatkov

### UI na robu omrežja

UI na robu omrežja pomeni lokalno izvajanje algoritmov UI in jezikovnih modelov na strojni opremi blizu mesta nastanka podatkov, brez zanašanja na oblačne vire za sklepanje. Zmanjšuje zakasnitev, izboljšuje zasebnost in omogoča sprejemanje odločitev v realnem času.

### Osnovna načela:
- **sklepanje na napravi**: Modeli UI se izvajajo na robnih napravah (telefonih, usmerjevalnikih, mikrokontrolerjih in industrijskih računalnikih)
- **delovanje brez povezave**: Deluje brez stalne internetne povezave
- **majhna zakasnitev**: Takojšnji odzivi, primerni za sisteme v realnem času
- **suverenost podatkov**: Občutljivi podatki ostanejo lokalni, kar izboljšuje varnost in skladnost

### Majhni jezikovni modeli (SLM-ji)

SLM-ji, kot so Phi-4, Mistral-7B in Gemma, so optimizirane različice večjih LLM-jev, naučene ali destilirane za:
- **manjši pomnilniški odtis**: Učinkovito uporabo omejenega pomnilnika robnih naprav
- **manjše računske zahteve**: Optimizacijo za zmogljivost procesorjev in robnih grafičnih procesorjev
- **hitrejši zagon**: Hitro inicializacijo za odzivne aplikacije

Omogočajo zmogljive NLP-zmožnosti, hkrati pa upoštevajo omejitve:
- **vgrajenih sistemov**: naprav IoT in industrijskih krmilnikov
- **mobilnih naprav**: pametnih telefonov in tabličnih računalnikov z možnostjo delovanja brez povezave
- **naprav IoT**: senzorjev in pametnih naprav z omejenimi viri
- **robnih strežnikov**: lokalnih procesnih enot z omejenimi viri grafičnega procesorja
- **osebnih računalnikov**: scenarijev uporabe namiznih in prenosnih računalnikov

## Moduli tečaja in navigacija

| Modul | Tema | Področje fokusa | Ključna vsebina | Raven | Trajanje |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Uvod v EdgeAI](./introduction.md) | Temelji in kontekst | Pregled EdgeAI • Industrijske uporabe • Uvod v SLM-je • Učni cilji | Začetna | 1–2 uri |
| [📚 01](../../Module01) | [Osnove EdgeAI](./Module01/README.md) | Primerjava UI v oblaku in na robu omrežja | Osnove EdgeAI • Študije primerov iz resničnega sveta • Priročnik za implementacijo • Uvajanje na robu omrežja | Začetna | 3–4 ure |
| [🧠 02](../../Module02) | [Temelji modelov SLM](./Module02/README.md) | Družine modelov in arhitektura | Družina Phi • Družina Qwen • Družina Gemma • BitNET • μModel • Phi-Silica | Začetna | 4–5 ur |
| [🚀 03](../../Module03) | [Praksa uvajanja SLM-jev](./Module03/README.md) | Lokalno uvajanje in uvajanje v oblaku | Napredno učenje • Lokalno okolje • Uvajanje v oblaku | Srednja | 4–5 ur |
| [⚙️ 04](../../Module04) | [Zbirka orodij za optimizacijo modelov](./Module04/README.md) | Večplatformska optimizacija | Uvod • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Sinteza poteka dela | Srednja | 5–6 ur |
| [🔧 05](../../Module05) | [SLMOps v produkciji](./Module05/README.md) | Produkcijsko delovanje | Uvod v SLMOps • Destilacija modelov • Dodatno učenje • Uvajanje v produkcijo | Napredna | 5–6 ur |
| [🤖 06](../../Module06) | [Agenti UI in klicanje funkcij](./Module06/README.md) | Ogrodja agentov in MCP | Uvod v agente • Klicanje funkcij • Model Context Protocol | Napredna | 4–5 ur |
| [💻 07](../../Module07) | [Implementacija na platformah](./Module07/README.md) | Večplatformski primeri | AI Toolkit • Foundry Local • Razvoj za Windows | Napredna | 3–4 ure |
| [🏭 08](../../Module08) | [Zbirka orodij Foundry Local](./Module08/README.md) | Primeri, pripravljeni za produkcijo | Vzorčne aplikacije (podrobnosti spodaj) | Strokovna | Različno; glejte ocene trajanja v razdelku |

### 🏭 **Modul 08: Vzorčne aplikacije**

- [01: Hiter začetek z REST Chat](./Module08/samples/01/README.md)
- [02: Integracija z OpenAI SDK](./Module08/samples/02/README.md)
- [03: Odkrivanje in primerjalno testiranje modelov](./Module08/samples/03/README.md)
- [04: Aplikacija RAG s Chainlit](./Module08/samples/04/README.md)
- [05: Orkestracija več agentov](./Module08/samples/05/README.md)
- [06: Usmerjevalnik modelov kot orodij](./Module08/samples/06/README.md)
- [07: Neposredni odjemalec API](./Module08/samples/07/README.md)
- [08: Aplikacija za klepet v sistemu Windows 11](./Module08/samples/08/README.md)
- [09: Napredni sistem z več agenti](./Module08/samples/09/README.md)
- [10: Ogrodje Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Delavnica: praktična učna pot**

Celovito gradivo za praktično delavnico z implementacijami, pripravljenimi za produkcijo:

- **[Vodnik po delavnici](./Workshop/Readme.md)** - Celotni učni cilji, rezultati in navigacija po virih
- **Primeri v Pythonu** (6 srečanj) - Posodobljeno z najboljšimi praksami, obravnavo napak in izčrpno dokumentacijo
- **Zvezki Jupyter** (8 interaktivnih) - Vadnice po korakih z merili uspešnosti in spremljanjem zmogljivosti
- **Vodniki za srečanja** - Podrobni vodniki v obliki Markdown za vsako srečanje delavnice
- **Orodja za preverjanje** - Skripte za preverjanje kakovosti kode in izvajanje hitrih testov

**Kaj boste izdelali:**
- Lokalne aplikacije za klepet z UI s podporo za pretočno generiranje
- Cevovode RAG z vrednotenjem kakovosti (RAGAS)
- Orodja za primerjalno testiranje in primerjavo več modelov
- Sisteme za orkestracijo več agentov
- Inteligentno usmerjanje modelov z izbiro glede na opravilo

### 🎙️ **Delavnica o agentih: praktično delo – AI Podcast Studio**

Od začetka izdelajte produkcijski cevovod za podcaste, ki ga poganja UI! V tej poglobljeni delavnici se boste naučili ustvariti celovit sistem z več agenti, ki zamisli pretvori v profesionalne epizode podcastov.

**[🎬 Začnite delavnico AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Vaša naloga**: Zaženite »Future Bytes« — tehnološki podcast, ki ga v celoti poganjajo agenti UI, ki jih boste ustvarili sami. Brez odvisnosti od oblaka in stroškov API-ja — vse se izvaja lokalno na vašem računalniku.

**Zakaj je to nekaj posebnega:**
- **🤖 Resnična orkestracija več agentov** - Ustvarite specializirane agente UI, ki raziskujejo, pišejo in ustvarjajo zvok
- **🎯 Celovit produkcijski cevovod** - Od izbire teme do končnega zvočnega posnetka podcasta
- **💻 100-odstotno lokalno uvajanje** - Uporablja Ollama in lokalne modele (Qwen-3-8B) za popolno zasebnost in nadzor
- **🎤 Integracija pretvorbe besedila v govor** - Skripte pretvorite v naravno zveneče pogovore z več govorci
- **✋ Delovni tokovi s človekom v zanki** - Koraki za odobritev zagotavljajo kakovost in hkrati ohranjajo avtomatizacijo

**Učna pot v treh dejanjih:**

| Dejanje | Poudarek | Ključne spretnosti | Trajanje |
|-----|-------|------------|----------|
| **[Dejanje 1: Spoznajte svoje pomočnike z umetno inteligenco](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Ustvarite svojega prvega agenta z umetno inteligenco | Integracija orodij • Iskanje po spletu • Reševanje problemov • Agentično sklepanje | 2–3 ure |
| **[Dejanje 2: Sestavite svojo produkcijsko ekipo](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Usklajujte več agentov | Usklajevanje ekipe • Delovni tokovi odobritev • Vmesnik DevUI • Človeški nadzor | 3–4 ure |
| **[Dejanje 3: Oživite svoj podkast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Ustvarite zvok podkasta | Pretvorba besedila v govor • Sinteza govora z več govorci • Dolgi zvočni posnetki • Popolna avtomatizacija | 2–3 ure |

**Uporabljene tehnologije:**
- **Microsoft Agent Framework** - Orkestracija in usklajevanje več agentov
- **Ollama** - Lokalno izvajalno okolje za modele umetne inteligence (oblak ni potreben)
- **Qwen-3-8B** - Odprtokodni jezikovni model, optimiziran za agentska opravila
- **API-ji za pretvorbo besedila v govor** - Sinteza naravnega govora za ustvarjanje podkastov

**Podpora strojni opremi:**
- ✅ **Način CPU** - Deluje na vsakem sodobnem računalniku (Priporočeno je vsaj 8 GB RAM-a)
- 🚀 **Pospeševanje z GPU-jem** - Bistveno hitrejše sklepanje z grafičnimi procesorji NVIDIA/AMD
- ⚡ **Podpora za NPU** - Pospeševanje z nevronsko procesno enoto naslednje generacije

**Primerno za:**
- Razvijalce, ki se učijo o sistemih umetne inteligence z več agenti
- Vse, ki jih zanimata avtomatizacija in delovni tokovi z umetno inteligenco
- Ustvarjalce vsebin, ki raziskujejo produkcijo s pomočjo umetne inteligence
- Študente, ki preučujejo praktične vzorce orkestracije umetne inteligence

**Začnite ustvarjati**: [🎙️ Delavnica: Studio podkastov z umetno inteligenco →](./WorkshopForAgentic/README.md)

### 📊 **Povzetek učne poti**
- **Začetna pot**: Modula 01–02, ki obravnavata osnove Edge AI in družine modelov SLM
- **Srednja pot**: Modula 03–04, ki obravnavata lokalno uvajanje in uvajanje v oblaku ter optimizacijo modelov
- **Napredna pot**: Moduli 05–07, ki obravnavajo SLMOps, agente umetne inteligence in implementacijo platforme
- **Ekspertna pot**: Modul 08 z desetimi vzorci Foundry Local

## Kaj boste ustvarili

### 🎯 Ključne kompetence
- **Arhitektura Edge AI**: Načrtovanje sistemov umetne inteligence, ki najprej delujejo lokalno in se povezujejo z oblakom
- **Optimizacija modelov**: Kvantizirajte in stisnite modele za uvajanje na robnih napravah, nato pa na ciljni napravi izmerite kakovost in zmogljivost
- **Uvajanje na več platformah**: Sistemi Windows, mobilni in vgrajeni sistemi ter hibridni sistemi oblak–rob
- **Delovanje v produkciji**: Spremljanje, skaliranje in vzdrževanje Edge AI v produkciji

### 🏗️ Praktični projekti
- **Aplikacije za klepet Foundry Local**: Izvorna aplikacija za Windows 11 z možnostjo preklapljanja med modeli
- **Sistemi z več agenti**: Koordinator s specializiranimi agenti za zapletene delovne tokove  
- **Aplikacije RAG**: Lokalna obdelava dokumentov z vektorskim iskanjem
- **Usmerjevalniki modelov**: Inteligentna izbira modela na podlagi analize opravila
- **Ogrodja API-jev**: Odjemalci, pripravljeni za produkcijo, s pretakanjem in spremljanjem stanja
- **Večplatformska orodja**: LangChain/vzorci integracije za Semantic Kernel

### 🏢 Uporaba v panogah
**Proizvodnja** • **Zdravstvo** • **Avtonomna vozila** • **Pametna mesta** • **Mobilne aplikacije**

## Hitri začetek

**Priporočena učna pot** (čas je odvisen od izbranih modulov, vzorcev in vaj):

0. **📖 Uvod** ([Introduction.md](./introduction.md)): osnove EdgeAI + kontekst panoge + učni okvir
1. **📚 Osnove** (Modula 01–02): koncepti EdgeAI + družine modelov SLM
2. **⚙️ Optimizacija** (Modula 03–04): ogrodja za uvajanje + kvantizacijo  
3. **🚀 Produkcija** (Modula 05–06): SLMOps + agenti umetne inteligence + klicanje funkcij
4. **💻 Implementacija** (Modula 07–08): vzorci platforme + nabor orodij Foundry Local

Vsak modul vključuje teorijo, praktične vaje in vzorce kode, pripravljene za produkcijo.

## Vpliv na kariero

**Tehnične vloge**: Arhitekt rešitev EdgeAI • Inženir strojnega učenja (Edge) • Razvijalec umetne inteligence za IoT • Razvijalec mobilnih rešitev z umetno inteligenco

**Panoge**: Proizvodnja 4.0 • Zdravstvena tehnologija • Avtonomni sistemi • FinTech • Zabavna elektronika

**Projekti za portfelj**: Sistemi z več agenti • Produkcijske aplikacije RAG • Večplatformsko uvajanje • Optimizacija zmogljivosti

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

## Poudarki tečaja

✅ **Postopno učenje**: Teorija → praksa → uvajanje v produkcijo  
✅ **Resnični primeri uporabe**: Microsoft, Japan Airlines, implementacije v podjetjih  
✅ **Praktični vzorci**: 10 vzorcev Foundry Local, 6 delavnic s sejami Python in 8 beležnic
✅ **Poudarek na zmogljivosti**: Na ciljni napravi izmerite kakovost modela, zakasnitev in porabo virov
✅ **Več platform**: Windows, mobilne in vgrajene naprave, hibridno okolje oblak–rob  
✅ **Pripravljeno za produkcijo**: Spremljanje, skaliranje, varnost in ogrodja za skladnost

📖 **[Na voljo je učni priročnik](STUDY_GUIDE.md)**: Strukturirane učne poti in orodja za samoocenjevanje; izberite dejavnosti glede na čas, ki ga imate na voljo.

---

**EdgeAI predstavlja prihodnost uvajanja umetne inteligence**: najprej lokalno, z varovanjem zasebnosti in učinkovito. Usvojite te spretnosti in ustvarite naslednjo generacijo inteligentnih aplikacij.

## Drugi tečaji

Naša ekipa ustvarja tudi druge tečaje! Oglejte si:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j za začetnike](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js za začetnike](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain za začetnike](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenti
[![AZD za začetnike](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI za začetnike](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP za začetnike](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenti umetne inteligence za začetnike](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija o generativni umetni inteligenci
[![Generativna umetna inteligenca za začetnike](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generativna umetna inteligenca (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Temeljno učenje
[![Strojno učenje za začetnike](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Podatkovna znanost za začetnike](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Umetna inteligenca za začetnike](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kibernetska varnost za začetnike](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Spletni razvoj za začetnike](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT za začetnike](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Razvoj XR za začetnike](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serija Copilot
[![Copilot za programiranje s pomočjo umetne inteligence](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot za C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Pustolovščina s Copilotom](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Pomoč

Če se zataknete ali imate vprašanja o ustvarjanju aplikacij z umetno inteligenco, se pridružite:

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Če želite podati povratne informacije o izdelku ali prijaviti napake med ustvarjanjem, obiščite:

[![Forum za razvijalce Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->