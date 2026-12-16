# Modul 08: Praktisk arbeid med Microsoft Foundry Local – komplett verktøykasse for utviklere

## Oversikt

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) representerer neste generasjon utvikling av KI på kantenheten, og gir utviklere kraftige verktøy for å bygge, distribuere og skalere KI-programmer lokalt, samtidig som sømløs integrasjon med Azure AI Foundry opprettholdes. Denne modulen gir en grundig innføring i Foundry Local, fra installasjon til avansert agentutvikling.

**Nøkkelteknologier:**
- Microsoft Foundry Local CLI og SDK
- Integrasjon med Azure AI Foundry
- Modellinferens på enheten
- Lokal hurtigbufring og optimalisering av modeller
- Agentbaserte arkitekturer

## Læringsmål

Når du har fullført denne modulen, kan du:

- **Bli ekspert på Foundry Local**: Installere, konfigurere og optimalisere for utvikling på Windows 11
- **Distribuere ulike modeller**: Kjøre phi-, qwen-, deepseek- og GPT-modeller lokalt med CLI-kommandoer
- **Bygge produksjonsløsninger**: Opprette KI-programmer med avansert promptutforming og dataintegrasjon
- **Utnytte økosystemet for åpen kildekode**: Integrere Hugging Face-modeller og bidrag fra fellesskapet
- **Utvikle KI-agenter**: Bygge intelligente agenter med funksjoner for forankring og orkestrering
- **Implementere mønstre for virksomheter**: Opprette modulære, skalerbare KI-løsninger for produksjonsdistribusjon

## Øktstruktur

### [1: Kom i gang med Foundry Local](./01.FoundryLocalSetup.md)
**Fokus**: Installasjon, CLI-oppsett, modelldistribusjon og maskinvareoptimalisering

**Hovedtemaer**: Fullstendig installasjon • CLI-kommandoer • Modellhurtigbuffer • Maskinvareakselerasjon • Distribusjon av flere modeller

**Eksempel**: [Rask oppstart for REST-chat](./samples/01/README.md) • [OpenAI SDK-integrasjon](./samples/02/README.md) • [Modelloppdagelse og -referansemåling](./samples/03/README.md)

**Varighet**: 2–3 timer | **Nivå**: Nybegynner

---

### [2: Bygg KI-løsninger med Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Fokus**: Avansert promptutforming, dataintegrasjon og skytilkobling

**Hovedtemaer**: Promptutforming • Dataintegrasjon • Azure-arbeidsflyter • Ytelsesoptimalisering • Overvåking

**Eksempel**: [Chainlit RAG-program](./samples/04/README.md)

**Varighet**: 2–3 timer | **Nivå**: Middels

---

### [3: Modeller med åpen kildekode i Foundry Local](./03.OpenSourceModels.md)
**Fokus**: Hugging Face-integrasjon, BYOM-strategier og modeller fra fellesskapet

**Hovedtemaer**: HuggingFace-integrasjon • Ta med egen modell • Innsikt fra Model Mondays • Bidrag fra fellesskapet • Modellvalg

**Eksempel**: [Orkestrering av flere agenter](./samples/05/README.md)

**Varighet**: 2–3 timer | **Nivå**: Middels

---

### [4: Utforsk banebrytende modeller](./04.CuttingEdgeModels.md)
**Fokus**: LLM-er kontra SLM-er, implementering av EdgeAI og avanserte demonstrasjoner

**Hovedtemaer**: Modellsammenligning • Inferens på kantenheten kontra skyen • Phi + ONNX Runtime • Chainlit RAG-program • WebGPU-optimalisering

**Eksempel**: [Ruter for modeller som verktøy](./samples/06/README.md)

**Varighet**: 3–4 timer | **Nivå**: Avansert

---

### [5: Bygg KI-drevne agenter raskt](./05.AIPoweredAgents.md)
**Fokus**: Agentarkitekturer, systemmeldinger, forankring og orkestrering

**Hovedtemaer**: Mønstre for agentutforming • Utforming av systemmeldinger • Forankringsteknikker • Multiagentsystemer • Produksjonsdistribusjon

