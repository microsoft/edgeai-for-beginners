# Modul 08: Praktická práce s Microsoft Foundry Local – kompletní sada nástrojů pro vývojáře

## Přehled

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) představuje další generaci vývoje edge AI a poskytuje vývojářům výkonné nástroje k místnímu vytváření, nasazování a škálování aplikací AI při zachování bezproblémové integrace s Azure AI Foundry. Tento modul se podrobně věnuje Foundry Local od instalace až po pokročilý vývoj agentů.

**Klíčové technologie:**
- Microsoft Foundry Local CLI a SDK
- Integrace s Azure AI Foundry
- Odvozování modelů přímo v zařízení
- Místní ukládání modelů do mezipaměti a optimalizace
- Architektury založené na agentech

## Cíle výuky

Po absolvování tohoto modulu budete umět:

- **Ovládnout Foundry Local**: Nainstalovat, nakonfigurovat a optimalizovat pro vývoj ve Windows 11
- **Nasazovat různé modely**: Spouštět modely phi, qwen, deepseek a GPT místně pomocí příkazů CLI
- **Vytvářet produkční řešení**: Vytvářet aplikace AI s pokročilým návrhem promptů a integrací dat
- **Využívat ekosystém open source**: Integrovat modely Hugging Face a příspěvky komunity
- **Vyvíjet agenty AI**: Vytvářet inteligentní agenty s možnostmi ukotvení a orchestrace
- **Implementovat podnikové vzory**: Vytvářet modulární a škálovatelná řešení AI pro produkční nasazení

## Struktura lekcí

### [1: Začínáme s Foundry Local](./01.FoundryLocalSetup.md)
**Zaměření**: Instalace, nastavení CLI, nasazení modelů a optimalizace hardwaru

**Klíčová témata**: Kompletní instalace • Příkazy CLI • Ukládání modelů do mezipaměti • Hardwarová akcelerace • Nasazení více modelů

**Ukázka**: [Rychlý start REST Chat](./samples/01/README.md) • [Integrace OpenAI SDK](./samples/02/README.md) • [Vyhledávání modelů a srovnávací testy](./samples/03/README.md)

**Délka**: 2–3 hodiny | **Úroveň**: Začátečník

---

### [2: Vytváření řešení AI s Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Zaměření**: Pokročilý návrh promptů, integrace dat a cloudové připojení

**Klíčová témata**: Návrh promptů • Integrace dat • Pracovní postupy Azure • Optimalizace výkonu • Monitorování

**Ukázka**: [Aplikace RAG v Chainlit](./samples/04/README.md)

**Délka**: 2–3 hodiny | **Úroveň**: Pokročilý

---

### [3: Modely open source ve Foundry Local](./03.OpenSourceModels.md)
**Zaměření**: Integrace s Hugging Face, strategie BYOM a komunitní modely

**Klíčová témata**: Integrace s Hugging Face • Přineste si vlastní model • Poznatky ze série Model Mondays • Příspěvky komunity • Výběr modelů

**Ukázka**: [Orchestrace více agentů](./samples/05/README.md)

**Délka**: 2–3 hodiny | **Úroveň**: Pokročilý

---

### [4: Objevování nejmodernějších modelů](./04.CuttingEdgeModels.md)
**Zaměření**: LLM versus SLM, implementace EdgeAI a pokročilá ukázková řešení

**Klíčová témata**: Srovnání modelů • Odvozování na okraji sítě versus v cloudu • Phi + ONNX Runtime • Aplikace RAG v Chainlit • Optimalizace WebGPU

**Ukázka**: [Směrovač modelů jako nástrojů](./samples/06/README.md)

**Délka**: 3–4 hodiny | **Úroveň**: Pokročilý

---

### [5: Rychlé vytváření agentů s podporou AI](./05.AIPoweredAgents.md)
**Zaměření**: Architektury agentů, systémové prompty, ukotvení a orchestrace

