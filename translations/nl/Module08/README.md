# Module 08: Praktisch aan de slag met Microsoft Foundry Local - Complete toolkit voor ontwikkelaars

## Overzicht

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) is de volgende generatie edge-AI-ontwikkeling en biedt ontwikkelaars krachtige tools om AI-toepassingen lokaal te bouwen, implementeren en schalen, met behoud van naadloze integratie met Azure AI Foundry. Deze module behandelt Foundry Local uitgebreid, van installatie tot geavanceerde agentontwikkeling.

**Belangrijke technologieën:**
- Microsoft Foundry Local CLI en SDK
- Integratie met Azure AI Foundry
- Modelinferentie op het apparaat
- Lokale modelcaching en -optimalisatie
- Agentgebaseerde architecturen

## Leerdoelen

Na het voltooien van deze module kun je:

- **Foundry Local beheersen**: Installeren, configureren en optimaliseren voor ontwikkeling met Windows 11
- **Diverse modellen implementeren**: phi-, qwen-, deepseek- en GPT-modellen lokaal uitvoeren met CLI-opdrachten
- **Productieoplossingen bouwen**: AI-toepassingen maken met geavanceerde prompt engineering en gegevensintegratie
- **Het open-source-ecosysteem benutten**: Hugging Face-modellen en bijdragen vanuit de community integreren
- **AI-agents ontwikkelen**: Intelligente agents bouwen met mogelijkheden voor grounding en orkestratie
- **Enterprisepatronen implementeren**: Modulaire, schaalbare AI-oplossingen maken voor implementatie in productie

## Programma van de sessies

### [1: Aan de slag met Foundry Local](./01.FoundryLocalSetup.md)
**Focus**: Installatie, CLI-configuratie, modelimplementatie en hardwareoptimalisatie

**Belangrijke onderwerpen**: Volledige installatie • CLI-opdrachten • Modelcaching • Hardwareversnelling • Implementatie van meerdere modellen

**Voorbeeld**: [REST Chat Quickstart](./samples/01/README.md) • [Integratie met de OpenAI SDK](./samples/02/README.md) • [Modeldetectie en benchmarking](./samples/03/README.md)

**Duur**: 2-3 uur | **Niveau**: Beginner

---

### [2: AI-oplossingen bouwen met Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Focus**: Geavanceerde prompt engineering, gegevensintegratie en cloudconnectiviteit

**Belangrijke onderwerpen**: Prompt engineering • Gegevensintegratie • Azure-workflows • Prestatieoptimalisatie • Monitoring

**Voorbeeld**: [Chainlit RAG-toepassing](./samples/04/README.md)

**Duur**: 2-3 uur | **Niveau**: Gemiddeld

---

### [3: Open-sourcemodellen met Foundry Local](./03.OpenSourceModels.md)
**Focus**: Integratie met Hugging Face, BYOM-strategieën en communitymodellen

**Belangrijke onderwerpen**: Integratie met HuggingFace • Eigen modellen meenemen • Inzichten uit Model Mondays • Bijdragen vanuit de community • Modelselectie

**Voorbeeld**: [Orkestratie van meerdere agents](./samples/05/README.md)

**Duur**: 2-3 uur | **Niveau**: Gemiddeld

---

### [4: Geavanceerde modellen verkennen](./04.CuttingEdgeModels.md)
**Focus**: LLM's versus SLM's, implementatie van EdgeAI en geavanceerde demo's

**Belangrijke onderwerpen**: Modellen vergelijken • Inferentie aan de edge versus in de cloud • Phi + ONNX Runtime • Chainlit RAG-app • WebGPU-optimalisatie

**Voorbeeld**: [Router voor modellen als tools](./samples/06/README.md)

**Duur**: 3-4 uur | **Niveau**: Gevorderd

---

### [5: Snel AI-agents bouwen](./05.AIPoweredAgents.md)
**Focus**: Agentarchitecturen, systeemprompts, grounding en orkestratie

**Belangrijke onderwerpen**: Ontwerppatronen voor agents • Systeemprompt-engineering • Groundingtechnieken • Multi-agentsystemen • Implementatie in productie

