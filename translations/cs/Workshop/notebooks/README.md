# Sešity workshopu

> **Interaktivní Jupyter Notebooky pro praktické studium Edge AI**
>
> Postupné výukové materiály vlastním tempem, které vedou od základních dokončení chatu až po pokročilé systémy s více agenty pomocí Microsoft Foundry Local a malých jazykových modelů.

---

## 📖 Úvod

Vítejte v kolekci **EdgeAI for Beginners Workshop Notebooks** . Tyto interaktivní Jupyter Notebooky nabízejí praktickou výuku, při níž budete v reálném čase psát, spouštět a zkoušet kód pro Edge AI.

### Proč Jupyter Notebooky?

Na rozdíl od tradičních výukových materiálů nabízejí tyto notebooky:

- **Interaktivní výuku**: Spouštějte buňky s kódem a ihned sledujte výsledky
- **Experimentování**: Upravujte parametry a sledujte změny v reálném čase
- **Dokumentaci**: Vysvětlení přímo v textu a buňky Markdown vás provedou jednotlivými koncepty
- **Reprodukovatelnost**: Kompletní funkční příklady, na které se můžete odkazovat a znovu je použít
- **Vizualizaci**: Zobrazujte metriky výkonu, embeddingy a výsledky přímo v notebooku

### Čím jsou tyto notebooky výjimečné?

Každý notebook je navržen podle **osvědčených postupů připravených pro produkční nasazení**:

✅ **Komplexní zpracování chyb** – Odolné zvládání výpadků a informativní chybové zprávy  
✅ **Nápověda k typům a dokumentace** – Přehledné signatury funkcí a docstringy  
✅ **Monitorování výkonu** – Sledování využití tokenů a měření latence  
✅ **Modulární návrh** – Opakovaně použitelné postupy, které můžete přizpůsobit svým projektům  
✅ **Postupná složitost** – Systematicky navazuje na předchozí lekce

---

## 🎯 Cíle výuky

### Klíčové dovednosti, které si osvojíte

Prací s těmito notebooky si osvojíte:

1. **Správu lokálních služeb AI**
   - Konfiguraci a správu služeb Microsoft Foundry Local
   - Výběr a načítání vhodných modelů pro váš hardware
   - Monitorování využití prostředků a optimalizaci výkonu
   - Zjišťování služeb a kontrolu jejich stavu

2. **Vývoj aplikací AI**
   - Implementaci lokálního dokončování chatu kompatibilního s OpenAI
   - Vytváření streamovacích rozhraní pro lepší uživatelský dojem
   - Návrh účinných promptů pro malé jazykové modely
   - Integraci lokálních modelů do aplikací

3. **Generování rozšířené o vyhledávání (RAG)**
   - Vytváření sémantického vyhledávání pomocí vektorových embeddingů
   - Zakotvení odpovědí LLM v dokumentech pro konkrétní doménu
   - Vyhodnocování kvality RAG pomocí metrik RAGAS
   - Škálování od prototypu po produkční nasazení

4. **Optimalizaci výkonu**
   - Systematické porovnávání více modelů
   - Měření latence, propustnosti a doby do prvního tokenu
   - Porovnávání malých a velkých jazykových modelů
   - Výběr optimálních modelů na základě výkonu/a kompromisů v kvalitě

5. **Orchestrace více agentů**
   - Návrh specializovaných agentů pro různé úlohy
   - Implementaci paměti agentů a správy kontextu
   - Koordinaci více agentů ve složitých pracovních postupech
   - Vytváření koordinačních vzorů pro spolupráci agentů

6. **Inteligentní směrování modelů**
   - Implementaci detekce záměru a porovnávání vzorů
   - Automatické směrování dotazů k vhodným modelům
   - Vytváření vícekrokových procesů (plánování → provedení → vylepšení)
   - Návrh škálovatelných architektur modelů jako nástrojů

---

## 🎓 Výsledky výuky

### Co vytvoříte

