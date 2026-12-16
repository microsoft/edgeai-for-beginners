# EdgeAI pentru începători 


![Imaginea de copertă a cursului](../../translated_images/ro/cover.eb18d1b9605d754b.webp)

[![Contribuitori GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Probleme GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Solicitări de extragere GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Contribuțiile prin solicitări de extragere sunt binevenite](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Fork-uri GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Urmați acești pași pentru a începe să utilizați aceste resurse:

1. **Creați un fork al depozitului**: Faceți clic pe [![fork-uri GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clonați depozitul**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Alăturați-vă comunității Discord Azure AI Foundry și întâlniți experți și alți dezvoltatori**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Suport pentru mai multe limbi

#### Traduceri întreținute cu [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabă](../ar/README.md) | [Bengaleză](../bn/README.md) | [Bulgară](../bg/README.md) | [Birmană (Myanmar)](../my/README.md) | [Chineză (Simplificată)](../zh-CN/README.md) | [Chineză (Tradițională, Hong Kong)](../zh-HK/README.md) | [Chineză (Tradițională, Macao)](../zh-MO/README.md) | [Chineză (Tradițională, Taiwan)](../zh-TW/README.md) | [Croată](../hr/README.md) | [Cehă](../cs/README.md) | [Daneză](../da/README.md) | [Neerlandeză](../nl/README.md) | [Estonă](../et/README.md) | [Finlandeză](../fi/README.md) | [Franceză](../fr/README.md) | [Germană](../de/README.md) | [Greacă](../el/README.md) | [Ebraică](../he/README.md) | [Hindi](../hi/README.md) | [Maghiară](../hu/README.md) | [Indoneziană](../id/README.md) | [Italiană](../it/README.md) | [Japoneză](../ja/README.md) | [Kannada](../kn/README.md) | [Khmeră](../km/README.md) | [Coreeană](../ko/README.md) | [Lituaniană](../lt/README.md) | [Malaeză](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepaleză](../ne/README.md) | [Pidgin nigerian](../pcm/README.md) | [Norvegiană](../no/README.md) | [Persană (Farsi)](../fa/README.md) | [Poloneză](../pl/README.md) | [Portugheză (Brazilia)](../pt-BR/README.md) | [Portugheză (Portugalia)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Română](./README.md) | [Rusă](../ru/README.md) | [Sârbă (Chirilică)](../sr/README.md) | [Slovacă](../sk/README.md) | [Slovenă](../sl/README.md) | [Spaniolă](../es/README.md) | [Swahili](../sw/README.md) | [Suedeză](../sv/README.md) | [Tagalog (Filipineză)](../tl/README.md) | [Tamilă](../ta/README.md) | [Telugu](../te/README.md) | [Thailandeză](../th/README.md) | [Turcă](../tr/README.md) | [Ucraineană](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnameză](../vi/README.md)

> **Preferați să clonați local??**
>
> Acest depozit include traduceri în peste 50 de limbi, ceea ce mărește semnificativ dimensiunea descărcării. Pentru a clona depozitul fără traduceri, utilizați o extragere parțială:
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
> Astfel, obțineți tot ce vă trebuie pentru a parcurge cursul, cu o descărcare mult mai rapidă.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Dacă doriți să vedeți limbile suplimentare acceptate pentru traducere, acestea sunt enumerate [aici](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introducere

Bine ați venit la **EdgeAI pentru începători** – călătoria dumneavoastră cuprinzătoare în lumea transformatoare a inteligenței artificiale la marginea rețelei. Acest curs face legătura între capabilitățile puternice ale inteligenței artificiale și implementarea practică, în lumea reală, pe dispozitive edge, ajutându-vă să valorificați potențialul AI chiar acolo unde sunt generate datele și trebuie luate deciziile.

### Ce veți învăța

Acest curs vă conduce de la conceptele fundamentale la implementări pregătite pentru producție și acoperă:
- **Modele lingvistice mici (SLM-uri)** optimizate pentru implementarea pe dispozitive edge
- **Optimizare adaptată hardware-ului** pe diverse platforme
- **Inferență în timp real** cu capabilități de protejare a confidențialității
- **Implementare în producție** strategii pentru aplicații de întreprindere

### De ce contează EdgeAI

AI la marginea rețelei reprezintă o schimbare de paradigmă care răspunde provocărilor moderne esențiale:
- **Confidențialitate și securitate**: Procesați local datele sensibile, fără a le expune în cloud
- **Performanță în timp real**: Eliminați latența rețelei pentru aplicațiile critice din punct de vedere al timpului
- **Eficiență a costurilor**: Reduceți cheltuielile pentru lățimea de bandă și calculul în cloud
- **Operațiuni reziliente**: Mențineți funcționalitatea în timpul întreruperilor rețelei
- **Conformitate cu reglementările**: Respectați cerințele privind suveranitatea datelor

### AI la marginea rețelei

AI la marginea rețelei se referă la rularea locală a algoritmilor AI și a modelelor lingvistice pe hardware, aproape de locul în care sunt generate datele, fără a depinde de resurse cloud pentru inferență. Reduce latența, îmbunătățește confidențialitatea și permite luarea deciziilor în timp real.

### Principii de bază:
- **Inferență pe dispozitiv**: Modelele AI rulează pe dispozitive edge (telefoane, routere, microcontrolere, PC-uri industriale)
- **Funcționare offline**: Funcționează fără o conexiune permanentă la internet
- **Latență redusă**: Răspunsuri imediate, potrivite pentru sistemele în timp real
- **Suveranitatea datelor**: Păstrează local datele sensibile, îmbunătățind securitatea și conformitatea

### Modele lingvistice mici (SLM-uri)

SLM-urile precum Phi-4, Mistral-7B și Gemma sunt versiuni optimizate ale LLM-urilor mai mari—antrenate sau distilate pentru:
- **Amprentă de memorie redusă**: Utilizarea eficientă a memoriei limitate a dispozitivelor edge
- **Necesar de calcul mai redus**: Optimizate pentru performanța CPU-urilor și GPU-urilor edge
- **Pornire mai rapidă**: Inițializare rapidă pentru aplicații receptive

Acestea oferă capabilități NLP puternice, respectând în același timp constrângerile:
- **Sistemelor încorporate**: Dispozitive IoT și controlere industriale
- **Dispozitivelor mobile**: Telefoane inteligente și tablete cu funcționalități offline
- **Dispozitivelor IoT**: Senzori și dispozitive inteligente cu resurse limitate
- **Serverelor edge**: Unități de procesare locale cu resurse GPU limitate
- **Calculatoarelor personale**: Scenarii de implementare pe desktop și laptop

## Modulele cursului și navigarea

| Modul | Subiect | Domeniu de interes | Conținut principal | Nivel | Durată |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introducere în EdgeAI](./introduction.md) | Fundamente și context | Prezentare generală EdgeAI • Aplicații industriale • Introducere în SLM-uri • Obiective de învățare | Începător | 1–2 ore |
| [📚 01](../../Module01) | [Fundamentele EdgeAI](./Module01/README.md) | Comparație între AI în cloud și AI la marginea rețelei | Fundamentele EdgeAI • Studii de caz din lumea reală • Ghid de implementare • Implementare edge | Începător | 3–4 ore |
| [🧠 02](../../Module02) | [Fundamentele modelelor SLM](./Module02/README.md) | Familii de modele și arhitectură | Familia Phi • Familia Qwen • Familia Gemma • BitNET • μModel • Phi-Silica | Începător | 4–5 ore |
| [🚀 03](../../Module03) | [Exerciții practice de implementare a SLM-urilor](./Module03/README.md) | Implementare locală și în cloud | Învățare avansată • Mediu local • Implementare în cloud | Intermediar | 4–5 ore |
| [⚙️ 04](../../Module04) | [Set de instrumente pentru optimizarea modelelor](./Module04/README.md) | Optimizare multiplatformă | Introducere • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Sinteza fluxului de lucru | Intermediar | 5–6 ore |
| [🔧 05](../../Module05) | [SLMOps în producție](./Module05/README.md) | Operațiuni în producție | Introducere în SLMOps • Distilarea modelelor • Ajustarea fină • Implementarea în producție | Avansat | 5–6 ore |
| [🤖 06](../../Module06) | [Agenți AI și apelarea funcțiilor](./Module06/README.md) | Cadre pentru agenți și MCP | Introducere în agenți • Apelarea funcțiilor • Protocolul de context al modelului | Avansat | 4–5 ore |
| [💻 07](../../Module07) | [Implementarea pe platforme](./Module07/README.md) | Exemple multiplatformă | AI Toolkit • Foundry Local • Dezvoltare pentru Windows | Avansat | 3–4 ore |
| [🏭 08](../../Module08) | [Setul de instrumente Foundry Local](./Module08/README.md) | Exemple pregătite pentru producție | Aplicații exemplificative (consultați detaliile de mai jos) | Expert | Variabilă; consultați estimările din secțiune |

### 🏭 **Modulul 08: Aplicații exemplificative**

- [01: Pornire rapidă pentru chat REST](./Module08/samples/01/README.md)
- [02: Integrare cu SDK-ul OpenAI](./Module08/samples/02/README.md)
- [03: Descoperirea și evaluarea comparativă a modelelor](./Module08/samples/03/README.md)
- [04: Aplicație RAG cu Chainlit](./Module08/samples/04/README.md)
- [05: Orchestrarea mai multor agenți](./Module08/samples/05/README.md)
- [06: Router pentru modele ca instrumente](./Module08/samples/06/README.md)
- [07: Client API direct](./Module08/samples/07/README.md)
- [08: Aplicație de chat pentru Windows 11](./Module08/samples/08/README.md)
- [09: Sistem avansat cu mai mulți agenți](./Module08/samples/09/README.md)
- [10: Cadru Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Atelier: parcurs practic de învățare**

Materiale complete pentru un atelier practic, cu implementări pregătite pentru producție:

- **[Ghidul atelierului](./Workshop/Readme.md)** - Obiective de învățare, rezultate și navigare în resurse, toate incluse
- **Exemple Python** (6 sesiuni) - Actualizate cu cele mai bune practici, tratarea erorilor și documentație cuprinzătoare
- **Notebook-uri Jupyter** (8 interactive) - Tutoriale pas cu pas, cu evaluări comparative și monitorizarea performanței
- **Ghiduri de sesiune** - Ghiduri detaliate în Markdown pentru fiecare sesiune a atelierului
- **Instrumente de validare** - Scripturi pentru verificarea calității codului și rularea testelor de bază

**Ce veți crea:**
- Aplicații locale de chat AI cu suport pentru redarea în flux
- Fluxuri RAG cu evaluarea calității (RAGAS)
- Instrumente pentru evaluarea comparativă și compararea mai multor modele
- Sisteme de orchestrare cu mai mulți agenți
- Rutare inteligentă a modelelor, cu selecție bazată pe sarcini

### 🎙️ **Atelier despre agenți: exerciții practice – Studioul de podcasturi AI**

Construiți de la zero un flux de producție pentru podcasturi bazat pe AI! Acest atelier captivant vă învață să creați un sistem complet cu mai mulți agenți, care transformă ideile în episoade de podcast profesionale.

**[🎬 Începeți atelierul Studioul de podcasturi AI](./WorkshopForAgentic/README.md)**

**Misiunea dumneavoastră**: Lansați „Future Bytes” — un podcast tehnologic alimentat în întregime de agenți AI pe care îi veți crea chiar dumneavoastră. Fără dependențe de cloud, fără costuri API — totul rulează local pe computerul dumneavoastră.

**Ce îl face unic:**
- **🤖 Orchestrare reală cu mai mulți agenți** - Creați agenți AI specializați care cercetează, redactează și produc materiale audio
- **🎯 Flux complet de producție** - De la selectarea subiectului până la obținerea materialului audio final al podcastului
- **💻 Implementare 100% locală** - Utilizează Ollama și modele locale (Qwen-3-8B) pentru confidențialitate și control complet
- **🎤 Integrarea conversiei textului în vorbire** - Transformă scenariile în conversații naturale cu mai mulți vorbitori
- **✋ Fluxuri de lucru cu intervenție umană** - Etapele de aprobare asigură calitatea, menținând automatizarea

**Parcurs de învățare în trei acte:**

| Act | Obiectiv | Competențe-cheie | Durată |
|-----|-------|------------|----------|
| **[Actul 1: Fă cunoștință cu asistenții AI](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Construiește primul tău agent AI | Integrarea instrumentelor • Căutare pe web • Rezolvarea problemelor • Raționament agentic | 2-3 ore |
| **[Actul 2: Asamblează echipa de producție](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Coordonează mai mulți agenți | Coordonarea echipei • Fluxuri de aprobare • Interfața DevUI • Supraveghere umană | 3-4 ore |
| **[Actul 3: Dă viață podcastului tău](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generează sunet pentru podcast | Conversie text în vorbire • Sinteză cu mai mulți vorbitori • Audio de lungă durată • Automatizare completă | 2-3 ore |

**Tehnologii utilizate:**
- **Microsoft Agent Framework** - Orchestrarea și coordonarea mai multor agenți
- **Ollama** - Rulare locală a modelelor AI (nu este necesar cloudul)
- **Qwen-3-8B** - Model lingvistic open-source optimizat pentru sarcini agentice
- **API-uri de conversie text în vorbire** - Sinteză vocală naturală pentru generarea de podcasturi

**Suport hardware:**
- ✅ **Mod CPU** - Funcționează pe orice computer modern (Se recomandă minimum 8 GB RAM)
- 🚀 **Accelerare GPU** - Inferență semnificativ mai rapidă cu GPU-uri NVIDIA/AMD
- ⚡ **Suport NPU** - Accelerare de ultimă generație cu unitatea de procesare neuronală

**Ideal pentru:**
- Dezvoltatori care învață despre sistemele AI cu mai mulți agenți
- Oricine este interesat de automatizarea și fluxurile de lucru AI
- Creatori de conținut care explorează producția asistată de AI
- Studenți care studiază tipare practice de orchestrare AI

**Începe să construiești**: [🎙️ Atelierul The AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Rezumatul parcursului de învățare**
- **Parcurs pentru începători**: Modulele 01-02, despre elementele fundamentale Edge AI și familiile de modele SLM
- **Parcurs intermediar**: Modulele 03-04, despre implementarea locală și în cloud și optimizarea modelelor
- **Parcurs avansat**: Modulele 05-07, despre SLMOps, agenți AI și implementarea platformelor
- **Parcurs pentru experți**: Modulul 08, cu zece exemple Foundry Local

## Ce vei construi

### 🎯 Competențe de bază
- **Arhitectură Edge AI**: Proiectează sisteme AI cu prioritate locală și integrare în cloud
- **Optimizarea modelelor**: Cuantizează și comprimă modelele pentru implementarea la marginea rețelei, apoi măsoară calitatea și performanța pe dispozitivul țintă
- **Implementare pe mai multe platforme**: Sisteme Windows, mobile, încorporate și hibride cloud-edge
- **Operațiuni în producție**: Monitorizarea, scalarea și întreținerea AI Edge în producție

### 🏗️ Proiecte practice
- **Aplicații de chat Foundry Local**: Aplicație nativă pentru Windows 11, cu posibilitatea de a schimba modelele
- **Sisteme cu mai mulți agenți**: Coordonator cu agenți specializați pentru fluxuri de lucru complexe  
- **Aplicații RAG**: Procesarea locală a documentelor cu căutare vectorială
- **Rutere de modele**: Selectarea inteligentă a modelelor pe baza analizei sarcinii
- **Cadre de lucru API**: Clienți pregătiți pentru producție, cu streaming și monitorizarea stării de funcționare
- **Instrumente multiplatformă**: LangChain/Tipare de integrare Semantic Kernel

### 🏢 Aplicații industriale
**Producție** • **Sănătate** • **Vehicule autonome** • **Orașe inteligente** • **Aplicații mobile**

## Pornire rapidă

**Parcurs de învățare recomandat** (durata depinde de modulele, exemplele și exercițiile pe care le alegi):

0. **📖 Introducere** ([Introduction.md](./introduction.md)): Fundamentele EdgeAI + context industrial + cadru de învățare
1. **📚 Fundamente** (Modulele 01-02): Concepte EdgeAI + familii de modele SLM
2. **⚙️ Optimizare** (Modulele 03-04): Cadre de lucru pentru implementare + cuantizare  
3. **🚀 Producție** (Modulele 05-06): SLMOps + agenți AI + apelarea funcțiilor
4. **💻 Implementare** (Modulele 07-08): Exemple de platformă + setul de instrumente Foundry Local

Fiecare modul include teorie, exerciții practice și exemple de cod pregătite pentru producție.

## Impact profesional

**Roluri tehnice**: Arhitect de soluții EdgeAI • Inginer ML (Edge) • Dezvoltator AI pentru IoT • Dezvoltator AI pentru dispozitive mobile

**Domenii industriale**: Producție 4.0 • Tehnologii medicale • Sisteme autonome • FinTech • Electronice de larg consum

**Proiecte de portofoliu**: Sisteme cu mai mulți agenți • Aplicații RAG pentru producție • Implementare multiplatformă • Optimizarea performanței

## Structura depozitului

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

## Puncte forte ale cursului

✅ **Învățare progresivă**: Teorie → Practică → Implementare în producție  
✅ **Studii de caz reale**: Microsoft, Japan Airlines, implementări la nivel de întreprindere  
✅ **Exemple practice**: 10 exemple Foundry Local, 6 sesiuni Python de atelier și 8 notebookuri
✅ **Accent pe performanță**: Măsoară calitatea modelului, latența și utilizarea resurselor pe dispozitivul țintă
✅ **Multiplatformă**: Windows, dispozitive mobile, sisteme încorporate, soluții hibride cloud-edge  
✅ **Pregătit pentru producție**: Monitorizare, scalare, securitate, cadre de conformitate

📖 **[Ghid de studiu disponibil](STUDY_GUIDE.md)**: Parcursuri de învățare structurate și instrumente de autoevaluare; alege activități potrivite timpului de care dispui.

---

**EdgeAI reprezintă viitorul implementării AI**: cu prioritate locală, care protejează confidențialitatea și este eficientă. Stăpânește aceste competențe pentru a construi următoarea generație de aplicații inteligente.

## Alte cursuri

Echipa noastră creează și alte cursuri! Descoperă:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pentru începători](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pentru începători](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pentru începători](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenți
[![AZD pentru începători](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI pentru începători](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pentru începători](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenți AI pentru începători](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria despre IA generativă
[![IA generativă pentru începători](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativă (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativă (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativă (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Învățare de bază
[![ML pentru începători](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Știința datelor pentru începători](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI pentru începători](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Securitate cibernetică pentru începători](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Dezvoltare web pentru începători](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pentru începători](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Dezvoltare XR pentru începători](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria Copilot
[![Copilot pentru programare în pereche cu AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pentru C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Obține ajutor

Dacă întâmpini dificultăți sau ai întrebări despre crearea aplicațiilor AI, alătură-te:

[![Discordul Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Dacă ai feedback despre produs sau întâmpini erori în timpul dezvoltării, accesează:

[![Forumul pentru dezvoltatori Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->