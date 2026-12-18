# Zápisníky workshopu

> **Interaktívne zápisníky Jupyter na praktické učenie Edge AI**
>
> Postupné výukové kurzy vlastným tempom, ktoré vás prevedú od základných dokončení chatu až po pokročilé systémy s viacerými agentmi pomocou Microsoft Foundry Local a malých jazykových modelov.

---

## 📖 Úvod

Vitajte v kolekcii **Zápisníkov workshopu EdgeAI pre začiatočníkov** . Tieto interaktívne zápisníky Jupyter ponúkajú praktické vzdelávanie, pri ktorom budete v reálnom čase písať, spúšťať a experimentovať s kódom Edge AI.

### Prečo zápisníky Jupyter?

Na rozdiel od tradičných výukových kurzov tieto zápisníky ponúkajú:

- **Interaktívne učenie**: Spúšťajte bunky s kódom a okamžite sledujte výsledky
- **Experimentovanie**: Upravujte parametre a sledujte zmeny v reálnom čase
- **Dokumentácia**: Vysvetlenia priamo v texte a bunky Markdown vás prevedú jednotlivými konceptmi
- **Reprodukovateľnosť**: Kompletné funkčné príklady, na ktoré sa môžete odvolať a opätovne ich použiť
- **Vizualizácia**: Zobrazujte metriky výkonu, vektory embeddings a výsledky priamo v zápisníku

### Čím sú tieto zápisníky výnimočné?

Každý zápisník je navrhnutý podľa **osvedčených postupov pripravených na produkčné nasadenie**:

✅ **Komplexné spracovanie chýb** – Plynulé znižovanie funkčnosti a informatívne chybové hlásenia  
✅ **Typové anotácie a dokumentácia** – Prehľadné signatúry funkcií a docstringy  
✅ **Monitorovanie výkonu** – Sledovanie využitia tokenov a meranie latencie  
✅ **Modulárny návrh** – Opakovane použiteľné vzory, ktoré si môžete prispôsobiť svojim projektom  
✅ **Postupne rastúca náročnosť** – Systematicky nadväzuje na predchádzajúce lekcie

---

## 🎯 Ciele vzdelávania

### Kľúčové zručnosti, ktoré získate

Pri práci s týmito zápisníkmi si osvojíte:

1. **Správa lokálnych služieb AI**
   - Konfigurácia a správa služieb Microsoft Foundry Local
   - Výber a načítanie vhodných modelov pre váš hardvér
   - Monitorovanie využitia zdrojov a optimalizácia výkonu
   - Vyhľadávanie služieb a kontrola ich stavu

2. **Vývoj aplikácií AI**
   - Lokálna implementácia dokončovania chatu kompatibilného s OpenAI
   - Vytváranie streamovacích rozhraní pre lepší používateľský zážitok
   - Návrh účinných promptov pre malé jazykové modely
   - Integrácia lokálnych modelov do aplikácií

3. **Generovanie rozšírené o vyhľadávanie (RAG)**
   - Vytváranie sémantického vyhľadávania pomocou vektorových embeddings
   - Ukotvenie odpovedí LLM v dokumentoch špecifických pre danú oblasť
   - Hodnotenie kvality RAG pomocou metrík RAGAS
   - Škálovanie od prototypu po produkčné nasadenie

4. **Optimalizácia výkonu**
   - Systematické porovnávanie viacerých modelov
   - Meranie latencie, priepustnosti a času do prvého tokenu
   - Porovnávanie malých jazykových modelov a veľkých jazykových modelov
   - Výber optimálnych modelov na základe kompromisov medzi výkonom/a kvalitou

5. **Orchestrácia viacerých agentov**
   - Návrh špecializovaných agentov na rôzne úlohy
   - Implementácia pamäte agentov a správy kontextu
   - Koordinácia viacerých agentov v zložitých pracovných postupoch
   - Vytváranie vzorov koordinátora na spoluprácu agentov

6. **Inteligentné smerovanie modelov**
   - Implementácia detekcie zámerov a porovnávania vzorov
   - Automatické smerovanie dopytov k vhodným modelom
   - Vytváranie viacstupňových procesov (plán → vykonanie → spresnenie)
   - Návrh škálovateľných architektúr, v ktorých modely slúžia ako nástroje

---