**Klíčová témata**: Vzory návrhu agentů • Návrh systémových promptů • Techniky ukotvení • Systémy s více agenty • Produkční nasazení

**Ukázka**: [Orchestrace více agentů](./samples/05/README.md) • [Pokročilý systém s více agenty](./samples/09/README.md)

**Délka**: 3–4 hodiny | **Úroveň**: Pokročilý

---

### [6: Foundry Local – modely jako nástroje](./06.ModelsAsTools.md)
**Zaměření**: Modulární řešení AI, podnikové škálování a vzory pro produkční prostředí

**Klíčová témata**: Modely jako nástroje • Nasazení přímo v zařízení • SDK/Integrace API • Podnikové architektury • Strategie škálování

**Ukázka**: [Směrovač modelů jako nástrojů](./samples/06/README.md) • [Framework Foundry Tools](./samples/10/README.md)

**Délka**: 3–4 hodiny | **Úroveň**: Expert

---

### [7: Vzory přímé integrace API](./samples/07/README.md)
**Zaměření**: Integrace výhradně přes REST API, bez závislostí na SDK, pro maximální kontrolu

**Klíčová témata**: Implementace klienta HTTP • Vlastní ověřování • Monitorování stavu modelů • Streamované odpovědi • Ošetřování chyb v produkčním prostředí

**Ukázka**: [Přímý klient API](./samples/07/README.md)

**Délka**: 2–3 hodiny | **Úroveň**: Pokročilý

---

### [8: Nativní chatovací aplikace pro Windows 11](./samples/08/README.md)
**Zaměření**: Vytváření moderních nativních chatovacích aplikací s integrací Foundry Local

**Klíčová témata**: Vývoj v Electronu • Fluent Design System • Nativní integrace s Windows • Streamování v reálném čase • Návrh chatovacího rozhraní

**Ukázka**: [Chatovací aplikace pro Windows 11](./samples/08/README.md)

**Délka**: 3–4 hodiny | **Úroveň**: Pokročilý

---

### [9: Pokročilá orchestrace více agentů](./samples/09/README.md)
**Zaměření**: Propracovaná koordinace agentů, delegování specializovaných úloh a spolupracující pracovní postupy AI

**Klíčová témata**: Inteligentní koordinace agentů • Vzory volání funkcí • Komunikace mezi agenty • Orchestrace pracovních postupů • Mechanismy zajištění kvality

**Ukázka**: [Pokročilý systém s více agenty](./samples/09/README.md)

**Délka**: 4–5 hodin | **Úroveň**: Expert

---

### [10: Foundry Local jako framework nástrojů](./samples/10/README.md)
**Zaměření**: Architektura zaměřená na nástroje pro integraci Foundry Local do stávajících aplikací a frameworků

**Klíčová témata**: Integrace LangChain • Funkce Semantic Kernel • Frameworky REST API • Nástroje CLI • Integrace Jupyter • Vzory produkčního nasazení

**Ukázka**: [Framework Foundry Tools](./samples/10/README.md)

**Délka**: 4–5 hodin | **Úroveň**: Expert

## Požadavky

Foundry Local standardně přiřazuje dynamický port. Ukázky v Pythonu používající v2
SDK spouštějí volitelnou službu HTTP a načítají její adresu URL z `manager.urls`; externí
klienti mohou potřebovat port zobrazený pomocí `foundry server status`.

### Systémové požadavky
- **Operační systém**: Windows 11 (verze 22H2 nebo novější)
- **Paměť**: 16 GB RAM (Pro větší modely se doporučuje 32 GB)
- **Úložiště**: 50 GB volného místa pro ukládání modelů do mezipaměti
- **Hardware**: Doporučuje se zařízení s podporou NPU (Copilot+ PC), GPU je volitelná
- **Síť**: Vysokorychlostní internet pro počáteční stahování modelů