**Eksempel**: [Orkestrering av flere agenter](./samples/05/README.md) • [Avansert multiagentsystem](./samples/09/README.md)

**Varighet**: 3–4 timer | **Nivå**: Avansert

---

### [6: Foundry Local – modeller som verktøy](./06.ModelsAsTools.md)
**Fokus**: Modulære KI-løsninger, skalering i virksomheter og produksjonsmønstre

**Hovedtemaer**: Modeller som verktøy • Distribusjon på enheten • SDK/API-integrasjon • Virksomhetsarkitekturer • Skaleringsstrategier

**Eksempel**: [Ruter for modeller som verktøy](./samples/06/README.md) • [Foundry Tools-rammeverk](./samples/10/README.md)

**Varighet**: 3–4 timer | **Nivå**: Ekspert

---

### [7: Mønstre for direkte API-integrasjon](./samples/07/README.md)
**Fokus**: Ren REST API-integrasjon uten SDK-avhengigheter for maksimal kontroll

**Hovedtemaer**: Implementering av HTTP-klient • Egendefinert autentisering • Overvåking av modelltilstand • Strømming av svar • Feilhåndtering i produksjon

**Eksempel**: [Direkte API-klient](./samples/07/README.md)

**Varighet**: 2–3 timer | **Nivå**: Middels

---

### [8: Opprinnelig chatprogram for Windows 11](./samples/08/README.md)
**Fokus**: Bygging av moderne, opprinnelige chatprogrammer med Foundry Local-integrasjon

**Hovedtemaer**: Electron-utvikling • Fluent Design System • Opprinnelig Windows-integrasjon • Strømming i sanntid • Utforming av chatgrensesnitt

**Eksempel**: [Chatprogram for Windows 11](./samples/08/README.md)

**Varighet**: 3–4 timer | **Nivå**: Avansert

---

### [9: Avansert orkestrering av flere agenter](./samples/09/README.md)
**Fokus**: Avansert koordinering av agenter, delegering av spesialiserte oppgaver og samarbeidende KI-arbeidsflyter

**Hovedtemaer**: Intelligent koordinering av agenter • Mønstre for funksjonskall • Kommunikasjon mellom agenter • Arbeidsflytorkestrering • Mekanismer for kvalitetssikring

**Eksempel**: [Avansert multiagentsystem](./samples/09/README.md)

**Varighet**: 4–5 timer | **Nivå**: Ekspert

---

### [10: Foundry Local som verktøyrammeverk](./samples/10/README.md)
**Fokus**: Verktøybasert arkitektur for integrering av Foundry Local i eksisterende programmer og rammeverk

**Hovedtemaer**: LangChain-integrasjon • Semantic Kernel-funksjoner • REST API-rammeverk • CLI-verktøy • Jupyter-integrasjon • Mønstre for produksjonsdistribusjon

**Eksempel**: [Foundry Tools-rammeverk](./samples/10/README.md)

**Varighet**: 4–5 timer | **Nivå**: Ekspert

## Forutsetninger

Foundry Local tilordner som standard en dynamisk port. Python-eksempler som bruker v2
SDK-en starter den valgfrie HTTP-tjenesten og leser URL-adressen fra `manager.urls`; eksterne
klienter må kanskje bruke porten som vises av `foundry server status`.

### Systemkrav
- **Operativsystem**: Windows 11 (22H2 eller nyere)
- **Minne**: 16 GB RAM (32 GB anbefales for større modeller)
- **Lagring**: 50 GB ledig plass for hurtigbufring av modeller
- **Maskinvare**: Enhet med NPU anbefales (Copilot+ PC), GPU er valgfritt
- **Nettverk**: Høyhastighetsinternett for innledende nedlasting av modeller

### Utviklingsmiljø
- Visual Studio Code med AI Toolkit-utvidelsen
- Python 3.11–3.13 og pip (kompatibelt med de delte Module08-kravene)
- Git for versjonskontroll
- PowerShell eller ledetekst
- Azure CLI (valgfritt for skyintegrasjon)

