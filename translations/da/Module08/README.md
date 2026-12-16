# Modul 08: Praktisk arbejde med Microsoft Foundry Local – komplet udviklerværktøjssæt

## Oversigt

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) repræsenterer næste generation af edge-AI-udvikling og giver udviklere effektive værktøjer til at bygge, udrulle og skalere AI-applikationer lokalt, samtidig med at integrationen med Azure AI Foundry forbliver problemfri. Dette modul giver en omfattende gennemgang af Foundry Local fra installation til avanceret agentudvikling.

**Nøgleteknologier:**
- Microsoft Foundry Local CLI og SDK
- Integration med Azure AI Foundry
- Inferens af modeller på enheden
- Lokal caching og optimering af modeller
- Agentbaserede arkitekturer

## Læringsmål

Når du har gennemført dette modul, kan du:

- **Blive fortrolig med Foundry Local**: Installere, konfigurere og optimere til udvikling på Windows 11
- **Udrulle forskellige modeller**: Køre phi-, qwen-, deepseek- og GPT-modeller lokalt med CLI-kommandoer
- **Bygge produktionsløsninger**: Oprette AI-applikationer med avanceret prompt engineering og dataintegration
- **Udnytte open source-økosystemet**: Integrere Hugging Face-modeller og bidrag fra fællesskabet
- **Udvikle AI-agenter**: Bygge intelligente agenter med grounding- og orkestreringsfunktioner
- **Implementere virksomhedsmønstre**: Oprette modulære, skalerbare AI-løsninger til produktionsudrulning

## Modulstruktur

### [1: Kom godt i gang med Foundry Local](./01.FoundryLocalSetup.md)
**Fokus**: Installation, CLI-opsætning, modeludrulning og hardwareoptimering

**Emner**: Komplet installation • CLI-kommandoer • Modelcaching • Hardwareacceleration • Udrulning af flere modeller

**Eksempel**: [Hurtigstart til REST-chat](./samples/01/README.md) • [OpenAI SDK-integration](./samples/02/README.md) • [Modelfindning og benchmarking](./samples/03/README.md)

**Varighed**: 2-3 timer | **Niveau**: Begynder

---

### [2: Byg AI-løsninger med Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Fokus**: Avanceret prompt engineering, dataintegration og cloudforbindelse

**Emner**: Prompt engineering • Dataintegration • Azure-arbejdsgange • Ydeevneoptimering • Overvågning

**Eksempel**: [Chainlit RAG-applikation](./samples/04/README.md)

**Varighed**: 2-3 timer | **Niveau**: Mellemniveau

---

### [3: Open source-modeller i Foundry Local](./03.OpenSourceModels.md)
**Fokus**: Hugging Face-integration, BYOM-strategier og fællesskabsmodeller

**Emner**: HuggingFace-integration • Medbring din egen model • Indsigter fra Model Mondays • Bidrag fra fællesskabet • Modelvalg

**Eksempel**: [Orkestrering af flere agenter](./samples/05/README.md)

**Varighed**: 2-3 timer | **Niveau**: Mellemniveau

---

### [4: Udforsk banebrydende modeller](./04.CuttingEdgeModels.md)
**Fokus**: LLM'er vs. SLM'er, implementering af EdgeAI og avancerede demonstrationer

**Emner**: Sammenligning af modeller • Inferens på edge vs. cloud • Phi + ONNX Runtime • Chainlit RAG-app • WebGPU-optimering

**Eksempel**: [Models-as-Tools-router](./samples/06/README.md)

**Varighed**: 3-4 timer | **Niveau**: Avanceret

---

### [5: Byg AI-drevne agenter hurtigt](./05.AIPoweredAgents.md)
**Fokus**: Agentarkitekturer, systemprompter, grounding og orkestrering

**Emner**: Designmønstre for agenter • Systemprompt engineering • Grounding-teknikker • Multiagentsystemer • Produktionsudrulning

