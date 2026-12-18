# Modul 08: Praktická práca s Microsoft Foundry Local – kompletná súprava nástrojov pre vývojárov

## Prehľad

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) predstavuje ďalšiu generáciu vývoja umelej inteligencie na okrajových zariadeniach a poskytuje vývojárom výkonné nástroje na lokálne vytváranie, nasadzovanie a škálovanie aplikácií umelej inteligencie pri zachovaní bezproblémovej integrácie s Azure AI Foundry. Tento modul poskytuje komplexný prehľad Foundry Local od inštalácie až po pokročilý vývoj agentov.

**Kľúčové technológie:**
- CLI a SDK Microsoft Foundry Local
- Integrácia s Azure AI Foundry
- Lokálne spúšťanie modelov na zariadení
- Lokálne ukladanie modelov do vyrovnávacej pamäte a optimalizácia
- Architektúry založené na agentoch

## Ciele vzdelávania

Po absolvovaní tohto modulu budete vedieť:

- **Ovládať Foundry Local**: Inštalovať, konfigurovať a optimalizovať prostredie pre vývoj v systéme Windows 11
- **Nasadzovať rôzne modely**: Spúšťať modely phi, qwen, deepseek a GPT lokálne pomocou príkazov CLI
- **Vytvárať produkčné riešenia**: Vytvárať aplikácie umelej inteligencie s pokročilým navrhovaním promptov a integráciou údajov
- **Využívať ekosystém open source**: Integrovať modely Hugging Face a príspevky komunity
- **Vyvíjať agentov umelej inteligencie**: Vytvárať inteligentných agentov s možnosťami ukotvenia a orchestrácie
- **Implementovať podnikové vzory**: Vytvárať modulárne a škálovateľné riešenia umelej inteligencie na produkčné nasadenie

## Štruktúra lekcií

### [1: Začíname s Foundry Local](./01.FoundryLocalSetup.md)
**Zameranie**: Inštalácia, nastavenie CLI, nasadzovanie modelov a optimalizácia hardvéru

**Kľúčové témy**: Kompletná inštalácia • Príkazy CLI • Ukladanie modelov do vyrovnávacej pamäte • Hardvérová akcelerácia • Nasadzovanie viacerých modelov

**Ukážka**: [Rýchly úvod do chatu cez REST](./samples/01/README.md) • [Integrácia so súpravou OpenAI SDK](./samples/02/README.md) • [Vyhľadávanie a porovnávanie modelov](./samples/03/README.md)

**Trvanie**: 2 – 3 hodiny | **Úroveň**: Začiatočník

---

### [2: Vytváranie riešení umelej inteligencie pomocou Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Zameranie**: Pokročilé navrhovanie promptov, integrácia údajov a cloudové pripojenie

**Kľúčové témy**: Navrhovanie promptov • Integrácia údajov • Pracovné postupy Azure • Optimalizácia výkonu • Monitorovanie

**Ukážka**: [Aplikácia RAG v Chainlit](./samples/04/README.md)

**Trvanie**: 2 – 3 hodiny | **Úroveň**: Mierne pokročilý

---

### [3: Modely open source vo Foundry Local](./03.OpenSourceModels.md)
**Zameranie**: Integrácia s Hugging Face, stratégie BYOM a komunitné modely

**Kľúčové témy**: Integrácia s Hugging Face • Použitie vlastného modelu • Postrehy zo série Model Mondays • Príspevky komunity • Výber modelov

**Ukážka**: [Orchestrácia viacerých agentov](./samples/05/README.md)

**Trvanie**: 2 – 3 hodiny | **Úroveň**: Mierne pokročilý

---

### [4: Preskúmanie najmodernejších modelov](./04.CuttingEdgeModels.md)
**Zameranie**: LLM verzus SLM, implementácia EdgeAI a pokročilé ukážky

**Kľúčové témy**: Porovnávanie modelov • Odvodzovanie na okraji siete verzus v cloude • Phi + ONNX Runtime • Aplikácia RAG v Chainlit • Optimalizácia WebGPU

**Ukážka**: [Smerovač modelov ako nástrojov](./samples/06/README.md)

**Trvanie**: 3 – 4 hodiny | **Úroveň**: Pokročilý

---

### [5: Rýchle vytváranie agentov umelej inteligencie](./05.AIPoweredAgents.md)
**Zameranie**: Architektúry agentov, systémové prompty, ukotvenie a orchestrácia

