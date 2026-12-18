# Moodul 08: Microsoft Foundry Locali praktiline kasutamine – täielik arendaja tööriistakomplekt

## Ülevaade

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) esindab servtehisintellekti arenduse järgmist põlvkonda, pakkudes arendajatele võimsaid tööriistu tehisintellektirakenduste kohalikuks loomiseks, juurutamiseks ja skaleerimiseks ning tagades sujuva integratsiooni Azure AI Foundryga. Moodul käsitleb põhjalikult Foundry Locali alates paigaldamisest kuni täiustatud agentide arendamiseni.

**Põhitehnoloogiad:**
- Microsoft Foundry Locali CLI ja SDK
- Azure AI Foundry integratsioon
- Mudelijärelduste tegemine seadmes
- Kohalik mudelite vahemällu salvestamine ja optimeerimine
- Agentidel põhinevad arhitektuurid

## Õpieesmärgid

Pärast selle mooduli läbimist oskad:

- **Valda Foundry Locali**: Paigalda, konfigureeri ja optimeeri Windows 11 arenduskeskkonna jaoks
- **Juuruta eri mudeleid**: Käivita phi-, qwen-, deepseek- ja GPT-mudeleid kohapeal CLI-käskude abil
- **Loo tootmislahendusi**: Loo täiustatud viipade koostamise ja andmete integreerimisega tehisintellektirakendusi
- **Kasuta avatud lähtekoodiga ökosüsteemi**: Integreeri Hugging Face'i mudeleid ja kogukonna panuseid
- **Arenda tehisintellekti agente**: Loo maandamise ja orkestreerimise võimalustega nutikaid agente
- **Rakenda ettevõttemustreid**: Loo modulaarseid ja skaleeritavaid tehisintellektilahendusi tootmiskeskkonda juurutamiseks

## Sessioonide ülesehitus

### [1: Alustamine Foundry Localiga](./01.FoundryLocalSetup.md)
**Fookus**: Paigaldamine, CLI seadistamine, mudelite juurutamine ja riistvara optimeerimine

**Põhiteemad**: Täielik paigaldus • CLI-käsud • Mudelite vahemällu salvestamine • Riistvaraline kiirendus • Mitme mudeli juurutamine

**Näidis**: [REST-vestluse kiirjuhend](./samples/01/README.md) • [OpenAI SDK integreerimine](./samples/02/README.md) • [Mudelite avastamine ja võrdluskatsetused](./samples/03/README.md)

**Kestus**: 2–3 tundi | **Tase**: Algaja

---

### [2: Tehisintellektilahenduste loomine Azure AI Foundryga](./02.AzureAIFoundryIntegration.md)
**Fookus**: Täiustatud viipade koostamine, andmete integreerimine ja pilveühendus

**Põhiteemad**: Viipade koostamine • Andmete integreerimine • Azure'i töövood • Jõudluse optimeerimine • Seire

**Näidis**: [Chainliti RAG-rakendus](./samples/04/README.md)

**Kestus**: 2–3 tundi | **Tase**: Kesktase

---

### [3: Avatud lähtekoodiga mudelid Foundry Localis](./03.OpenSourceModels.md)
**Fookus**: Hugging Face'i integratsioon, BYOM-strateegiad ja kogukonna mudelid

**Põhiteemad**: Hugging Face'i integratsioon • Oma mudeli kasutamine • Model Mondaysi ülevaated • Kogukonna panused • Mudeli valimine

**Näidis**: [Mitme agendi orkestreerimine](./samples/05/README.md)

**Kestus**: 2–3 tundi | **Tase**: Kesktase

---

### [4: Uute tippmudelite uurimine](./04.CuttingEdgeModels.md)
**Fookus**: LLM-id vs. SLM-id, EdgeAI rakendamine ja täiustatud demod

**Põhiteemad**: Mudelite võrdlemine • Servtöötlus vs. pilvejäreldused • Phi + ONNX Runtime • Chainliti RAG-rakendus • WebGPU optimeerimine

**Näidis**: [Mudelite kui tööriistade ruuter](./samples/06/README.md)

**Kestus**: 3–4 tundi | **Tase**: Edasijõudnu

---

### [5: Tehisintellektil põhinevate agentide kiire loomine](./05.AIPoweredAgents.md)
**Fookus**: Agentide arhitektuurid, süsteemiviibad, maandamine ja orkestreerimine

