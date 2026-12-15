# 08. modul: Gyakorlati munka a Microsoft Foundry Local használatával – teljes fejlesztői eszköztár

## Áttekintés

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) az élenjáró edge AI-fejlesztést képviseli: hatékony eszközöket biztosít a fejlesztőknek, amelyekkel helyben építhetnek, telepíthetnek és méretezhetnek AI-alkalmazásokat, miközben zökkenőmentesen integrálódnak az Azure AI Foundryval. Ez a modul átfogó áttekintést nyújt a Foundry Localról, a telepítéstől a fejlett ügynökfejlesztésig.

**Fő technológiák:**
- Microsoft Foundry Local CLI és SDK
- Azure AI Foundry-integráció
- Eszközön végzett modellkövetkeztetés
- Helyi modellgyorsítótárazás és -optimalizálás
- Ügynökalapú architektúrák

## Tanulási célok

A modul elvégzésével a következőkre leszel képes:

- **A Foundry Local magabiztos használata**: Telepítés, konfigurálás és optimalizálás Windows 11-es fejlesztéshez
- **Változatos modellek üzembe helyezése**: Phi-, qwen-, deepseek- és GPT-modellek helyi futtatása CLI-parancsokkal
- **Éles környezetre kész megoldások létrehozása**: AI-alkalmazások létrehozása fejlett prompttervezéssel és adatintegrációval
- **Nyílt forráskódú ökoszisztéma kihasználása**: Hugging Face-modellek és közösségi hozzájárulások integrálása
- **AI-ügynökök fejlesztése**: Intelligens ügynökök építése megalapozási és vezénylési képességekkel
- **Vállalati minták alkalmazása**: Moduláris, skálázható AI-megoldások létrehozása éles környezetben történő üzembe helyezéshez

## A foglalkozások felépítése

### [1: Ismerkedés a Foundry Locallal](./01.FoundryLocalSetup.md)
**Fókusz**: Telepítés, CLI beállítása, modellek üzembe helyezése és hardveroptimalizálás

**Fő témák**: Teljes telepítés • CLI-parancsok • Modellgyorsítótárazás • Hardveres gyorsítás • Többmodellű üzembe helyezés

**Példa**: [REST Chat – gyors kezdés](./samples/01/README.md) • [OpenAI SDK-integráció](./samples/02/README.md) • [Modelfelderítés és -teljesítménymérés](./samples/03/README.md)

**Időtartam**: 2–3 óra | **Szint**: Kezdő

---

### [2: AI-megoldások építése az Azure AI Foundryval](./02.AzureAIFoundryIntegration.md)
**Fókusz**: Fejlett prompttervezés, adatintegráció és felhőkapcsolat

**Fő témák**: Prompttervezés • Adatintegráció • Azure-munkafolyamatok • Teljesítményoptimalizálás • Monitorozás

**Példa**: [Chainlit RAG-alkalmazás](./samples/04/README.md)

**Időtartam**: 2–3 óra | **Szint**: Középhaladó

---

### [3: Nyílt forráskódú modellek a Foundry Localban](./03.OpenSourceModels.md)
**Fókusz**: Hugging Face-integráció, BYOM-stratégiák és közösségi modellek

**Fő témák**: HuggingFace-integráció • Saját modell használata • A Model Mondays tanulságai • Közösségi hozzájárulások • Modellválasztás

**Példa**: [Többügynökös vezénylés](./samples/05/README.md)

**Időtartam**: 2–3 óra | **Szint**: Középhaladó

---

### [4: A legmodernebb modellek felfedezése](./04.CuttingEdgeModels.md)
**Fókusz**: LLM-ek és SLM-ek, EdgeAI-megvalósítás és fejlett bemutatók

**Fő témák**: Modellek összehasonlítása • Edge- és felhőalapú következtetés • Phi + ONNX Runtime • Chainlit RAG-alkalmazás • WebGPU-optimalizálás

**Példa**: [Models-as-Tools útválasztó](./samples/06/README.md)

**Időtartam**: 3–4 óra | **Szint**: Haladó

---

### [5: AI-alapú ügynökök gyors létrehozása](./05.AIPoweredAgents.md)
**Fókusz**: Ügynökarchitektúrák, rendszerpromptok, megalapozás és vezénylés