### Vývojové prostředí
- Visual Studio Code s rozšířením AI Toolkit
- Python 3.11–3.13 a pip (kompatibilní se sdílenými požadavky modulu Module08)
- Git pro správu verzí
- PowerShell nebo příkazový řádek
- Azure CLI (volitelné pro cloudovou integraci)

### Předpokládané znalosti
- Základní porozumění AI/a konceptům ML
- Znalost příkazového řádku
- Základy programování v Pythonu
- Koncepty REST API
- Základní znalost promptování a odvozování modelů

## Časový plán modulu

**Celkový odhad délky částí**: 28–38 hodin při sečtení odhadů všech deseti částí. Některé části používají stejné ukázky, takže tento součet nepředstavuje čas potřebný k dokončení každé jedinečné ukázky pouze jednou.

| Lekce | Oblast zaměření | Ukázky | Čas | Složitost |
|---------|------------|---------|------|------------|
|  1 | Nastavení a základy | 01, 02, 03 | 2–3 hodiny | Začátečník |
|  2 | Řešení AI | 04 | 2–3 hodiny | Pokročilý |
|  3 | Open source | 05 | 2–3 hodiny | Pokročilý |
|  4 | Pokročilé modely | 06 | 3–4 hodiny | Pokročilý |
|  5 | Agenti AI | 05, 09 | 3–4 hodiny | Pokročilý |
|  6 | Podnikové nástroje | 06, 10 | 3–4 hodiny | Expert |
|  7 | Přímá integrace API | 07 | 2–3 hodiny | Pokročilý |
|  8 | Chatovací aplikace pro Windows 11 | 08 | 3–4 hodiny | Pokročilý |
|  9 | Pokročilý systém s více agenty | 09 | 4–5 hodin | Expert |
| 10 | Framework nástrojů | 10 | 4–5 hodin | Expert |

## Klíčové zdroje