**Põhiteemad**: Agentide kujundusmustrid • Süsteemiviipade koostamine • Maandamistehnikad • Mitme agendiga süsteemid • Tootmiskeskkonda juurutamine

**Näidis**: [Mitme agendi orkestreerimine](./samples/05/README.md) • [Täiustatud mitme agendiga süsteem](./samples/09/README.md)

**Kestus**: 3–4 tundi | **Tase**: Edasijõudnu

---

### [6: Foundry Local – mudelid tööriistadena](./06.ModelsAsTools.md)
**Fookus**: Modulaarsed tehisintellektilahendused, ettevõttetasemel skaleerimine ja tootmismustrid

**Põhiteemad**: Mudelid tööriistadena • Seadmes juurutamine • SDK/API integreerimine • Ettevõtte arhitektuurid • Skaleerimisstrateegiad

**Näidis**: [Mudelite kui tööriistade ruuter](./samples/06/README.md) • [Foundry Toolsi raamistik](./samples/10/README.md)

**Kestus**: 3–4 tundi | **Tase**: Ekspert

---

### [7: Otsese API integreerimise mustrid](./samples/07/README.md)
**Fookus**: Täielikult REST API-põhine integreerimine ilma SDK-sõltuvusteta, et tagada maksimaalne kontroll

**Põhiteemad**: HTTP-kliendi rakendamine • Kohandatud autentimine • Mudelite seisundi jälgimine • Voogvastused • Tootmiskeskkonna veakäsitlus

**Näidis**: [Otsene API-klient](./samples/07/README.md)

**Kestus**: 2–3 tundi | **Tase**: Kesktase

---

### [8: Windows 11 algupärane vestlusrakendus](./samples/08/README.md)
**Fookus**: Kaasaegsete algupäraste vestlusrakenduste loomine Foundry Locali integratsiooniga

**Põhiteemad**: Electroni arendus • Fluent Design System • Windowsi algupärane integratsioon • Reaalajas voogedastus • Vestlusliidese kujundus

**Näidis**: [Windows 11 vestlusrakendus](./samples/08/README.md)

**Kestus**: 3–4 tundi | **Tase**: Edasijõudnu

---

### [9: Täiustatud mitme agendi orkestreerimine](./samples/09/README.md)
**Fookus**: Keerukas agentide koordineerimine, eriülesannete delegeerimine ja koostööl põhinevad tehisintellekti töövood

**Põhiteemad**: Agentide nutikas koordineerimine • Funktsioonide väljakutsumise mustrid • Agentidevaheline suhtlus • Töövoogude orkestreerimine • Kvaliteedi tagamise mehhanismid

**Näidis**: [Täiustatud mitme agendiga süsteem](./samples/09/README.md)

**Kestus**: 4–5 tundi | **Tase**: Ekspert

---

### [10: Foundry Local tööriistade raamistikuna](./samples/10/README.md)
**Fookus**: Tööriistakeskne arhitektuur Foundry Locali integreerimiseks olemasolevatesse rakendustesse ja raamistikesse

**Põhiteemad**: LangChaini integratsioon • Semantic Kerneli funktsioonid • REST API raamistikud • CLI-tööriistad • Jupyteri integratsioon • Tootmiskeskkonda juurutamise mustrid

**Näidis**: [Foundry Toolsi raamistik](./samples/10/README.md)

**Kestus**: 4–5 tundi | **Tase**: Ekspert

## Eeltingimused

Foundry Local määrab vaikimisi dünaamilise pordi. V2
SDK-d kasutavad Pythoni näidised käivitavad valikulise HTTP-teenuse ja loevad selle URL-i väärtusest `manager.urls`; välised
kliendid võivad vajada pordi numbrit, mida näitab `foundry server status`.

### Süsteeminõuded
- **Operatsioonisüsteem**: Windows 11 (22H2 või uuem)
- **Mälu**: 16 GB RAM-i (Suuremate mudelite jaoks on soovitatav 32 GB)
- **Salvestusruum**: 50 GB vaba ruumi mudelite vahemällu salvestamiseks
- **Riistvara**: Soovitatav on NPU-ga seade (Copilot+ PC), GPU on valikuline
- **Võrk**: Mudelid tuleb esialgu alla laadida kiire internetiühenduse kaudu

### Arenduskeskkond
- Visual Studio Code koos AI Toolkit laiendusega
- Python 3.11–3.13 ja pip (ühildub jagatud faili Module08 nõuetega)
- Git versioonihalduseks
- PowerShell või käsuviip
- Azure CLI (valikuline pilveintegratsiooni jaoks)

