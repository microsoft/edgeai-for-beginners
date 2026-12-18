# 08 modulis: praktinis darbas su „Microsoft Foundry Local“ – visas kūrėjo įrankių rinkinys

## Apžvalga

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) – naujos kartos DI kūrimo įrankis, suteikiantis kūrėjams galingas priemones DI programoms kurti, diegti ir plėsti vietoje, kartu užtikrinant sklandžią integraciją su „Azure AI Foundry“. Šiame modulyje išsamiai aptariama „Foundry Local“ – nuo diegimo iki pažangios agentų kūrimo praktikos.

**Pagrindinės technologijos:**
- „Microsoft Foundry Local“ CLI ir SDK
- Integracija su „Azure AI Foundry“
- Modelių išvedimas įrenginyje
- Vietinė modelių talpykla ir optimizavimas
- Agentais pagrįstos architektūros

## Mokymosi tikslai

Baigę šį modulį, galėsite:

- **Įvaldyti „Foundry Local“**: Įdiegti, konfigūruoti ir optimizuoti darbui su „Windows 11“
- **Diegti įvairius modelius**: Vykdyti „phi“, „qwen“, „deepseek“ ir GPT modelius vietoje, naudodami CLI komandas
- **Kurti gamybines sistemas**: Kurti DI programas naudodami pažangias promptų inžinerijos ir duomenų integravimo priemones
- **Pasitelkti atvirojo kodo ekosistemą**: Integruoti „Hugging Face“ modelius ir bendruomenės indėlį
- **Kurti DI agentus**: Kurti išmaniuosius agentus su pagrindimo ir orkestravimo galimybėmis
- **Taikyti įmonių šablonus**: Kurti modulinius, plečiamus DI sprendimus, skirtus diegti gamybinėje aplinkoje

## Užsiėmimų struktūra

### [1: Darbo su „Foundry Local“ pradžia](./01.FoundryLocalSetup.md)
**Pagrindinė tema**: Diegimas, CLI sąranka, modelių diegimas ir aparatinės įrangos optimizavimas

**Pagrindinės temos**: Visas diegimo procesas • CLI komandos • Modelių talpykla • Aparatinės įrangos spartinimas • Kelių modelių diegimas

**Pavyzdys**: [Greitoji REST pokalbių sąranka](./samples/01/README.md) • [Integracija su „OpenAI SDK“](./samples/02/README.md) • [Modelių paieška ir našumo palyginimas](./samples/03/README.md)

**Trukmė**: 2–3 valandos | **Lygis**: Pradedantiesiems

---

### [2: DI sprendimų kūrimas naudojant „Azure AI Foundry“](./02.AzureAIFoundryIntegration.md)
**Pagrindinė tema**: Pažangi promptų inžinerija, duomenų integravimas ir debesijos ryšys

**Pagrindinės temos**: Promptų inžinerija • Duomenų integravimas • „Azure“ darbo eigos • Našumo optimizavimas • Stebėsena

**Pavyzdys**: [„Chainlit“ RAG programa](./samples/04/README.md)

**Trukmė**: 2–3 valandos | **Lygis**: Vidutinis

---

### [3: Atvirojo kodo modeliai „Foundry Local“ aplinkoje](./03.OpenSourceModels.md)
**Pagrindinė tema**: Integracija su „Hugging Face“, BYOM strategijos ir bendruomenės modeliai

**Pagrindinės temos**: Integracija su „Hugging Face“ • Savo modelio naudojimas • „Model Mondays“ įžvalgos • Bendruomenės indėlis • Modelių pasirinkimas

**Pavyzdys**: [Kelių agentų orkestravimas](./samples/05/README.md)

**Trukmė**: 2–3 valandos | **Lygis**: Vidutinis

---

### [4: Pažangiausių modelių tyrinėjimas](./04.CuttingEdgeModels.md)
**Pagrindinė tema**: LLM ir SLM, „EdgeAI“ diegimas ir pažangios demonstracijos

**Pagrindinės temos**: Modelių palyginimas • Išvedimas įrenginyje ir debesijoje • „Phi“ + „ONNX Runtime“ • „Chainlit“ RAG programa • „WebGPU“ optimizavimas

**Pavyzdys**: [Modelių kaip įrankių parinkiklis](./samples/06/README.md)

**Trukmė**: 3–4 valandos | **Lygis**: Pažengusiems

---

### [5: Greitas DI agentų kūrimas](./05.AIPoweredAgents.md)
**Pagrindinė tema**: Agentų architektūros, sistemos promptai, pagrindimas ir orkestravimas

**Pagrindinės temos**: Agentų projektavimo šablonai • Sistemos promptų inžinerija • Pagrindimo metodai • Kelių agentų sistemos • Diegimas gamybinėje aplinkoje