### Kunnskapsforutsetninger
- Grunnleggende forståelse av KI/ML-konsepter
- Kjennskap til kommandolinjen
- Grunnleggende Python-programmering
- REST API-konsepter
- Grunnleggende kunnskap om prompting og modellinferens

## Modultidslinje

**Samlet estimat for delene**: 28–38 timer når estimatene for alle ti delene legges sammen. Flere deler bruker de samme eksemplene, så denne summen angir ikke tiden det tar å gjennomføre hvert unike eksempel én gang.

| Økt | Fokusområde | Eksempler | Tid | Kompleksitet |
|---------|------------|---------|------|------------|
|  1 | Oppsett og grunnleggende kunnskap | 01, 02, 03 | 2–3 timer | Nybegynner |
|  2 | KI-løsninger | 04 | 2–3 timer | Middels |
|  3 | Åpen kildekode | 05 | 2–3 timer | Middels |
|  4 | Avanserte modeller | 06 | 3–4 timer | Avansert |
|  5 | KI-agenter | 05, 09 | 3–4 timer | Avansert |
|  6 | Virksomhetsverktøy | 06, 10 | 3–4 timer | Ekspert |
|  7 | Direkte API-integrasjon | 07 | 2–3 timer | Middels |
|  8 | Chatprogram for Windows 11 | 08 | 3–4 timer | Avansert |
|  9 | Avansert multiagent | 09 | 4–5 timer | Ekspert |
| 10 | Verktøyrammeverk | 10 | 4–5 timer | Ekspert |

## Viktige ressurser

