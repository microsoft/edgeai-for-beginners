# EdgeAI pre začiatočníkov – workshop

> **Praktická vzdelávacia cesta na vytváranie produkčne pripravených aplikácií Edge AI**
>
> Osvojte si lokálne nasadzovanie AI pomocou Microsoft Foundry Local – od prvého dokončenia chatu až po orchestráciu viacerých agentov v 6 postupných lekciách.

---

## 🎯 Úvod

Vitajte na **workshope EdgeAI pre začiatočníkov** – praktickom sprievodcovi s cvičeniami na vytváranie inteligentných aplikácií, ktoré bežia výlučne na lokálnom hardvéri. Tento workshop premieňa teoretické koncepty Edge AI na praktické zručnosti prostredníctvom postupne náročnejších cvičení s využitím Microsoft Foundry Local a malých jazykových modelov (SLM).

### Prečo tento workshop?

**Revolúcia Edge AI je tu**

Organizácie na celom svete prechádzajú od AI závislej od cloudu k edge computingu z troch zásadných dôvodov:

1. **Ochrana súkromia a súlad s predpismi** – spracúvajte citlivé údaje lokálne bez ich prenosu do cloudu (HIPAA, GDPR a finančné predpisy)
2. **Výkon** – odstráňte sieťovú latenciu (50 – 500 ms lokálne oproti 500 – 2 000 ms pri komunikácii s cloudom)
3. **Kontrola nákladov** – odstráňte poplatky za každý token a škálujte bez cloudových nákladov

**Edge AI je však iná**

Spúšťanie AI lokálne si vyžaduje nové zručnosti:
- Výber a optimalizácia modelov s ohľadom na obmedzené zdroje
- Správa lokálnych služieb a hardvérová akcelerácia
- Tvorba promptov pre menšie modely
- Vzory produkčného nasadzovania pre edge zariadenia

**Tento workshop vám tieto zručnosti poskytne**

Počas šiestich tematických lekcií prejdete od základnej ukážky lokálneho chatu k porovnávaniu modelov, vyhľadávaniu a vzorom pre viacerých agentov. Voliteľné cvičenia si vyberte podľa svojho nastavenia a dostupného času.

---

## 📚 Ciele vzdelávania

Po absolvovaní tohto workshopu budete vedieť:

### Kľúčové kompetencie
1. **Nasadzovať a spravovať lokálne služby AI**
   - Nainštalovať a nakonfigurovať Microsoft Foundry Local
   - Vyberať vhodné modely na nasadenie na okrajových zariadeniach
   - Spravovať životný cyklus modelov (sťahovanie, načítanie, ukladanie do vyrovnávacej pamäte)
   - Monitorovať využitie zdrojov a optimalizovať výkon

2. **Vytvárať aplikácie využívajúce AI**
   - Lokálne implementovať dokončovanie chatu kompatibilné s OpenAI
   - Navrhovať účinné prompty pre malé jazykové modely
   - Spracúvať streamované odpovede na zlepšenie používateľského zážitku
   - Integrovať lokálne modely do existujúcich aplikácií

3. **Vytvárať systémy RAG (generovanie s podporou vyhľadávania) (Retrieval Augmented Generation)**
   - Vytvárať sémantické vyhľadávanie pomocou embeddingov
   - Zakladať odpovede LLM na znalostiach špecifických pre danú oblasť
   - Vyhodnocovať kvalitu RAG pomocou štandardných metrík odvetvia
   - Škálovať od prototypu po produkciu

4. **Optimalizovať výkon modelov**
   - Porovnávať viacero modelov pre konkrétne použitie
   - Merať latenciu, priepustnosť a čas do prvého tokenu
   - Vyberať optimálne modely podľa rýchlosti/a kompromisov v kvalite
   - Porovnávať kompromisy medzi SLM a LLM v reálnych scenároch

5. **Orchestrácia systémov s viacerými agentmi**
   - Navrhovať špecializovaných agentov na rôzne úlohy
   - Implementovať pamäť agentov a správu kontextu
   - Koordinovať agentov v zložitých pracovných postupoch
   - Inteligentne smerovať požiadavky medzi viacerými modelmi

