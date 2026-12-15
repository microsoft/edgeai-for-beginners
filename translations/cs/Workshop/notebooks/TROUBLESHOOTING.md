# Sešity Workshopu – průvodce řešením problémů

## Obsah

- [Běžné problémy a jejich řešení](#common-issues-and-solutions)
- [Specifické problémy lekce 04](#session-04-specific-issues)
- [Specifické problémy lekce 05](#session-05-specific-issues)
- [Specifické problémy lekce 06](#session-06-specific-issues)
- [Problémy specifické pro hardware](#hardware-specific-issues)
- [Diagnostické příkazy](#diagnostic-commands)
- [Kde získat pomoc](#getting-help)

---

## Běžné problémy a jejich řešení

### 🔴 Nedostatek paměti CUDA

**Chybová zpráva:**
```
CUDA failure 2: out of memory
```

**Příčina:** GPU nemá dostatek VRAM k načtení modelu.

**Řešení:**

#### Možnost 1: Použijte varianty pro CPU (Doporučeno)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Možnost 2: Použijte menší modely na GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Možnost 3: Uvolněte paměť GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Možnost 4: Zvyšte paměť GPU (pokud je to možné)
- Zavřete karty prohlížeče, editory videa a další aplikace využívající GPU
- Omezte vizuální efekty Windows
- Použijte dedikované GPU, pokud máte integrovanou i dedikovanou grafickou kartu

---

### 🔴 APIConnectionError: Chyba připojení

**Chybová zpráva:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Příčina:** Služba Foundry Local není spuštěná nebo není dostupná.

**Řešení:**

#### Krok 1: Zkontrolujte stav služby
```bash
foundry server status
```

#### Krok 2: Spusťte zastavenou službu
```bash
foundry server start
```

#### Krok 3: Ověřte koncový bod
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Krok 4: Načtěte požadované modely
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Krok 5: Restartujte jádro notebooku
Po spuštění služby a načtení modelů restartujte jádro notebooku a znovu spusťte všechny buňky.

---

### 🔴 Model nebyl nalezen v katalogu

**Chybová zpráva:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Příčina:** Model není stažený ani načtený ve Foundry Local.

**Řešení:**

#### Možnost 1: Stáhněte a načtěte modely
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Možnost 2: Použijte režim automatického výběru
Upravte CATALOG tak, aby používal názvy základních modelů (bez `-cpu` přípony):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Foundry Local SDK automaticky vybere nejvhodnější variantu (CPU, GPU nebo NPU) pro váš hardware.

---

### 🔴 HttpResponseError: 500 – Načtení modelu se nezdařilo

**Chybová zpráva:**
```
HttpResponseError: 500 - Failed loading model
```

**Příčina:** Soubor modelu je poškozený nebo nekompatibilní s hardwarem.

**Řešení:**

#### Stáhněte model znovu
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Použijte jinou variantu
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Modul nebyl nalezen

**Chybová zpráva:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Příčina:** Balíček foundry-local-sdk není nainstalovaný.

**Řešení:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Pomalý první požadavek

**Příznak:** První dokončení trvá déle než 30 sekund, další požadavky jsou rychlé.

**Příčina:** Jde o běžné chování – při prvním požadavku služba načítá model do paměti.

**Řešení:**

#### Předem načtěte modely
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Nechte službu spuštěnou
```bash
# Start service manually and leave it running
foundry server start
```

---

## Specifické problémy lekce 04

### Nesprávné nastavení portu

**Problém:** Notebook používá zastaralý nebo nesprávný koncový bod.

**Řešení:**

1. Zjistěte, který koncový bod Foundry Local používá:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Upravte buňku 10 v notebooku:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Restartujte jádro a znovu spusťte buňky 6, 8, 10, 12, 16, 20, 22

---

### Nesprávný výběr modelu

**Problém:** Notebook zobrazuje gpt-oss-20b nebo qwen2.5-7b místo qwen2.5-1.5b

**Řešení:**

1. Restartujte jádro notebooku (vymaže starý stav proměnných)
2. Spusťte znovu buňku 10 (Nastavte aliasy modelů)
3. Spusťte znovu buňku 12 (Zobrazte konfiguraci)
4. **Ověřte:** buňka 12 by měla zobrazit `LLM Model: qwen2.5-1.5b`

---

### Diagnostická buňka selhává

**Problém:** Buňka 16 zobrazuje „❌ Služba Foundry Local nebyla nalezena!"

**Řešení:**

1. Ověřte, zda je služba spuštěná:
```bash
foundry server status
```

2. Ručně otestujte koncový bod:
```bash
curl http://localhost:<port>/v1/models
```

3. Pokud curl funguje, ale notebook ne:
   - Restartujte jádro notebooku
   - Spusťte buňky znovu v tomto pořadí: 6, 8, 10, 12, 14, 16

4. Pokud curl selže:
   - Spusťte službu: `foundry server start`
   - Načtěte modely: `foundry run phi-4-mini` a `foundry run qwen2.5-1.5b`

---

### Kontrola před spuštěním selhává

**Problém:** Buňka 20 zobrazuje chyby připojení, přestože diagnostika proběhla úspěšně

**Řešení:**

1. Zkontrolujte, zda jsou modely načtené:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Pokud modely chybí:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Po načtení modelů spusťte znovu buňku 20

---

### Porovnání selhává a vrací hodnoty None

**Problém:** Buňka 22 se dokončí, ale jako latenci zobrazuje None

**Řešení:**

1. Nejprve ověřte, že kontrola před spuštěním proběhla úspěšně (buňka 20)
2. Spusťte znovu buňku 22 – při prvním požadavku se modely možná musí zahřát
3. Ověřte, zda jsou načtené oba modely: `foundry model list`

---

## Specifické problémy lekce 05

### Agent používá nesprávný model

**Problém:** Agent nepoužívá očekávaný model

**Řešení:**

Ověřte konfiguraci:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Pokud jsou modely nesprávné, restartujte jádro.

---

### Přetečení kontextu paměti

**Problém:** Odpovědi agenta se postupem času zhoršují

**Řešení:** Toto se již řeší automaticky – agenti si v paměti ponechávají pouze posledních 6 zpráv.

---

## Specifické problémy lekce 06

### Záměna modelu pro CPU a GPU

**Problém:** Při použití výchozí konfigurace dochází k chybám CUDA

**Řešení:** Výchozí konfigurace nyní používá modely pro CPU. Pokud se zobrazují chyby CUDA:

1. Ověřte, že používáte výchozí katalog pro CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Restartujte jádro a znovu spusťte všechny buňky

---

### Rozpoznávání záměru nefunguje

**Problém:** Výzvy se směrují k nesprávným modelům

**Řešení:**

Otestujte rozpoznávání záměru:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Pokud je potřeba upravit vzory, aktualizujte RULES.

---

## Problémy specifické pro hardware

### GPU NVIDIA

**Kontrola stavu GPU:**
```bash
nvidia-smi
```

**Běžné problémy:**
- **Zastaralý ovladač**: Aktualizujte ovladače NVIDIA
- **Neshoda verze CUDA**: Přeinstalujte Foundry Local
- **Fragmentovaná paměť GPU**: Restartujte systém

### NPU Qualcomm

**Kontrola stavu NPU:**
```bash
foundry device info
```

**Běžné problémy:**
- **Ovladače NPU nejsou nainstalované**: Nainstalujte ovladače NPU Qualcomm
- **Varianta NPU není k dispozici**: Použijte variantu pro CPU
- **Verze Windows je příliš stará**: Aktualizujte Windows 11 na nejnovější verzi

### Systémy pouze s CPU

**Doporučené modely:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Tipy pro výkon:**
- Používejte nejmenší modely
- Snižte max_tokens
- Při prvním požadavku počítejte s delší dobou čekání

---

## Diagnostické příkazy

### Zkontrolujte vše
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### V Pythonu
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Kde získat pomoc

### 1. Zkontrolujte protokoly
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problémy na GitHubu
- Vyhledejte existující problémy: https://github.com/microsoft/Foundry-Local/issues
- Vytvořte nový problém a uveďte:
  - Chybovou zprávu (celý text)
  - Výstup příkazu `foundry server status`
  - Výstup příkazu `foundry --version`
  - informace o GPU/NPU (například nvidia-smi.)
  - Postup k reprodukci problému

### 3. Dokumentace
- **Hlavní úložiště**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referenční příručka CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Řešení problémů**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Kontrolní seznam rychlých oprav

Když se něco pokazí, zkuste postupně následující kroky:

- [ ] Zkontrolujte, zda je služba spuštěná: `foundry server status`
- [ ] Restartujte službu: `foundry server stop && foundry server start`
- [ ] Ověřte, zda model existuje: `foundry model list | grep phi-4-mini`
- [ ] Načtěte požadované modely: `foundry run phi-4-mini`
- [ ] Zkontrolujte paměť GPU: `nvidia-smi` (pokud používáte NVIDIA)
- [ ] Použijte základní alias podporující CPU, například `qwen3-0.6b`; katalog vybere variantu
- [ ] Restartujte jádro notebooku
- [ ] Vymažte výstupy notebooku a znovu spusťte všechny buňky
- [ ] Přeinstalujte SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Restartujte systém (jako poslední možnost)

---

## Tipy, jak problémům předcházet

### Osvědčené postupy

1. **Vždy nejprve zkontrolujte službu:**
   ```bash
   foundry server status
   ```

2. **Ve výchozím nastavení používejte varianty pro CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Před spuštěním notebooků modely předem načtěte:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Nechte službu spuštěnou:**
   - Zbytečně/nezastavujte ani nespouštějte službu
   - Mezi jednotlivými relacemi ji nechte běžet na pozadí

5. **Sledujte využití prostředků:**
   - Před spuštěním zkontrolujte paměť GPU
   - Zavřete nepotřebné aplikace využívající GPU
   - Použijte Správce úloh / nvidia-smi

6. **Pravidelně aktualizujte:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Naposledy aktualizováno:** 8. října 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->