**Pavyzdys**: [Kelių agentų orkestravimas](./samples/05/README.md) • [Pažangi kelių agentų sistema](./samples/09/README.md)

**Trukmė**: 3–4 valandos | **Lygis**: Pažengusiems

---

### [6: „Foundry Local“ – modeliai kaip įrankiai](./06.ModelsAsTools.md)
**Pagrindinė tema**: Moduliniai DI sprendimai, plėtra įmonės mastu ir gamybinės aplinkos šablonai

**Pagrindinės temos**: Modeliai kaip įrankiai • Diegimas įrenginyje • SDK/API integracija • Įmonių architektūros • Plėtros strategijos

**Pavyzdys**: [Modelių kaip įrankių parinkiklis](./samples/06/README.md) • [„Foundry Tools“ sistema](./samples/10/README.md)

**Trukmė**: 3–4 valandos | **Lygis**: Ekspertams

---

### [7: Tiesioginės API integracijos šablonai](./samples/07/README.md)
**Pagrindinė tema**: Tiesioginė REST API integracija be SDK priklausomybių, užtikrinanti maksimalią kontrolę

**Pagrindinės temos**: HTTP kliento diegimas • Tinkinta autentifikacija • Modelių būklės stebėsena • Srautinis atsakymų perdavimas • Gamybinės aplinkos klaidų apdorojimas

**Pavyzdys**: [Tiesioginis API klientas](./samples/07/README.md)

**Trukmė**: 2–3 valandos | **Lygis**: Vidutinis

---

### [8: „Windows 11“ vietinė pokalbių programa](./samples/08/README.md)
**Pagrindinė tema**: Šiuolaikinių vietinių pokalbių programų kūrimas, integruojant „Foundry Local“

**Pagrindinės temos**: „Electron“ kūrimas • „Fluent Design System“ • Vietinė „Windows“ integracija • Srautinis duomenų perdavimas realiuoju laiku • Pokalbių sąsajos kūrimas

**Pavyzdys**: [„Windows 11“ pokalbių programa](./samples/08/README.md)

**Trukmė**: 3–4 valandos | **Lygis**: Pažengusiems

---

### [9: Pažangus kelių agentų orkestravimas](./samples/09/README.md)
**Pagrindinė tema**: Sudėtingas agentų koordinavimas, specializuotų užduočių delegavimas ir bendradarbiaujančios DI darbo eigos

**Pagrindinės temos**: Išmanusis agentų koordinavimas • Funkcijų iškvietimo šablonai • Agentų tarpusavio ryšys • Darbo eigos orkestravimas • Kokybės užtikrinimo mechanizmai

**Pavyzdys**: [Pažangi kelių agentų sistema](./samples/09/README.md)

**Trukmė**: 4–5 valandos | **Lygis**: Ekspertams

---

### [10: „Foundry Local“ kaip įrankių sistema](./samples/10/README.md)
**Pagrindinė tema**: Įrankiais pagrįsta architektūra, skirta „Foundry Local“ integruoti į esamas programas ir sistemas

**Pagrindinės temos**: Integracija su „LangChain“ • „Semantic Kernel“ funkcijos • REST API sistemos • CLI įrankiai • „Jupyter“ integracija • Diegimo gamybinėje aplinkoje šablonai

**Pavyzdys**: [„Foundry Tools“ sistema](./samples/10/README.md)

**Trukmė**: 4–5 valandos | **Lygis**: Ekspertams

## Būtinosios sąlygos

Pagal numatytuosius nustatymus „Foundry Local“ priskiria dinaminį prievadą. „Python“ pavyzdžiai, kuriuose naudojamas v2
SDK, paleidžia pasirinktinę HTTP paslaugą ir nuskaito jos URL iš `manager.urls`; išorinėms
klientų programoms gali reikėti naudoti rodomą prievadą `foundry server status`.

### Sistemos reikalavimai
- **Operacinė sistema**: „Windows 11“ (22H2 arba naujesnė versija)
- **Atmintis**: 16 GB RAM (Didesniems modeliams rekomenduojama 32 GB)
- **Saugykla**: 50 GB laisvos vietos modelių talpyklai
- **Aparatinė įranga**: Rekomenduojamas įrenginys su NPU („Copilot+“ kompiuteris), GPU nebūtinas
- **Tinklas**: Spartus internetas pirminiam modelių atsisiuntimui

### Kūrimo aplinka
- „Visual Studio Code“ su „AI Toolkit“ plėtiniu
- „Python 3.11–3.13“ ir pip (suderinama su bendrinamais „Module08“ reikalavimais)
- „Git“ versijų kontrolei
- „PowerShell“ arba komandų eilutė
- „Azure CLI“ (pasirenkama debesijos integracijai)