**Kľúčové témy**: Vzory návrhu agentov • Navrhovanie systémových promptov • Techniky ukotvenia • Systémy viacerých agentov • Produkčné nasadenie

**Ukážka**: [Orchestrácia viacerých agentov](./samples/05/README.md) • [Pokročilý systém viacerých agentov](./samples/09/README.md)

**Trvanie**: 3 – 4 hodiny | **Úroveň**: Pokročilý

---

### [6: Foundry Local – modely ako nástroje](./06.ModelsAsTools.md)
**Zameranie**: Modulárne riešenia umelej inteligencie, podnikové škálovanie a produkčné vzory

**Kľúčové témy**: Modely ako nástroje • Nasadenie na zariadení • SDK/Integrácia rozhrania API • Podnikové architektúry • Stratégie škálovania

**Ukážka**: [Smerovač modelov ako nástrojov](./samples/06/README.md) • [Rámec Foundry Tools](./samples/10/README.md)

**Trvanie**: 3 – 4 hodiny | **Úroveň**: Expert

---

### [7: Vzory priamej integrácie API](./samples/07/README.md)
**Zameranie**: Čistá integrácia REST API bez závislostí od SDK, ktorá poskytuje maximálnu mieru kontroly

**Kľúčové témy**: Implementácia klienta HTTP • Vlastné overovanie • Monitorovanie stavu modelu • Streamované odpovede • Spracovanie chýb v produkčnom prostredí

**Ukážka**: [Priamy klient API](./samples/07/README.md)

**Trvanie**: 2 – 3 hodiny | **Úroveň**: Mierne pokročilý

---

### [8: Natívna četovacia aplikácia pre Windows 11](./samples/08/README.md)
**Zameranie**: Vytváranie moderných natívnych četovacích aplikácií s integráciou Foundry Local

**Kľúčové témy**: Vývoj v Electron • Fluent Design System • Natívna integrácia so systémom Windows • Streamovanie v reálnom čase • Návrh četovacieho rozhrania

**Ukážka**: [Četovacia aplikácia pre Windows 11](./samples/08/README.md)

**Trvanie**: 3 – 4 hodiny | **Úroveň**: Pokročilý

---

### [9: Pokročilá orchestrácia viacerých agentov](./samples/09/README.md)
**Zameranie**: Pokročilá koordinácia agentov, delegovanie špecializovaných úloh a spolupracujúce pracovné postupy umelej inteligencie

**Kľúčové témy**: Inteligentná koordinácia agentov • Vzory volania funkcií • Komunikácia medzi agentmi • Orchestrácia pracovných postupov • Mechanizmy zabezpečenia kvality

**Ukážka**: [Pokročilý systém viacerých agentov](./samples/09/README.md)

**Trvanie**: 4 – 5 hodín | **Úroveň**: Expert

---

### [10: Foundry Local ako rámec nástrojov](./samples/10/README.md)
**Zameranie**: Architektúra založená na nástrojoch na integráciu Foundry Local do existujúcich aplikácií a rámcov

**Kľúčové témy**: Integrácia s LangChain • Funkcie Semantic Kernel • Rámce REST API • Nástroje CLI • Integrácia s Jupyter • Vzory produkčného nasadenia

**Ukážka**: [Rámec Foundry Tools](./samples/10/README.md)

**Trvanie**: 4 – 5 hodín | **Úroveň**: Expert

## Predpoklady

Foundry Local predvolene priraďuje dynamický port. Ukážky v Pythone, ktoré používajú v2
SDK, spúšťajú voliteľnú službu HTTP a načítavajú jej URL z `manager.urls`; externí
klienti môžu potrebovať port zobrazený na `foundry server status`.

### Systémové požiadavky
- **Operačný systém**: Windows 11 (verzia 22H2 alebo novšia)
- **Pamäť**: 16 GB RAM (Pre väčšie modely sa odporúča 32 GB)
- **Úložisko**: 50 GB voľného miesta na ukladanie modelov do vyrovnávacej pamäte
- **Hardvér**: Odporúča sa zariadenie s podporou NPU (Copilot+ PC), GPU je voliteľné
- **Sieť**: Vysokorýchlostné internetové pripojenie na počiatočné sťahovanie modelov

### Vývojové prostredie
- Visual Studio Code s rozšírením AI Toolkit
- Python 3.11–3.13 a pip (kompatibilné so zdieľanými požiadavkami Module08)
- Git na správu verzií
- PowerShell alebo príkazový riadok
- Azure CLI (voliteľné pre cloudovú integráciu)