**Voorbeeld**: [Orkestratie van meerdere agents](./samples/05/README.md) • [Geavanceerd multi-agentsysteem](./samples/09/README.md)

**Duur**: 3-4 uur | **Niveau**: Gevorderd

---

### [6: Foundry Local - Modellen als tools](./06.ModelsAsTools.md)
**Focus**: Modulaire AI-oplossingen, schalen voor enterprises en productiepatronen

**Belangrijke onderwerpen**: Modellen als tools • Implementatie op het apparaat • SDK/API-integratie • Enterprisearchitecturen • Schaalstrategieën

**Voorbeeld**: [Router voor modellen als tools](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Duur**: 3-4 uur | **Niveau**: Expert

---

### [7: Patronen voor directe API-integratie](./samples/07/README.md)
**Focus**: Zuivere REST API-integratie zonder SDK-afhankelijkheden voor maximale controle

**Belangrijke onderwerpen**: Implementatie van HTTP-client • Aangepaste verificatie • Bewaking van modelstatus • Streamingreacties • Foutafhandeling voor productie

**Voorbeeld**: [Directe API-client](./samples/07/README.md)

**Duur**: 2-3 uur | **Niveau**: Gemiddeld

---

### [8: Native chattoepassing voor Windows 11](./samples/08/README.md)
**Focus**: Moderne native chattoepassingen bouwen met integratie van Foundry Local

**Belangrijke onderwerpen**: Electron-ontwikkeling • Fluent Design System • Native Windows-integratie • Realtime streaming • Ontwerp van chatinterfaces

**Voorbeeld**: [Chattoepassing voor Windows 11](./samples/08/README.md)

**Duur**: 3-4 uur | **Niveau**: Gevorderd

---

### [9: Geavanceerde orkestratie van meerdere agents](./samples/09/README.md)
**Focus**: Geavanceerde coördinatie van agents, gespecialiseerde taaktoewijzing en samenwerkende AI-workflows

**Belangrijke onderwerpen**: Intelligente coördinatie van agents • Patronen voor functieaanroepen • Communicatie tussen agents • Workfloworkestratie • Mechanismen voor kwaliteitsborging

**Voorbeeld**: [Geavanceerd multi-agentsysteem](./samples/09/README.md)

**Duur**: 4-5 uur | **Niveau**: Expert

---

### [10: Foundry Local als framework voor tools](./samples/10/README.md)
**Focus**: Toolgerichte architectuur voor integratie van Foundry Local in bestaande toepassingen en frameworks

**Belangrijke onderwerpen**: LangChain-integratie • Semantic Kernel-functies • REST API-frameworks • CLI-tools • Jupyter-integratie • Patronen voor implementatie in productie

**Voorbeeld**: [Foundry Tools Framework](./samples/10/README.md)

**Duur**: 4-5 uur | **Niveau**: Expert

## Vereisten

Foundry Local wijst standaard een dynamische poort toe. Python-voorbeelden die de v2
SDK gebruiken, starten de optionele HTTP-service en lezen de URL ervan uit `manager.urls`; externe
clients hebben mogelijk de poort nodig die wordt weergegeven door `foundry server status`.

### Systeemvereisten
- **Besturingssysteem**: Windows 11 (22H2 of hoger)
- **Geheugen**: 16 GB RAM (32 GB aanbevolen voor grotere modellen)
- **Opslagruimte**: 50 GB vrije ruimte voor modelcaching
- **Hardware**: Apparaat met NPU aanbevolen (Copilot+ PC), GPU optioneel
- **Netwerk**: Snelle internetverbinding voor het downloaden van modellen bij de eerste keer

### Ontwikkelomgeving
- Visual Studio Code met de AI Toolkit-extensie
- Python 3.11–3.13 en pip (compatibel met de gedeelde vereisten van Module08)
- Git voor versiebeheer
- PowerShell of Opdrachtprompt
- Azure CLI (optioneel voor cloudintegratie)

### Vereiste voorkennis
- Basiskennis van AI/ML-concepten
- Vertrouwdheid met de opdrachtregel
- Basiskennis van programmeren in Python
- REST API-concepten
- Basiskennis van prompting en modelinferentie

## Tijdlijn van de module

**Geschatte totale duur van de onderdelen**: 28-38 uur als je de geschatte duur van alle tien onderdelen bij elkaar optelt. Verschillende onderdelen gebruiken dezelfde voorbeelden opnieuw, dus deze som geeft niet de tijd weer die nodig is om elk uniek voorbeeld één keer te voltooien.

| Sessie | Aandachtsgebied | Voorbeelden | Tijd | Complexiteit |
|---------|------------|---------|------|------------|
|  1 | Installatie en basisbeginselen | 01, 02, 03 | 2-3 uur | Beginner |
|  2 | AI-oplossingen | 04 | 2-3 uur | Gemiddeld |
|  3 | Open source | 05 | 2-3 uur | Gemiddeld |
|  4 | Geavanceerde modellen | 06 | 3-4 uur | Gevorderd |
|  5 | AI-agents | 05, 09 | 3-4 uur | Gevorderd |
|  6 | Enterprisetools | 06, 10 | 3-4 uur | Expert |
|  7 | Directe API-integratie | 07 | 2-3 uur | Gemiddeld |
|  8 | Chat-app voor Windows 11 | 08 | 3-4 uur | Gevorderd |
|  9 | Geavanceerde multi-agent | 09 | 4-5 uur | Expert |
| 10 | Tools-framework | 10 | 4-5 uur | Expert |

## Belangrijke bronnen

**Officiële documentatie:**
- [Microsoft Foundry Local op GitHub](https://github.com/microsoft/Foundry-Local) - Broncode en officiële voorbeelden
- [Documentatie van Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Volledige installatie- en gebruikshandleiding
- [Model Mondays-reeks](https://aka.ms/model-mondays) - Wekelijkse uitgelichte modellen en tutorials

**Community en ondersteuning:**
- [Discussies over Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Vragen en antwoorden vanuit de community en verzoeken om functies
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) - Het laatste nieuws en aanbevolen werkwijzen

## Leerresultaten

Na het voltooien van deze module ben je in staat om:

### Technische beheersing
- **Implementeren en beheren**: Foundry Local-installaties in ontwikkel- en productieomgevingen
- **Modellen integreren**: Naadloos werken met diverse modelfamilies van Microsoft, Hugging Face en communitybronnen
- **Toepassingen bouwen**: Productieklaar gemaakte AI-toepassingen met geavanceerde functies en optimalisaties ontwikkelen
- **Agents ontwikkelen**: Geavanceerde AI-agents implementeren met grounding, redenering en toolintegratie

### Strategisch inzicht
- **Architectuurbeslissingen**: Goed onderbouwde keuzes maken tussen lokale implementatie en implementatie in de cloud
- **Prestatieoptimalisatie**: Inferentieprestaties optimaliseren voor verschillende hardwareconfiguraties
- **Schaalbaarheid voor enterprises**: Toepassingen ontwerpen die meegroeien van lokale prototypes tot enterprise-implementaties
- **Privacy en beveiliging**: Privacyvriendelijke AI-oplossingen implementeren met lokale inferentie

### Innovatievermogen
- **Snel prototypen**: Snel AI-toepassingsconcepten bouwen en testen met alle 10 voorbeeldpatronen
- **Community-integratie**: Open-sourcemodellen benutten en bijdragen aan het ecosysteem
- **Geavanceerde patronen**: Geavanceerde AI-patronen implementeren, waaronder RAG, agents en toolintegratie
- **Frameworks beheersen**: Integratie op expertniveau met LangChain, Semantic Kernel, Chainlit en Electron
- **Implementatie in productie**: Schaalbare AI-oplossingen implementeren, van lokale prototypes tot enterprisesystemen
- **Klaar voor de toekomst**: Toepassingen bouwen die klaar zijn voor opkomende AI-technologieën en -patronen

## Aan de slag

1. **Omgeving instellen**: Zorg voor Windows 11 met de aanbevolen hardware (zie Vereisten)
2. **Foundry Local installeren**: Volg sessie 1 voor de volledige installatie en configuratie
3. **Voorbeeld 01 uitvoeren**: Begin met eenvoudige REST API-integratie om te controleren of de installatie werkt
4. **De voorbeelden stap voor stap doorlopen**: Voltooi voorbeelden 01-10 om de stof grondig te beheersen

## Succescriteria

Houd je voortgang bij met alle 10 uitgebreide voorbeelden:

### Basisniveau (Voorbeelden 01-03)
- [ ] Foundry Local succesvol installeren en configureren
- [ ] REST API-integratie voltooien (Voorbeeld 01)
- [ ] Compatibiliteit met de OpenAI SDK implementeren (Voorbeeld 02)
- [ ] Modeldetectie en benchmarking uitvoeren (Voorbeeld 03)

### Toepassingsniveau (Voorbeelden 04-06)
- [ ] Ten minste 4 verschillende modelfamilies implementeren en uitvoeren
- [ ] Een functionele RAG-chattoepassing bouwen (Voorbeeld 04)
- [ ] Een systeem voor orkestratie van meerdere agents maken (Voorbeeld 05)
- [ ] Intelligente modelroutering implementeren (Voorbeeld 06)

### Niveau voor geavanceerde integratie (Voorbeelden 07-10)
- [ ] Een productieklaar API-client bouwen (Voorbeeld 07)
- [ ] Een native chattoepassing voor Windows 11 ontwikkelen (Voorbeeld 08)
- [ ] Een geavanceerd multi-agentsysteem implementeren (Voorbeeld 09)
- [ ] Een uitgebreid tools-framework maken (Voorbeeld 10)

### Indicatoren voor beheersing
- [ ] Alle 10 voorbeelden zonder fouten uitvoeren
- [ ] Ten minste 3 voorbeelden aanpassen aan specifieke gebruiksscenario's
- [ ] 2 of meer voorbeelden implementeren in omgevingen die productie nabootsen
- [ ] Verbeteringen of uitbreidingen bijdragen aan de voorbeeldcode
- [ ] Foundry Local-patronen integreren in persoonlijke/en professionele projecten

## Snelstartgids - Alle 10 voorbeelden

### Omgeving instellen (Vereist voor alle voorbeelden)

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

### Voorbeelden van de basis (01-06)

**Voorbeeld 01: REST Chat Quickstart**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Voorbeeld 02: Integratie met de OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Voorbeeld 03: Modeldetectie en benchmarking**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Voorbeeld 04: Chainlit RAG-toepassing**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Voorbeeld 05: Orkestratie van meerdere agents**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Voorbeeld 06: Router voor modellen als tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Voorbeelden van geavanceerde integratie (07-10)

**Voorbeeld 07: Directe API-client**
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

**Voorbeeld 08: Chattoepassing voor Windows 11**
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

**Voorbeeld 09: Geavanceerd multi-agentsysteem**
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

**Voorbeeld 10: Foundry Tools Framework**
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

### Problemen met veelvoorkomende issues oplossen

**Verbindingsfouten met Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemen met het laden van modellen**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Afhankelijkheidsproblemen**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Samenvatting

Deze module vertegenwoordigt de voorhoede van de ontwikkeling van edge-AI en combineert de tools van Microsoft op ondernemingsniveau met de flexibiliteit en innovatie van het open-source-ecosysteem. Door Foundry Local onder de knie te krijgen aan de hand van alle 10 uitgebreide voorbeelden, ben je klaar om voorop te lopen in de ontwikkeling van AI-toepassingen.

**Compleet leertraject:**
- **Basis** (Voorbeelden 01-03): API-integratie en modelbeheer
- **Toepassingen** (Voorbeelden 04-06): RAG, agents en intelligente routering 
- **Geavanceerd** (Voorbeelden 07-10): productieframeworks en integratie op ondernemingsniveau

Voor integratie met Azure OpenAI (Sessie 2), raadpleeg de README-bestanden van de afzonderlijke voorbeelden voor de vereiste omgevingsvariabelen en instellingen voor de API-versie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->