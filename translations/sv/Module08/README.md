# Modul 08: Praktiskt arbete med Microsoft Foundry Local – komplett utvecklarverktygslåda

## Översikt

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) representerar nästa generation av edge-AI-utveckling och ger utvecklare kraftfulla verktyg för att bygga, distribuera och skala AI-program lokalt med sömlös integration med Azure AI Foundry. Modulen ger en heltäckande genomgång av Foundry Local, från installation till avancerad agentutveckling.

**Nyckeltekniker:**
- Microsoft Foundry Local CLI och SDK
- Azure AI Foundry-integrering
- Inferens av modeller på enheten
- Lokal modellcachelagring och optimering
- Agentbaserade arkitekturer

## Lärandemål

När du har slutfört den här modulen kommer du att kunna:

- **Bemästra Foundry Local**: Installera, konfigurera och optimera för utveckling i Windows 11
- **Distribuera olika modeller**: Köra phi-, qwen-, deepseek- och GPT-modeller lokalt med CLI-kommandon
- **Bygga produktionslösningar**: Skapa AI-program med avancerad promptteknik och dataintegrering
- **Utnyttja ekosystemet med öppen källkod**: Integrera Hugging Face-modeller och bidrag från communityn
- **Utveckla AI-agenter**: Bygga intelligenta agenter med förankrings- och orkestreringsfunktioner
- **Implementera företagsmönster**: Skapa modulära, skalbara AI-lösningar för produktionsdistribution

## Modulens upplägg

### [1: Kom igång med Foundry Local](./01.FoundryLocalSetup.md)
**Fokus**: Installation, CLI-konfiguration, modelldistribution och hårdvaruoptimering

**Nyckelämnen**: Fullständig installation • CLI-kommandon • Modellcachelagring • Hårdvaruacceleration • Distribution av flera modeller

**Exempel**: [Snabbstart för REST-chatt](./samples/01/README.md) • [OpenAI SDK-integrering](./samples/02/README.md) • [Modellidentifiering och prestandamätning](./samples/03/README.md)

**Längd**: 2–3 timmar | **Nivå**: Nybörjare

---

### [2: Bygg AI-lösningar med Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Fokus**: Avancerad promptteknik, dataintegrering och molnanslutning

**Nyckelämnen**: Promptteknik • Dataintegrering • Azure-arbetsflöden • Prestandaoptimering • Övervakning

**Exempel**: [Chainlit RAG-program](./samples/04/README.md)

**Längd**: 2–3 timmar | **Nivå**: Medelnivå

---

### [3: Modeller med öppen källkod i Foundry Local](./03.OpenSourceModels.md)
**Fokus**: Hugging Face-integrering, BYOM-strategier och communitymodeller

**Nyckelämnen**: Hugging Face-integrering • Ta med egen modell • Insikter från Model Mondays • Bidrag från communityn • Modellval

**Exempel**: [Orkestrering av flera agenter](./samples/05/README.md)

**Längd**: 2–3 timmar | **Nivå**: Medelnivå

---

### [4: Utforska banbrytande modeller](./04.CuttingEdgeModels.md)
**Fokus**: LLM jämfört med SLM, EdgeAI-implementering och avancerade demonstrationer

**Nyckelämnen**: Modelljämförelse • Inferens på edge-enhet jämfört med i molnet • Phi + ONNX Runtime • Chainlit RAG-program • WebGPU-optimering

**Exempel**: [Router för modeller som verktyg](./samples/06/README.md)

**Längd**: 3–4 timmar | **Nivå**: Avancerad

---

### [5: Bygg AI-drivna agenter snabbt](./05.AIPoweredAgents.md)
**Fokus**: Agentarkitekturer, systempromptar, förankring och orkestrering

**Nyckelämnen**: Designmönster för agenter • Tekniker för systempromptar • Förankringstekniker • Multiagentsystem • Produktionsdistribution

**Exempel**: [Orkestrering av flera agenter](./samples/05/README.md) • [Avancerat multiagentsystem](./samples/09/README.md)

**Längd**: 3–4 timmar | **Nivå**: Avancerad

---

### [6: Foundry Local – modeller som verktyg](./06.ModelsAsTools.md)
**Fokus**: Modulära AI-lösningar, skalning för företag och produktionsmönster

**Nyckelämnen**: Modeller som verktyg • Distribution på enheten • SDK/API-integrering • Företagsarkitekturer • Skalningsstrategier

