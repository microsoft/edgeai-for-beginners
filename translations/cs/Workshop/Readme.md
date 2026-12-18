# EdgeAI pro začátečníky – workshop

> **Praktická vzdělávací cesta k vytváření produkčně připravených aplikací Edge AI**
>
> Osvojte si nasazování lokální AI od první konverzační odpovědi až po orchestraci více agentů v 6 postupně náročnějších lekcích pomocí Microsoft Foundry Local.

---

## 🎯 Úvod

Vítejte na workshopu **EdgeAI pro začátečníky** – praktickém průvodci tvorbou inteligentních aplikací, které běží výhradně na místním hardwaru. Tento workshop převádí teoretické koncepty Edge AI do dovedností použitelných v praxi prostřednictvím postupně náročnějších cvičení s využitím Microsoft Foundry Local a malých jazykových modelů (SLM).

### Proč právě tento workshop?

**Revoluce Edge AI je tady**

Organizace po celém světě přecházejí od AI závislé na cloudu k edge computingu ze tří zásadních důvodů:

1. **Ochrana soukromí a soulad s předpisy** – Zpracovávejte citlivá data lokálně bez přenosu do cloudu (HIPAA, GDPR, finanční předpisy)
2. **Výkon** – Odstraňte síťovou latenci (50–500 ms lokálně oproti 500–2000 ms při komunikaci s cloudem)
3. **Kontrola nákladů** – Zrušte poplatky API za token a škálujte bez cloudových nákladů

**Edge AI je ale jiná**

Provozování AI v místním prostředí vyžaduje nové dovednosti:
- Výběr a optimalizace modelů s ohledem na omezené zdroje
- Správa místních služeb a hardwarová akcelerace
- Tvorba promptů pro menší modely
- Vzory produkčního nasazení pro edge zařízení

**Tento workshop vás tyto dovednosti naučí**

V šesti zaměřených lekcích se posunete od základní ukázky místního chatu k porovnávání modelů, vyhledávání a vzorům pro více agentů. Volitelná cvičení vybírejte podle svého prostředí a času, který máte k dispozici.

---

## 📚 Cíle vzdělávání

Po absolvování tohoto workshopu budete umět:

### Klíčové kompetence
1. **Nasazovat a spravovat místní služby AI**
   - Nainstalovat a nakonfigurovat Microsoft Foundry Local
   - Vybírat vhodné modely pro nasazení na edge zařízeních
   - Spravovat životní cyklus modelů (stahování, načítání, ukládání do mezipaměti)
   - Sledovat využití prostředků a optimalizovat výkon

2. **Vytvářet aplikace využívající AI**
   - Lokálně implementovat dokončování chatu kompatibilní s OpenAI
   - Navrhovat účinné prompty pro malé jazykové modely
   - Zpracovávat streamované odpovědi pro lepší uživatelský dojem
   - Integrovat místní modely do stávajících aplikací

3. **Vytvářet systémy RAG (generování obohacené o vyhledávání) (RAG)**
   - Vytvářet sémantické vyhledávání pomocí embeddingů
   - Opírat odpovědi LLM o znalosti specifické pro danou oblast
   - Vyhodnocovat kvalitu RAG pomocí oborových standardních metrik
   - Škálovat od prototypu k produkčnímu nasazení

4. **Optimalizovat výkon modelů**
   - Porovnávat výkon více modelů pro své případy použití
   - Měřit latenci, propustnost a dobu do prvního tokenu
   - Vybírat optimální modely podle rychlosti/a kvality
   - Porovnávat kompromisy mezi SLM a LLM v reálných situacích

5. **Orchestrovat systémy s více agenty**
   - Navrhovat specializované agenty pro různé úlohy
   - Implementovat paměť agentů a správu kontextu
   - Koordinovat agenty ve složitých pracovních postupech
   - Inteligentně směrovat požadavky mezi více modely

6. **Nasazovat řešení připravená pro produkční provoz**
   - Implementovat zpracování chyb a logiku opakování pokusů
   - Sledovat využití tokenů a systémových prostředků
   - Vytvářet škálovatelné architektury s využitím vzorů model-as-tools
   - Plánovat přechod od edge řešení k hybridnímu (edge + cloud)

---

## 🎓 Výsledky vzdělávání

### Co vytvoříte

Na konci tohoto workshopu budete mít vytvořené:

| Lekce | Výstup | Předvedené dovednosti |
|---------|-------------|---------------------|
| **1** | Chatovací aplikaci se streamováním | Nastavení služby, základní dokončování, streamovaný uživatelský dojem |
| **2** | Systém RAG s vyhodnocováním | Embeddingy, sémantické vyhledávání, metriky kvality |
| **3** | Sadu pro porovnávání více modelů | Měření výkonu, porovnávání modelů |
| **4** | Porovnávač SLM a LLM | Analýza kompromisů, optimalizační strategie |
| **5** | Orchestrátor více agentů | Návrh agentů, správa paměti, koordinace |
| **6** | Inteligentní systém směrování | Detekce záměrů, výběr modelu, škálovatelnost |

### Matice kompetencí

| Úroveň dovedností | Lekce 1–2 | Lekce 3–4 | Lekce 5–6 |
|-------------|-------------|-------------|-------------|
| **Začátečník** | ✅ Nastavení a základy | ⚠️ Náročné | ❌ Příliš pokročilé |
| **Mírně pokročilý** | ✅ Rychlé zopakování | ✅ Hlavní část výuky | ⚠️ Rozšiřující cíle |
| **Pokročilý** | ✅ Snadno zvládnete | ✅ Zdokonalení | ✅ Vzory pro produkční provoz |

### Dovednosti využitelné v kariéře

**Po absolvování tohoto workshopu budete připraveni:**

✅ **Vytvářet aplikace s důrazem na ochranu soukromí**
- Zdravotnické aplikace zpracovávající PHI/PII lokálně
- Finanční služby s požadavky na soulad s předpisy
- Vládní systémy vyžadující datovou suverenitu

✅ **Optimalizovat pro edge prostředí**
- Zařízení IoT s omezenými prostředky
- Mobilní aplikace fungující přednostně offline
- Systémy pracující v reálném čase s nízkou latencí

✅ **Navrhovat inteligentní architektury**
- Systémy s více agenty pro složité pracovní postupy
- Hybridní nasazení na edge a v cloudu
- Cenově optimalizovaná infrastruktura AI

✅ **Vést iniciativy v oblasti Edge AI**
- Vyhodnocovat proveditelnost Edge AI pro projekty
- Vybírat vhodné modely a frameworky
- Navrhovat škálovatelná řešení místní AI

---

## 🗺️ Struktura workshopu

### Přehled lekcí (6 lekcí × 30 minut = 3 hodiny)

| Lekce | Téma | Zaměření | Délka |
|---------|-------|-------|----------|
| **1** | Začínáme s Foundry Local | Instalace, ověření, první dokončování | 30 min |
| **2** | Vytváření řešení AI s RAG | Tvorba promptů, embeddingy, vyhodnocování | 30 min |
| **3** | Modely s otevřeným zdrojovým kódem | Objevování, porovnávání a výběr modelů | 30 min |
| **4** | Nejmodernější modely | SLM a LLM, optimalizace, frameworky | 30 min |
| **5** | Agenti využívající AI | Návrh agentů, orchestrace, paměť | 30 min |
| **6** | Modely jako nástroje | Směrování, řetězení, strategie škálování | 30 min |

---

## 🚀 Rychlý start

### Předpoklady

**Systémové požadavky:**
- **Operační systém**: Windows 10/11, macOS 11+ nebo Linux (Ubuntu 20.04+)
- **RAM**: Minimálně 8 GB, doporučeno 16 GB a více
- **Úložiště**: 10 GB a více volného místa pro modely
- **CPU**: Moderní procesor s podporou AVX2
- **GPU** (volitelné): kompatibilní s CUDA nebo Qualcomm NPU pro akceleraci