**Eksempel**: [Orkestrering af flere agenter](./samples/05/README.md) • [Avanceret multiagentsystem](./samples/09/README.md)

**Varighed**: 3-4 timer | **Niveau**: Avanceret

---

### [6: Foundry Local – modeller som værktøjer](./06.ModelsAsTools.md)
**Fokus**: Modulære AI-løsninger, skalering i virksomheder og produktionsmønstre

**Emner**: Modeller som værktøjer • Udrulning på enheden • SDK/API-integration • Virksomhedsarkitekturer • Skaleringsstrategier

**Eksempel**: [Models-as-Tools-router](./samples/06/README.md) • [Foundry Tools Framework](./samples/10/README.md)

**Varighed**: 3-4 timer | **Niveau**: Ekspert

---

### [7: Mønstre for direkte API-integration](./samples/07/README.md)
**Fokus**: Ren REST API-integration uden SDK-afhængigheder, så du får maksimal kontrol

**Emner**: Implementering af HTTP-klient • Brugerdefineret godkendelse • Overvågning af modeltilstand • Streamingsvar • Fejlhåndtering til produktion

**Eksempel**: [Direkte API-klient](./samples/07/README.md)

**Varighed**: 2-3 timer | **Niveau**: Mellemniveau

---

### [8: Indbygget chatapplikation til Windows 11](./samples/08/README.md)
**Fokus**: Udvikling af moderne, indbyggede chatapplikationer med integration af Foundry Local

**Emner**: Electron-udvikling • Fluent Design System • Indbygget Windows-integration • Streaming i realtid • Design af chatgrænseflade

**Eksempel**: [Chatapplikation til Windows 11](./samples/08/README.md)

**Varighed**: 3-4 timer | **Niveau**: Avanceret

---

### [9: Avanceret orkestrering af flere agenter](./samples/09/README.md)
**Fokus**: Avanceret koordinering af agenter, delegering af specialiserede opgaver og samarbejdende AI-arbejdsgange

**Emner**: Intelligent koordinering af agenter • Mønstre for funktionskald • Kommunikation mellem agenter • Arbejdsgangsorkestrering • Mekanismer til kvalitetssikring

**Eksempel**: [Avanceret multiagentsystem](./samples/09/README.md)

**Varighed**: 4-5 timer | **Niveau**: Ekspert

---

### [10: Foundry Local som værktøjsramme](./samples/10/README.md)
**Fokus**: Værktøjsorienteret arkitektur til integration af Foundry Local i eksisterende applikationer og frameworks

**Emner**: LangChain-integration • Semantic Kernel-funktioner • REST API-frameworks • CLI-værktøjer • Jupyter-integration • Mønstre for produktionsudrulning

**Eksempel**: [Foundry Tools Framework](./samples/10/README.md)

**Varighed**: 4-5 timer | **Niveau**: Ekspert

## Forudsætninger

Foundry Local tildeler som standard en dynamisk port. Python-eksempler, der bruger v2
SDK'et starter den valgfrie HTTP-tjeneste og henter dens URL fra `manager.urls`; eksterne
klienter skal muligvis bruge den port, der vises af `foundry server status`.

### Systemkrav
- **Operativsystem**: Windows 11 (22H2 eller nyere)
- **Hukommelse**: 16 GB RAM (32 GB anbefales til større modeller)
- **Lagerplads**: 50 GB ledig plads til modelcaching
- **Hardware**: En enhed med NPU anbefales (Copilot+ PC), GPU valgfri
- **Netværk**: Hurtig internetforbindelse til indledende download af modeller

### Udviklingsmiljø
- Visual Studio Code med AI Toolkit-udvidelsen
- Python 3.11–3.13 og pip (kompatibel med de fælles Module08-krav)
- Git til versionsstyring
- PowerShell eller Kommandoprompt
- Azure CLI (valgfrit til cloudintegration)

### Forudsætninger for viden
- Grundlæggende forståelse af AI/ML-begreber
- Kendskab til kommandolinjen
- Grundlæggende Python-programmering
- REST API-begreber
- Grundlæggende kendskab til promptning og modelinferens

