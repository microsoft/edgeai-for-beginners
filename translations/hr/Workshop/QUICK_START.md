# Kratki vodič za radionicu

## Preduvjeti

### 1. Instalirajte Foundry Local

Slijedite službeni vodič za instalaciju:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalirajte Pythonove ovisnosti

U direktoriju Workshop:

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

## Pokretanje primjera s radionice

### Sesija 01: Osnovni razgovor

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Varijable okruženja:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesija 02: RAG cjevovod

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Varijable okruženja:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesija 02: Evaluacija RAG-a (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Napomena**: Zahtijeva instalaciju dodatnih ovisnosti putem `requirements.txt`

### Sesija 03: Usporedno testiranje

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Varijable okruženja:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Izlaz**: JSON s mjernim podacima o latenciji, propusnosti i vremenu do prvog tokena

### Sesija 04: Usporedba modela

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Varijable okruženja:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesija 05: Orkestracija više agenata

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Varijable okruženja:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesija 06: Usmjerivač modela

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testira logiku usmjeravanja** s više namjera (kod, sažimanje, klasifikacija)

### Sesija 06: Cjevovod

```bash
python -m session06.models_pipeline
```

**Složen cjevovod u više koraka** s planiranjem, izvršavanjem i doradom

## Skripte

### Izvoz izvješća o usporednom testiranju

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Izlaz**: Markdown tablica i JSON s mjernim podacima

### Obrasci CLI-ja za provjeru Markdowna

```bash
python lint_markdown_cli.py --verbose
```

**Svrha**: Otkriva zastarjele obrasce CLI-ja u dokumentaciji

## Testiranje

### Brzi testovi

```bash
cd Workshop
python -m tests.smoke
```

**Testira**: osnovnu funkcionalnost ključnih primjera

## Rješavanje problema

### Usluga nije pokrenuta

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Pogreške pri uvozu modula

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Pogreške povezivanja

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model nije pronađen

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referenca varijabli okruženja

### Osnovna konfiguracija
| Varijabla | Zadana vrijednost | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Razlikuje se | Alias modela koji se upotrebljava |
| `FOUNDRY_LOCAL_ENDPOINT` | (prazno) | Povezivanje s postojećom uslugom kompatibilnom s OpenAI-jem |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Neobavezni URL za povezivanje lokalne SDK usluge |
| `SHOW_USAGE` | `0` | Prikaz statistike o upotrebi tokena |
| `RETRY_ON_FAIL` | `1` | Omogućivanje logike ponovnog pokušaja |
| `RETRY_BACKOFF` | `1.0` | Početna odgoda ponovnog pokušaja (sekundi) |

### Postavke specifične za sesiju
| Varijabla | Zadana vrijednost | Opis |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model za ugradnje |
| `RAG_QUESTION` | Pogledajte primjer | Pitanje za RAG test |
| `BENCH_MODELS` | Razlikuje se | Modeli odvojeni zarezima |
| `BENCH_ROUNDS` | `3` | Iteracije usporednog testiranja |
| `BENCH_PROMPT` | Pogledajte primjer | Upit za usporedno testiranje |
| `BENCH_STREAM` | `0` | Mjerenje latencije do prvog tokena |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model glavnog agenta |
| `AGENT_MODEL_EDITOR` | Glavni | Model agenta za uređivanje |
| `SLM_ALIAS` | `qwen3-0.6b` | Mali jezični model |
| `LLM_ALIAS` | `qwen2.5-7b` | Veliki jezični model |
| `COMPARE_PROMPT` | Pogledajte primjer | Upit za usporedbu |

## Preporučeni modeli

### Razvoj i testiranje
- **qwen3-0.6b** - Polazna točka za male modele koji rade na procesoru
- **phi-4-mini** - Uravnotežena kvaliteta i brzina
- **qwen2.5-0.5b** - Vrlo brz za klasifikaciju
- **qwen3-1.7b** - Veći model iz serije Qwen 3

### Produkcijski scenariji
- **phi-4-mini** - Opće namjene
- **qwen2.5-coder-0.5b** - Generiranje koda
- **qwen2.5-7b** - Odgovori visoke kvalitete

## Dokumentacija SDK-a

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Zatražite pomoć

1. Provjerite status usluge: `foundry server status`
2. Pregledajte zapisnike: provjerite zapisnike usluge Foundry Local
3. Provjerite dokumentaciju SDK-a: https://github.com/microsoft/Foundry-Local
4. Pregledajte ogledni kod: svi primjeri sadrže detaljne docstringove

## Sljedeći koraci

1. Prođite sve sesije radionice redom
2. Isprobajte različite modele
3. Prilagodite primjere svojim slučajevima upotrebe

---

**Posljednje ažuriranje**: 2025-01-08  
**Verzija radionice**: Najnovija  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->