### Būtinos žinios
- Pagrindinis DI supratimas/ML sąvokos
- Darbo su komandine eilute pagrindai
- „Python“ programavimo pagrindai
- REST API sąvokos
- Pagrindinės promptų kūrimo ir modelių išvedimo žinios

## Modulio tvarkaraštis

**Bendra numatoma skirsnių trukmė**: 28–38 valandos, sudėjus visų dešimties skirsnių trukmę. Keliuose skirsniuose naudojami tie patys pavyzdžiai, todėl ši suma neatspindi laiko, kurio reikia kiekvienam unikaliam pavyzdžiui atlikti vieną kartą.

| Užsiėmimas | Pagrindinė sritis | Pavyzdžiai | Trukmė | Sudėtingumas |
|---------|------------|---------|------|------------|
|  1 | Sąranka ir pagrindai | 01, 02, 03 | 2–3 valandos | Pradedantiesiems |
|  2 | DI sprendimai | 04 | 2–3 valandos | Vidutinis |
|  3 | Atvirasis kodas | 05 | 2–3 valandos | Vidutinis |
|  4 | Pažangūs modeliai | 06 | 3–4 valandos | Pažengusiems |
|  5 | DI agentai | 05, 09 | 3–4 valandos | Pažengusiems |
|  6 | Įmonių įrankiai | 06, 10 | 3–4 valandos | Ekspertams |
|  7 | Tiesioginė API integracija | 07 | 2–3 valandos | Vidutinis |
|  8 | „Windows 11“ pokalbių programa | 08 | 3–4 valandos | Pažengusiems |
|  9 | Pažangūs kelių agentų sprendimai | 09 | 4–5 valandos | Ekspertams |
| 10 | Įrankių sistema | 10 | 4–5 valandos | Ekspertams |

## Pagrindiniai ištekliai

