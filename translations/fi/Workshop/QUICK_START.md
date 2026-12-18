# Workshopin pika-aloitusopas

## Edellytykset

### 1. Asenna Foundry Local

Noudata virallista asennusopasta:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Asenna Python-riippuvuudet

Workshop-hakemistosta:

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

## Workshop-esimerkkien suorittaminen

### Istunto 01: Peruskeskustelu

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Ympäristömuuttujat:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Istunto 02: RAG-putki

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Ympäristömuuttujat:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Istunto 02: RAG-arviointi (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Huomautus**: Edellyttää lisäriippuvuuksien asentamista komennolla `requirements.txt`

### Istunto 03: Suorituskyvyn vertailu

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Ympäristömuuttujat:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Tuloste**: JSON, joka sisältää viiveen, läpimenon ja ensimmäisen tokenin mittarit

### Istunto 04: Mallien vertailu

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Ympäristömuuttujat:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Istunto 05: Moniagenttiorkestrointi

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Ympäristömuuttujat:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Istunto 06: Mallireititin

```bash
cd Workshop/samples
python -m session06.models_router
```

**Testaa reitityslogiikkaa** useilla tarkoitteilla (koodi, tiivistäminen, luokittelu)

### Istunto 06: Putki

```bash
python -m session06.models_pipeline
```

**Monivaiheinen putki** suunnittelulla, suorittamisella ja tarkentamisella

## Komentosarjat

### Vie vertailuraportti

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Tuloste**: Markdown-taulukko ja JSON-mittarit

### Markdown CLI -mallien lint-tarkistus

```bash
python lint_markdown_cli.py --verbose
```

**Tarkoitus**: Tunnistaa vanhentuneet CLI-mallit dokumentaatiosta

## Testaus

### Pikatestit

```bash
cd Workshop
python -m tests.smoke
```

**Testaa**: Keskeisten esimerkkien perustoiminnallisuuden

## Vianmääritys

### Palvelu ei ole käynnissä

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Moduulin tuontivirheet

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Yhteysvirheet

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Mallia ei löydy

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Ympäristömuuttujien viite

### Keskeiset määritykset
| Muuttuja | Oletusarvo | Kuvaus |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Vaihtelee | Käytettävä mallin alias |
| `FOUNDRY_LOCAL_ENDPOINT` | (tyhjä) | Yhdistä olemassa olevaan OpenAI-yhteensopivaan palveluun |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | Valinnainen paikallisen SDK-palvelun sidontaosoite |
| `SHOW_USAGE` | `0` | Näytä tokenien käyttötilastot |
| `RETRY_ON_FAIL` | `1` | Ota uudelleenyrityslogiikka käyttöön |
| `RETRY_BACKOFF` | `1.0` | Alkuperäinen uudelleenyrityksen viive (sekuntia) |

### Istuntokohtaiset
| Muuttuja | Oletusarvo | Kuvaus |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Upotusmalli |
| `RAG_QUESTION` | Katso esimerkki | RAG-testikysymys |
| `BENCH_MODELS` | Vaihtelee | Pilkulla erotetut mallit |
| `BENCH_ROUNDS` | `3` | Vertailukierrosten määrä |
| `BENCH_PROMPT` | Katso esimerkki | Vertailukehote |
| `BENCH_STREAM` | `0` | Mittaa ensimmäisen tokenin viive |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Ensisijaisen agentin malli |
| `AGENT_MODEL_EDITOR` | Ensisijainen | Muokkaaja-agentin malli |
| `SLM_ALIAS` | `qwen3-0.6b` | Pieni kielimalli |
| `LLM_ALIAS` | `qwen2.5-7b` | Suuri kielimalli |
| `COMPARE_PROMPT` | Katso esimerkki | Vertailukehote |

## Suositellut mallit

### Kehitys ja testaus
- **qwen3-0.6b** - Pieni, suorittimeen soveltuva lähtökohta
- **phi-4-mini** - Tasapainoinen laatu ja nopeus
- **qwen2.5-0.5b** - Erittäin nopea luokitteluun
- **qwen3-1.7b** - Suurempi Qwen 3 -vaihtoehto

### Tuotantokäyttötilanteet
- **phi-4-mini** - Yleiskäyttöinen
- **qwen2.5-coder-0.5b** - Koodin generointi
- **qwen2.5-7b** - Laadukkaat vastaukset

## SDK-dokumentaatio

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Ohjeiden saaminen

1. Tarkista palvelun tila: `foundry server status`
2. Tarkastele lokeja: Tarkista Foundry Local -palvelun lokit
3. Tarkista SDK-dokumentaatio: https://github.com/microsoft/Foundry-Local
4. Tutustu esimerkkikoodiin: Kaikissa esimerkeissä on yksityiskohtaiset docstring-kommentit

## Seuraavat vaiheet

1. Suorita kaikki Workshop-istunnot järjestyksessä
2. Kokeile eri malleja
3. Muokkaa esimerkkejä käyttötapauksiisi sopiviksi

---

**Päivitetty viimeksi**: 2025-01-08  
**Workshop-versio**: Uusin  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->