## 🎓 Výsledky vzdelávania

### Čo vytvoríte

| Zápisník | Výstup | Preukázané zručnosti | Náročnosť |
|----------|-------------|---------------------|------------|
| **Lekcia 01** | Chatovacia aplikácia so streamovaním | Nastavenie služby, základné dokončovanie, používateľský zážitok so streamovaním | ⭐ Začiatočník |
| **Lekcia 02 (RAG)** | Proces RAG s vyhodnocovaním | Vektory embeddings, sémantické vyhľadávanie, metriky kvality | ⭐⭐ Stredne pokročilý |
| **Lekcia 02 (Vyhodnocovanie)** | Hodnotenie kvality RAG | Metriky RAGAS, systematické vyhodnocovanie | ⭐⭐ Stredne pokročilý |
| **Lekcia 03** | Porovnávanie viacerých modelov | Meranie výkonu, porovnávanie modelov | ⭐⭐ Stredne pokročilý |
| **Lekcia 04** | Porovnávač SLM a LLM | Analýza kompromisov, stratégie optimalizácie | ⭐⭐⭐ Pokročilý |
| **Lekcia 05** | Orchestrátor viacerých agentov | Návrh agentov, pamäť, koordinácia | ⭐⭐⭐ Pokročilý |
| **Lekcia 06 (Smerovač)** | Inteligentný systém smerovania | Detekcia zámerov, výber modelu | ⭐⭐⭐ Pokročilý |
| **Lekcia 06 (Proces)** | Viackrokový proces | Plán/vykonanie/spresnenie pracovných postupov | ⭐⭐⭐ Pokročilý |

### Postupné rozvíjanie kompetencií

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Program workshopu

### 🚀 Pol dňa workshopu (3,5 hodiny)

**Ideálne pre: školenia tímov, hackatóny, konferenčné workshopy**

| Čas | Trvanie | Lekcia | Témy | Aktivity |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Nastavenie a úvod | Nastavenie prostredia, inštalácia Foundry Local | Inštalácia závislostí, overenie nastavenia |
| **0:30** | 30 min | Lekcia 01 | Základné dokončovanie chatu, streamovanie | Spustenie zápisníka, úprava promptov |
| **1:00** | 45 min | Lekcia 02 | Proces RAG, vektory embeddings, vyhodnocovanie | Vytvorenie systému RAG, testovanie dopytov |
| **1:45** | 15 min | Prestávka | ☕ Káva a otázky | — |
| **2:00** | 30 min | Lekcia 03 | Porovnávanie viacerých modelov | Porovnanie 3 alebo viacerých modelov |
| **2:30** | 30 min | Lekcia 04 | Kompromisy medzi SLM a LLM | Analýza výkonu/kvalita |
| **3:00** | 30 min | Lekcie 05 – 06 | Systémy s viacerými agentmi a smerovanie | Preskúmanie pokročilých vzorov |

**Výstup**: Účastníci odídu so 6 funkčnými aplikáciami Edge AI a vzormi kódu pripravenými na produkčné nasadenie.

---

### 🎓 Celodenný workshop (6 hodín)

**Ideálne pre: hĺbkové školenia, intenzívne kurzy, univerzitné kurzy**

| Čas | Trvanie | Lekcia | Témy | Aktivity |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Nastavenie a teória | Nastavenie prostredia, základy Edge AI | Inštalácia, overenie, diskusia o prípadoch použitia |
| **0:45** | 45 min | Lekcia 01 | Podrobný rozbor dokončovania chatu | Implementácia základného a streamovaného chatu |
| **1:30** | 30 min | Prestávka | ☕ Káva a nadväzovanie kontaktov | — |
| **2:00** | 60 min | Lekcia 02 (Oboje) | Proces RAG + vyhodnocovanie pomocou RAGAS | Vytvorenie kompletného systému RAG |
| **3:00** | 30 min | Praktické cvičenie 1 | Vlastné RAG pre vašu oblasť | Použitie na vlastných dokumentoch |
| **3:30** | 30 min | Obed | 🍽️ | — |
| **4:00** | 45 min | Lekcia 03 | Metodika porovnávania | Systematické porovnávanie modelov |
| **4:45** | 45 min | Lekcia 04 | Stratégie optimalizácie | Analýza SLM a LLM |
| **5:30** | 60 min | Lekcie 05 – 06 | Pokročilá orchestrácia | Systémy s viacerými agentmi, smerovanie |
| **6:30** | 30 min | Praktické cvičenie 2 | Vytvorenie vlastného systému agentov | Návrh vlastného orchestrátora |