## Tidsplan for modulet

**Samlet tidsestimat for afsnittene**: 28-38 timer, hvis estimaterne for alle ti afsnit lægges sammen. Flere afsnit genbruger de samme eksempler, så summen afspejler ikke den tid, det tager at gennemføre hvert unikke eksempel én gang.

| Session | Fokusområde | Eksempler | Tid | Kompleksitet |
|---------|------------|---------|------|------------|
|  1 | Opsætning og grundlæggende emner | 01, 02, 03 | 2-3 timer | Begynder |
|  2 | AI-løsninger | 04 | 2-3 timer | Mellemniveau |
|  3 | Open source | 05 | 2-3 timer | Mellemniveau |
|  4 | Avancerede modeller | 06 | 3-4 timer | Avanceret |
|  5 | AI-agenter | 05, 09 | 3-4 timer | Avanceret |
|  6 | Værktøjer til virksomheder | 06, 10 | 3-4 timer | Ekspert |
|  7 | Direkte API-integration | 07 | 2-3 timer | Mellemniveau |
|  8 | Chatapp til Windows 11 | 08 | 3-4 timer | Avanceret |
|  9 | Avanceret multiagent | 09 | 4-5 timer | Ekspert |
| 10 | Værktøjsramme | 10 | 4-5 timer | Ekspert |

## Vigtige ressourcer