**Oficiální dokumentace:**
- [GitHub Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) – zdrojový kód a oficiální ukázky
- [Dokumentace Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – kompletní průvodce nastavením a používáním
- [Série Model Mondays](https://aka.ms/model-mondays) – týdenní přehledy modelů a návody

**Komunita a podpora:**
- [Diskuse o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) – komunitní otázky a odpovědi a žádosti o nové funkce
- [Komunita vývojářů Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) – nejnovější zprávy a osvědčené postupy

## Výsledky výuky

Po absolvování tohoto modulu budete schopni:

### Technické dovednosti
- **Nasazovat a spravovat**: instalace Foundry Local ve vývojových i produkčních prostředích
- **Integrovat modely**: Bezproblémově pracovat s různými rodinami modelů od Microsoftu, Hugging Face a komunitních zdrojů
- **Vytvářet aplikace**: Vytvářet aplikace AI připravené pro produkční prostředí s pokročilými funkcemi a optimalizacemi
- **Vyvíjet agenty**: Implementovat propracované agenty AI s ukotvením, uvažováním a integrací nástrojů

### Strategické porozumění
- **Rozhodování o architektuře**: Informovaně volit mezi místním nasazením a nasazením v cloudu
- **Optimalizace výkonu**: Optimalizovat výkon odvozování v různých hardwarových konfiguracích
- **Podnikové škálování**: Navrhovat aplikace, které lze škálovat od místních prototypů až po podniková nasazení
- **Ochrana soukromí a zabezpečení**: Implementovat řešení AI chránící soukromí pomocí místního odvozování

### Schopnosti inovovat
- **Rychlé prototypování**: Rychle vytvářet a testovat koncepty aplikací AI napříč všemi 10 ukázkovými vzory
- **Zapojení do komunity**: Využívat modely open source a přispívat do ekosystému
- **Pokročilé vzory**: Implementovat nejmodernější vzory AI, včetně RAG, agentů a integrace nástrojů
- **Dokonalá znalost frameworků**: Integrace na expertní úrovni s LangChain, Semantic Kernel, Chainlit a Electron
- **Produkční nasazení**: Nasazovat škálovatelná řešení AI od místních prototypů až po podnikové systémy
- **Vývoj připravený na budoucnost**: Vytvářet aplikace připravené na nové technologie a vzory AI

## Začínáme

1. **Nastavení prostředí**: Zajistěte Windows 11 a doporučený hardware (viz Požadavky)
2. **Nainstalujte Foundry Local**: Postupujte podle lekce 1, kde najdete kompletní instalaci a konfiguraci
3. **Spusťte ukázku 01**: Začněte základní integrací REST API a ověřte nastavení
4. **Postupujte ukázkami**: Pro důkladné zvládnutí tématu dokončete ukázky 01–10

## Kritéria úspěchu

Sledujte svůj pokrok při procházení všech 10 podrobných ukázek:

### Základy (Ukázky 01–03)
- [ ] Úspěšně nainstalovat a nakonfigurovat Foundry Local
- [ ] Dokončit integraci REST API (Ukázka 01)
- [ ] Implementovat kompatibilitu s OpenAI SDK (Ukázka 02)
- [ ] Provést vyhledání modelů a srovnávací testy (Ukázka 03)

### Aplikační úroveň (Ukázky 04–06)
- [ ] Nasadit a spustit alespoň 4 různé rodiny modelů
- [ ] Vytvořit funkční chatovací aplikaci RAG (Ukázka 04)
- [ ] Vytvořit systém orchestrace více agentů (Ukázka 05)
- [ ] Implementovat inteligentní směrování modelů (Ukázka 06)

### Úroveň pokročilé integrace (Ukázky 07–10)
- [ ] Vytvořit klienta API připraveného pro produkční prostředí (Ukázka 07)
- [ ] Vyvinout nativní chatovací aplikaci pro Windows 11 (Ukázka 08)
- [ ] Implementovat pokročilý systém s více agenty (Ukázka 09)
- [ ] Vytvořit komplexní framework nástrojů (Ukázka 10)

### Ukazatele zvládnutí
- [ ] Úspěšně spustit všech 10 ukázek bez chyb
- [ ] Přizpůsobit alespoň 3 ukázky konkrétním případům použití
- [ ] Nasadit alespoň 2 ukázky v prostředí podobném produkčnímu
- [ ] Přispět vylepšeními nebo rozšířeními ukázkového kódu
- [ ] Integrovat vzory Foundry Local do osobních/i pracovních projektů

## Průvodce rychlým startem – všech 10 ukázek

### Nastavení prostředí (Požadováno pro všechny ukázky)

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

### Základní ukázky (01-06)

**Ukázka 01: Rychlý start REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Ukázka 02: Integrace OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Ukázka 03: Vyhledávání modelů a srovnávací testy**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Ukázka 04: Aplikace RAG v Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Ukázka 05: Orchestrace více agentů**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Ukázka 06: Směrovač modelů jako nástrojů**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Ukázky pokročilé integrace (07-10)

**Ukázka 07: Přímý klient API**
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

**Ukázka 08: Chatovací aplikace pro Windows 11**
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

**Ukázka 09: Pokročilý systém s více agenty**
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

**Ukázka 10: Framework Foundry Tools**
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

### Řešení běžných problémů

**Chyby připojení k Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problémy s načítáním modelů**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problémy se závislostmi**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Shrnutí

Tento modul představuje špičku vývoje edge AI a kombinuje podnikové nástroje Microsoftu s flexibilitou a inovacemi open-source ekosystému. Díky zvládnutí Foundry Local prostřednictvím všech 10 podrobných ukázek se ocitnete na špici vývoje aplikací AI.

**Kompletní vzdělávací cesta:**
- **Základy** (Ukázky 01–03): integrace API a správa modelů
- **Aplikace** (Ukázky 04–06): RAG, agenti a inteligentní směrování 
- **Pokročilé** (Ukázky 07–10): produkční frameworky a podniková integrace

Integraci Azure OpenAI (relace 2), požadované proměnné prostředí a nastavení verze API najdete v souborech README jednotlivých ukázek.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->