**Výstup**: Hlboké pochopenie vzorov Edge AI a 2 vlastné projekty.

---

### 📚 Samostatné štúdium vlastným tempom (2 týždne)

**Ideálne pre: individuálnych študentov, online kurzy, samoštúdium**

#### 1. týždeň: Základy (6 hodín)

| Deň | Zameranie | Trvanie | Zápisníky | Domáca úloha |
|-----|-------|----------|-----------|----------|
| **Po** | Nastavenie a základy | 1,5 hodiny | Lekcia 01 | Upravte prompty, otestujte streamovanie |
| **St** | Základy RAG | 2 hodiny | Lekcia 02 (obe) | Pridajte vlastné dokumenty |
| **Pi** | Porovnávanie | 1,5 hodiny | Lekcia 03 | Porovnajte ďalšie modely |
| **So** | Opakovanie a precvičovanie | 1 hodina | Celý 1. týždeň | Dokončite cvičenia, odlaďte chyby |

#### 2. týždeň: Pokročilé témy (5 hodín)

| Deň | Zameranie | Trvanie | Zápisníky | Domáca úloha |
|-----|-------|----------|-----------|----------|
| **Po** | Optimalizácia | 1,5 hodiny | Lekcia 04 | Zdokumentujte kompromisy |
| **St** | Systémy s viacerými agentmi | 2 hodiny | Lekcia 05 | Navrhnite vlastných agentov |
| **Pi** | Inteligentné smerovanie | 1,5 hodiny | Lekcia 06 (obe) | Vytvorte logiku smerovania |
| **So** | Záverečný projekt | 2 hodiny | Integrácia | Skombinujte viacero vzorov |

**Výstup**: Zvládnutie vzorov Edge AI a projekt do portfólia.

---

## 📔 Opisy zápisníkov

### 📘 Lekcia 01: Základná chatovacia aplikácia
**Súbor**: `session01_chat_bootstrap.ipynb`  
**Trvanie**: 20 – 30 minút  
**Predpoklady**: Žiadne  
**Náročnosť**: ⭐ Začiatočník

**Čo sa naučíte**:
- Inštalovať a konfigurovať Python SDK Foundry Local
- Používať `FoundryLocalManager` na automatické vyhľadávanie služieb
- Implementovať základné dokončovanie chatu pomocou API kompatibilného s OpenAI
- Vytvárať streamované odpovede pre lepší používateľský zážitok
- Bezproblémovo spracovať chyby a nedostupnosť služby

**Kľúčové koncepty**: Správa služieb, dokončovanie chatu, streamovanie, spracovanie chýb

**Čo vytvoríte**: Interaktívna chatovacia aplikácia s podporou streamovania

---

### 📗 Lekcia 02: Proces RAG
**Súbor**: `session02_rag_pipeline.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcia 01  
**Náročnosť**: ⭐⭐ Stredne pokročilý

**Čo sa naučíte**:
- Implementovať generovanie rozšírené o vyhľadávanie (RAG) vzor
- Vytvárať vektorové embeddings pomocou sentence-transformers
- Vytvárať sémantické vyhľadávanie pomocou kosínusovej podobnosti
- Ukotviť odpovede LLM v dokumentoch z danej oblasti
- Spracovať voliteľné závislosti pomocou ochranných podmienok pri importe

**Kľúčové koncepty**: Architektúra RAG, vektory embeddings, sémantické vyhľadávanie, vektorová podobnosť

**Čo vytvoríte**: Systém otázok a odpovedí založený na dokumentoch

---

### 📗 Lekcia 02: Vyhodnocovanie RAG pomocou RAGAS
**Súbor**: `session02_rag_eval_ragas.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcia 02: Proces RAG  
**Náročnosť**: ⭐⭐ Stredne pokročilý

