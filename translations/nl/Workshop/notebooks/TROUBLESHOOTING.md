# Workshopnotebooks - Gids voor probleemoplossing

## Inhoudsopgave

- [Veelvoorkomende problemen en oplossingen](#common-issues-and-solutions)
- [Specifieke problemen in sessie 04](#session-04-specific-issues)
- [Specifieke problemen in sessie 05](#session-05-specific-issues)
- [Specifieke problemen in sessie 06](#session-06-specific-issues)
- [Hardwaregerelateerde problemen](#hardware-specific-issues)
- [Diagnostische opdrachten](#diagnostic-commands)
- [Hulp krijgen](#getting-help)

---

## Veelvoorkomende problemen en oplossingen

### 🔴 Onvoldoende CUDA-geheugen

**Foutmelding:**
```
CUDA failure 2: out of memory
```

**Oorzaak:** De GPU heeft onvoldoende VRAM om het model te laden.

**Oplossingen:**

#### Optie 1: CPU-varianten gebruiken (Aanbevolen)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Optie 2: Kleinere modellen op de GPU gebruiken
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Optie 3: GPU-geheugen vrijmaken
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Optie 4: GPU-geheugen uitbreiden (indien mogelijk)
- Sluit browsertabbladen, videobewerkers of andere GPU-apps
- Verminder de visuele effecten van Windows
- Gebruik een afzonderlijke GPU als je zowel een geïntegreerde als een afzonderlijke GPU hebt

---

### 🔴 APIConnectionError: verbindingsfout

**Foutmelding:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Oorzaak:** De Foundry Local-service is niet actief of niet toegankelijk.

**Oplossingen:**

#### Stap 1: Controleer de servicestatus
```bash
foundry server status
```

#### Stap 2: Start de service als deze is gestopt
```bash
foundry server start
```

#### Stap 3: Controleer het eindpunt
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Stap 4: Laad de vereiste modellen
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Stap 5: Start de notebookkernel opnieuw
Nadat je de service hebt gestart en de modellen hebt geladen, start je de notebookkernel opnieuw en voer je alle cellen opnieuw uit.

---

### 🔴 Model niet gevonden in de catalogus

**Foutmelding:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Oorzaak:** Het model is niet gedownload of geladen in Foundry Local.

**Oplossingen:**

#### Optie 1: Modellen downloaden en laden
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

#### Optie 2: Automatische selectie gebruiken
Werk je CATALOG bij zodat deze de basisnamen van de modellen gebruikt (zonder `-cpu` achtervoegsel):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

De Foundry Local SDK selecteert automatisch de beste variant (CPU, GPU of NPU) voor je hardware.

---

### 🔴 HttpResponseError: 500 - Laden van model mislukt

**Foutmelding:**
```
HttpResponseError: 500 - Failed loading model
```

**Oorzaak:** Het modelbestand is beschadigd of niet compatibel met de hardware.

**Oplossingen:**

#### Download het model opnieuw
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Gebruik een andere variant
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: geen module gevonden

**Foutmelding:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Oorzaak:** Het pakket foundry-local-sdk is niet geïnstalleerd.

**Oplossingen:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Trage eerste aanvraag

**Symptoom:** De eerste voltooiing duurt meer dan 30 seconden; volgende aanvragen zijn snel.

**Oorzaak:** Dit is normaal gedrag: bij de eerste aanvraag wordt het model door de service in het geheugen geladen.

**Oplossingen:**

#### Modellen vooraf laden
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Laat de service actief
```bash
# Start service manually and leave it running
foundry server start
```

---

## Specifieke problemen in sessie 04

### Verkeerde poortconfiguratie

**Probleem:** De notebook gebruikt een verouderd of onjuist eindpunt.

**Oplossing:**

1. Controleer welk eindpunt Foundry Local gebruikt:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Werk cel 10 in de notebook bij:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Start de kernel opnieuw en voer cellen 6, 8, 10, 12, 16, 20 en 22 opnieuw uit

---

### Verkeerde modelselectie

**Probleem:** De notebook toont gpt-oss-20b of qwen2.5-7b in plaats van qwen2.5-1.5b

**Oplossing:**

1. Start de notebookkernel opnieuw (wist oude variabelenstatus)
2. Voer cel 10 opnieuw uit (Stel modelaliassen in)
3. Voer cel 12 opnieuw uit (Configuratie weergeven)
4. **Controleer:** Cel 12 moet tonen `LLM Model: qwen2.5-1.5b`

---

### Diagnostische cel mislukt

**Probleem:** Cel 16 toont "❌ Foundry Local-service niet gevonden!"

**Oplossing:**

1. Controleer of de service actief is:
```bash
foundry server status
```

2. Test het eindpunt handmatig:
```bash
curl http://localhost:<port>/v1/models
```

3. Als curl werkt maar de notebook niet:
   - Start de notebookkernel opnieuw
   - Voer de cellen in deze volgorde opnieuw uit: 6, 8, 10, 12, 14, 16

4. Als curl niet werkt:
   - Start de service: `foundry server start`
   - Laad de modellen: `foundry run phi-4-mini` en `foundry run qwen2.5-1.5b`

---

### Controle vooraf mislukt

**Probleem:** Cel 20 toont verbindingsfouten, hoewel de diagnose is geslaagd

**Oplossing:**

1. Controleer of de modellen zijn geladen:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Als er modellen ontbreken:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Voer cel 20 opnieuw uit nadat de modellen zijn geladen

---

### Vergelijking mislukt met None-waarden

**Probleem:** Cel 22 wordt uitgevoerd, maar toont de latentie als None

**Oplossing:**

1. Controleer eerst of de controle vooraf is geslaagd (cel 20)
2. Voer cel 22 opnieuw uit - de modellen moeten mogelijk eerst opwarmen
3. Controleer of beide modellen zijn geladen: `foundry model list`

---

## Specifieke problemen in sessie 05

### Agent gebruikt verkeerd model

**Probleem:** Agent gebruikt niet het verwachte model

**Oplossing:**

Controleer de configuratie:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Start de kernel opnieuw als de modellen onjuist zijn.

---

### Geheugencontext loopt over

**Probleem:** De reacties van de agent worden na verloop van tijd slechter

**Oplossing:** Dit wordt al automatisch afgehandeld: agents bewaren alleen de laatste 6 berichten in het geheugen.

---

## Specifieke problemen in sessie 06

### Verwarring tussen CPU- en GPU-modellen

**Probleem:** CUDA-fouten bij gebruik van de standaardconfiguratie

**Oplossing:** De standaardconfiguratie gebruikt nu CPU-modellen. Als je CUDA-fouten ziet:

1. Controleer of je de standaard-CPU-catalogus gebruikt:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Start de kernel opnieuw en voer alle cellen opnieuw uit

---

### Intentiedetectie werkt niet

**Probleem:** Prompts worden naar de verkeerde modellen doorgestuurd

**Oplossing:**

Test de intentiedetectie:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Werk RULES bij als patronen moeten worden aangepast.

---

## Hardwaregerelateerde problemen

### NVIDIA-GPU

**GPU-status controleren:**
```bash
nvidia-smi
```

**Veelvoorkomende problemen:**
- **Verouderd stuurprogramma**: Werk de NVIDIA-stuurprogramma's bij
- **CUDA-versie komt niet overeen**: Installeer Foundry Local opnieuw
- **GPU-geheugen is gefragmenteerd**: Start het systeem opnieuw op

### Qualcomm-NPU

**NPU-status controleren:**
```bash
foundry device info
```

**Veelvoorkomende problemen:**
- **NPU-stuurprogramma's zijn niet geïnstalleerd**: Installeer de Qualcomm-NPU-stuurprogramma's
- **NPU-variant niet beschikbaar**: Gebruik de CPU-variant
- **Windows-versie is te oud**: Werk bij naar de nieuwste versie van Windows 11

### Systemen met alleen een CPU

**Aanbevolen modellen:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Prestatietips:**
- Gebruik de kleinste modellen
- Verlaag max_tokens
- Heb geduld bij de eerste aanvraag

---

## Diagnostische opdrachten

### Alles controleren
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

### In Python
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

## Hulp krijgen

### 1. Logboeken controleren
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-problemen
- Zoek naar bestaande problemen: https://github.com/microsoft/Foundry-Local/issues
- Maak een nieuw probleem aan met:
  - Foutmelding (volledige tekst)
  - Uitvoer van `foundry server status`
  - Uitvoer van `foundry --version`
  - GPU/NPU-informatie (nvidia-smi, enz.)
  - Stappen om het probleem te reproduceren

### 3. Documentatie
- **Hoofdrepository**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referentie**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Probleemoplossing**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Checklist voor snelle oplossingen

Probeer deze stappen in deze volgorde wanneer er iets misgaat:

- [ ] Controleer of de service actief is: `foundry server status`
- [ ] Start de service opnieuw: `foundry server stop && foundry server start`
- [ ] Controleer of het model bestaat: `foundry model list | grep phi-4-mini`
- [ ] Laad de vereiste modellen: `foundry run phi-4-mini`
- [ ] Controleer het GPU-geheugen: `nvidia-smi` (als je NVIDIA gebruikt)
- [ ] Gebruik een basisalias die CPU ondersteunt, zoals `qwen3-0.6b`; laat de catalogus de variant selecteren
- [ ] Start de notebookkernel opnieuw
- [ ] Wis de uitvoer van de notebook en voer alle cellen opnieuw uit
- [ ] Installeer de SDK opnieuw: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Start het systeem opnieuw op (als laatste redmiddel)

---

## Tips om problemen te voorkomen

### Aanbevolen werkwijzen

1. **Controleer altijd eerst de service:**
   ```bash
   foundry server status
   ```

2. **Gebruik standaard CPU-varianten:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Laad modellen vooraf voordat je notebooks uitvoert:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Laat de service actief:**
   - Stop de service niet en/start deze niet onnodig
   - Laat de service tussen sessies door op de achtergrond actief

5. **Houd het gebruik van bronnen in de gaten:**
   - Controleer het GPU-geheugen voordat je begint
   - Sluit onnodige GPU-applicaties
   - Gebruik Taakbeheer / nvidia-smi

6. **Werk regelmatig bij:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Laatst bijgewerkt:** 8 oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->