| Lekce | Výstup | Předvedené dovednosti | Obtížnost |
|----------|-------------|---------------------|------------|
| **Lekce 01** | Chatovací aplikace se streamováním | Nastavení služby, základní dokončování, streamovací UX | ⭐ Začátečník |
| **Lekce 02 (RAG)** | Proces RAG s vyhodnocením | Embeddingy, sémantické vyhledávání, metriky kvality | ⭐⭐ Středně pokročilý |
| **Lekce 02 (Vyhodnocení)** | Vyhodnocovač kvality RAG | Metriky RAGAS, systematické vyhodnocování | ⭐⭐ Středně pokročilý |
| **Lekce 03** | Benchmark více modelů | Měření výkonu, porovnávání modelů | ⭐⭐ Středně pokročilý |
| **Lekce 04** | Porovnání SLM a LLM | Analýza kompromisů, strategie optimalizace | ⭐⭐⭐ Pokročilý |
| **Lekce 05** | Orchestrátor více agentů | Návrh agentů, paměť, koordinace | ⭐⭐⭐ Pokročilý |
| **Lekce 06 (Směrovač)** | Inteligentní systém směrování | Detekce záměru, výběr modelu | ⭐⭐⭐ Pokročilý |
| **Lekce 06 (Proces)** | Vícekrokový proces | Plánování/provedení/vylepšení pracovních postupů | ⭐⭐⭐ Pokročilý |

### Postupné rozvíjení kompetencí

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Program workshopu

### 🚀 Půldenní workshop (3,5 hodiny)

**Ideální pro: týmová školení, hackathony, konferenční workshopy**

| Čas | Délka | Lekce | Témata | Aktivity |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Nastavení a úvod | Nastavení prostředí, instalace Foundry Local | Instalace závislostí, ověření nastavení |
| **0:30** | 30 min | Lekce 01 | Základní dokončování chatu, streamování | Spuštění notebooku, úprava promptů |
| **1:00** | 45 min | Lekce 02 | Proces RAG, embeddingy, vyhodnocení | Vytvoření systému RAG, testování dotazů |
| **1:45** | 15 min | Přestávka | ☕ Káva a dotazy | — |
| **2:00** | 30 min | Lekce 03 | Benchmarking více modelů | Porovnání alespoň 3 modelů |
| **2:30** | 30 min | Lekce 04 | Kompromisy mezi SLM a LLM | Analýza výkonu/a kvality |
| **3:00** | 30 min | Lekce 05–06 | Systémy s více agenty a směrování | Prozkoumání pokročilých vzorů |

**Výstup**: Účastníci si odnesou 6 funkčních aplikací Edge AI a vzory kódu připravené pro produkční nasazení.

---

### 🎓 Celodenní workshop (6 hodin)

**Ideální pro: hloubková školení, intenzivní kurzy, univerzitní kurzy**

| Čas | Délka | Lekce | Témata | Aktivity |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Nastavení a teorie | Nastavení prostředí, základy Edge AI | Instalace, ověření, diskuse o případech použití |
| **0:45** | 45 min | Lekce 01 | Podrobný rozbor dokončování chatu | Implementace základního chatu i streamování |
| **1:30** | 30 min | Přestávka | ☕ Káva a navazování kontaktů | — |
| **2:00** | 60 min | Lekce 02 (obojí) | Proces RAG a vyhodnocení pomocí RAGAS | Vytvoření kompletního systému RAG |
| **3:00** | 30 min | Praktická laboratoř 1 | Vlastní RAG pro vaši doménu | Použití na vlastních dokumentech |
| **3:30** | 30 min | Oběd | 🍽️ | — |
| **4:00** | 45 min | Lekce 03 | Metodika benchmarkingu | Systematické porovnávání modelů |
| **4:45** | 45 min | Lekce 04 | Strategie optimalizace | Analýza SLM a LLM |
| **5:30** | 60 min | Lekce 05–06 | Pokročilá orchestrace | Systémy s více agenty, směrování |
| **6:30** | 30 min | Praktická laboratoř 2 | Vytvoření vlastního systému agentů | Návrh vlastního orchestrátoru |

