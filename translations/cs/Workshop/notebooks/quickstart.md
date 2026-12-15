# Sešity workshopu – stručný průvodce

## Obsah

- [Předpoklady](#prerequisites)
- [Počáteční nastavení](#initial-setup)
- [Lekce 04: Porovnání modelů](#session-04-model-comparison)
- [Lekce 05: Orchestrátor s více agenty](#session-05-multi-agent-orchestrator)
- [Lekce 06: Směrování modelů podle záměru](#session-06-intent-based-model-routing)
- [Proměnné prostředí](#environment-variables)
- [Běžné příkazy](#common-commands)

---

## Předpoklady

### 1. Instalace Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Ověření instalace:**
```bash
foundry --version
```

### 2. Instalace závislostí Pythonu

```bash
cd Workshop
pip install -r requirements.txt
```

Nebo nainstalujte jednotlivé balíčky:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Počáteční nastavení

### Spuštění služby Foundry Local

**Nutné před spuštěním jakéhokoli sešitu:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Očekávaný výstup:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Stažení a načtení modelů

Sešity ve výchozím nastavení používají tyto modely:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Ověření nastavení

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Lekce 04: Porovnání modelů

### Účel
Porovnejte výkon malých jazykových modelů (SLM) a velkých jazykových modelů (LLM.).

### Rychlé nastavení

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Spuštění sešitu

1. **Otevřete** `session04_model_compare.ipynb` ve VS Code nebo Jupyteru
2. **Restartujte jádro** (Jádro → Restartovat jádro)
3. **Spusťte všechny buňky** v daném pořadí

### Klíčová konfigurace

**Výchozí modely:**
- **SLM:** `phi-4-mini` (~4 GB RAM, rychlejší)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, optimalizovaný pro paměť)

**Proměnné prostředí (volitelné):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Očekávaný výstup

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Přizpůsobení

**Použijte jiné modely:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Vlastní prompt:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Kontrolní seznam ověření

- [ ] Buňka 12 zobrazuje správné modely (phi-4-mini, qwen2.5-1.5b)
- [ ] Buňka 12 zobrazuje správný koncový bod (port <port>)
- [ ] Diagnostika v buňce 16 proběhne úspěšně (✅ Služba je spuštěná)
- [ ] Předběžná kontrola v buňce 20 proběhne úspěšně (oba modely jsou v pořádku)
- [ ] Porovnání v buňce 22 se dokončí a zobrazí hodnoty latence
- [ ] Ověření v buňce 24 zobrazí 🎉 VŠECHNY KONTROLY PROBĚHLY ÚSPĚŠNĚ!

### Odhad času
- **První spuštění:** 5–10 minut (včetně stahování modelů)
- **Další spuštění:** 1–2 minuty

---

## Lekce 05: Orchestrátor s více agenty

### Účel
Předveďte spolupráci více agentů pomocí Foundry Local SDK – agenti spolupracují na vytváření propracovanějších výstupů.

### Rychlé nastavení

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Spuštění sešitu

1. **Otevřete** `session05_agents_orchestrator.ipynb`
2. **Restartujte jádro**
3. **Spusťte všechny buňky** v daném pořadí

### Klíčová konfigurace

**Výchozí nastavení (Stejný model pro oba agenty):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Pokročilé nastavení (Různé modely):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architektura

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Očekávaný výstup

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Rozšíření

**Přidejte další agenty:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Dávkové testování:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Odhad času
- **První spuštění:** 3–5 minut
- **Další spuštění:** 1–2 minuty na otázku

---

## Lekce 06: Směrování modelů podle záměru

### Účel
Inteligentně směrujte prompty ke specializovaným modelům podle rozpoznaného záměru.

### Rychlé nastavení

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Poznámka:** Lekce 06 ve výchozím nastavení používá modely CPU kvůli maximální kompatibilitě.

### Spuštění sešitu

1. **Otevřete** `session06_models_router.ipynb`
2. **Restartujte jádro**
3. **Spusťte všechny buňky** v daném pořadí

### Klíčová konfigurace

**Výchozí katalog (Modely CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativa (Modely GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Rozpoznávání záměru

Směrovač používá regulární výrazy k rozpoznávání záměru:

| Záměr | Příklady vzorů | Směrováno na |
|--------|-----------------|-----------|
| `code` | „refactor“, „implement function“ | phi-3.5-mini |
| `classification` | „categorize“, „classify this“ | qwen2.5-0.5b |
| `summarize` | „summarize“, „tl;dr“ | qwen3-0.6b |
| `general` | Vše ostatní | qwen3-0.6b |

### Očekávaný výstup

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Přizpůsobení

**Přidání vlastního záměru:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Povolení sledování tokenů:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Přechod na modely GPU

Pokud máte alespoň 8 GB VRAM:

1. V **buňce #6**, zakomentujte katalog CPU
2. Odkomentujte katalog GPU
3. Načtěte modely GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Restartujte jádro a znovu spusťte sešit

### Odhad času
- **První spuštění:** 5–10 minut (načítání modelů)
- **Další spuštění:** 30–60 sekund na test

---

## Proměnné prostředí

### Globální konfigurace

Nastavte před spuštěním Jupyteru/VS Code:

**Windows (Příkazový řádek):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Konfigurace v sešitu

Nastavte na začátku libovolného sešitu:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Běžné příkazy

### Správa služby

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Správa modelů

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Testování koncových bodů

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Diagnostické příkazy

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Doporučené postupy

### Před spuštěním jakéhokoli sešitu

1. **Zkontrolujte, zda je služba spuštěná:**
   ```bash
   foundry server status
   ```

2. **Ověřte, zda jsou modely načtené:**
   ```bash
   foundry model list
   ```

3. **Restartujte jádro sešitu** pokud jej spouštíte znovu

4. **Vymažte všechny výstupy** pro čisté spuštění

### Správa prostředků

1. **Ve výchozím nastavení používejte modely CPU** kvůli kompatibilitě
2. **Přejděte na modely GPU** pouze pokud máte alespoň 8 GB VRAM
3. **Zavřete ostatní aplikace využívající GPU** před spuštěním
4. **Nechte službu spuštěnou** mezi jednotlivými sešity
5. **Sledujte využití prostředků** ve Správci úloh / nvidia-smi

### Řešení potíží

1. **Vždy nejprve zkontrolujte službu** a teprve potom hledejte chyby v kódu
2. **Restartujte jádro** pokud se zobrazuje zastaralá konfigurace
3. **Znovu spusťte diagnostické buňky** po každé změně
4. **Zkontrolujte názvy modelů** zda odpovídají načteným modelům
5. **Ověřte port koncového bodu** zda odpovídá stavu služby

---

## Stručný přehled: aliasy modelů

### Běžné modely

| Alias | Velikost | Vhodné použití | RAM/VRAM | Varianty |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Obecná konverzace, shrnování | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generování kódu, refaktoring | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Obecné úlohy, efektivní provoz | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rychlý, nenáročný na prostředky | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Klasifikace, minimální nároky na prostředky | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Názvy variant

- **Základní název** (např. `phi-4-mini`): Automaticky vybere nejvhodnější variantu pro váš hardware
- **`-cpu`**: Optimalizováno pro CPU, funguje všude
- **`-cuda-gpu`**: Optimalizováno pro GPU NVIDIA, vyžaduje alespoň 8 GB VRAM
- **`-npu`**: Optimalizováno pro NPU Qualcomm, vyžaduje ovladače NPU

**Doporučení:** Používejte základní názvy (bez přípony) a nechte Foundry Local automaticky vybrat nejvhodnější variantu.

---

## Známky úspěšného nastavení

Vše je připraveno, když vidíte:

✅ `foundry server status` zobrazuje stav „running“
✅ `foundry model list` zobrazuje požadované modely
✅ Služba je dostupná na správném koncovém bodě
✅ Kontrola stavu vrací 200 OK
✅ Diagnostické buňky sešitu proběhnou úspěšně
✅ Ve výstupu nejsou žádné chyby připojení

---

## Kde hledat pomoc

### Dokumentace
- **Hlavní repozitář**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referenční příručka CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Řešení potíží**: Viz `troubleshooting.md` v tomto adresáři

### Problémy na GitHubu
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Poslední aktualizace:** 8. října 2025
**Verze:** Sešity workshopu 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->