**Fő témák**: Ügynöktervezési minták • Rendszerpromptok tervezése • Megalapozási technikák • Többügynökös rendszerek • Éles környezetben történő üzembe helyezés

**Példa**: [Többügynökös vezénylés](./samples/05/README.md) • [Fejlett többügynökös rendszer](./samples/09/README.md)

**Időtartam**: 3–4 óra | **Szint**: Haladó

---

### [6: Foundry Local – modellek eszközként](./06.ModelsAsTools.md)
**Fókusz**: Moduláris AI-megoldások, vállalati méretezés és éles környezetre szabott minták

**Fő témák**: Modellek eszközként • Eszközön történő üzembe helyezés • SDK/API-integráció • Vállalati architektúrák • Méretezési stratégiák

**Példa**: [Models-as-Tools útválasztó](./samples/06/README.md) • [Foundry-eszközök keretrendszere](./samples/10/README.md)

**Időtartam**: 3–4 óra | **Szint**: Szakértő

---

### [7: Közvetlen API-integrációs minták](./samples/07/README.md)
**Fókusz**: Tiszta REST API-integráció SDK-függőségek nélkül, a maximális irányítás érdekében

**Fő témák**: HTTP-kliens megvalósítása • Egyéni hitelesítés • Modellállapot monitorozása • Folyamatos válaszok • Éles környezeti hibakezelés

**Példa**: [Közvetlen API-kliens](./samples/07/README.md)

**Időtartam**: 2–3 óra | **Szint**: Középhaladó

---

### [8: Windows 11-es natív csevegőalkalmazás](./samples/08/README.md)
**Fókusz**: Modern natív csevegőalkalmazások készítése Foundry Local-integrációval

**Fő témák**: Electron-fejlesztés • Fluent Design System • Natív Windows-integráció • Valós idejű adatfolyam • Csevegőfelület tervezése

**Példa**: [Windows 11-es csevegőalkalmazás](./samples/08/README.md)

**Időtartam**: 3–4 óra | **Szint**: Haladó

---

### [9: Fejlett többügynökös vezénylés](./samples/09/README.md)
**Fókusz**: Kifinomult ügynökkoordináció, speciális feladatdelegálás és együttműködő AI-munkafolyamatok

**Fő témák**: Intelligens ügynökkoordináció • Függvényhívási minták • Ügynökök közötti kommunikáció • Munkafolyamat-vezénylés • Minőségbiztosítási mechanizmusok

**Példa**: [Fejlett többügynökös rendszer](./samples/09/README.md)

**Időtartam**: 4–5 óra | **Szint**: Szakértő

---

### [10: A Foundry Local eszközkeretrendszerként](./samples/10/README.md)
**Fókusz**: Eszközközpontú architektúra a Foundry Local meglévő alkalmazásokba és keretrendszerekbe történő integrálásához

**Fő témák**: LangChain-integráció • Semantic Kernel-függvények • REST API-keretrendszerek • CLI-eszközök • Jupyter-integráció • Éles környezeti üzembehelyezési minták

**Példa**: [Foundry-eszközök keretrendszere](./samples/10/README.md)

**Időtartam**: 4–5 óra | **Szint**: Szakértő

## Előfeltételek

A Foundry Local alapértelmezés szerint dinamikus portot használ. A v2-t használó Python-példák
SDK-ja elindítja a választható HTTP-szolgáltatást, és annak URL-jét innen olvassa be `manager.urls`; külső
klienseknek szükségük lehet a következő által megjelenített portra: `foundry server status`.

### Rendszerkövetelmények
- **Operációs rendszer**: Windows 11 (22H2 vagy újabb)
- **Memória**: 16 GB RAM (Nagyobb modellekhez 32 GB ajánlott)
- **Tárhely**: 50 GB szabad hely a modellek gyorsítótárazásához
- **Hardver**: NPU-val rendelkező eszköz ajánlott (Copilot+ PC), a GPU választható
- **Hálózat**: Nagy sebességű internetkapcsolat a kezdeti modellletöltésekhez

### Fejlesztői környezet
- Visual Studio Code AI Toolkit-bővítménnyel
- Python 3.11–3.13 és pip (kompatibilis a Module08 közös követelményeivel)
- Git verziókezeléshez
- PowerShell vagy Parancssor
- Azure CLI (felhőintegrációhoz választható)

