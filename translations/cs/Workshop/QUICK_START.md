# Stručný průvodce workshopem

## Předpoklady

### 1. Instalace Foundry Local

Postupujte podle oficiálního průvodce instalací:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalace závislostí Pythonu

V adresáři Workshop:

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

## Spouštění ukázek workshopu

### Lekce 01: Základní chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Proměnné prostředí:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Lekce 02: RAG pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Proměnné prostředí:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Lekce 02: Vyhodnocení RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Poznámka**: Vyžaduje instalaci dalších závislostí pomocí `requirements.txt`

### Lekce 03: Benchmarkování

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Proměnné prostředí:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Výstup**: JSON s metrikami latence, propustnosti a času do prvního tokenu

### Lekce 04: Porovnání modelů

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Proměnné prostředí:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Lekce 05: Orchestrace více agentů

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Proměnné prostředí:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Lekce 06: Směrovač modelů

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testuje logiku směrování** s více záměry (kód, shrnutí, klasifikace)

### Lekce 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Složitá vícekroková pipeline** s plánováním, prováděním a dolaďováním

## Skripty

### Exportovat zprávu o benchmarku

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Výstup**: Tabulka Markdown + metriky JSON

### Vzory příkazového řádku CLI pro kontrolu Markdownu

```bash
python lint_markdown_cli.py --verbose
```

**Účel**: Odhalování zastaralých vzorů CLI v dokumentaci

## Testování

### Základní testy

```bash
cd Workshop
python -m tests.smoke
```

**Testuje**: Základní funkčnost klíčových ukázek

## Řešení problémů

### Služba neběží

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Chyby při importu modulů

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Chyby připojení

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model nebyl nalezen

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Přehled proměnných prostředí

### Základní konfigurace
| Proměnná | Výchozí hodnota | Popis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Liší se | Alias modelu, který se má použít |
| `FOUNDRY_LOCAL_ENDPOINT` | (prázdné) | Připojení k existující službě kompatibilní s OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Volitelná adresa URL pro místní službu SDK |
| `SHOW_USAGE` | `0` | Zobrazit statistiky využití tokenů |
| `RETRY_ON_FAIL` | `1` | Povolit logiku opakování pokusů |
| `RETRY_BACKOFF` | `1.0` | Počáteční prodleva před opakováním (sekundy) |

### Specifické pro jednotlivé lekce
| Proměnná | Výchozí hodnota | Popis |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model pro vkládání |
| `RAG_QUESTION` | Viz ukázka | Testovací otázka RAG |
| `BENCH_MODELS` | Liší se | Modely oddělené čárkami |
| `BENCH_ROUNDS` | `3` | Počet iterací benchmarku |
| `BENCH_PROMPT` | Viz ukázka | Prompt benchmarku |
| `BENCH_STREAM` | `0` | Měřit latenci do prvního tokenu |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model hlavního agenta |
| `AGENT_MODEL_EDITOR` | Hlavní | Model agenta Editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Malý jazykový model |
| `LLM_ALIAS` | `qwen2.5-7b` | Velký jazykový model |
| `COMPARE_PROMPT` | Viz ukázka | Prompt pro porovnání |

## Doporučené modely

### Vývoj a testování
- **qwen3-0.6b** - Malý model vhodný pro začátek na CPU
- **phi-4-mini** - Vyvážený poměr kvality a rychlosti
- **qwen2.5-0.5b** - Velmi rychlý pro klasifikaci
- **qwen3-1.7b** - Větší varianta Qwen 3

### Produkční scénáře
- **phi-4-mini** - Univerzální použití
- **qwen2.5-coder-0.5b** - Generování kódu
- **qwen2.5-7b** - Kvalitní odpovědi

## Dokumentace SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Jak získat pomoc

1. Zkontrolujte stav služby: `foundry server status`
2. Zobrazit protokoly: Zkontrolujte protokoly služby Foundry Local
3. Zkontrolujte dokumentaci SDK: https://github.com/microsoft/Foundry-Local
4. Projděte si ukázkový kód: Všechny ukázky obsahují podrobné docstringy

## Další kroky

1. Postupně dokončete všechny lekce workshopu
2. Experimentujte s různými modely
3. Upravte ukázky pro své případy použití

---

**Naposledy aktualizováno**: 2025-01-08  
**Verze workshopu**: Nejnovější  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->