**Officiel dokumentation:**
- [Microsoft Foundry Local på GitHub](https://github.com/microsoft/Foundry-Local) - Kildekode og officielle eksempler
- [Dokumentation til Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Komplet vejledning til opsætning og brug
- [Model Mondays-serien](https://aka.ms/model-mondays) - Ugentlige højdepunkter om modeller og vejledninger

**Fællesskab og support:**
- [Foundry Local-diskussioner](https://github.com/microsoft/Foundry-Local/discussions) - Spørgsmål og svar fra fællesskabet samt funktionsønsker
- [Microsoft AI-udviklerfællesskabet](https://techcommunity.microsoft.com/category/artificialintelligence) - Seneste nyheder og bedste praksis

## Læringsudbytte

Når du har gennemført dette modul, vil du kunne:

### Teknisk beherskelse
- **Udrulle og administrere**: Foundry Local-installationer i udviklings- og produktionsmiljøer
- **Integrere modeller**: Arbejde problemfrit med forskellige modelfamilier fra Microsoft, Hugging Face og fællesskabet
- **Bygge applikationer**: Oprette produktionsklare AI-applikationer med avancerede funktioner og optimeringer
- **Udvikle agenter**: Implementere avancerede AI-agenter med grounding, ræsonnering og værktøjsintegration

### Strategisk forståelse
- **Arkitekturbeslutninger**: Træffe velinformerede valg mellem lokal udrulning og cloududrulning
- **Ydeevneoptimering**: Optimere inferensens ydeevne på tværs af forskellige hardwarekonfigurationer
- **Skalering til virksomheder**: Designe applikationer, der kan skaleres fra lokale prototyper til udrulning i virksomheder
- **Privatliv og sikkerhed**: Implementere AI-løsninger, der beskytter privatlivet, med lokal inferens

### Innovationskompetencer
- **Hurtig prototyping**: Bygge og teste AI-applikationskoncepter hurtigt på tværs af alle 10 eksempelmønstre
- **Integration med fællesskabet**: Udnytte open source-modeller og bidrage til økosystemet
- **Avancerede mønstre**: Implementere banebrydende AI-mønstre, herunder RAG, agenter og værktøjsintegration
- **Beherskelse af frameworks**: Integration på ekspertniveau med LangChain, Semantic Kernel, Chainlit og Electron
- **Produktionsudrulning**: Udrulle skalerbare AI-løsninger fra lokale prototyper til virksomhedssystemer
- **Fremtidssikret udvikling**: Bygge applikationer, der er klar til nye AI-teknologier og -mønstre

## Kom godt i gang

1. **Opsætning af miljø**: Sørg for, at du har Windows 11 og den anbefalede hardware (se Forudsætninger)
2. **Installer Foundry Local**: Følg session 1 for at gennemføre installation og konfiguration
3. **Kør eksempel 01**: Begynd med grundlæggende REST API-integration for at kontrollere opsætningen
4. **Arbejd dig gennem eksemplerne**: Gennemfør eksemplerne 01-10 for at opnå omfattende beherskelse

## Succeskriterier

Følg dine fremskridt gennem alle 10 omfattende eksempler:

### Grundlæggende niveau (Eksempler 01-03)
- [ ] Installer og konfigurer Foundry Local uden problemer
- [ ] Gennemfør REST API-integration (Eksempel 01)
- [ ] Implementer kompatibilitet med OpenAI SDK (Eksempel 02)
- [ ] Udfør modelfindning og benchmarking (Eksempel 03)

### Applikationsniveau (Eksempler 04-06)
- [ ] Udrul og kør mindst 4 forskellige modelfamilier
- [ ] Byg en velfungerende RAG-chatapplikation (Eksempel 04)
- [ ] Opret et orkestreringssystem med flere agenter (Eksempel 05)
- [ ] Implementer intelligent modelrouting (Eksempel 06)

### Avanceret integrationsniveau (Eksempler 07-10)
- [ ] Byg en produktionsklar API-klient (Eksempel 07)
- [ ] Udvikl en indbygget chatapplikation til Windows 11 (Eksempel 08)
- [ ] Implementer et avanceret multiagentsystem (Eksempel 09)
- [ ] Opret en komplet værktøjsramme (Eksempel 10)

### Tegn på beherskelse
- [ ] Kør alle 10 eksempler uden fejl
- [ ] Tilpas mindst 3 eksempler til specifikke anvendelsestilfælde
- [ ] Udrul mindst 2 eksempler i miljøer, der ligner produktionsmiljøer
- [ ] Bidrag med forbedringer eller udvidelser til eksempelkoden
- [ ] Integrer Foundry Local-mønstre i personlige/og professionelle projekter

## Hurtigstartguide – alle 10 eksempler

### Opsætning af miljø (Påkrævet til alle eksempler)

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

### Grundlæggende eksempler (01-06)

**Eksempel 01: Hurtigstart til REST-chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Eksempel 02: OpenAI SDK-integration**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Eksempel 03: Modelfindning og benchmarking**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Eksempel 04: Chainlit RAG-applikation**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Eksempel 05: Orkestrering af flere agenter**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Eksempel 06: Models-as-Tools-router**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Avancerede integrationseksempler (07-10)

**Eksempel 07: Direkte API-klient**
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

**Eksempel 08: Chatapplikation til Windows 11**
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

**Eksempel 09: Avanceret multiagentsystem**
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

**Eksempel 10: Foundry Tools Framework**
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

### Fejlfinding af almindelige problemer

**Forbindelsesfejl i Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemer med indlæsning af modeller**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Afhængighedsproblemer**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Opsummering

Dette modul repræsenterer det ypperste inden for udvikling af edge-AI og kombinerer Microsofts værktøjer i virksomhedsklasse med open source-økosystemets fleksibilitet og innovation. Ved at mestre Foundry Local gennem alle 10 omfattende eksempler er du godt rustet til at være på forkant med udviklingen af AI-applikationer.

**Komplet læringssti:**
- **Grundlæggende** (Eksempler 01-03): API-integration og modeladministration
- **Applikationer** (Eksempler 04-06): RAG, agenter og intelligent routing 
- **Avanceret** (Eksempler 07-10): Produktionsframeworks og virksomhedsintegration

For integration med Azure OpenAI (Session 2), se de enkelte README-filer for eksemplerne for at finde de nødvendige miljøvariabler og indstillinger for API-versionen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->