**Exempel**: [Router för modeller som verktyg](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Längd**: 3–4 timmar | **Nivå**: Expert

---

### [7: Mönster för direkt API-integrering](./samples/07/README.md)
**Fokus**: Ren REST API-integrering utan SDK-beroenden för maximal kontroll

**Nyckelämnen**: Implementering av HTTP-klient • Anpassad autentisering • Övervakning av modellhälsa • Strömmade svar • Felhantering för produktion

**Exempel**: [Direkt API-klient](./samples/07/README.md)

**Längd**: 2–3 timmar | **Nivå**: Medelnivå

---

### [8: Inbyggt chattprogram för Windows 11](./samples/08/README.md)
**Fokus**: Bygga moderna inbyggda chattprogram med Foundry Local-integrering

**Nyckelämnen**: Electron-utveckling • Fluent Design System • Inbyggd Windows-integrering • Direktuppspelning i realtid • Design av chattgränssnitt

**Exempel**: [Chattprogram för Windows 11](./samples/08/README.md)

**Längd**: 3–4 timmar | **Nivå**: Avancerad

---

### [9: Avancerad orkestrering av flera agenter](./samples/09/README.md)
**Fokus**: Avancerad koordinering av agenter, specialiserad delegering av uppgifter och AI-arbetsflöden i samarbete

**Nyckelämnen**: Intelligent koordinering av agenter • Mönster för funktionsanrop • Kommunikation mellan agenter • Arbetsflödesorkestrering • Mekanismer för kvalitetssäkring

**Exempel**: [Avancerat multiagentsystem](./samples/09/README.md)

**Längd**: 4–5 timmar | **Nivå**: Expert

---

### [10: Foundry Local som verktygsramverk](./samples/10/README.md)
**Fokus**: Verktygsorienterad arkitektur för att integrera Foundry Local i befintliga program och ramverk

**Nyckelämnen**: LangChain-integrering • Semantic Kernel-funktioner • REST API-ramverk • CLI-verktyg • Jupyter-integrering • Mönster för produktionsdistribution

**Exempel**: [Foundry Tools Framework](./samples/10/README.md)

**Längd**: 4–5 timmar | **Nivå**: Expert

## Förkunskaper

Foundry Local tilldelar som standard en dynamisk port. Python-exempel som använder v2
SDK startar den valfria HTTP-tjänsten och hämtar dess URL från `manager.urls`; externa
klienter kan behöva porten som visas av `foundry server status`.

### Systemkrav
- **Operativsystem**: Windows 11 (22H2 eller senare)
- **Minne**: 16 GB RAM (32 GB rekommenderas för större modeller)
- **Lagring**: 50 GB ledigt utrymme för modellcachelagring
- **Hårdvara**: Enhet med NPU rekommenderas (Copilot+ PC), GPU är valfri
- **Nätverk**: Snabb internetanslutning för den första modellhämtningen

### Utvecklingsmiljö
- Visual Studio Code med tillägget AI Toolkit
- Python 3.11–3.13 och pip (kompatibelt med de gemensamma kraven för Module08)
- Git för versionshantering
- PowerShell eller Kommandotolken
- Azure CLI (valfritt för molnintegrering)

### Förkunskaper
- Grundläggande förståelse för AI/ML-begrepp
- Vana vid kommandoraden
- Grundläggande Python-programmering
- REST API-begrepp
- Grundläggande kunskaper om promptning och modellinferens

## Modultidslinje

**Uppskattad total tid för avsnitten**: 28–38 timmar om uppskattningarna för alla tio avsnitt läggs ihop. Flera avsnitt använder samma exempel, så summan motsvarar inte den tid som krävs för att slutföra varje unikt exempel en gång.

| Avsnitt | Fokusområde | Exempel | Tid | Svårighetsgrad |
|---------|------------|---------|------|------------|
|  1 | Konfiguration och grunder | 01, 02, 03 | 2–3 timmar | Nybörjare |
|  2 | AI-lösningar | 04 | 2–3 timmar | Medelnivå |
|  3 | Öppen källkod | 05 | 2–3 timmar | Medelnivå |
|  4 | Avancerade modeller | 06 | 3–4 timmar | Avancerad |
|  5 | AI-agenter | 05, 09 | 3–4 timmar | Avancerad |
|  6 | Företagsverktyg | 06, 10 | 3–4 timmar | Expert |
|  7 | Direkt API-integrering | 07 | 2–3 timmar | Medelnivå |
|  8 | Chattprogram för Windows 11 | 08 | 3–4 timmar | Avancerad |
|  9 | Avancerat multiagentsystem | 09 | 4–5 timmar | Expert |
| 10 | Verktygsramverk | 10 | 4–5 timmar | Expert |

## Viktiga resurser

**Officiell dokumentation:**
- [Microsoft Foundry Local GitHub](https://github.com/microsoft/Foundry-Local) - Källkod och officiella exempel
- [Dokumentation för Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Fullständig installations- och användarhandbok
- [Model Mondays-serien](https://aka.ms/model-mondays) - Veckovisa modellnyheter och självstudier

**Community och support:**
- [Foundry Local-diskussioner](https://github.com/microsoft/Foundry-Local/discussions) - Frågor och svar från communityn samt funktionsönskemål
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - Senaste nytt och bästa praxis

## Läranderesultat

När du har slutfört den här modulen kommer du att kunna:

### Teknisk kompetens
- **Distribuera och hantera**: Foundry Local-installationer i utvecklings- och produktionsmiljöer
- **Integrera modeller**: Arbeta smidigt med olika modellfamiljer från Microsoft, Hugging Face och communitykällor
- **Bygga program**: Skapa AI-program som är redo för produktion, med avancerade funktioner och optimeringar
- **Utveckla agenter**: Implementera avancerade AI-agenter med förankring, resonemang och verktygsintegrering

### Strategisk förståelse
- **Arkitekturbeslut**: Göra välgrundade val mellan lokal distribution och molndistribution
- **Prestandaoptimering**: Optimera inferensprestanda för olika hårdvarukonfigurationer
- **Skalning för företag**: Utforma program som kan skalas från lokala prototyper till företagsdistributioner
- **Integritet och säkerhet**: Implementera integritetsskyddande AI-lösningar med lokal inferens

### Innovationsförmåga
- **Snabb prototyputveckling**: Bygga och testa AI-programkoncept snabbt med alla 10 exempeltyper
- **Integrering med communityn**: Utnyttja modeller med öppen källkod och bidra till ekosystemet
- **Avancerade mönster**: Implementera banbrytande AI-mönster, däribland RAG, agenter och verktygsintegrering
- **Behärska ramverk**: Integrering på expertnivå med LangChain, Semantic Kernel, Chainlit och Electron
- **Produktionsdistribution**: Distribuera skalbara AI-lösningar från lokala prototyper till företagssystem
- **Framtidssäker utveckling**: Bygga program som är redo för nya AI-tekniker och mönster

## Kom igång

1. **Miljökonfiguration**: Kontrollera att du har Windows 11 och rekommenderad hårdvara (se Förkunskaper)
2. **Installera Foundry Local**: Följ avsnitt 1 för en fullständig installation och konfiguration
3. **Kör exempel 01**: Börja med grundläggande REST API-integrering för att verifiera konfigurationen
4. **Arbeta dig igenom exemplen**: Slutför exemplen 01–10 för att få en heltäckande behärskning

## Framgångsmått

Följ dina framsteg genom alla 10 omfattande exempel:

### Grundnivå (Exemplen 01–03)
- [ ] Installera och konfigurera Foundry Local utan problem
- [ ] Slutför REST API-integreringen (Exempel 01)
- [ ] Implementera kompatibilitet med OpenAI SDK (Exempel 02)
- [ ] Utför modellidentifiering och prestandamätning (Exempel 03)

### Programnivå (Exemplen 04–06)
- [ ] Distribuera och köra minst 4 olika modellfamiljer
- [ ] Bygga ett fungerande RAG-chattprogram (Exempel 04)
- [ ] Skapa ett orkestreringssystem för flera agenter (Exempel 05)
- [ ] Implementera intelligent modellroutning (Exempel 06)

### Avancerad integreringsnivå (Exemplen 07–10)
- [ ] Bygga en API-klient som är redo för produktion (Exempel 07)
- [ ] Utveckla ett inbyggt chattprogram för Windows 11 (Exempel 08)
- [ ] Implementera ett avancerat multiagentsystem (Exempel 09)
- [ ] Skapa ett heltäckande verktygsramverk (Exempel 10)

### Tecken på att du behärskar innehållet
- [ ] Köra alla 10 exempel utan fel
- [ ] Anpassa minst 3 exempel för specifika användningsområden
- [ ] Distribuera minst 2 exempel i produktionsliknande miljöer
- [ ] Bidra med förbättringar eller utökningar av exempelkoden
- [ ] Integrera Foundry Local-mönster i personliga/projekt och yrkesprojekt

## Snabbstartsguide – alla 10 exempel

### Miljökonfiguration (Krävs för alla exempel)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Grundläggande exempel (01-06)

**Exempel 01: Snabbstart för REST-chatt**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Exempel 02: OpenAI SDK-integrering**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Exempel 03: Modellidentifiering och prestandamätning**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Exempel 04: Chainlit RAG-program**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Exempel 05: Orkestrering av flera agenter**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Exempel 06: Router för modeller som verktyg**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Avancerade integreringsexempel (07-10)

**Exempel 07: Direkt API-klient**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Exempel 08: Chattprogram för Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Exempel 09: Avancerat multiagentsystem**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Exempel 10: Foundry Tools-ramverk**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Felsökning av vanliga problem

**Anslutningsfel för Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problem med modellinläsning**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Beroendeproblem**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Sammanfattning

Den här modulen representerar den allra senaste utvecklingen inom edge-AI och kombinerar Microsofts verktyg av företagsklass med flexibiliteten och innovationskraften i ekosystemet med öppen källkod. Genom att bemästra Foundry Local med hjälp av alla 10 omfattande exempel kommer du att ligga i framkant inom utveckling av AI-program.

**Fullständig inlärningsväg:**
- **Grunderna** (Exempel 01–03): API-integrering och modellhantering
- **Program** (Exempel 04–06): RAG, agenter och intelligent dirigering 
- **Avancerat** (Exempel 07–10): produktionsramverk och företagsintegrering

För Azure OpenAI-integrering (session 2), se README-filerna för de enskilda exemplen för information om nödvändiga miljövariabler och API-versionsinställningar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->