### Eelteadmised
- Tehisintellekti põhialuste mõistmine/Masinõppe (ML) kontseptsioonid
- Käsurea kasutamise oskus
- Pythoni programmeerimise alused
- REST API kontseptsioonid
- Viipade koostamise ja mudelite järelduste tegemise põhiteadmised

## Mooduli ajakava

**Sektsioonide hinnanguline kogukestus**: 28–38 tundi kõigi kümne sektsiooni hinnanguid liites. Mitmes sektsioonis kasutatakse samu näidiseid, seega ei näita see summa iga ainulaadse näidise ühekordseks läbimiseks kuluvat aega.

| Sessioon | Fookusvaldkond | Näidised | Aeg | Keerukus |
|---------|------------|---------|------|------------|
|  1 | Seadistamine ja põhialused | 01, 02, 03 | 2–3 tundi | Algaja |
|  2 | Tehisintellektilahendused | 04 | 2–3 tundi | Kesktase |
|  3 | Avatud lähtekood | 05 | 2–3 tundi | Kesktase |
|  4 | Täiustatud mudelid | 06 | 3–4 tundi | Edasijõudnu |
|  5 | Tehisintellekti agendid | 05, 09 | 3–4 tundi | Edasijõudnu |
|  6 | Ettevõttetööriistad | 06, 10 | 3–4 tundi | Ekspert |
|  7 | Otsene API integreerimine | 07 | 2–3 tundi | Kesktase |
|  8 | Windows 11 vestlusrakendus | 08 | 3–4 tundi | Edasijõudnu |
|  9 | Täiustatud mitme agendiga süsteem | 09 | 4–5 tundi | Ekspert |
| 10 | Tööriistade raamistik | 10 | 4–5 tundi | Ekspert |

## Põhiressursid