**Offisiell dokumentasjon:**
- [Microsoft Foundry Local på GitHub](https://github.com/microsoft/Foundry-Local) – Kildekode og offisielle eksempler
- [Dokumentasjon for Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – Komplett veiledning for oppsett og bruk
- [Model Mondays-serien](https://aka.ms/model-mondays) – Ukentlige modellnyheter og veiledninger

**Fellesskap og støtte:**
- [Diskusjoner om Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) – Spørsmål og svar fra fellesskapet samt forslag til funksjoner
- [Microsoft AI-utviklerfellesskap](https://techcommunity.microsoft.com/category/artificialintelligence) – Siste nytt og anbefalte fremgangsmåter

## Læringsutbytte

Når du har fullført denne modulen, vil du kunne:

### Teknisk mestring
- **Distribuere og administrere**: Foundry Local-installasjoner i utviklings- og produksjonsmiljøer
- **Integrere modeller**: Arbeide sømløst med ulike modelfamilier fra Microsoft, Hugging Face og fellesskapet
- **Bygge programmer**: Opprette KI-programmer som er klare for produksjon, med avanserte funksjoner og optimaliseringer
- **Utvikle agenter**: Implementere avanserte KI-agenter med forankring, resonnering og verktøyintegrasjon

### Strategisk forståelse
- **Arkitekturbeslutninger**: Ta velbegrunnede valg mellom lokal distribusjon og skydistribusjon
- **Ytelsesoptimalisering**: Optimalisere inferensytelsen på ulike maskinvarekonfigurasjoner
- **Skalering i virksomheter**: Utforme programmer som kan skaleres fra lokale prototyper til distribusjoner i virksomheter
- **Personvern og sikkerhet**: Implementere KI-løsninger som ivaretar personvernet, med lokal inferens

### Innovasjonsmuligheter
- **Rask prototyping**: Bygge og teste KI-programkonsepter raskt med alle de 10 eksempel mønstrene
- **Integrasjon med fellesskapet**: Utnytte modeller med åpen kildekode og bidra til økosystemet
- **Avanserte mønstre**: Implementere banebrytende KI-mønstre, inkludert RAG, agenter og verktøyintegrasjon
- **Mestring av rammeverk**: Ekspertintegrasjon med LangChain, Semantic Kernel, Chainlit og Electron
- **Produksjonsdistribusjon**: Distribuere skalerbare KI-løsninger fra lokale prototyper til virksomhetssystemer
- **Klar for fremtiden**: Bygge programmer som er klare for nye KI-teknologier og -mønstre

## Kom i gang

1. **Miljøoppsett**: Kontroller at du har Windows 11 og anbefalt maskinvare (se Forutsetninger)
2. **Installer Foundry Local**: Følg økt 1 for fullstendig installasjon og konfigurasjon
3. **Kjør eksempel 01**: Start med grunnleggende REST API-integrasjon for å kontrollere oppsettet
4. **Gå gjennom eksemplene**: Fullfør eksemplene 01–10 for å oppnå grundig mestring

## Suksessmål

Følg med på fremgangen gjennom alle de 10 omfattende eksemplene:

### Grunnleggende nivå (Eksemplene 01–03)
- [ ] Installer og konfigurer Foundry Local
- [ ] Fullfør REST API-integrasjonen (Eksempel 01)
- [ ] Implementer kompatibilitet med OpenAI SDK (Eksempel 02)
- [ ] Utfør modelloppdagelse og referansemåling (Eksempel 03)

### Programnivå (Eksemplene 04–06)
- [ ] Distribuer og kjør minst fire ulike modelfamilier
- [ ] Bygg et fungerende RAG-chatprogram (Eksempel 04)
- [ ] Opprett et system for orkestrering av flere agenter (Eksempel 05)
- [ ] Implementer intelligent modellruting (Eksempel 06)

### Avansert integrasjonsnivå (Eksemplene 07–10)
- [ ] Bygg en API-klient som er klar for produksjon (Eksempel 07)
- [ ] Utvikle et opprinnelig chatprogram for Windows 11 (Eksempel 08)
- [ ] Implementer et avansert multiagentsystem (Eksempel 09)
- [ ] Opprett et omfattende verktøyrammeverk (Eksempel 10)

### Tegn på mestring
- [ ] Kjør alle 10 eksemplene uten feil
- [ ] Tilpass minst tre eksempler til bestemte bruksområder
- [ ] Distribuer minst to eksempler i produksjonslignende miljøer
- [ ] Bidra med forbedringer eller utvidelser til eksempelkoden
- [ ] Integrer Foundry Local-mønstre i egne/prosjekter, både personlige og profesjonelle

## Hurtigstartveiledning – alle 10 eksemplene

### Miljøoppsett (Kreves for alle eksemplene)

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

### Grunnleggende kjerneeksempler (01-06)

**Eksempel 01: Rask oppstart for REST-chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Eksempel 02: OpenAI SDK-integrasjon**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Eksempel 03: Modelloppdagelse og -referansemåling**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Eksempel 04: Chainlit RAG-program**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Eksempel 05: Orkestrering av flere agenter**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Eksempel 06: Ruter for modeller som verktøy**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Avanserte integrasjonseksempler (07-10)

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

**Eksempel 08: Chatprogram for Windows 11**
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

**Eksempel 09: Avansert multiagentsystem**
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

**Eksempel 10: Foundry Tools-rammeverket**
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

### Feilsøking av vanlige problemer

**Tilkoblingsfeil i Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemer med lasting av modeller**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Avhengighetsproblemer**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Sammendrag

Denne modulen representerer det ypperste innen utvikling av edge-AI, og kombinerer Microsofts verktøy i bedriftsklassen med fleksibiliteten og innovasjonen i åpen kildekode-økosystemet. Ved å mestre Foundry Local gjennom alle de 10 omfattende eksemplene vil du være i forkant av utviklingen av AI-applikasjoner.

**Fullstendig læringsløp:**
- **Grunnleggende** (Eksempler 01–03): API-integrasjon og modelladministrasjon
- **Applikasjoner** (Eksempler 04–06): RAG, agenter og intelligent ruting 
- **Avansert** (Eksempler 07–10): Produksjonsrammeverk og bedriftsintegrasjon

For integrasjon med Azure OpenAI (økt 2), se README-filene for de enkelte eksemplene for informasjon om nødvendige miljøvariabler og API-versjonsinnstillinger.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->