**Výstup**: Důkladné pochopení vzorů Edge AI a 2 vlastní projekty.

---

### 📚 Samostudium vlastním tempem (2 týdny)

**Ideální pro: jednotlivce, online kurzy, samostudium**

#### 1. týden: Základy (6 hodin)

| Den | Zaměření | Délka | Notebooky | Domácí úkol |
|-----|-------|----------|-----------|----------|
| **Po** | Nastavení a základy | 1,5 hodiny | Lekce 01 | Upravte prompty, otestujte streamování |
| **St** | Základy RAG | 2 hodiny | Lekce 02 (obojí) | Přidejte vlastní dokumenty |
| **Pá** | Benchmarking | 1,5 hodiny | Lekce 03 | Porovnejte další modely |
| **So** | Opakování a procvičování | 1 hodina | Všechny lekce 1. týdne | Dokončete cvičení, opravte chyby |

#### 2. týden: Pokročilá témata (5 hodin)

| Den | Zaměření | Délka | Notebooky | Domácí úkol |
|-----|-------|----------|-----------|----------|
| **Po** | Optimalizace | 1,5 hodiny | Lekce 04 | Zdokumentujte kompromisy |
| **St** | Systémy s více agenty | 2 hodiny | Lekce 05 | Navrhněte vlastní agenty |
| **Pá** | Inteligentní směrování | 1,5 hodiny | Lekce 06 (obojí) | Vytvořte logiku směrování |
| **So** | Závěrečný projekt | 2 hodiny | Integrace | Kombinujte více vzorů |

**Výstup**: Zvládnutí vzorů Edge AI a projekt do portfolia.

---

## 📔 Popis notebooků

### 📘 Lekce 01: Základy chatu
**Soubor**: `session01_chat_bootstrap.ipynb`  
**Délka**: 20–30 minut  
**Předpoklady**: Žádné  
**Obtížnost**: ⭐ Začátečník

**Co se naučíte**:
- Nainstalovat a nakonfigurovat Foundry Local Python SDK
- Použít `FoundryLocalManager` pro automatické zjišťování služeb
- Implementovat základní dokončování chatu pomocí API kompatibilního s OpenAI
- Vytvářet streamované odpovědi pro lepší uživatelský dojem
- Elegantně zpracovávat chyby a nedostupnost služeb

**Klíčové koncepty**: Správa služeb, dokončování chatu, streamování, zpracování chyb

**Co vytvoříte**: Interaktivní chatovací aplikaci s podporou streamování

---

### 📗 Lekce 02: Proces RAG
**Soubor**: `session02_rag_pipeline.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 01  
**Obtížnost**: ⭐⭐ Středně pokročilý

**Co se naučíte**:
- Implementovat generování rozšířené o vyhledávání (RAG) vzor
- Vytvářet vektorové embeddingy pomocí sentence-transformers
- Vytvářet sémantické vyhledávání s využitím kosinové podobnosti
- Zakotvit odpovědi LLM v dokumentech dané domény
- Ošetřit volitelné závislosti pomocí kontrol při importu

**Klíčové koncepty**: Architektura RAG, embeddingy, sémantické vyhledávání, vektorová podobnost

**Co vytvoříte**: Systém otázek a odpovědí založený na dokumentech

---

### 📗 Lekce 02: Vyhodnocování RAG pomocí RAGAS
**Soubor**: `session02_rag_eval_ragas.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 02: Proces RAG  
**Obtížnost**: ⭐⭐ Středně pokročilý

**Co se naučíte**:
- Vyhodnocovat kvalitu RAG pomocí oborových standardních metrik
- Měřit relevanci kontextu a odpovědí a věrnost
- Používat framework RAGAS pro systematické vyhodnocování
- Identifikovat a řešit problémy s kvalitou RAG
- Vytvářet vyhodnocovací datové sady pro svou doménu