**Ametlik dokumentatsioon:**
- [Microsoft Foundry Locali GitHub](https://github.com/microsoft/Foundry-Local) – lähtekood ja ametlikud näidised
- [Azure AI Foundry dokumentatsioon](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – täielik seadistus- ja kasutusjuhend
- [Model Mondaysi sari](https://aka.ms/model-mondays) – iganädalased mudelite tutvustused ja õpetused

**Kogukond ja tugi:**
- [Foundry Locali arutelud](https://github.com/microsoft/Foundry-Local/discussions) – kogukonna küsimused ja vastused ning funktsioonitaotlused
- [Microsofti tehisintellekti arendajate kogukond](https://techcommunity.microsoft.com/category/artificialintelligence) – värskeimad uudised ja head tavad

## Õpitulemused

Pärast mooduli läbimist oskad:

### Tehnilised oskused
- **Juurutada ja hallata**: Foundry Locali paigaldusi arendus- ja tootmiskeskkondades
- **Integreerida mudeleid**: Kasutada sujuvalt eri mudeliperesid Microsoftilt, Hugging Face'ilt ja kogukonnast
- **Luua rakendusi**: Luua tootmisvalmis tehisintellektirakendusi täiustatud funktsioonide ja optimeeringutega
- **Arendada agente**: Rakendada keerukaid tehisintellekti agente maandamise, arutlusvõime ja tööriistade integreerimisega

### Strateegiline arusaam
- **Arhitektuuriotsused**: Teha põhjendatud valikuid kohaliku ja pilvepõhise juurutamise vahel
- **Jõudluse optimeerimine**: Optimeerida järelduste tegemise jõudlust eri riistvarakonfiguratsioonides
- **Ettevõttetasemel skaleerimine**: Kavandada rakendusi, mis skaleeruvad kohalikest prototüüpidest ettevõttetaseme juurutusteni
- **Privaatsus ja turvalisus**: Rakendada privaatsust säilitavaid tehisintellektilahendusi kohalike järeldustega

### Innovatsioonivõimekus
- **Kiire prototüüpimine**: Luua ja katsetada kiiresti tehisintellektirakenduste ideid kõigi 10 näidismustri põhjal
- **Kogukonnaga lõimumine**: Kasutada avatud lähtekoodiga mudeleid ja anda oma panus ökosüsteemi
- **Täiustatud mustrid**: Rakendada tipptasemel tehisintellektimustreid, sealhulgas RAG-i, agente ja tööriistade integreerimist
- **Raamistike valdamine**: Eksperditasemel integreerimine LangChaini, Semantic Kerneli, Chainliti ja Electroniga
- **Tootmiskeskkonda juurutamine**: Juurutada skaleeritavaid tehisintellektilahendusi kohalikest prototüüpidest ettevõttesüsteemideni
- **Tulevikukindel arendus**: Luua rakendusi, mis on valmis uute tehisintellektitehnoloogiate ja -mustrite kasutuselevõtuks

## Alustamine

1. **Keskkonna seadistamine**: Veendu, et kasutad Windows 11 ja soovitatud riistvara (vaata eeltingimusi)
2. **Foundry Locali paigaldamine**: Järgi sessiooni 1 täielikke paigaldus- ja konfigureerimisjuhiseid
3. **Käivita näidis 01**: Alusta REST API põhiintegratsioonist, et seadistust kontrollida
4. **Läbi näidised järjest**: Põhjalike oskuste omandamiseks läbi näidised 01–10

## Edu mõõdikud

Jälgi oma edenemist kõigi 10 põhjaliku näidise läbimisel:

### Algtase (Näidised 01–03)
- [ ] Paigalda ja konfigureeri Foundry Local edukalt
- [ ] Lõpeta REST API integreerimine (Näidis 01)
- [ ] Rakenda OpenAI SDK ühilduvus (Näidis 02)
- [ ] Avasta mudeleid ja tee võrdluskatsetusi (Näidis 03)

### Rakenduste tase (Näidised 04–06)
- [ ] Juuruta ja käivita vähemalt 4 eri mudeliperet
- [ ] Loo toimiv RAG-vestlusrakendus (Näidis 04)
- [ ] Loo mitme agendi orkestreerimissüsteem (Näidis 05)
- [ ] Rakenda nutikat mudelite suunamist (Näidis 06)

### Täiustatud integratsiooni tase (Näidised 07–10)
- [ ] Loo tootmisvalmis API-klient (Näidis 07)
- [ ] Arenda Windows 11 algupärane vestlusrakendus (Näidis 08)
- [ ] Rakenda täiustatud mitme agendiga süsteem (Näidis 09)
- [ ] Loo terviklik tööriistade raamistik (Näidis 10)

### Oskuste valdamise näitajad
- [ ] Käivita edukalt ja vigadeta kõik 10 näidist
- [ ] Kohanda vähemalt 3 näidist konkreetseteks kasutusjuhtudeks
- [ ] Juuruta vähemalt 2 näidist tootmiskeskkonna sarnastes keskkondades
- [ ] Täienda näidiskoodi või panusta sellesse
- [ ] Integreeri Foundry Locali mustrid oma isiklikesse/ja tööalastesse projektidesse

## Kiirjuhend – kõik 10 näidist

### Keskkonna seadistamine (Nõutav kõigi näidiste jaoks)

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

### Põhialuste näidised (01-06)

**Näidis 01: REST-vestluse kiirjuhend**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Näidis 02: OpenAI SDK integreerimine**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Näidis 03: Mudelite avastamine ja võrdluskatsetused**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Näidis 04: Chainliti RAG-rakendus**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Näidis 05: Mitme agendi orkestreerimine**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Näidis 06: Mudelite kui tööriistade ruuter**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Täiustatud integratsiooni näidised (07-10)

**Näidis 07: Otsene API-klient**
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

**Näidis 08: Windows 11 vestlusrakendus**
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

**Näidis 09: Täiustatud mitme agendiga süsteem**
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

**Näidis 10: Foundry Toolsi raamistik**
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

### Levinud probleemide tõrkeotsing

**Foundry Locali ühenduse vead**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Mudeli laadimise probleemid**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Sõltuvusprobleemid**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Kokkuvõte

See moodul esindab servtehisintellekti arenduse tipptaset, ühendades Microsofti ettevõtetele mõeldud tööriistad avatud lähtekoodiga ökosüsteemi paindlikkuse ja uuenduslikkusega. Õppides põhjalikult tundma Foundry Localit kõigi 10 põhjaliku näite kaudu, oled tehisintellekti rakenduste arenduse esirinnas.

**Täielik õpitee:**
- **Alused** (Näited 01–03): API-integratsioon ja mudelite haldus
- **Rakendused** (Näited 04–06): RAG, agendid ja intelligentne marsruutimine 
- **Edasijõudnutele** (Näited 07–10): tootmisraamistikud ja ettevõtteintegratsioon

Azure OpenAI integratsiooni kohta (2. sessioon), vaata nõutavate keskkonnamuutujate ja API versiooni sätete kohta iga näite README-faile.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->