**Čo sa naučíte**:
- Hodnotiť kvalitu RAG pomocou štandardných metrík v odvetví
- Merať relevantnosť kontextu, relevantnosť odpovede a vernosť
- Používať rámec RAGAS na systematické vyhodnocovanie
- Identifikovať a riešiť problémy s kvalitou RAG
- Vytvárať súbory údajov na vyhodnocovanie pre vašu oblasť

**Kľúčové koncepty**: Vyhodnocovanie RAG, metriky RAGAS, meranie kvality, systematické testovanie

**Čo vytvoríte**: Rámec na vyhodnocovanie kvality RAG

---

### 📙 Lekcia 03: Porovnávanie modelov OSS
**Súbor**: `session03_benchmark_oss_models.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcia 01  
**Náročnosť**: ⭐⭐ Stredne pokročilý

**Čo sa naučíte**:
- Systematicky porovnávať viacero modelov
- Merať latenciu, priepustnosť a čas do prvého tokenu
- Zabezpečiť plynulé zníženie funkčnosti pri zlyhaní modelov
- Porovnávať výkon naprieč rodinami modelov
- Vizualizovať a analyzovať výsledky porovnávania

**Kľúčové koncepty**: Porovnávanie výkonu, meranie latencie, porovnávanie modelov, štatistická analýza

**Čo vytvoríte**: Súprava na porovnávanie viacerých modelov

---

### 📙 Lekcia 04: Porovnávanie modelov (SLM a LLM)
**Súbor**: `session04_model_compare.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcie 01, 03  
**Náročnosť**: ⭐⭐⭐ Pokročilý

**Čo sa naučíte**:
- Porovnávať malé jazykové modely a veľké jazykové modely
- Analyzovať kompromisy medzi výkonom a kvalitou
- Merať metriky vhodnosti pre nasadenie na okrajových zariadeniach
- Vyberať optimálne modely vzhľadom na obmedzenia nasadenia
- Zdokumentovať kritériá výberu modelu

**Kľúčové koncepty**: Výber modelu, analýza kompromisov, stratégie optimalizácie, plánovanie nasadenia

**Čo vytvoríte**: Rámec na porovnávanie SLM a LLM

---

### 📕 Lekcia 05: Orchestrátor viacerých agentov
**Súbor**: `session05_agents_orchestrator.ipynb`  
**Trvanie**: 45 – 60 minút  
**Predpoklady**: Lekcie 01 – 02  
**Náročnosť**: ⭐⭐⭐ Pokročilý

**Čo sa naučíte**:
- Navrhovať špecializovaných agentov na rôzne úlohy
- Implementovať pamäť agentov a správu kontextu
- Vytvárať vzory koordinátora na spoluprácu agentov
- Spracovať komunikáciu a odovzdávanie úloh medzi agentmi
- Monitorovať výkon systému s viacerými agentmi

**Kľúčové koncepty**: Architektúra agentov, vzory koordinátora, správa pamäte, orchestrácia agentov

**Čo vytvoríte**: Systém s viacerými agentmi, koordinátorom a špecialistami

---