**Požadavky na software:**
- **Python 3.11+** ([Stažení](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Průvodce instalací](#1-install-foundry-local))
- **Git** ([Stažení](https://git-scm.com/downloads))
- **Visual Studio Code** (doporučeno) ([Stažení](https://code.visualstudio.com/))

### Nastavení ve 3 krocích

#### 1. Nainstalujte Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Ověřte instalaci:**
```bash
foundry --version
foundry server status
```

**Pro tento příklad spusťte Foundry Local na konkrétním portu**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Ověřte, že vše funguje:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Vyhledání dostupných modelů**
Chcete-li zjistit, které modely jsou dostupné ve vaší instanci Foundry Local, můžete se dotázat koncového bodu modelů:

```bash
# cmd/bash/powershell
foundry model list
```

Použití webového koncového bodu 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Naklonujte úložiště a nainstalujte závislosti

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

#### 3. Spusťte svou první ukázku

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Úspěch!** Měli byste vidět streamovanou odpověď o Edge AI.

---

## 📦 Zdroje workshopu

### Ukázky v Pythonu

Postupné praktické příklady předvádějící jednotlivé koncepty:

| Lekce | Ukázka | Popis | Doba běhu |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Základní chat a streamování | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG s embeddingy | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Vyhodnocování kvality RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Porovnávání více modelů | ~2–3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Porovnání SLM a LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Systém s více agenty | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Směrování podle záměru | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Vícekrokový postup | ~60 s |

### Notebooky Jupyter

Interaktivní zkoumání s vysvětleními a vizualizacemi:

| Lekce | Notebook | Popis | Obtížnost |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Základy chatu a streamování | ⭐ Začátečník |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Vytvoření systému RAG | ⭐⭐ Mírně pokročilý |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Vyhodnocení kvality RAG | ⭐⭐ Mírně pokročilý |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Porovnávání modelů | ⭐⭐ Mírně pokročilý |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Porovnání modelů | ⭐⭐ Mírně pokročilý |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orchestrace agentů | ⭐⭐⭐ Pokročilý |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Směrování podle záměru | ⭐⭐⭐ Pokročilý |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orchestrace postupů | ⭐⭐⭐ Pokročilý |

### Dokumentace

Podrobné příručky a referenční materiály:

| Dokument | Popis | Kdy použít |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Průvodce rychlým nastavením | Začínáte od začátku |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Přehled příkazů a API | Potřebujete rychlé odpovědi |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Vzory a příklady SDK | Píšete kód |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Průvodce proměnnými prostředí | Konfigurace ukázek |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Běžné problémy a jejich řešení | Řešení problémů |

---

## 🎓 Doporučení pro vzdělávací cestu

### Pro začátečníky (3–4 hodiny)
1. ✅ Lekce 1: Začínáme (zaměřte se na nastavení a základní chat)
2. ✅ Lekce 2: Základy RAG (zpočátku vynechte vyhodnocování)
3. ✅ Lekce 3: Jednoduché porovnávání výkonu (pouze 2 modely)
4. ⏭️ Lekce 4–6 zatím přeskočte
5. 🔄 K lekcím 4–6 se vraťte po vytvoření první aplikace

### Pro vývojáře se středně pokročilými zkušenostmi (3 hodiny)
1. ⚡ Lekce 1: Rychlé ověření nastavení
2. ✅ Lekce 2: Kompletní pipeline RAG včetně vyhodnocení
3. ✅ Lekce 3: Kompletní sada pro porovnávání výkonu
4. ✅ Lekce 4: Optimalizace modelů
5. ✅ Lekce 5–6: Zaměřte se na architektonické vzory

### Pro pokročilé odborníky (2–3 hodiny)
1. ⚡ Lekce 1–3: Rychlé zopakování a ověření
2. ✅ Lekce 4: Podrobný rozbor optimalizace
3. ✅ Lekce 5: Architektura s více agenty
4. ✅ Lekce 6: Vzory pro produkční provoz a škálování
5. 🚀 Rozšíření: Vytvořte vlastní logiku směrování a hybridní nasazení

---

## Sada lekcí workshopu (Strukturované 30minutové laboratorní lekce)

Pokud postupujete podle zkráceného workshopu o 6 lekcích, použijte tyto specializované průvodce (každý odpovídá příslušným širším dokumentům modulů výše a doplňuje je):

| Lekce workshopu | Průvodce | Hlavní zaměření |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalace, ověření, spuštění phi a GPT-OSS-20B, akcelerace |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Tvorba promptů, vzory RAG, zakotvení v datech CSV a dokumentech, migrace |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integrace Hugging Face, porovnávání výkonu, výběr modelů |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM a LLM, WebGPU, RAG v Chainlit, akcelerace ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Role agentů, paměť, nástroje, orchestrace |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Směrování, řetězení, cesta ke škálování v Azure |

Každý soubor lekce obsahuje: abstrakt, vzdělávací cíle, 30minutový průběh ukázky, úvodní projekt, kontrolní seznam ověření, řešení problémů a odkazy na oficiální Foundry Local Python SDK.

### Ukázkové skripty

Instalace závislostí workshopu (Windows):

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

Pokud službu Foundry Local spouštíte na jiném (Windows) počítači nebo virtuálním počítači s macOS, exportujte koncový bod:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Lekce | Skript(y) | Popis |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inicializace služby a streamovaný chat |
| 2 | `samples/session02/rag_pipeline.py` | Základní RAG (vložené do paměti) |
|   | `samples/session02/rag_eval_ragas.py` | Vyhodnocení RAG pomocí metrik ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Testování latence a propustnosti více modelů |
| 4 | `samples/session04/model_compare.py` | Porovnání SLM a LLM (latence a ukázkový výstup) |
| 5 | `samples/session05/agents_orchestrator.py` | Výzkumná pipeline se dvěma agenty → redakční pipeline |
| 6 | `samples/session06/models_router.py` | Ukázka směrování podle záměru |
|   | `samples/session06/models_pipeline.py` | Vícekrokový plán/provést/řetězec pro vylepšení |

### Proměnné prostředí (Společné pro ukázky)

| Proměnná | Účel | Příklad |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Výchozí alias jednoho modelu pro základní ukázky | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | Explicitní SLM a větší model pro porovnání | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Seznam aliasů oddělených čárkami pro testování výkonu | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Počet opakování testu výkonu pro každý model | `3` |
| `BENCH_PROMPT` | Prompt použitý při testování výkonu | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Model vkládání vět ze sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Přepsání testovacího dotazu pro pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Přepsání dotazu pro pipeline agentů | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias modelu pro výzkumného agenta | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias modelu pro redaktora (se může lišit) | `gpt-oss-20b` |
| `SHOW_USAGE` | Když `1`, vytiskne využití tokenů pro každé dokončení | `1` |
| `RETRY_ON_FAIL` | Když `1`, jednou zopakuje pokus při přechodných chybách chatu | `1` |
| `RETRY_BACKOFF` | Počet sekund čekání před opakováním pokusu | `1.0` |

Pokud proměnná není nastavena, skripty použijí vhodné výchozí hodnoty. Pro ukázky s jedním modelem obvykle stačí `FOUNDRY_LOCAL_ALIAS`.

### Pomocný modul

Všechny ukázky nyní sdílejí pomocnou funkci `samples/workshop_utils.py` poskytující:

* Ukládání do mezipaměti `FoundryLocalManager` + vytvoření klienta OpenAI
* `chat_once()` pomocná funkce s volitelným opakováním pokusu a výpisem využití
* Jednoduché hlášení o využití tokenů (povolit pomocí `SHOW_USAGE=1`)

Tím se omezuje duplikace a zdůrazňují osvědčené postupy pro efektivní orchestraci místních modelů.

## Volitelná vylepšení (napříč lekcemi)

| Téma | Vylepšení | Lekce | Proměnná prostředí / Přepínač |
|-------|-------------|----------|--------------|
| Determinismus | Pevná teplota a stabilní sady promptů | 1–6 | Nastavit `temperature=0`, `top_p=1` |
| Viditelnost využití tokenů | Konzistentní náklady/výuka efektivity | 1–6 | `SHOW_USAGE=1` |
| Streamování prvního tokenu | Metrika vnímané latence | 1,3,4,6 | `BENCH_STREAM=1` (test) |
| Odolnost při opakování pokusů | Zvládá přechodné prodlevy při studeném startu | Všechny | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agenti s více modely | Specializace různých rolí | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Adaptivní směrování | Heuristiky záměru a nákladů | 6 | Rozšíření směrovače o logiku eskalace |
| Vektorová paměť | Dlouhodobé sémantické vybavování | 2,5,6 | Integrace FAISS/Index vkládání Chroma |
| Export trasování | Auditování a vyhodnocování | 2,5,6 | Připojení řádků JSON pro každý krok |
| Kritéria kvality | Kvalitativní sledování | 3–6 | Pomocné hodnoticí prompty |
| Základní testy | Rychlé ověření před workshopem | Všechny | `python Workshop/tests/smoke.py` |

### Deterministický rychlý start

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

U stejných opakovaných vstupů očekávejte stabilní počty tokenů.

### Vyhodnocení RAG (Lekce 2)

Použijte `rag_eval_ragas.py` k výpočtu relevance odpovědi, věrnosti a přesnosti kontextu na malé syntetické datové sadě:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Rozšiřte ukázku zadáním rozsáhlejšího souboru JSONL s otázkami, kontexty a správnými odpověďmi a poté jej převeďte na formát Hugging Face `Dataset`.

## Dodatek: přesnost příkazů CLI

Workshop záměrně používá pouze aktuálně dokumentované / stabilní příkazy Foundry Local CLI.

### Odkazované stabilní příkazy

| Kategorie | Příkaz | Účel |
|----------|---------|---------|
| Základní | `foundry --version` | Zobrazit nainstalovanou verzi |
| Služba | `foundry server start` | Spustit místní službu (pokud se nespustí automaticky) |
| Služba | `foundry server status` | Zobrazit stav služby |
| Modely | `foundry model list` | Vypsat katalog / dostupné modely |
| Modely | `foundry model download <alias>` | Stáhnout váhy modelu do mezipaměti |
| Modely | `foundry run <alias>` | Spustit model; CLI jej v případě potřeby stáhne |
| Modely | `foundry model unload <alias>` | Uvolnit model z paměti |
| Modely | `foundry complete <model> "<prompt>"` | Odeslat jednorázový prompt |
| Služba | `foundry server stop` | Zastavit server Foundry Local |
| Mezipaměť | `foundry cache remove <alias>` | Odebrat model z mezipaměti |
| Mezipaměť | `foundry cache list` | Vypsat modely (stažené) modely |

### Vzor jednorázového promptu

Místo zastaralého `model chat` podpříkazu použijte:

```powershell
foundry complete <alias> "Your question here"
```

Tím se provede jeden cyklus/odpovědi na prompt a poté se program ukončí.

### Odstraněné / Vynechávané vzory

| Zastaralé / Nedokumentované | Náhrada / Pokyny |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Použijte běžný `foundry model list` |
| `foundry model list --cached` | Použijte `foundry cache list` |
| `foundry model stats <model>` | Použijte skript Pythonu pro testování výkonu a nástroje operačního systému (Správce úloh / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Testování výkonu a telemetrie

- Latence, p95, tokeny/s: `samples/session03/benchmark_oss_models.py`
- Latence do prvního tokenu (streamování): nastavte `BENCH_STREAM=1`
- Využití prostředků: systémové nástroje pro monitorování (Správce úloh, Monitor aktivity, `nvidia-smi`).

Jakmile se příkazy telemetrie CLI ustálí v upstreamu, lze je začlenit do markdownových souborů lekcí s minimálními úpravami.

### Automatická kontrola lintem

Automatický linter zabraňuje opětovnému zavedení zastaralých vzorů CLI do bloků kódu v markdownových souborech:

Skript: `Workshop/scripts/lint_markdown_cli.py`

Zastaralé vzory jsou uvnitř bloků kódu zakázány.

Doporučené náhrady:
| Zastaralé | Náhrada |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Skript pro testování výkonu + systémové nástroje |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Spusťte místně:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Akce GitHubu: `.github/workflows/markdown-cli-lint.yml` spouští se při každém odeslání změn a každém PR.

Volitelný háček pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Stručná tabulka přechodu z CLI na SDK

| Úloha | Jednořádkový příkaz CLI | Ekvivalent v SDK (v Pythonu) Ekvivalent | Poznámky |
|------|---------------|-------------------------|-------|
| Jednorázové spuštění modelu (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inicializujte `FoundryLocalManager` pomocí `Configuration`, použijte `manager.catalog.get_model("qwen3-0.6b")`, stáhněte/načtěte jej, zavolejte `manager.start_web_service()`a poté použijte `manager.urls[0] + "/v1"` | Singleton SDK 2.5.0 a volitelný vzor webové služby |
| Stáhnout (mezipaměti) model | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Vyhledat model v katalogu SDK |
| Vypsat katalog | `foundry model list` | `# use manager for each alias or maintain known list` | CLI agreguje; SDK v současnosti vytváří instanci pro každý alias |
| Vypsat modely v mezipaměti | `foundry cache list` | Pomocí Foundry Local CLI zkontrolujte stažené modely | SDK 2.5.0 spravuje modely prostřednictvím katalogu |
| Získat adresu URL koncového bodu | (implicitní) | `manager.urls[0] + "/v1"` | Vyžaduje konfiguraci volitelné webové služby |
| Zahřát model | `foundry run <alias>` a poté první prompt | `chat_once(alias, messages=[...])` (pomocný nástroj) | Pomocné nástroje zahřívají model při počáteční latenci studeného startu |
| Změřit latenci | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (nebo nový skript exportéru) | Pro konzistentní metriky upřednostněte skript |
| Zastavit / uvolnit model | `foundry model unload <alias>` | (Není zpřístupněno – restartovat službu / proces) | V průběhu workshopu to obvykle není potřeba |
| Načíst využití tokenů | (zobrazit výstup) | `resp.usage.total_tokens` | K dispozici, pokud backend vrací objekt využití |

## Export benchmarku do Markdownu

Použijte skript `Workshop/scripts/export_benchmark_markdown.py` ke spuštění nového benchmarku (se stejnou logikou jako `samples/session03/benchmark_oss_models.py`) a k vygenerování tabulky Markdown vhodné pro GitHub spolu se surovým JSONem.

### Příklad

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Vygenerované soubory:
| Soubor | Obsah |
|------|----------|
| `benchmark_report.md` | Tabulka Markdown s poznámkami k interpretaci |
| `benchmark_report.json` | Pole nezpracovaných metrik (pro porovnání změn / sledování trendů) |

Nastavte `BENCH_STREAM=1` v prostředí, chcete-li zahrnout latenci do prvního tokenu, pokud je podporována.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->