### Požadované znalosti
- Základné pochopenie umelej inteligencie/a konceptov strojového učenia
- Znalosť príkazového riadka
- Základy programovania v Pythone
- Koncepty REST API
- Základné znalosti tvorby promptov a odvodzovania modelov

## Časový plán modulu

**Celkový odhad času na sekcie**: 28 – 38 hodín pri sčítaní odhadov všetkých desiatich sekcií. V niekoľkých sekciách sa používajú rovnaké ukážky, preto tento súčet nevyjadruje čas potrebný na dokončenie každej jedinečnej ukážky iba raz.

| Lekcia | Oblasť zamerania | Ukážky | Čas | Zložitosť |
|---------|------------|---------|------|------------|
|  1 | Nastavenie a základy | 01, 02, 03 | 2 – 3 hodiny | Začiatočník |
|  2 | Riešenia umelej inteligencie | 04 | 2 – 3 hodiny | Mierne pokročilý |
|  3 | Open source | 05 | 2 – 3 hodiny | Mierne pokročilý |
|  4 | Pokročilé modely | 06 | 3 – 4 hodiny | Pokročilý |
|  5 | Agenti umelej inteligencie | 05, 09 | 3 – 4 hodiny | Pokročilý |
|  6 | Podnikové nástroje | 06, 10 | 3 – 4 hodiny | Expert |
|  7 | Priama integrácia API | 07 | 2 – 3 hodiny | Mierne pokročilý |
|  8 | Četovacia aplikácia pre Windows 11 | 08 | 3 – 4 hodiny | Pokročilý |
|  9 | Pokročilí agenti s viacerými agentmi | 09 | 4 – 5 hodín | Expert |
| 10 | Rámec nástrojov | 10 | 4 – 5 hodín | Expert |

## Kľúčové zdroje