**Klíčové koncepty**: Vyhodnocování RAG, metriky RAGAS, měření kvality, systematické testování

**Co vytvoříte**: Framework pro vyhodnocování kvality RAG

---

### 📙 Lekce 03: Benchmark modelů OSS
**Soubor**: `session03_benchmark_oss_models.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 01  
**Obtížnost**: ⭐⭐ Středně pokročilý

**Co se naučíte**:
- Systematicky porovnávat více modelů
- Měřit latenci, propustnost a dobu do prvního tokenu
- Implementovat odolné zvládání selhání modelů
- Porovnávat výkon různých rodin modelů
- Vizualizovat a analyzovat výsledky benchmarků

**Klíčové koncepty**: Benchmarkování výkonu, měření latence, porovnávání modelů, statistická analýza

**Co vytvoříte**: Sadu nástrojů pro benchmarking více modelů

---

### 📙 Lekce 04: Porovnání modelů (SLM a LLM)
**Soubor**: `session04_model_compare.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 01, 03  
**Obtížnost**: ⭐⭐⭐ Pokročilý

**Co se naučíte**:
- Porovnávat malé a velké jazykové modely
- Analyzovat kompromisy mezi výkonem a kvalitou
- Měřit metriky vhodnosti pro edge zařízení
- Vybírat optimální modely s ohledem na omezení nasazení
- Dokumentovat kritéria pro výběr modelů

**Klíčové koncepty**: Výběr modelů, analýza kompromisů, strategie optimalizace, plánování nasazení

**Co vytvoříte**: Framework pro porovnávání SLM a LLM

---

### 📕 Lekce 05: Orchestrátor více agentů
**Soubor**: `session05_agents_orchestrator.ipynb`  
**Délka**: 45–60 minut  
**Předpoklady**: Lekce 01–02  
**Obtížnost**: ⭐⭐⭐ Pokročilý

**Co se naučíte**:
- Navrhovat specializované agenty pro různé úlohy
- Implementovat paměť agentů a správu kontextu
- Vytvářet koordinační vzory pro spolupráci agentů
- Zpracovávat komunikaci a předávání úloh mezi agenty
- Monitorovat výkon systému s více agenty

**Klíčové koncepty**: Architektura agentů, koordinační vzory, správa paměti, orchestrace agentů

**Co vytvoříte**: Systém více agentů s koordinátorem a specializovanými agenty

---

