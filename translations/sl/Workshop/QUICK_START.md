# Kratki vodnik za začetek delavnice

## Predpogoji

### 1. Namestite Foundry Local

Upoštevajte uradna navodila za namestitev:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Namestite odvisnosti za Python

V imeniku Workshop:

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

## Zagon vzorčnih primerov za Workshop

### Seja 01: Osnovni klepet

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Spremenljivke okolja:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Seja 02: Cevovod RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Spremenljivke okolja:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Seja 02: Vrednotenje RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Opomba**: Zahteva dodatne odvisnosti, nameščene z ukazom `requirements.txt`

### Seja 03: Primerjalno testiranje

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Spremenljivke okolja:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Izhod**: JSON z meritvami zakasnitve, prepustnosti in časa do prvega žetona

### Seja 04: Primerjava modelov

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Spremenljivke okolja:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Seja 05: Orkestracija več agentov

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Spremenljivke okolja:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Seja 06: Usmerjevalnik modelov

```bash
cd Workshop/samples
python -m session06.models_router
```

**Preizkuša logiko usmerjanja** z več nameni (koda, povzemanje, klasifikacija)

### Seja 06: Cevovod

```bash
python -m session06.models_pipeline
```

**Kompleksen večstopenjski cevovod** z načrtovanjem, izvajanjem in izboljševanjem

## Skripti

### Izvoz poročila primerjalnega testiranja

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Izhod**: Tabela Markdown + meritve JSON

### Vzorce ukazov CLI za preverjanje Markdowna

```bash
python lint_markdown_cli.py --verbose
```

**Namen**: Zazna zastarele vzorce CLI v dokumentaciji

## Testiranje

### Preizkusi delovanja

```bash
cd Workshop
python -m tests.smoke
```

**Preizkuša**: osnovno delovanje ključnih vzorčnih primerov

## Odpravljanje težav

### Storitev ne deluje

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Napake pri uvozu modulov

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Napake pri povezavi

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modela ni mogoče najti

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referenca spremenljivk okolja

### Osnovna konfiguracija
| Spremenljivka | Privzeto | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Se razlikuje | Vzdevek modela za uporabo |
| `FOUNDRY_LOCAL_ENDPOINT` | (prazno) | Povezava z obstoječo storitvijo, združljivo z OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Izbirni URL za vezavo lokalne storitve SDK |
| `SHOW_USAGE` | `0` | Prikaži statistiko porabe žetonov |
| `RETRY_ON_FAIL` | `1` | Omogoči logiko ponovnih poskusov |
| `RETRY_BACKOFF` | `1.0` | Začetni zamik pred ponovnim poskusom (sekund) |

### Za posamezno sejo
| Spremenljivka | Privzeto | Opis |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model za vdelave |
| `RAG_QUESTION` | Glejte vzorčni primer | Testno vprašanje RAG |
| `BENCH_MODELS` | Se razlikuje | Z vejicami ločeni modeli |
| `BENCH_ROUNDS` | `3` | Število ponovitev primerjalnega testiranja |
| `BENCH_PROMPT` | Glejte vzorčni primer | Poziv za primerjalno testiranje |
| `BENCH_STREAM` | `0` | Izmeri zakasnitev do prvega žetona |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model primarnega agenta |
| `AGENT_MODEL_EDITOR` | Primarni | Model agenta urejevalnika |
| `SLM_ALIAS` | `qwen3-0.6b` | Majhen jezikovni model |
| `LLM_ALIAS` | `qwen2.5-7b` | Velik jezikovni model |
| `COMPARE_PROMPT` | Glejte vzorčni primer | Poziv za primerjavo |

## Priporočeni modeli

### Razvoj in testiranje
- **qwen3-0.6b** - Majhen model za začetek, ki deluje na procesorju
- **phi-4-mini** - Uravnotežena kakovost in hitrost
- **qwen2.5-0.5b** - Zelo hiter za klasifikacijo
- **qwen3-1.7b** - Večja možnost iz družine Qwen 3

### Produkcijski scenariji
- **phi-4-mini** - Za splošno rabo
- **qwen2.5-coder-0.5b** - Generiranje kode
- **qwen2.5-7b** - Kakovostni odgovori

## Dokumentacija SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Poiščite pomoč

1. Preverite stanje storitve: `foundry server status`
2. Oglejte si dnevnike: Preverite dnevnike storitve Foundry Local
3. Preverite dokumentacijo SDK: https://github.com/microsoft/Foundry-Local
4. Preglejte vzorčno kodo: vsi vzorčni primeri vsebujejo podrobne docstringe

## Naslednji koraki

1. Po vrsti dokončajte vse seje delavnice
2. Preizkusite različne modele
3. Prilagodite vzorčne primere svojim primerom uporabe

---

**Nazadnje posodobljeno**: 2025-01-08  
**Različica delavnice**: Najnovejša  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->