### 📕 Lekcia 06: Smerovač modelov
**Súbor**: `session06_models_router.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcie 01, 03  
**Náročnosť**: ⭐⭐⭐ Pokročilý

**Čo sa naučíte**:
- Implementovať detekciu zámerov a porovnávanie vzorov
- Vytvárať smerovanie modelov na základe kľúčových slov
- Automaticky smerovať dopyty k vhodným modelom
- Konfigurovať registre viacerých modelov
- Monitorovať rozhodnutia o smerovaní a výkon

**Kľúčové koncepty**: Detekcia zámerov, smerovanie modelov, porovnávanie vzorov, inteligentný výber

**Čo vytvoríte**: Inteligentný systém smerovania modelov

---

### 📕 Lekcia 06: Viackrokový proces
**Súbor**: `session06_models_pipeline.ipynb`  
**Trvanie**: 30 – 45 minút  
**Predpoklady**: Lekcie 01, 06: Smerovač  
**Náročnosť**: ⭐⭐⭐ Pokročilý

**Čo sa naučíte**:
- Vytvárať viackrokové procesy AI (plán → vykonanie → spresnenie)
- Integrovať smerovač na inteligentný výber modelov
- Implementovať spracovanie chýb a obnovu v procesoch
- Monitorovať výkon a jednotlivé fázy procesu
- Navrhovať škálovateľné architektúry, v ktorých modely slúžia ako nástroje

**Kľúčové koncepty**: Architektúra procesov, viacstupňové spracovanie, obnova po chybách, vzory škálovateľnosti

**Čo vytvoríte**: Inteligentný viackrokový proces so smerovaním

---

## 🚀 Začíname

### Predpoklady

**Systémové požiadavky**:
- **Operačný systém**: Windows 10/11, macOS 11+ alebo Linux (Ubuntu 20.04+)
- **RAM**: minimálne 8 GB, odporúča sa 16 GB+
- **Úložisko**: 10 GB+ voľného miesta na modely
- **Hardvér**: CPU s AVX2; GPU (CUDA, Qualcomm NPU) voliteľné

**Softvérové požiadavky**:
- **Python 3.11+** s pip
- **Jupyter Notebook** alebo **VS Code** s rozšírením Jupyter
- **Microsoft Foundry Local** nainštalovaný a nakonfigurovaný
- **Git** (na klonovanie repozitára)

### Postup inštalácie

#### 1. Nainštalujte Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Overenie inštalácie**:
```bash
foundry --version
```

#### 2. Nastavte prostredie Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Spustite Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Spustite Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Rýchle overenie

Spustite toto v bunke Pythonu a overte nastavenie:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Očakávaný výstup**: Pozdravná odpoveď z lokálneho modelu.

---

## 📝 Osvedčené postupy pre workshop

### Pre lektorov

**Pred workshopom**:
- ✅ Odošlite pokyny na inštaláciu týždeň vopred
- ✅ Otestujte všetky notebooky na cieľovom hardvéri
- ✅ Pripravte sprievodcu riešením bežných problémov
- ✅ Pripravte záložné modely (phi-3.5-mini pre prípad, že phi-4-mini nebude fungovať)
- ✅ Vytvorte spoločný chatovací kanál na otázky

**Počas workshopu**:
- ✅ Začnite rýchlou kontrolou prostredia (5 minút)
- ✅ Ihneď zdieľajte zdroje na riešenie problémov
- ✅ Podporujte experimentovanie a úpravy
- ✅ Strategicky zaraďujte prestávky (po každých 2 lekciách)
- ✅ Zabezpečte dostupnosť asistentov na individuálnu pomoc

**Po workshope**:
- ✅ Zdieľajte kompletné funkčné notebooky a riešenia
- ✅ Poskytnite odkazy na ďalšie zdroje
- ✅ Vytvorte dotazník spätnej väzby na zlepšenie
- ✅ Ponúknite konzultačné hodiny na dodatočné otázky

### Pre účastníkov

**Využite učenie naplno**:
- ✅ Dokončite nastavenie pred začiatkom workshopu
- ✅ Sami spustite každú bunku kódu (nestačí ich len čítať)
- ✅ Experimentujte s parametrami a promptmi
- ✅ Zaznamenávajte si poznatky a záludnosti
- ✅ Pýtajte sa, keď sa zaseknete (pravdepodobne majú rovnakú otázku aj ostatní)

**Bežné chyby, ktorým sa treba vyhnúť**:
- ❌ Preskakovanie poradia spúšťania buniek (spúšťajte ich postupne)
- ❌ Nepozorné čítanie chybových hlásení
- ❌ Ponáhľanie sa bez porozumenia
- ❌ Ignorovanie vysvetlení v Markdown
- ❌ Neukladanie upravených notebookov

**Tipy na ladenie**:
1. **Služba nie je spustená**: Skontrolujte `foundry server status`
2. **Chyby pri importe**: Overte, či je aktivované virtuálne prostredie
3. **Model sa nenašiel**: Spustite `foundry model list` a vypíšte načítané modely
4. **Pomalý výkon**: Skontrolujte využitie RAM a zatvorte ostatné aplikácie
5. **Neočakávané výsledky**: Reštartujte jadro a spustite všetky bunky od začiatku

---

## 🔗 Ďalšie zdroje

### Materiály workshopu

- **[Hlavná príručka workshopu](../Readme.md)** - Prehľad, ciele učenia, kariérne možnosti
- **[Ukážky Pythonu](../../../../Workshop/samples)** - Zodpovedajúce skripty Pythonu pre jednotlivé lekcie
- **[Príručky k lekciám](../../../../Workshop)** - Podrobné príručky v Markdown (Session01-06)
- **[Skripty](../../../../Workshop/scripts)** - Pomôcky na overovanie a testovanie
- **[Riešenie problémov](./TROUBLESHOOTING.md)** - Bežné problémy a ich riešenia
- **[Rýchly začiatok](./quickstart.md)** - Stručná príručka na rýchle spustenie

### Dokumentácia

- **[Dokumentácia Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Oficiálna dokumentácia Microsoftu
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referenčná príručka OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentácia k modelom na tvorbu vektorových reprezentácií
- **[Rámec RAGAS](https://docs.ragas.io/)** - Metriky na vyhodnocovanie RAG

### Komunita

- **[Diskusie na GitHube](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Pýtajte sa, zdieľajte projekty
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Podpora komunity v reálnom čase
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Technické otázky a odpovede

---

## 🎯 Odporúčané učebné cesty

### Začiatočnícka cesta (Začnite tu)

1. **Lekcia 01** - Základy chatovania
2. **Lekcia 02** - Proces RAG
3. **Lekcia 03** - Porovnávanie modelov

**Čas**: ~2 hodiny | **Zameranie**: Základné vzory

---

### Stredne pokročilá cesta

1. Dokončite začiatočnícku cestu
2. **Lekcia 02** - Vyhodnocovanie RAG
3. **Lekcia 04** - Porovnávanie modelov

**Čas**: ~4 hodiny | **Zameranie**: Kvalita a optimalizácia

---

### Pokročilá cesta (Celý workshop)

1. Dokončite stredne pokročilú cestu
2. **Lekcia 05** - Orchestrátor viacerých agentov
3. **Lekcia 06** - Smerovač modelov
4. **Lekcia 06** - Viackrokový proces

**Čas**: ~6 hodín | **Zameranie**: Produkčné vzory

---

### Cesta vlastného projektu

1. Dokončite začiatočnícku cestu (Lekcie 01 – 03)
2. Vyberte si JEDNU pokročilú lekciu podľa svojho cieľa:
   - **Vytvorenie aplikácie RAG?** → Lekcia 02 Vyhodnocovanie
   - **Optimalizácia výkonu?** → Lekcia 04 Porovnávanie
   - **Zložité pracovné postupy?** → Lekcia 05 Orchestrátor
   - **Škálovateľná architektúra?** → Lekcia 06 Smerovač + Proces

**Čas**: ~3 hodiny | **Zameranie**: Zručnosti pre konkrétny projekt

---

## 📊 Ukazovatele úspechu

Sledujte svoj pokrok podľa týchto míľnikov:

- [ ] **Dokončené nastavenie** - Foundry Local je spustený, všetky závislosti sú nainštalované
- [ ] **Prvý chat** - Dokončená lekcia 01, streamovaný chat funguje
- [ ] **Vytvorené RAG** - Dokončená lekcia 02, systém otázok a odpovedí nad dokumentmi funguje
- [ ] **Porovnané modely** - Dokončená lekcia 03, zhromaždené údaje o výkone
- [ ] **Analyzované kompromisy** - Dokončená lekcia 04, zdokumentované kritériá výberu modelu
- [ ] **Zorganizovaní agenti** - Dokončená lekcia 05, systém viacerých agentov funguje
- [ ] **Implementované smerovanie** - Dokončená lekcia 06, inteligentný výber modelu funguje
- [ ] **Vlastný projekt** - Vzory z workshopu použité vo vlastnom prípade použitia

---

## 🤝 Prispievanie

Našli ste problém alebo máte návrh? Príspevky sú vítané!

- **Nahlásiť problémy**: [Problémy na GitHube](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Navrhnúť zlepšenia**: [Diskusie na GitHube](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Odoslať žiadosti o stiahnutie**: Postupujte podľa [Pokynov na prispievanie](../../AGENTS.md)

---

## 📄 Licencia

Tento workshop je súčasťou repozitára [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) a je licencovaný pod licenciou [MIT License](../../../../LICENSE).

---

**Ste pripravení vytvárať produkčne pripravené aplikácie Edge AI?**  
**Začnite lekciou [Lekcia 01: Základy chatovania](./session01_chat_bootstrap.ipynb) →**

---

*Posledná aktualizácia: 8. októbra 2025 | Verzia workshopu: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->