### Előzetes ismeretek
- A mesterséges intelligencia alapjainak ismerete/ML-fogalmak
- Parancssori alapismeretek
- A Python programozás alapjai
- REST API-k alapfogalmai
- A promptolás és a modellkövetkeztetés alapvető ismerete

## A modul időbeosztása

**A szakaszok becsült összideje**: Mind a tíz szakasz becsült időtartamát összeadva 28–38 óra. Több szakasz ugyanazokat a példákat használja, ezért ez az összeg nem az összes egyedi példa egyszeri elvégzéséhez szükséges időt jelzi.

| Foglalkozás | Fókuszterület | Példák | Idő | Nehézség |
|---------|------------|---------|------|------------|
|  1 | Beállítás és alapok | 01, 02, 03 | 2–3 óra | Kezdő |
|  2 | AI-megoldások | 04 | 2–3 óra | Középhaladó |
|  3 | Nyílt forráskód | 05 | 2–3 óra | Középhaladó |
|  4 | Fejlett modellek | 06 | 3–4 óra | Haladó |
|  5 | AI-ügynökök | 05, 09 | 3–4 óra | Haladó |
|  6 | Vállalati eszközök | 06, 10 | 3–4 óra | Szakértő |
|  7 | Közvetlen API-integráció | 07 | 2–3 óra | Középhaladó |
|  8 | Windows 11-es csevegőalkalmazás | 08 | 3–4 óra | Haladó |
|  9 | Fejlett többügynökös rendszer | 09 | 4–5 óra | Szakértő |
| 10 | Eszközkeretrendszer | 10 | 4–5 óra | Szakértő |

## Fontos források