6. **Nasadzovať riešenia pripravené na produkciu**
   - Implementovať spracovanie chýb a logiku opakovania
   - Monitorovať využitie tokenov a systémových zdrojov
   - Vytvárať škálovateľné architektúry založené na vzoroch modelu ako nástroja
   - Plánovať cesty migrácie z edge prostredia na hybridné (edge + cloud)

---

## 🎓 Výsledky vzdelávania

### Čo vytvoríte

Po skončení tohto workshopu budete mať vytvorené:

| Lekcia | Výstup | Preukázané zručnosti |
|---------|-------------|---------------------|
| **1** | Chatovacia aplikácia so streamovaním | Nastavenie služby, základné dokončovanie, používateľský zážitok pri streamovaní |
| **2** | Systém RAG s vyhodnocovaním | Embeddingy, sémantické vyhľadávanie, metriky kvality |
| **3** | Súprava na porovnávanie viacerých modelov | Meranie výkonu, porovnávanie modelov |
| **4** | Porovnávač SLM a LLM | Analýza kompromisov, stratégie optimalizácie |
| **5** | Orchestrátor viacerých agentov | Návrh agentov, správa pamäte, koordinácia |
| **6** | Systém inteligentného smerovania | Detekcia zámeru, výber modelu, škálovateľnosť |

### Matica kompetencií

| Úroveň zručností | Lekcie 1 – 2 | Lekcie 3 – 4 | Lekcie 5 – 6 |
|-------------|-------------|-------------|-------------|
| **Začiatočník** | ✅ Nastavenie a základy | ⚠️ Náročné | ❌ Príliš pokročilé |
| **Mierne pokročilý** | ✅ Rýchle zopakovanie | ✅ Hlavné učivo | ⚠️ Výzva navyše |
| **Pokročilý** | ✅ Bez problémov | ✅ Zdokonalenie | ✅ Produkčné vzory |

### Zručnosti pripravené na kariéru

**Po tomto workshope budete pripravení:**

✅ **Vytvárať aplikácie s dôrazom na ochranu súkromia**
- Zdravotnícke aplikácie spracúvajúce chránené zdravotné informácie/osobné údaje lokálne
- Finančné služby s požiadavkami na súlad s predpismi
- Vládne systémy s požiadavkami na suverenitu údajov

✅ **Optimalizovať pre okrajové prostredia**
- Zariadenia IoT s obmedzenými zdrojmi
- Mobilné aplikácie fungujúce prednostne offline
- Systémy v reálnom čase s nízkou latenciou

✅ **Navrhovať inteligentné architektúry**
- Systémy s viacerými agentmi pre zložité pracovné postupy
- Hybridné nasadenia na okraji siete a v cloude
- Nákladovo optimalizovaná infraštruktúra AI

✅ **Viesť iniciatívy v oblasti Edge AI**
- Posudzovať uskutočniteľnosť Edge AI v projektoch
- Vyberať vhodné modely a frameworky
- Navrhovať škálovateľné lokálne riešenia AI

---

## 🗺️ Štruktúra workshopu

### Prehľad lekcií (6 lekcií × 30 minút = 3 hodiny)

| Lekcia | Téma | Zameranie | Trvanie |
|---------|-------|-------|----------|
| **1** | Začíname s Foundry Local | Inštalácia, overenie, prvé dokončenia | 30 min |
| **2** | Vytváranie riešení AI pomocou RAG | Tvorba promptov, embeddingy, vyhodnocovanie | 30 min |
| **3** | Open source modely | Objavovanie, porovnávanie a výber modelov | 30 min |
| **4** | Najmodernejšie modely | SLM a LLM, optimalizácia, frameworky | 30 min |
| **5** | Agenti využívajúci AI | Návrh agentov, orchestrácia, pamäť | 30 min |
| **6** | Modely ako nástroje | Smerovanie, reťazenie, stratégie škálovania | 30 min |

---

## 🚀 Rýchly začiatok

### Predpoklady

