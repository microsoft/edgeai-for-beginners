# Työpajan esimerkit – pikaopas

**Viimeksi päivitetty**: 8. lokakuuta 2025

---

## 🚀 Pika-aloitus

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Esimerkkien yleiskatsaus

| Istunto | Esimerkki | Tarkoitus | Aika |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Peruskeskustelu + suoratoisto | ~30 s |
| 02 | `rag_pipeline.py` | RAG upotuksilla | ~45 s |
| 02 | `rag_eval_ragas.py` | RAG-arviointi | ~60 s |
| 03 | `benchmark_oss_models.py` | Mallien vertailutestaus | ~2 min |
| 04 | `model_compare.py` | SLM vs. LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Moniagenttijärjestelmä | ~60 s |
| 06 | `models_router.py` | Aikomusten reititys | ~45 s |
| 06 | `models_pipeline.py` | Monivaiheinen putki | ~60 s |

---

## 🛠️ Ympäristömuuttujat

### Olennaiset
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Istuntokohtaiset
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Validointi ja testaus

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Vianmääritys

### Yhteysvirhe
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Tuontivirhe
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Mallia ei löydy
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Hidas suorituskyky
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Yleiset toimintamallit

### Peruskeskustelu
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Hae asiakas
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Virheenkäsittely
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Suoratoisto
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Mallin valinta

| Malli | Koko | Sopii parhaiten | Nopeus |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Nopea luokittelu | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Nopea koodin generointi | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Luova kirjoittaminen | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Koodi, refaktorointi | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Yleiskäyttö, tiivistelmät | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Yleiskäyttö, tiivistelmät | ⚡⚡ |
| `qwen2.5-7b` | 7B | Monimutkainen päättely | ⚡ |

---

## 🔗 Resurssit

- **SDK-dokumentaatio**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Pikaopas**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Vinkkejä

1. **Tallenna asiakasoliot välimuistiin**: `workshop_utils` tallentaa sen puolestasi välimuistiin
2. **Käytä pienempiä malleja**: Aloita mallilla `qwen3-0.6b` testausta varten
3. **Ota käyttötilastot käyttöön**: Aseta `SHOW_USAGE=1` tokenien käytön seuraamiseksi
4. **Eräkäsittely**: Käsittele useita kehotteita peräkkäin
5. **Pienempi max_tokens**: Vähentää viivettä nopeissa vastauksissa

---

## 🎯 Esimerkkityönkulut

### Testaa kaikki
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Vertaile malleja
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### RAG-putki
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Moniagenttijärjestelmä
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Pika-apu**: Suorita mikä tahansa esimerkki komennolla `--help` hakemistosta `samples` tai tarkista docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Kaikki esimerkit päivitetty lokakuussa 2025 Foundry Local SDK:n parhaiden käytäntöjen mukaisiksi** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->