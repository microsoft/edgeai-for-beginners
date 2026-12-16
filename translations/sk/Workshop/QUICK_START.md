# Stručný sprievodca workshopom

## Predpoklady

### 1. Nainštalujte Foundry Local

Postupujte podľa oficiálneho návodu na inštaláciu:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Nainštalujte závislosti Pythonu

V adresári Workshop:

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

## Spustenie ukážok z workshopu

### Relácia 01: Základný chat

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Premenné prostredia:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Relácia 02: RAG pipeline

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Premenné prostredia:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Relácia 02: Vyhodnotenie RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Poznámka**: Vyžaduje dodatočné závislosti nainštalované pomocou `requirements.txt`

### Relácia 03: Porovnávanie výkonu

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Premenné prostredia:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Výstup**: JSON s metrikami latencie, priepustnosti a času do prvého tokenu

### Relácia 04: Porovnanie modelov

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Premenné prostredia:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Relácia 05: Orchestrácia viacerých agentov

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Premenné prostredia:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Relácia 06: Smerovač modelov

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testuje logiku smerovania** s viacerými zámermi (kód, sumarizácia, klasifikácia)

### Relácia 06: Pipeline

```bash
python -m session06.models_pipeline
```

**Komplexná viacstupňová pipeline** s plánovaním, vykonávaním a dolaďovaním

## Skripty

### Exportovať správu o porovnávaní výkonu

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Výstup**: Tabuľka v Markdown formáte + metriky JSON

### Kontrola vzorov CLI v Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Účel**: Zisťuje zastarané vzory CLI v dokumentácii

## Testovanie

### Základné testy

```bash
cd Workshop
python -m tests.smoke
```

**Testuje**: základné funkcie kľúčových ukážok

## Riešenie problémov

### Služba nie je spustená

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Chyby pri importe modulov

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Chyby pripojenia

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Model sa nenašiel

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referenčný prehľad premenných prostredia

### Základná konfigurácia
| Premenná | Predvolená hodnota | Opis |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Líši sa | Alias modelu, ktorý sa má použiť |
| `FOUNDRY_LOCAL_ENDPOINT` | (prázdne) | Pripojí sa k existujúcej službe kompatibilnej s OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Voliteľná adresa URL lokálnej služby SDK |
| `SHOW_USAGE` | `0` | Zobraziť štatistiky využitia tokenov |
| `RETRY_ON_FAIL` | `1` | Povoliť logiku opakovania pokusov |
| `RETRY_BACKOFF` | `1.0` | Počiatočné oneskorenie pred opakovaním pokusu (sekundy) |

### Špecifické pre reláciu
| Premenná | Predvolená hodnota | Opis |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Model vkladania |
| `RAG_QUESTION` | Pozrite si ukážku | Testovacia otázka pre RAG |
| `BENCH_MODELS` | Líši sa | Modely oddelené čiarkami |
| `BENCH_ROUNDS` | `3` | Počet iterácií porovnávania výkonu |
| `BENCH_PROMPT` | Pozrite si ukážku | Výzva na porovnávanie výkonu |
| `BENCH_STREAM` | `0` | Zmerať latenciu do prvého tokenu |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Model primárneho agenta |
| `AGENT_MODEL_EDITOR` | Primárny | Model agenta editora |
| `SLM_ALIAS` | `qwen3-0.6b` | Malý jazykový model |
| `LLM_ALIAS` | `qwen2.5-7b` | Veľký jazykový model |
| `COMPARE_PROMPT` | Pozrite si ukážku | Výzva na porovnanie |

## Odporúčané modely

### Vývoj a testovanie
- **qwen3-0.6b** - Vhodný malý model na začiatok, schopný fungovať na CPU
- **phi-4-mini** - Vyvážený pomer kvality a rýchlosti
- **qwen2.5-0.5b** - Veľmi rýchly pri klasifikácii
- **qwen3-1.7b** - Väčší model z rodiny Qwen 3

### Produkčné scenáre
- **phi-4-mini** - Na všeobecné použitie
- **qwen2.5-coder-0.5b** - Generovanie kódu
- **qwen2.5-7b** - Kvalitné odpovede

## Dokumentácia SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Získanie pomoci

1. Skontrolujte stav služby: `foundry server status`
2. Zobrazenie protokolov: Skontrolujte protokoly služby Foundry Local
3. Skontrolujte dokumentáciu SDK: https://github.com/microsoft/Foundry-Local
4. Prezrite si ukážkový kód: Všetky ukážky obsahujú podrobné docstringy

## Ďalšie kroky

1. Postupne dokončite všetky relácie workshopu
2. Experimentujte s rôznymi modelmi
3. Upravte ukážky podľa svojich prípadov použitia

---

**Posledná aktualizácia**: 2025-01-08  
**Verzia workshopu**: Najnovšia  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->