**Systémové požiadavky:**
- **Operačný systém**: Windows 10/11, macOS 11+ alebo Linux (Ubuntu 20.04+)
- **RAM**: minimálne 8 GB, odporúča sa 16 GB alebo viac
- **Úložisko**: aspoň 10 GB voľného miesta pre modely
- **CPU**: Moderný procesor s podporou AVX2
- **GPU** (voliteľné): kompatibilná s CUDA alebo Qualcomm NPU na akceleráciu

**Požiadavky na softvér:**
- **Python 3.11+** ([Stiahnuť](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Sprievodca inštaláciou](#1-install-foundry-local))
- **Git** ([Stiahnuť](https://git-scm.com/downloads))
- **Visual Studio Code** (odporúčané) ([Stiahnuť](https://code.visualstudio.com/))

### Nastavenie v 3 krokoch

#### 1. Nainštalujte Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Overte inštaláciu:**
```bash
foundry --version
foundry server status
```

**V tomto príklade spustite Foundry Local na konkrétnom porte**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Overte, či funguje:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Vyhľadanie dostupných modelov**
Ak chcete zistiť, ktoré modely sú dostupné vo vašej inštancii Foundry Local, môžete sa dotázať na koncový bod modelov:

```bash
# cmd/bash/powershell
foundry model list
```

Použitie webového koncového bodu 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Naklonujte úložisko a nainštalujte závislosti

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Spustite svoju prvú ukážku

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Úspech!** Mali by ste vidieť streamovanú odpoveď o Edge AI.

---

## 📦 Zdroje workshopu

### Ukážky v jazyku Python

Postupné praktické príklady, ktoré názorne predvedú jednotlivé koncepty:

| Lekcia | Ukážka | Opis | Čas spustenia |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Základný chat a streamovanie | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG s embeddingmi | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Vyhodnocovanie kvality RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Porovnávanie viacerých modelov | ~2 – 3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Porovnanie SLM a LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Systém s viacerými agentmi | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Smerovanie podľa zámeru | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Viackrokový proces | ~60 s |

### Poznámkové bloky Jupyter

Interaktívne skúmanie s vysvetleniami a vizualizáciami:

| Lekcia | Poznámkový blok | Opis | Náročnosť |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Základy chatu a streamovanie | ⭐ Začiatočník |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Vytvorenie systému RAG | ⭐⭐ Mierne pokročilý |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Vyhodnotenie kvality RAG | ⭐⭐ Mierne pokročilý |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Porovnávanie modelov | ⭐⭐ Mierne pokročilý |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Porovnanie modelov | ⭐⭐ Mierne pokročilý |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orchestrácia agentov | ⭐⭐⭐ Pokročilý |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Smerovanie podľa zámeru | ⭐⭐⭐ Pokročilý |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orchestrácia procesov | ⭐⭐⭐ Pokročilý |

### Dokumentácia

Komplexné príručky a referenčné materiály:

| Dokument | Opis | Kedy použiť |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Sprievodca rýchlym nastavením | Začínate od začiatku |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Prehľad príkazov a API | Potrebujete rýchle odpovede |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Vzory a príklady SDK | Pri písaní kódu |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Sprievodca premennými prostredia | Pri konfigurácii ukážok |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Bežné problémy a ich riešenia | Pri ladení problémov |

---

## 🎓 Odporúčané vzdelávacie cesty

### Pre začiatočníkov (3 – 4 hodiny)
1. ✅ Lekcia 1: Začíname (zamerajte sa na nastavenie a základný chat)
2. ✅ Lekcia 2: Základy RAG (vyhodnocovanie najprv vynechajte)
3. ✅ Lekcia 3: Jednoduché porovnávanie (iba 2 modely)
4. ⏭️ Zatiaľ vynechajte lekcie 4 – 6
5. 🔄 Vráťte sa k lekciám 4 – 6 po vytvorení prvej aplikácie

### Pre mierne pokročilých vývojárov (3 hodiny)
1. ⚡ Lekcia 1: Rýchle overenie nastavenia
2. ✅ Lekcia 2: Kompletný proces RAG s vyhodnocovaním
3. ✅ Lekcia 3: Úplná súprava na porovnávanie modelov
4. ✅ Lekcia 4: Optimalizácia modelov
5. ✅ Lekcie 5 – 6: Zamerajte sa na architektonické vzory

### Pre pokročilých odborníkov (2 – 3 hodiny)
1. ⚡ Lekcie 1 – 3: Rýchle zopakovanie a overenie
2. ✅ Lekcia 4: Podrobná optimalizácia
3. ✅ Lekcia 5: Architektúra s viacerými agentmi
4. ✅ Lekcia 6: Produkčné vzory a škálovanie
5. 🚀 Rozšírenie: Vytvorte vlastnú logiku smerovania a hybridné nasadenia

---

## Súbor lekcií workshopu (Tematické 30-minútové cvičenia)

Ak absolvujete skrátený workshop so 6 lekciami, použite tieto samostatné príručky (každá zodpovedá širšej dokumentácii modulov vyššie a dopĺňa ju):

| Lekcia workshopu | Príručka | Hlavné zameranie |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Inštalácia, overenie, spustenie phi a GPT-OSS-20B, akcelerácia |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Tvorba promptov, vzory RAG, ukotvenie v CSV a dokumentoch, migrácia |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integrácia Hugging Face, porovnávanie, výber modelov |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM a LLM, WebGPU, RAG v Chainlit, akcelerácia ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Roly agentov, pamäť, nástroje, orchestrácia |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Smerovanie, reťazenie, cesta k škálovaniu na Azure |

Každý súbor relácie obsahuje: abstrakt, vzdelávacie ciele, 30-minútový priebeh ukážky, štartovací projekt, kontrolný zoznam overenia, riešenie problémov a odkazy na oficiálny Python SDK Foundry Local.

### Ukážkové skripty

Nainštalujte závislosti workshopu (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Ak spúšťate službu Foundry Local na inom (Windows) počítači alebo virtuálnom počítači než macOS, exportujte koncový bod:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Relácia | Skript(y) | Opis |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inicializácia služby a streamovaný chat |
| 2 | `samples/session02/rag_pipeline.py` | Minimálne RAG (embeddingy v pamäti) |
|   | `samples/session02/rag_eval_ragas.py` | Vyhodnotenie RAG pomocou metrík ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Testovanie latencie a priepustnosti viacerých modelov |
| 4 | `samples/session04/model_compare.py` | Porovnanie SLM a LLM (latencia a ukážkový výstup) |
| 5 | `samples/session05/agents_orchestrator.py` | Výskumný proces dvoch agentov → redakčný proces |
| 6 | `samples/session06/models_router.py` | Ukážka smerovania podľa zámeru |
|   | `samples/session06/models_pipeline.py` | Viackrokový plán/vykonať/reťazec úprav |

### Premenné prostredia (Spoločné pre všetky ukážky)

| Premenná | Účel | Príklad |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Predvolený alias jedného modelu pre základné ukážky | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Explicitný SLM oproti väčšiemu modelu na porovnanie | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Zoznam aliasov oddelených čiarkami na testovanie | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Počet opakovaní testu pre každý model | `3` |
| `BENCH_PROMPT` | Prompt použitý pri testovaní | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model embeddingov sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Prepísanie testovacieho dotazu pre pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Prepísanie dotazu pre pipeline agentov | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias modelu pre výskumného agenta | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias modelu pre editora (sa môže líšiť) | `gpt-oss-20b` |
| `SHOW_USAGE` | Keď `1`, vypíše využitie tokenov pri každom dokončení | `1` |
| `RETRY_ON_FAIL` | Keď `1`, zopakuje pokus raz pri prechodných chybách chatu | `1` |
| `RETRY_BACKOFF` | Počet sekúnd čakania pred opakovaným pokusom | `1.0` |

Ak premenná nie je nastavená, skripty použijú vhodné predvolené hodnoty. Pri ukážkach s jedným modelom zvyčajne stačí `FOUNDRY_LOCAL_ALIAS`.

### Pomocný modul

Všetky ukážky teraz zdieľajú pomocnú funkciu `samples/workshop_utils.py` poskytujúcu:

* Ukladanie do vyrovnávacej pamäte `FoundryLocalManager` + vytvorenie klienta OpenAI
* `chat_once()` pomocná funkcia s voliteľným opakovaním pokusov + výpisom využitia
* Jednoduché vykazovanie využitia tokenov (povoliť pomocou `SHOW_USAGE=1`)

Tým sa obmedzuje duplicita a zdôrazňujú osvedčené postupy efektívnej orchestrácie lokálnych modelov.

## Voliteľné vylepšenia (Naprieč reláciami)

| Téma | Vylepšenie | Relácie | Premenná prostredia / Prepínač |
|-------|-------------|----------|--------------|
| Deterministickosť | Pevná teplota + stabilné množiny promptov | 1–6 | Nastaviť `temperature=0`, `top_p=1` |
| Prehľad o využití tokenov | Dôsledné vyučovanie nákladovej/efektívnosti | 1–6 | `SHOW_USAGE=1` |
| Najprv streamovanie prvého tokenu | Metrika vnímanej latencie | 1,3,4,6 | `BENCH_STREAM=1` (test) |
| Odolnosť pri opakovaných pokusoch | Zvládanie prechodného oneskorenia pri studenom štarte | Všetky | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenti s viacerými modelmi | Špecializácia rolí podľa typu | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptívne smerovanie | Heuristiky zámeru + nákladov | 6 | Rozšírte smerovač o logiku eskalácie |
| Vektorová pamäť | Dlhodobé sémantické vybavovanie | 2,5,6 | Integrovať FAISS/Index embeddingov Chroma |
| Export stôp | Auditovanie a vyhodnocovanie | 2,5,6 | Pridávať riadky JSON pre každý krok |
| Kritériá kvality | Kvalitatívne sledovanie | 3–6 | Sekundárne hodnotiace prompty |
| Testy základnej funkčnosti | Rýchle overenie pred workshopom | Všetky | `python Workshop/tests/smoke.py` |

### Rýchly deterministický začiatok

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Pri opakovaní rovnakých vstupov očakávajte stabilný počet tokenov.

### Vyhodnotenie RAG (Relácia 2)

Použite `rag_eval_ragas.py` na výpočet relevantnosti odpovede, vernosti a presnosti kontextu na malej syntetickej množine údajov:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Rozšírte to poskytnutím väčšieho súboru JSONL s otázkami, kontextmi a referenčnými odpoveďami a potom ho preveďte na Hugging Face `Dataset`.

## Príloha: presnosť príkazov CLI

Workshop zámerne používa iba aktuálne zdokumentované / stabilné príkazy Foundry Local CLI.

### Odkazy na stabilné príkazy

| Kategória | Príkaz | Účel |
|----------|---------|---------|
| Základné | `foundry --version` | Zobraziť nainštalovanú verziu |
| Služba | `foundry server start` | Spustiť lokálnu službu (ak sa nespustí automaticky) |
| Služba | `foundry server status` | Zobraziť stav služby |
| Modely | `foundry model list` | Zobraziť katalóg / dostupných modelov |
| Modely | `foundry model download <alias>` | Stiahnuť váhy modelu do vyrovnávacej pamäte |
| Modely | `foundry run <alias>` | Spustiť model; CLI ho stiahne, ak je to potrebné |
| Modely | `foundry model unload <alias>` | Uvoľniť model z pamäte |
| Modely | `foundry complete <model> "<prompt>"` | Odoslať jednorazový prompt |
| Služba | `foundry server stop` | Zastaviť server Foundry Local |
| Vyrovnávacia pamäť | `foundry cache remove <alias>` | Odstrániť model z vyrovnávacej pamäte |
| Vyrovnávacia pamäť | `foundry cache list` | Zobraziť modely vo vyrovnávacej pamäti (stiahnuté) modely |

### Vzor jednorazového promptu

Namiesto zastaraného `model chat` podpríkazu použite:

```powershell
foundry complete <alias> "Your question here"
```

Tým sa vykoná cyklus jedného promptu/a odpovede a potom sa skončí.

### Odstránené / Vzory, ktorým sa treba vyhnúť

| Zastarané / Nedokumentované | Náhrada / Pokyny |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Použite obyčajný `foundry model list` |
| `foundry model list --cached` | Použite `foundry cache list` |
| `foundry model stats <model>` | Použite skript benchmarku v Pythone + nástroje operačného systému (Správca úloh / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Testovanie a telemetria

- Latencia, p95, tokeny/sek: `samples/session03/benchmark_oss_models.py`
- Latencia do prvého tokenu (streamovanie): nastavte `BENCH_STREAM=1`
- Využitie zdrojov: systémové monitory (Správca úloh, Monitor aktivity, `nvidia-smi`).

Keď sa nové príkazy telemetrie CLI ustália v upstream, možno ich začleniť s minimálnymi úpravami súborov Markdown relácií.

### Automatická kontrola lintovania

Automatický linter zabraňuje opätovnému zavedeniu zastaraných vzorov CLI do ohraničených blokov kódu v súboroch Markdown:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Zastarané vzory sú blokované v blokoch kódu.

Odporúčané náhrady:
| Zastarané | Náhrada |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skript benchmarku + systémové nástroje |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Spustite lokálne:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Akcia GitHub: `.github/workflows/markdown-cli-lint.yml` spúšťa sa pri každom pushi a PR.

Voliteľný hook pre pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabuľka rýchleho prechodu z CLI na SDK

| Úloha | Jednoriadkový príkaz CLI | Ekvivalent (Python) v SDK | Poznámky |
|------|---------------|-------------------------|-------|
| Spustiť model raz (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inicializujte `FoundryLocalManager` pomocou `Configuration`, použite `manager.catalog.get_model("qwen3-0.6b")`, stiahnite/načítajte ho, zavolajte `manager.start_web_service()`, potom použite `manager.urls[0] + "/v1"` | Singleton SDK 2.5.0 a voliteľný vzor webovej služby |
| Stiahnuť (do vyrovnávacej pamäte) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Získať model z katalógu SDK |
| Zobraziť katalóg | `foundry model list` | `# use manager for each alias or maintain known list` | CLI zhromažďuje; SDK v súčasnosti vytvára inštancie pre každý alias |
| Zobraziť modely vo vyrovnávacej pamäti | `foundry cache list` | Na kontrolu stiahnutých modelov použite Foundry Local CLI | SDK 2.5.0 spravuje modely prostredníctvom katalógu |
| Získať URL koncového bodu | (implicitne) | `manager.urls[0] + "/v1"` | Vyžaduje konfiguráciu voliteľnej webovej služby |
| Predhriať model | `foundry run <alias>` a potom prvý prompt | `chat_once(alias, messages=[...])` (nástroj) | Pomocné nástroje riešia počiatočné zahriatie latencie pri studenom štarte |
| Zmerať latenciu | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (alebo nový skript exportéra) | Uprednostnite skript kvôli konzistentným metrikám |
| Zastaviť / uvoľniť model | `foundry model unload <alias>` | (Nie je sprístupnené – reštartujte službu / proces) | Zvyčajne nie je potrebné pre priebeh workshopu |
| Získať využitie tokenov | (zobraziť výstup) | `resp.usage.total_tokens` | Poskytuje sa, ak backend vráti objekt využitia |

## Export benchmarku do Markdownu

Použite skript `Workshop/scripts/export_benchmark_markdown.py` na spustenie nového benchmarku (rovnaká logika ako `samples/session03/benchmark_oss_models.py`) a výstup tabuľky Markdown vhodnej pre GitHub spolu so surovým JSON.

### Príklad

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Vygenerované súbory:
| Súbor | Obsah |
|------|----------|
| `benchmark_report.md` | Tabuľka Markdown + tipy na interpretáciu |
| `benchmark_report.json` | Pole nespracovaných metrík (na porovnávanie rozdielov / sledovanie trendov) |

Nastavte `BENCH_STREAM=1` v prostredí, aby sa zahrnula latencia do prvého tokenu, ak je podporovaná.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->