**Oficiálna dokumentácia:**
- [Microsoft Foundry Local na GitHube](https://github.com/microsoft/Foundry-Local) – Zdrojový kód a oficiálne ukážky
- [Dokumentácia Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) – Kompletná príručka nastavenia a používania
- [Séria Model Mondays](https://aka.ms/model-mondays) – Týždenné predstavenia modelov a návody

**Komunita a podpora:**
- [Diskusie o Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) – Otázky a odpovede komunity a požiadavky na funkcie
- [Komunita vývojárov Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) – Najnovšie správy a osvedčené postupy

## Výsledky vzdelávania

Po absolvovaní tohto modulu budete pripravení:

### Technické znalosti
- **Nasadzovať a spravovať**: inštalácie Foundry Local vo vývojových aj produkčných prostrediach
- **Integrovať modely**: Bezproblémovo pracovať s rôznymi skupinami modelov od Microsoftu, Hugging Face a komunitných zdrojov
- **Vytvárať aplikácie**: Vytvárať aplikácie umelej inteligencie pripravené na produkčné nasadenie s pokročilými funkciami a optimalizáciami
- **Vyvíjať agentov**: Implementovať pokročilých agentov umelej inteligencie s ukotvením, uvažovaním a integráciou nástrojov

### Strategické porozumenie
- **Architektonické rozhodnutia**: Informovane sa rozhodovať medzi lokálnym a cloudovým nasadením
- **Optimalizácia výkonu**: Optimalizovať výkon odvodzovania v rôznych hardvérových konfiguráciách
- **Podnikové škálovanie**: Navrhovať aplikácie škálovateľné od lokálnych prototypov až po podnikové nasadenia
- **Ochrana súkromia a zabezpečenie**: Implementovať riešenia umelej inteligencie chrániace súkromie pomocou lokálneho odvodzovania

### Inovačné schopnosti
- **Rýchle prototypovanie**: Rýchlo vytvárať a testovať koncepty aplikácií umelej inteligencie podľa všetkých 10 vzorov ukážok
- **Zapojenie do komunity**: Využívať modely open source a prispievať do ekosystému
- **Pokročilé vzory**: Implementovať najmodernejšie vzory umelej inteligencie vrátane RAG, agentov a integrácie nástrojov
- **Ovládanie rámcov**: Expertná úroveň integrácie s LangChain, Semantic Kernel, Chainlit a Electron
- **Produkčné nasadenie**: Nasadzovať škálovateľné riešenia umelej inteligencie od lokálnych prototypov až po podnikové systémy
- **Vývoj pripravený na budúcnosť**: Vytvárať aplikácie pripravené na vznikajúce technológie a vzory umelej inteligencie

## Začíname

1. **Nastavenie prostredia**: Zaistite, že máte systém Windows 11 a odporúčaný hardvér (pozrite si časť Predpoklady)
2. **Inštalácia Foundry Local**: Úplný postup inštalácie a konfigurácie nájdete v lekcii 1
3. **Spustenie ukážky 01**: Začnite základnou integráciou REST API a overte nastavenie
4. **Postupujte cez ukážky**: Pre komplexné zvládnutie prejdite ukážky 01 – 10

## Ukazovatele úspechu

Sledujte svoj pokrok pri práci so všetkými 10 komplexnými ukážkami:

### Základná úroveň (Ukážky 01 – 03)
- [ ] Úspešne nainštalovať a nakonfigurovať Foundry Local
- [ ] Dokončiť integráciu REST API (Ukážka 01)
- [ ] Implementovať kompatibilitu so súpravou OpenAI SDK (Ukážka 02)
- [ ] Vyhľadávať modely a porovnávať ich výkon (Ukážka 03)

### Úroveň aplikácií (Ukážky 04 – 06)
- [ ] Nasadiť a spustiť aspoň 4 rôzne skupiny modelov
- [ ] Vytvoriť funkčnú četovaciu aplikáciu RAG (Ukážka 04)
- [ ] Vytvoriť systém orchestrácie viacerých agentov (Ukážka 05)
- [ ] Implementovať inteligentné smerovanie modelov (Ukážka 06)

### Úroveň pokročilej integrácie (Ukážky 07 – 10)
- [ ] Vytvoriť klienta API pripraveného na produkčné nasadenie (Ukážka 07)
- [ ] Vyvinúť natívnu četovaciu aplikáciu pre Windows 11 (Ukážka 08)
- [ ] Implementovať pokročilý systém viacerých agentov (Ukážka 09)
- [ ] Vytvoriť komplexný rámec nástrojov (Ukážka 10)

### Ukazovatele zvládnutia
- [ ] Úspešne spustiť všetkých 10 ukážok bez chýb
- [ ] Prispôsobiť aspoň 3 ukážky konkrétnym prípadom použitia
- [ ] Nasadiť aspoň 2 ukážky v prostrediach podobných produkčným
- [ ] Prispieť vylepšeniami alebo rozšíreniami ukážkového kódu
- [ ] Integrovať vzory Foundry Local do vlastných/profesionálnych projektov

## Stručná príručka – všetkých 10 ukážok

### Nastavenie prostredia (Požadované pre všetky ukážky)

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

### Základné ukážky (01-06)

**Ukážka 01: Rýchly úvod do chatu cez REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Ukážka 02: Integrácia so súpravou OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Ukážka 03: Vyhľadávanie a porovnávanie modelov**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Ukážka 04: Aplikácia RAG v Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Ukážka 05: Orchestrácia viacerých agentov**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Ukážka 06: Smerovač modelov ako nástrojov**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Pokročilé ukážky integrácie (07-10)

**Ukážka 07: Priamy klient API**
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

**Ukážka 08: Četovacia aplikácia pre Windows 11**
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

**Ukážka 09: Pokročilý systém viacerých agentov**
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

**Ukážka 10: Rámec Foundry Tools**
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

### Riešenie bežných problémov

**Chyby pripojenia k Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problémy s načítaním modelu**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problémy so závislosťami**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Zhrnutie

Tento modul predstavuje špičku vývoja umelej inteligencie na okraji siete a spája podnikové nástroje spoločnosti Microsoft s flexibilitou a inováciami ekosystému s otvoreným zdrojovým kódom. Po zvládnutí Foundry Local prostredníctvom všetkých 10 komplexných ukážok budete stáť na čele vývoja aplikácií umelej inteligencie.

**Kompletná vzdelávacia cesta:**
- **Základy** (Ukážky 01 – 03): integrácia API a správa modelov
- **Aplikácie** (Ukážky 04 – 06): RAG, agenti a inteligentné smerovanie 
- **Pokročilé témy** (Ukážky 07 – 10): produkčné rámce a podniková integrácia

Pri integrácii so službou Azure OpenAI (Relácia 2), pozrite si v súboroch README jednotlivých ukážok požadované premenné prostredia a nastavenia verzie API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->