### 📕 Lekce 06: Směrovač modelů
**Soubor**: `session06_models_router.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 01, 03  
**Obtížnost**: ⭐⭐⭐ Pokročilý

**Co se naučíte**:
- Implementovat detekci záměru a porovnávání vzorů
- Vytvářet směrování modelů na základě klíčových slov
- Automaticky směrovat dotazy k vhodným modelům
- Konfigurovat registry více modelů
- Monitorovat rozhodnutí o směrování a výkon

**Klíčové koncepty**: Detekce záměru, směrování modelů, porovnávání vzorů, inteligentní výběr

**Co vytvoříte**: Inteligentní systém směrování modelů

---

### 📕 Lekce 06: Vícekrokový proces
**Soubor**: `session06_models_pipeline.ipynb`  
**Délka**: 30–45 minut  
**Předpoklady**: Lekce 01, 06: Směrovač  
**Obtížnost**: ⭐⭐⭐ Pokročilý

**Co se naučíte**:
- Vytvářet vícekrokové procesy AI (plánování → provedení → vylepšení)
- Integrovat směrovač pro inteligentní výběr modelů
- Implementovat zpracování chyb a obnovu procesu
- Monitorovat výkon a fáze procesu
- Navrhovat škálovatelné architektury modelů jako nástrojů

**Klíčové koncepty**: Architektura procesu, vícestupňové zpracování, obnova po chybách, vzory škálovatelnosti

**Co vytvoříte**: Vícekrokový inteligentní proces se směrováním

---

## 🚀 Začínáme

### Předpoklady

**Systémové požadavky**:
- **Operační systém**: Windows 10/11, macOS 11+ nebo Linux (Ubuntu 20.04+)
- **RAM**: minimálně 8 GB, doporučeno 16 GB nebo více
- **Úložiště**: alespoň 10 GB volného místa pro modely
- **Hardware**: CPU s AVX2; GPU (CUDA, Qualcomm NPU) volitelné

**Softwarové požadavky**:
- **Python 3.11+** s pip
- **Jupyter Notebook** nebo **VS Code** s rozšířením Jupyter
- **Microsoft Foundry Local** nainstalovaný a nakonfigurovaný
- **Git** (pro klonování repozitáře)

### Postup instalace

#### 1. Instalace Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Ověření instalace**:
```bash
foundry --version
```

#### 2. Nastavení prostředí Python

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

#### 3. Spuštění Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Spuštění Jupyteru

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Rychlé ověření

Spuštěním tohoto kódu v buňce Pythonu ověřte nastavení:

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

**Očekávaný výstup**: Odpověď v podobě pozdravu od místního modelu.

---

## 📝 Osvědčené postupy pro workshop

### Pro lektory

**Před workshopem**:
- ✅ Odešlete pokyny k instalaci týden předem
- ✅ Otestujte všechny notebooky na cílovém hardwaru
- ✅ Připravte průvodce řešením běžných problémů
- ✅ Připravte záložní modely (phi-3.5-mini pro případ, že phi-4-mini selže)
- ✅ Zřiďte společný chatovací kanál pro dotazy

**Během workshopu**:
- ✅ Začněte rychlou kontrolou prostředí (5 minut)
- ✅ Ihned sdílejte zdroje pro řešení problémů
- ✅ Podporujte experimentování a úpravy
- ✅ Strategicky zařazujte přestávky (po každých 2 lekcích)
- ✅ Zajistěte dostupnost asistentů pro individuální pomoc

**Po workshopu**:
- ✅ Sdílejte kompletní funkční notebooky a řešení
- ✅ Poskytněte odkazy na další zdroje
- ✅ Vytvořte dotazník zpětné vazby pro zlepšení
- ✅ Nabídněte konzultační hodiny pro následné dotazy

### Pro účastníky

**Jak se co nejvíc naučit**:
- ✅ Dokončete nastavení před začátkem workshopu
- ✅ Každou buňku s kódem spusťte sami (nejen čtěte)
- ✅ Experimentujte s parametry a prompty
- ✅ Zapisujte si poznatky a úskalí
- ✅ Když si nevíte rady, ptejte se (stejnou otázku nejspíš mají i ostatní)

**Časté chyby, kterým se vyhnout**:
- ❌ Přeskakování pořadí spouštění buněk (spouštějte postupně)
- ❌ Nepozorné čtení chybových hlášení
- ❌ Spěch bez porozumění
- ❌ Ignorování vysvětlení v Markdownu
- ❌ Neukládání upravených notebooků

**Tipy pro ladění**:
1. **Služba neběží**: Zkontrolujte `foundry server status`
2. **Chyby při importu**: Ověřte, že je aktivováno virtuální prostředí
3. **Model nebyl nalezen**: Spusťte `foundry model list` pro výpis načtených modelů
4. **Pomalý výkon**: Zkontrolujte využití RAM a zavřete ostatní aplikace
5. **Neočekávané výsledky**: Restartujte kernel a spusťte všechny buňky od začátku

---

## 🔗 Další zdroje

### Materiály workshopu

- **[Hlavní průvodce workshopem](../Readme.md)** - Přehled, vzdělávací cíle, kariérní uplatnění
- **[Ukázky v Pythonu](../../../../Workshop/samples)** - Odpovídající skripty Pythonu pro každou lekci
- **[Průvodci lekcemi](../../../../Workshop)** - Podrobní průvodci v Markdownu (Session01-06)
- **[Skripty](../../../../Workshop/scripts)** - Nástroje pro ověřování a testování
- **[Řešení problémů](./TROUBLESHOOTING.md)** - Běžné problémy a řešení
- **[Rychlý začátek](./quickstart.md)** - Průvodce rychlým zahájením

### Dokumentace

- **[Dokumentace Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Oficiální dokumentace Microsoftu
- **[OpenAI Python SDK](https://github.com/openai/openai-python)** - Referenční příručka OpenAI SDK
- **[Sentence Transformers](https://www.sbert.net/)** - Dokumentace modelů pro vytváření embeddingů
- **[Framework RAGAS](https://docs.ragas.io/)** - Metriky hodnocení RAG

### Komunita

- **[Diskuze na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Ptejte se a sdílejte projekty
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Podpora komunity v reálném čase
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Technické otázky a odpovědi

---

## 🎯 Doporučené studijní cesty

### Začátečnická cesta (Začněte zde)

1. **Session 01** - Základy chatování
2. **Session 02** - RAG pipeline
3. **Session 03** - Srovnávání modelů

**Doba**: ~2 hodiny | **Zaměření**: Základní postupy

---

### Středně pokročilá cesta

1. Dokončete začátečnickou cestu
2. **Session 02** - Hodnocení RAG
3. **Session 04** - Srovnání modelů

**Doba**: ~4 hodiny | **Zaměření**: Kvalita a optimalizace

---

### Pokročilá cesta (Celý workshop)

1. Dokončete středně pokročilou cestu
2. **Session 05** - Orchestrace více agentů
3. **Session 06** - Směrovač modelů
4. **Session 06** - Vícekroková pipeline

**Doba**: ~6 hodin | **Zaměření**: Postupy pro produkční prostředí

---

### Cesta vlastního projektu

1. Dokončete začátečnickou cestu (Sessions 01-03)
2. Vyberte JEDNU pokročilou lekci podle svého cíle:
   - **Tvorba aplikace RAG?** → Hodnocení v Session 02
   - **Optimalizace výkonu?** → Srovnání v Session 04
   - **Složité pracovní postupy?** → Orchestrace v Session 05
   - **Škálovatelná architektura?** → Směrovač + pipeline v Session 06

**Doba**: ~3 hodiny | **Zaměření**: Dovednosti pro konkrétní projekt

---

## 📊 Metriky úspěchu

Sledujte svůj pokrok podle těchto milníků:

- [ ] **Dokončené nastavení** - Foundry Local běží, všechny závislosti jsou nainstalovány
- [ ] **První chat** - Dokončena Session 01, streamovaný chat funguje
- [ ] **Vytvořené RAG** - Dokončena Session 02, systém otázek a odpovědí nad dokumenty funguje
- [ ] **Otestované modely** - Dokončena Session 03, shromážděna data o výkonu
- [ ] **Analyzované kompromisy** - Dokončena Session 04, zdokumentována kritéria výběru modelu
- [ ] **Orchestrace agentů** - Dokončena Session 05, systém více agentů funguje
- [ ] **Implementované směrování** - Dokončena Session 06, inteligentní výběr modelu funguje
- [ ] **Vlastní projekt** - Uplatnili jste postupy z workshopu ve vlastním případě použití

---

## 🤝 Přispívání

Narazili jste na problém nebo máte návrh? Vaše příspěvky vítáme!

- **Nahlásit problémy**: [Problémy na GitHubu](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Navrhnout vylepšení**: [Diskuze na GitHubu](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Odeslat žádost o začlenění změn**: Postupujte podle [pokynů pro přispívání](../../AGENTS.md)

---

## 📄 Licence

Tento workshop je součástí repozitáře [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) a je licencován pod licencí [MIT License](../../../../LICENSE).

---

**Jste připraveni vytvářet aplikace Edge AI připravené pro produkční nasazení?**  
**Začněte s [Session 01: Základy chatování](./session01_chat_bootstrap.ipynb) →**

---

*Poslední aktualizace: 8. října 2025 | Verze workshopu: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->