**Oficialioji dokumentacija:**
- [„Microsoft Foundry Local“ „GitHub“](https://github.com/microsoft/Foundry-Local) – išeities kodas ir oficialūs pavyzdžiai
- [„Azure AI Foundry“ dokumentacija](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – išsamus sąrankos ir naudojimo vadovas
- [„Model Mondays“ serija](https://aka.ms/model-mondays) – savaitės modelių apžvalgos ir mokomosios medžiagos

**Bendruomenė ir pagalba:**
- [„Foundry Local“ diskusijos](https://github.com/microsoft/Foundry-Local/discussions) – bendruomenės klausimai ir atsakymai, funkcijų užklausos
- [„Microsoft“ DI kūrėjų bendruomenė](https://techcommunity.microsoft.com/category/artificialintelligence) – naujausios naujienos ir geriausios praktikos

## Mokymosi rezultatai

Baigę šį modulį, galėsite:

### Techninės žinios
- **Diegti ir valdyti**: „Foundry Local“ dieginius kūrimo ir gamybinėse aplinkose
- **Integruoti modelius**: Sklandžiai dirbti su įvairiomis modelių šeimomis iš „Microsoft“, „Hugging Face“ ir bendruomenės šaltinių
- **Kurti programas**: Kurti gamybai paruoštas DI programas su pažangiomis funkcijomis ir optimizavimu
- **Kurti agentus**: Diegti sudėtingus DI agentus su pagrindimo, samprotavimo ir įrankių integravimo galimybėmis

### Strateginis supratimas
- **Architektūros sprendimai**: Pagrįstai pasirinkti vietinį arba debesijos diegimą
- **Našumo optimizavimas**: Optimizuoti išvedimo našumą naudojant skirtingas aparatinės įrangos konfigūracijas
- **Plėtra įmonės mastu**: Projektuoti programas, kurias galima plėsti nuo vietinių prototipų iki įmonės lygmens dieginių
- **Privatumas ir sauga**: Diegti privatumą užtikrinančius DI sprendimus, atliekant išvedimą vietoje

### Inovacijų galimybės
- **Greitas prototipų kūrimas**: Greitai kurti ir išbandyti DI programų koncepcijas pagal visus 10 pavyzdžių šablonų
- **Integracija į bendruomenę**: Pasitelkti atvirojo kodo modelius ir prisidėti prie ekosistemos
- **Pažangūs šablonai**: Diegti pažangiausius DI šablonus, įskaitant RAG, agentus ir įrankių integravimą
- **Sistemų įvaldymas**: Ekspertinio lygio integracija su „LangChain“, „Semantic Kernel“, „Chainlit“ ir „Electron“
- **Diegimas gamybinėje aplinkoje**: Diegti plečiamus DI sprendimus – nuo vietinių prototipų iki įmonės sistemų
- **Pasirengimas ateities sprendimams**: Kurti programas, paruoštas naujoms DI technologijoms ir šablonams

## Pradžia

1. **Aplinkos sąranka**: Įsitikinkite, kad naudojate „Windows 11“ ir rekomenduojamą aparatinę įrangą (žr. būtinuosius reikalavimus)
2. **Įdiekite „Foundry Local“**: Vadovaukitės 1 užsiėmimu, kad atliktumėte visą diegimą ir konfigūravimą
3. **Paleiskite 01 pavyzdį**: Pradėkite nuo pagrindinės REST API integracijos, kad patikrintumėte sąranką
4. **Atlikite pavyzdžius nuosekliai**: Atlikite 01–10 pavyzdžius, kad visapusiškai įvaldytumėte medžiagą

## Sėkmės rodikliai

Stebėkite pažangą atlikdami visus 10 išsamių pavyzdžių:

### Pagrindų lygis (01–03 pavyzdžiai)
- [ ] Sėkmingai įdiekite ir sukonfigūruokite „Foundry Local“
- [ ] Atlikite REST API integraciją (01 pavyzdys)
- [ ] Įgyvendinkite suderinamumą su „OpenAI SDK“ (02 pavyzdys)
- [ ] Atlikite modelių paiešką ir našumo palyginimą (03 pavyzdys)

### Programų lygis (04–06 pavyzdžiai)
- [ ] Įdiekite ir paleiskite bent 4 skirtingų šeimų modelius
- [ ] Sukurkite veikiančią RAG pokalbių programą (04 pavyzdys)
- [ ] Sukurkite kelių agentų orkestravimo sistemą (05 pavyzdys)
- [ ] Įgyvendinkite išmanųjį modelių parinkimą (06 pavyzdys)

### Pažangios integracijos lygis (07–10 pavyzdžiai)
- [ ] Sukurkite gamybai paruoštą API klientą (07 pavyzdys)
- [ ] Sukurkite vietinę „Windows 11“ pokalbių programą (08 pavyzdys)
- [ ] Įgyvendinkite pažangią kelių agentų sistemą (09 pavyzdys)
- [ ] Sukurkite išsamią įrankių sistemą (10 pavyzdys)

### Įvaldymo požymiai
- [ ] Sėkmingai paleiskite visus 10 pavyzdžių be klaidų
- [ ] Pritaikykite bent 3 pavyzdžius konkretiems naudojimo atvejams
- [ ] Įdiekite 2 ar daugiau pavyzdžių į gamybinę aplinką panašiose aplinkose
- [ ] Pateikite pavyzdinio kodo patobulinimų ar papildymų
- [ ] Integruokite „Foundry Local“ šablonus į asmeninius/ir profesinius projektus

## Spartusis pradžios vadovas – visi 10 pavyzdžių

### Aplinkos sąranka (Būtina visiems pavyzdžiams)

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

### Pagrindiniai pamatiniai pavyzdžiai (01-06)

**01 pavyzdys: greitoji REST pokalbių sąranka**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**02 pavyzdys: integracija su „OpenAI SDK“**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**03 pavyzdys: modelių paieška ir našumo palyginimas**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**04 pavyzdys: „Chainlit“ RAG programa**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**05 pavyzdys: kelių agentų orkestravimas**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**06 pavyzdys: modelių kaip įrankių parinkiklis**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Pažangios integracijos pavyzdžiai (07-10)

**07 pavyzdys: tiesioginis API klientas**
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

**08 pavyzdys: „Windows 11“ pokalbių programa**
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

**09 pavyzdys: pažangi kelių agentų sistema**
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

**10 pavyzdys: Foundry Tools sistema**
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

### Dažniausių problemų sprendimas

**Foundry Local ryšio klaidos**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Modelių įkėlimo problemos**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Priklausomybių problemos**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Santrauka

Šis modulis atspindi pažangiausią kraštinio DI kūrimo sritį, kurioje „Microsoft“ įmonėms skirti įrankiai derinami su atvirojo kodo ekosistemos lankstumu ir novatoriškumu. Įvaldę Foundry Local naudodami visus 10 išsamių pavyzdžių, atsidursite DI programų kūrimo priešakyje.

**Visas mokymosi kelias:**
- **Pagrindai** (1–3 pavyzdžiai): API integravimas ir modelių valdymas
- **Programos** (4–6 pavyzdžiai): RAG, agentai ir išmanusis maršrutizavimas 
- **Pažangusis lygis** (7–10 pavyzdžiai): gamybinės aplinkos sistemos ir integravimas įmonėje

Apie Azure OpenAI integravimą (2 sesija), reikiamus aplinkos kintamuosius ir API versijos parametrus žr. atskirų pavyzdžių README failuose.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->