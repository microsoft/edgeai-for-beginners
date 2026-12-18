# Riešenie problémov s poznámkovými blokmi workshopu

## Obsah

- [Bežné problémy a riešenia](#common-issues-and-solutions)
- [Problémy špecifické pre reláciu 04](#session-04-specific-issues)
- [Problémy špecifické pre reláciu 05](#session-05-specific-issues)
- [Problémy špecifické pre reláciu 06](#session-06-specific-issues)
- [Problémy špecifické pre hardvér](#hardware-specific-issues)
- [Diagnostické príkazy](#diagnostic-commands)
- [Získanie pomoci](#getting-help)

---

## Bežné problémy a riešenia

### 🔴 Nedostatok pamäte CUDA

**Chybové hlásenie:**
```
CUDA failure 2: out of memory
```

**Príčina:** GPU nemá dostatok pamäte VRAM na načítanie modelu.

**Riešenia:**

#### Možnosť 1: Použite varianty pre CPU (Odporúčané)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Možnosť 2: Použite menšie modely na GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Možnosť 3: Uvoľnite pamäť GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Možnosť 4: Zvýšte dostupnú pamäť GPU (ak je to možné)
- Zatvorte karty prehliadača, editory videa alebo iné aplikácie využívajúce GPU
- Znížte vizuálne efekty systému Windows
- Ak máte integrovanú aj dedikovanú GPU, použite dedikovanú

---

### 🔴 APIConnectionError: Chyba pripojenia

**Chybové hlásenie:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Príčina:** Služba Foundry Local nie je spustená alebo nie je dostupná.

**Riešenia:**

#### Krok 1: Skontrolujte stav služby
```bash
foundry server status
```

#### Krok 2: Ak je služba zastavená, spustite ju
```bash
foundry server start
```

#### Krok 3: Overte koncový bod
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Krok 4: Načítajte požadované modely
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Krok 5: Reštartujte jadro poznámkového bloku
Po spustení služby a načítaní modelov reštartujte jadro poznámkového bloku a znova spustite všetky bunky.

---

### 🔴 Model sa nenašiel v katalógu

**Chybové hlásenie:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Príčina:** Model nie je stiahnutý ani načítaný vo Foundry Local.

**Riešenia:**

#### Možnosť 1: Stiahnite a načítajte modely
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

#### Možnosť 2: Použite režim automatického výberu
Upravte CATALOG tak, aby používal základné názvy modelov (bez `-cpu` prípony):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Súprava Foundry Local SDK automaticky vyberie najvhodnejší variant (CPU, GPU alebo NPU) pre váš hardvér.

---

### 🔴 HttpResponseError: 500 – Načítanie modelu zlyhalo

**Chybové hlásenie:**
```
HttpResponseError: 500 - Failed loading model
```

**Príčina:** Súbor modelu je poškodený alebo nekompatibilný s hardvérom.

**Riešenia:**

#### Stiahnite model znova
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Použite iný variant
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Modul sa nenašiel

**Chybové hlásenie:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Príčina:** Balík foundry-local-sdk nie je nainštalovaný.

**Riešenia:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Pomalá prvá požiadavka

**Príznak:** Prvé dokončenie trvá viac ako 30 sekúnd, ďalšie požiadavky sú rýchle.

**Príčina:** Ide o bežné správanie – pri prvej požiadavke služba načítava model do pamäte.

**Riešenia:**

#### Vopred načítajte modely
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Nechajte službu spustenú
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problémy špecifické pre reláciu 04

### Nesprávne nastavenie portu

**Problém:** Poznámkový blok používa zastaraný alebo nesprávny koncový bod.

**Riešenie:**

1. Skontrolujte, ktorý koncový bod používa Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Aktualizujte bunku 10 v poznámkovom bloku:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Reštartujte jadro a znova spustite bunky 6, 8, 10, 12, 16, 20, 22

---

### Nesprávny výber modelu

**Problém:** Poznámkový blok zobrazuje gpt-oss-20b alebo qwen2.5-7b namiesto qwen2.5-1.5b

**Riešenie:**

1. Reštartujte jadro poznámkového bloku (vymaže starý stav premenných)
2. Znova spustite bunku 10 (Nastavte aliasy modelov)
3. Znova spustite bunku 12 (Zobraziť konfiguráciu)
4. **Overenie:** V bunke 12 by sa malo zobrazovať `LLM Model: qwen2.5-1.5b`

---

### Diagnostická bunka zlyhá

**Problém:** V bunke 16 sa zobrazuje „❌ Služba Foundry Local sa nenašla!"

**Riešenie:**

1. Overte, či je služba spustená:
```bash
foundry server status
```

2. Manuálne otestujte koncový bod:
```bash
curl http://localhost:<port>/v1/models
```

3. Ak curl funguje, ale poznámkový blok nie:
   - Reštartujte jadro poznámkového bloku
   - Znova spustite bunky v tomto poradí: 6, 8, 10, 12, 14, 16

4. Ak curl zlyhá:
   - Spustite službu: `foundry server start`
   - Načítajte modely: `foundry run phi-4-mini` a `foundry run qwen2.5-1.5b`

---

### Kontrola pred spustením zlyhá

**Problém:** V bunke 20 sa zobrazujú chyby pripojenia, hoci diagnostika prešla

**Riešenie:**

1. Skontrolujte, či sú modely načítané:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ak modely chýbajú:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Po načítaní modelov znova spustite bunku 20

---

### Porovnanie zlyháva a vracia hodnoty None

**Problém:** Bunka 22 sa dokončí, ale ako latencia zobrazuje hodnotu None

**Riešenie:**

1. Najprv skontrolujte, či kontrola pred spustením prešla (bunka 20)
2. Znova spustite bunku 22 – pri prvej požiadavke sa modely možno potrebujú zahriať
3. Overte, či sú načítané oba modely: `foundry model list`

---

## Problémy špecifické pre reláciu 05

### Agent používa nesprávny model

**Problém:** Agent nepoužíva očakávaný model

**Riešenie:**

Overte konfiguráciu:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Ak modely nie sú správne, reštartujte jadro.

---

### Preplnenie kontextu pamäte

**Problém:** Odpovede agenta sa časom zhoršujú

**Riešenie:** Toto sa už rieši automaticky – agenti si v pamäti ponechávajú iba posledných 6 správ.

---

## Problémy špecifické pre reláciu 06

### Zámena modelov CPU a GPU

**Problém:** Pri použití predvolenej konfigurácie sa zobrazujú chyby CUDA

**Riešenie:** Predvolená konfigurácia teraz používa modely pre CPU. Ak sa zobrazujú chyby CUDA:

1. Overte, či používate predvolený katalóg CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Reštartujte jadro a znova spustite všetky bunky

---

### Rozpoznávanie zámerov nefunguje

**Problém:** Výzvy sa smerujú k nesprávnym modelom

**Riešenie:**

Otestujte rozpoznávanie zámerov:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Ak je potrebné upraviť vzory, aktualizujte RULES.

---

## Problémy špecifické pre hardvér

### GPU NVIDIA

**Skontrolujte stav GPU:**
```bash
nvidia-smi
```

**Bežné problémy:**
- **Zastaraný ovládač**: Aktualizujte ovládače NVIDIA
- **Nesúlad verzie CUDA**: Preinštalujte Foundry Local
- **Fragmentovaná pamäť GPU**: Reštartujte systém

### NPU Qualcomm

**Skontrolujte stav NPU:**
```bash
foundry device info
```

**Bežné problémy:**
- **Ovládače NPU nie sú nainštalované**: Nainštalujte ovládače NPU od spoločnosti Qualcomm
- **Variant NPU nie je dostupný**: Použite variant pre CPU
- **Verzia systému Windows je príliš stará**: Aktualizujte na najnovšiu verziu systému Windows 11

### Systémy používajúce iba CPU

**Odporúčané modely:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Tipy na zvýšenie výkonu:**
- Používajte najmenšie modely
- Znížte max_tokens
- Pri prvej požiadavke počítajte s dlhším čakaním

---

## Diagnostické príkazy

### Skontrolovať všetko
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

### V Pythone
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

## Získanie pomoci

### 1. Skontrolujte denníky
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problémy na GitHube
- Vyhľadajte existujúce problémy: https://github.com/microsoft/Foundry-Local/issues
- Vytvorte nový problém a uveďte:
  - Chybové hlásenie (celé znenie)
  - Výstup príkazu `foundry server status`
  - Výstup príkazu `foundry --version`
  - GPU/informácie o NPU (nvidia-smi a podobne.)
  - Postup na reprodukovanie problému

### 3. Dokumentácia
- **Hlavné úložisko**: https://github.com/microsoft/Foundry-Local
- **Súprava Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referencia CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Riešenie problémov**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Kontrolný zoznam rýchlych riešení

Keď sa niečo pokazí, skúste postupne toto:

- [ ] Skontrolujte, či je služba spustená: `foundry server status`
- [ ] Reštartujte službu: `foundry server stop && foundry server start`
- [ ] Overte, či model existuje: `foundry model list | grep phi-4-mini`
- [ ] Načítajte požadované modely: `foundry run phi-4-mini`
- [ ] Skontrolujte pamäť GPU: `nvidia-smi` (ak používate NVIDIA)
- [ ] Použite základný alias podporujúci CPU, napríklad `qwen3-0.6b`; výber variantu prenechajte katalógu
- [ ] Reštartujte jadro poznámkového bloku
- [ ] Vymažte výstupy poznámkového bloku a znova spustite všetky bunky
- [ ] Preinštalujte SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Reštartujte systém (ako poslednú možnosť)

---

## Tipy na predchádzanie problémom

### Osvedčené postupy

1. **Vždy najskôr skontrolujte službu:**
   ```bash
   foundry server status
   ```

2. **Predvolene používajte varianty pre CPU:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Pred spustením poznámkových blokov vopred načítajte modely:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Nechajte službu spustenú:**
   - Zbytočne nezastavujte/a nespúšťajte službu
   - Medzi reláciami ju nechajte bežať na pozadí

5. **Monitorujte využitie prostriedkov:**
   - Pred spustením skontrolujte pamäť GPU
   - Zatvorte nepotrebné aplikácie využívajúce GPU
   - Správca úloh / nvidia-smi

6. **Pravidelne aktualizujte:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Posledná aktualizácia:** 8. októbra 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->