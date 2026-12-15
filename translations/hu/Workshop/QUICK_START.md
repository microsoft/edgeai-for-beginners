# Workshop – gyorsindítási útmutató

## Előfeltételek

### 1. A Foundry Local telepítése

Kövesd a hivatalos telepítési útmutatót:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. A Python-függőségek telepítése

A Workshop könyvtárból:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## A Workshop-példák futtatása

### 01. munkamenet: Alapvető csevegés

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Környezeti változók:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### 02. munkamenet: RAG-folyamat

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Környezeti változók:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### 02. munkamenet: RAG-kiértékelés (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Megjegyzés**: További függőségeket kell telepíteni a következővel: `requirements.txt`

### 03. munkamenet: Teljesítménymérés

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Környezeti változók:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Kimenet**: JSON a késleltetési, átviteli sebességi és első tokenre vonatkozó mérőszámokkal

### 04. munkamenet: Modellek összehasonlítása

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Környezeti változók:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### 05. munkamenet: Többügynökös összehangolás

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Környezeti változók:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### 06. munkamenet: Modellirányító

```bash
cd Workshop/samples
python -m session06.models_router
```

**Az útválasztási logikát teszteli** többféle szándékkal (kód, összefoglalás, osztályozás)

### 06. munkamenet: Folyamat

```bash
python -m session06.models_pipeline
```

**Összetett, több lépésből álló folyamat** tervezéssel, végrehajtással és finomítással

## Parancsfájlok

### Teljesítménymérési jelentés exportálása

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Kimenet**: Markdown-táblázat és JSON-mérőszámok

### Markdown-linter CLI-minták

```bash
python lint_markdown_cli.py --verbose
```

**Cél**: Elavult CLI-minták felismerése a dokumentációban

## Tesztelés

### Füsttesztek

```bash
cd Workshop
python -m tests.smoke
```

**Teszteli**: a kulcsfontosságú példák alapvető működését

## Hibaelhárítás

### A szolgáltatás nem fut

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Modulimportálási hibák

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Kapcsolódási hibák

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### A modell nem található

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Környezeti változók referenciája

### Alapvető konfiguráció
| Változó | Alapértelmezett érték | Leírás |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Változó | Használandó modellalias |
| `FOUNDRY_LOCAL_ENDPOINT` | (üres) | Kapcsolódás egy meglévő, OpenAI-kompatibilis szolgáltatáshoz |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Opcionális helyi SDK-szolgáltatás kötési URL-je |
| `SHOW_USAGE` | `0` | A tokenhasználati statisztikák megjelenítése |
| `RETRY_ON_FAIL` | `1` | Újrapróbálkozási logika engedélyezése |
| `RETRY_BACKOFF` | `1.0` | Kezdeti újrapróbálkozási késleltetés (másodperc) |

### Munkamenet-specifikus
| Változó | Alapértelmezett érték | Leírás |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Beágyazási modell |
| `RAG_QUESTION` | Lásd a példát | RAG-tesztkérdés |
| `BENCH_MODELS` | Változó | Vesszővel elválasztott modellek |
| `BENCH_ROUNDS` | `3` | Teljesítménymérési iterációk |
| `BENCH_PROMPT` | Lásd a példát | Teljesítménymérési prompt |
| `BENCH_STREAM` | `0` | Az első token késleltetésének mérése |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Elsődleges ügynökmodell |
| `AGENT_MODEL_EDITOR` | Elsődleges | Szerkesztőügynök-modell |
| `SLM_ALIAS` | `qwen3-0.6b` | Kisméretű nyelvi modell |
| `LLM_ALIAS` | `qwen2.5-7b` | Nagyméretű nyelvi modell |
| `COMPARE_PROMPT` | Lásd a példát | Összehasonlítási prompt |

## Ajánlott modellek

### Fejlesztés és tesztelés
- **qwen3-0.6b** - Jó kiindulópont, CPU-n is futtatható
- **phi-4-mini** - Kiegyensúlyozott minőség és sebesség
- **qwen2.5-0.5b** - Osztályozáshoz nagyon gyors
- **qwen3-1.7b** - Nagyobb Qwen 3-as modellváltozat

### Éles környezetű felhasználási esetek
- **phi-4-mini** - Általános célú
- **qwen2.5-coder-0.5b** - Kódgenerálás
- **qwen2.5-7b** - Kiváló minőségű válaszok

## SDK-dokumentáció

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Segítség kérése

1. Ellenőrizd a szolgáltatás állapotát: `foundry server status`
2. Naplók megtekintése: ellenőrizd a Foundry Local szolgáltatásnaplóit
3. Ellenőrizd az SDK dokumentációját: https://github.com/microsoft/Foundry-Local
4. Tekintsd át a példakódot: minden példához részletes docstringek tartoznak

## Következő lépések

1. Végezd el sorrendben a Workshop összes munkamenetét
2. Próbálj ki különböző modelleket
3. Módosítsd a példákat a saját felhasználási eseteidhez

---

**Utolsó frissítés**: 2025-01-08  
**Workshop-verzió**: Legújabb  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->