**Hivatalos dokumentáció:**
- [Microsoft Foundry Local a GitHubon](https://github.com/microsoft/Foundry-Local) – Forráskód és hivatalos példák
- [Azure AI Foundry dokumentáció](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – Teljes telepítési és használati útmutató
- [Model Mondays sorozat](https://aka.ms/model-mondays) – Heti modellbemutatók és oktatóanyagok

**Közösség és támogatás:**
- [Foundry Local-beszélgetések](https://github.com/microsoft/Foundry-Local/discussions) – Közösségi kérdések és válaszok, valamint funkcióigénylések
- [Microsoft AI Developer Community](https://techcommunity.microsoft.com/category/artificialintelligence) – Legfrissebb hírek és bevált gyakorlatok

## Tanulási eredmények

A modul elvégzése után képes leszel a következőkre:

### Technikai jártasság
- **Üzembe helyezés és felügyelet**: Foundry Local-telepítések fejlesztői és éles környezetekben
- **Modellek integrálása**: Különböző modellcsaládok zökkenőmentes használata a Microsofttól, a Hugging Face-től és a közösségi forrásokból
- **Alkalmazások készítése**: Éles használatra kész AI-alkalmazások létrehozása fejlett funkciókkal és optimalizálásokkal
- **Ügynökök fejlesztése**: Kifinomult AI-ügynökök megvalósítása megalapozással, következtetéssel és eszközintegrációval

### Stratégiai ismeretek
- **Architekturális döntések**: Megalapozott döntések a helyi és a felhőalapú üzembe helyezés között
- **Teljesítményoptimalizálás**: A következtetés teljesítményének optimalizálása különböző hardverkonfigurációkon
- **Vállalati méretezés**: Helyi prototípusoktól a vállalati üzembe helyezésig skálázható alkalmazások tervezése
- **Adatvédelem és biztonság**: Adatvédelmet biztosító AI-megoldások megvalósítása helyi következtetéssel

### Innovációs képességek
- **Gyors prototípuskészítés**: AI-alkalmazások ötleteinek gyors megvalósítása és tesztelése mind a 10 példaminta alapján
- **Közösségi integráció**: Nyílt forráskódú modellek használata és hozzájárulás az ökoszisztémához
- **Fejlett minták**: Élenjáró AI-minták, köztük a RAG, az ügynökök és az eszközintegráció megvalósítása
- **Keretrendszerek magabiztos használata**: Szakértői szintű integráció a LangChainnel, a Semantic Kernellel, a Chainlittel és az Electronnal
- **Üzembe helyezés éles környezetben**: Skálázható AI-megoldások telepítése a helyi prototípusoktól a vállalati rendszerekig
- **Jövőálló fejlesztés**: Újonnan megjelenő AI-technológiákra és mintákra felkészített alkalmazások létrehozása

## Első lépések

1. **Környezet beállítása**: Győződj meg arról, hogy Windows 11-et és az ajánlott hardvert használod (lásd az Előfeltételek részt)
2. **Foundry Local telepítése**: A teljes telepítéshez és konfiguráláshoz kövesd az 1. foglalkozást
3. **Az 01. példa futtatása**: A beállítás ellenőrzéséhez kezdd az alapvető REST API-integrációval
4. **Haladás a példákban**: A teljes jártasság megszerzéséhez végezd el a 01–10. példákat

## Sikermutatók

Kövesd nyomon a haladásodat mind a 10 átfogó példán keresztül:

### Alapszint (01–03. példák)
- [ ] A Foundry Local sikeres telepítése és konfigurálása
- [ ] REST API-integráció megvalósítása (01. példa)
- [ ] OpenAI SDK-kompatibilitás megvalósítása (02. példa)
- [ ] Modelfelderítés és -teljesítménymérés végrehajtása (03. példa)

### Alkalmazásszint (04–06. példák)
- [ ] Legalább 4 különböző modellcsalád üzembe helyezése és futtatása
- [ ] Működő RAG-alapú csevegőalkalmazás készítése (04. példa)
- [ ] Többügynökös vezénylőrendszer létrehozása (05. példa)
- [ ] Intelligens modellútválasztás megvalósítása (06. példa)

### Haladó integrációs szint (07–10. példák)
- [ ] Éles használatra kész API-kliens készítése (07. példa)
- [ ] Windows 11-es natív csevegőalkalmazás fejlesztése (08. példa)
- [ ] Fejlett többügynökös rendszer megvalósítása (09. példa)
- [ ] Átfogó eszközkeretrendszer létrehozása (10. példa)

### A jártasság mutatói
- [ ] Mind a 10 példa hibamentes futtatása
- [ ] Legalább 3 példa testreszabása konkrét felhasználási esetekhez
- [ ] Legalább 2 példa üzembe helyezése az éles környezetet utánzó környezetekben
- [ ] A példakód fejlesztése vagy bővítése
- [ ] A Foundry Local mintáinak beépítése személyes/és szakmai projektekbe

## Gyors útmutató – mind a 10 példa

### Környezet beállítása (Minden példához szükséges)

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

### Alapozó példák (01-06)

**01. példa: REST Chat – gyors kezdés**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**02. példa: OpenAI SDK-integráció**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**03. példa: Modelfelderítés és -teljesítménymérés**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**04. példa: Chainlit RAG-alkalmazás**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**05. példa: Többügynökös vezénylés**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**06. példa: Models-as-Tools útválasztó**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Fejlett integrációs példák (07-10)

**07. példa: Közvetlen API-kliens**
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

**08. példa: Windows 11-es csevegőalkalmazás**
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

**09. példa: Fejlett többügynökös rendszer**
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

**10. minta: Foundry Tools Framework**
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

### Gyakori problémák hibaelhárítása

**Foundry Local kapcsolódási hibák**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Modellbetöltési problémák**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Függőségi problémák**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Összefoglalás

Ez a modul a peremhálózati MI-fejlesztés élvonalát képviseli: a Microsoft vállalati szintű eszközeit a nyílt forráskódú ökoszisztéma rugalmasságával és innovációjával ötvözi. Ha elsajátítod a Foundry Local használatát mind a 10 átfogó mintán keresztül, az MI-alkalmazások fejlesztésének élvonalába kerülsz.

**Teljes tanulási útvonal:**
- **Alapok** (01–03. minta): API-integráció és modellkezelés
- **Alkalmazások** (04–06. minta): RAG, ügynökök és intelligens útválasztás 
- **Haladó szint** (07–10. minta): éles környezetbe szánt keretrendszerek és vállalati integráció

Az Azure OpenAI-integrációval kapcsolatban (2. munkamenet), a szükséges környezeti változókról és API-verzióbeállításokról az egyes minták README-fájljaiban tájékozódhatsz.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->