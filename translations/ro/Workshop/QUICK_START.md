# Ghid de pornire rapidă pentru atelier

## Cerințe preliminare

### 1. Instalați Foundry Local

Urmați ghidul oficial de instalare:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalați dependențele Python

Din directorul Workshop:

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

## Rularea exemplelor din atelier

### Sesiunea 01: Chat de bază

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Variabile de mediu:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesiunea 02: Flux RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Variabile de mediu:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesiunea 02: Evaluarea RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Notă**: Necesită dependențe suplimentare instalate prin `requirements.txt`

### Sesiunea 03: Evaluare comparativă

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Variabile de mediu:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Rezultat**: JSON cu valori pentru latență, debit și timpul până la primul token

### Sesiunea 04: Compararea modelelor

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Variabile de mediu:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesiunea 05: Orchestrarea mai multor agenți

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Variabile de mediu:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesiunea 06: Router de modele

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testează logica de rutare** cu mai multe intenții (cod, rezumare, clasificare)

### Sesiunea 06: Flux de procesare

```bash
python -m session06.models_pipeline
```

**Flux complex de procesare în mai mulți pași** cu planificare, execuție și rafinare

## Scripturi

### Exportarea raportului de evaluare comparativă

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Rezultat**: Tabel Markdown + valori JSON

### Modele CLI pentru verificarea sintaxei Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Scop**: Detectează modele CLI învechite în documentație

## Testare

### Teste de verificare rapidă

```bash
cd Workshop
python -m tests.smoke
```

**Testează**: Funcționalitatea de bază a exemplelor cheie

## Depanare

### Serviciul nu rulează

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Erori la importul modulelor

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Erori de conexiune

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modelul nu a fost găsit

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referința variabilelor de mediu

### Configurația de bază
| Variabilă | Valoare implicită | Descriere |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Variază | Aliasul modelului de utilizat |
| `FOUNDRY_LOCAL_ENDPOINT` | (gol) | Conectare la un serviciu OpenAI compatibil existent |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opțional de asociere a serviciului SDK local |
| `SHOW_USAGE` | `0` | Afișează statistici privind utilizarea tokenurilor |
| `RETRY_ON_FAIL` | `1` | Activează logica de reîncercare |
| `RETRY_BACKOFF` | `1.0` | Întârzierea inițială dintre reîncercări (secunde) |

### Specifice sesiunii
| Variabilă | Valoare implicită | Descriere |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model de încorporare |
| `RAG_QUESTION` | Consultați exemplul | Întrebare de testare RAG |
| `BENCH_MODELS` | Variază | Modele separate prin virgulă |
| `BENCH_ROUNDS` | `3` | Iterații de evaluare comparativă |
| `BENCH_PROMPT` | Consultați exemplul | Prompt de evaluare comparativă |
| `BENCH_STREAM` | `0` | Măsoară latența până la primul token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelul agentului principal |
| `AGENT_MODEL_EDITOR` | Principal | Modelul agentului editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Model lingvistic mic |
| `LLM_ALIAS` | `qwen2.5-7b` | Model lingvistic mare |
| `COMPARE_PROMPT` | Consultați exemplul | Prompt de comparație |

## Modele recomandate

### Dezvoltare și testare
- **qwen3-0.6b** - Punct de pornire modest, compatibil cu CPU
- **phi-4-mini** - Echilibru între calitate și viteză
- **qwen2.5-0.5b** - Foarte rapid pentru clasificare
- **qwen3-1.7b** - Opțiune Qwen 3 mai mare

### Scenarii de producție
- **phi-4-mini** - De uz general
- **qwen2.5-coder-0.5b** - Generare de cod
- **qwen2.5-7b** - Răspunsuri de înaltă calitate

## Documentația SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Obținerea ajutorului

1. Verificați starea serviciului: `foundry server status`
2. Vizualizați jurnalele: verificați jurnalele serviciului Foundry Local
3. Consultați documentația SDK: https://github.com/microsoft/Foundry-Local
4. Examinați codul exemplificativ: toate exemplele au docstring-uri detaliate

## Pașii următori

1. Parcurgeți toate sesiunile atelierului în ordine
2. Experimentați cu diferite modele
3. Modificați exemplele pentru cazurile dvs. de utilizare

---

**Ultima actualizare**: 2025-01-08  
**Versiunea atelierului**: Cea mai recentă  
**SDK**: SDK-ul Python Foundry Local 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->