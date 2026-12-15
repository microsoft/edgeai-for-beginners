# Műhelyjegyzetfüzetek – Hibaelhárítási útmutató

## Tartalomjegyzék

- [Gyakori problémák és megoldásaik](#common-issues-and-solutions)
- [A 04. munkamenet konkrét problémái](#session-04-specific-issues)
- [Az 05. munkamenet konkrét problémái](#session-05-specific-issues)
- [Az 06. munkamenet konkrét problémái](#session-06-specific-issues)
- [Hardverspecifikus problémák](#hardware-specific-issues)
- [Diagnosztikai parancsok](#diagnostic-commands)
- [Segítség kérése](#getting-help)

---

## Gyakori problémák és megoldásaik

### 🔴 CUDA: elfogyott a memória

**Hibaüzenet:**
```
CUDA failure 2: out of memory
```

**Kiváltó ok:** A GPU-n nincs elég VRAM a modell betöltéséhez.

**Megoldások:**

#### 1. lehetőség: CPU-változatok használata (Ajánlott)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### 2. lehetőség: kisebb modellek használata GPU-n
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### 3. lehetőség: GPU-memória felszabadítása
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### 4. lehetőség: GPU-memória növelése (ha lehetséges)
- Zárja be a böngészőlapokat, a videoszerkesztőket és más GPU-t használó alkalmazásokat
- Csökkentse a Windows vizuális effektusait
- Használja a dedikált GPU-t, ha integrált és dedikált GPU-val is rendelkezik

---

### 🔴 APIConnectionError: kapcsolódási hiba

**Hibaüzenet:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Kiváltó ok:** A Foundry Local szolgáltatás nem fut, vagy nem érhető el.

**Megoldások:**

#### 1. lépés: A szolgáltatás állapotának ellenőrzése
```bash
foundry server status
```

#### 2. lépés: Leállt szolgáltatás indítása
```bash
foundry server start
```

#### 3. lépés: A végpont ellenőrzése
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### 4. lépés: A szükséges modellek betöltése
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### 5. lépés: A jegyzetfüzet kerneljének újraindítása
A szolgáltatás elindítása és a modellek betöltése után indítsa újra a jegyzetfüzet kerneljét, majd futtassa újra az összes cellát.

---

### 🔴 A modell nem található a katalógusban

**Hibaüzenet:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Kiváltó ok:** A modell nincs letöltve vagy betöltve a Foundry Localban.

**Megoldások:**

#### 1. lehetőség: Modellek letöltése és betöltése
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

#### 2. lehetőség: Automatikus kiválasztási mód használata
Frissítse a CATALOG értékét úgy, hogy alapmodell-neveket használjon (a `-cpu` nélkül):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

A Foundry Local SDK automatikusan kiválasztja a legmegfelelőbb változatot (CPU-, GPU- vagy NPU-változatot) a hardveréhez.

---

### 🔴 HttpResponseError: 500 – Nem sikerült betölteni a modellt

**Hibaüzenet:**
```
HttpResponseError: 500 - Failed loading model
```

**Kiváltó ok:** A modellfájl sérült, vagy nem kompatibilis a hardverrel.

**Megoldások:**

#### Töltse le újra a modellt
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Használjon másik változatot
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: nem található modul

**Hibaüzenet:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Kiváltó ok:** A foundry-local-sdk csomag nincs telepítve.

**Megoldások:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Lassú az első kérés

**Tünet:** Az első generálás több mint 30 másodpercig tart, a későbbiek gyorsak.

**Kiváltó ok:** Ez normális: az első kéréskor a szolgáltatás betölti a modellt a memóriába.

**Megoldások:**

#### Modellek előzetes betöltése
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### A szolgáltatás folyamatos futtatása
```bash
# Start service manually and leave it running
foundry server start
```

---

## A 04. munkamenet konkrét problémái

### Hibás portbeállítás

**Probléma:** A jegyzetfüzet elavult vagy hibás végpontot használ.

**Megoldás:**

1. Ellenőrizze, hogy a Foundry Local melyik végpontot használja:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Frissítse a jegyzetfüzet 10. celláját:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Indítsa újra a kernelt, majd futtassa újra a 6., 8., 10., 12., 16., 20. és 22. cellát

---

### Hibás modellválasztás

**Probléma:** A jegyzetfüzet a qwen2.5-1.5b helyett a gpt-oss-20b vagy a qwen2.5-7b modellt jeleníti meg

**Megoldás:**

1. Indítsa újra a jegyzetfüzet kerneljét (ezzel törli a régi változóállapotot)
2. Futtassa újra a 10. cellát (Állítsa be a modellaliasokat)
3. Futtassa újra a 12. cellát (Konfiguráció megjelenítése)
4. **Ellenőrzés:** A 12. cellának ezt kell megjelenítenie `LLM Model: qwen2.5-1.5b`

---

### Nem fut le a diagnosztikai cella

**Probléma:** A 16. cellában ez jelenik meg: „❌ A Foundry Local szolgáltatás nem található!"

**Megoldás:**

1. Ellenőrizze, hogy fut-e a szolgáltatás:
```bash
foundry server status
```

2. Tesztelje manuálisan a végpontot:
```bash
curl http://localhost:<port>/v1/models
```

3. Ha a curl működik, de a jegyzetfüzet nem:
   - Indítsa újra a jegyzetfüzet kerneljét
   - Futtassa újra a cellákat sorrendben: 6, 8, 10, 12, 14, 16

4. Ha a curl nem működik:
   - Indítsa el a szolgáltatást: `foundry server start`
   - Töltse be a modelleket: `foundry run phi-4-mini` és `foundry run qwen2.5-1.5b`

---

### Sikertelen az előzetes ellenőrzés

**Probléma:** A 20. cella kapcsolódási hibákat jelez, noha a diagnosztika sikeres volt

**Megoldás:**

1. Ellenőrizze, hogy a modellek be vannak-e töltve:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Ha hiányoznak a modellek:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. A modellek betöltése után futtassa újra a 20. cellát

---

### Az összehasonlítás None értékekkel hiúsul meg

**Probléma:** A 22. cella lefut, de a késleltetés értékeként None jelenik meg

**Megoldás:**

1. Ellenőrizze, hogy először sikeres volt-e az előzetes ellenőrzés (20. cella)
2. Futtassa újra a 22. cellát – az első kérésnél szükség lehet a modellek bemelegítésére
3. Ellenőrizze, hogy mindkét modell be van-e töltve: `foundry model list`

---

## Az 05. munkamenet konkrét problémái

### Az ügynök nem a megfelelő modellt használja

**Probléma:** Az ügynök nem az elvárt modellt használja

**Megoldás:**

Ellenőrizze a konfigurációt:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Ha a modellek nem megfelelőek, indítsa újra a kernelt.

---

### Túlcsordul a memóriában tárolt kontextus

**Probléma:** Az ügynök válaszainak minősége idővel romlik

**Megoldás:** Ez már automatikusan kezelve van: az ügynökök csak az utolsó 6 üzenetet tartják a memóriában.

---

## Az 06. munkamenet konkrét problémái

### CPU- és GPU-modellek összekeverése

**Probléma:** CUDA-hibák jelentkeznek az alapértelmezett konfiguráció használatakor

**Megoldás:** Az alapértelmezett konfiguráció most CPU-modelleket használ. Ha CUDA-hibát tapasztal:

1. Ellenőrizze, hogy az alapértelmezett CPU-katalógust használja-e:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Indítsa újra a kernelt, majd futtassa újra az összes cellát

---

### Nem működik a szándékfelismerés

**Probléma:** A promptok rossz modellekhez vannak irányítva

**Megoldás:**

Tesztelje a szándékfelismerést:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Szükség esetén módosítsa a RULES szabályait.

---

## Hardverspecifikus problémák

### NVIDIA GPU

**A GPU állapotának ellenőrzése:**
```bash
nvidia-smi
```

**Gyakori problémák:**
- **Elavult illesztőprogram**: Frissítse az NVIDIA illesztőprogramjait
- **Nem egyező CUDA-verzió**: Telepítse újra a Foundry Local szolgáltatást
- **Töredezett GPU-memória**: Indítsa újra a rendszert

### Qualcomm NPU

**Az NPU állapotának ellenőrzése:**
```bash
foundry device info
```

**Gyakori problémák:**
- **Nincsenek telepítve az NPU illesztőprogramjai**: Telepítse a Qualcomm NPU illesztőprogramjait
- **Az NPU-változat nem érhető el**: Használja a CPU-változatot
- **Túl régi a Windows verziója**: Frissítsen a legújabb Windows 11-verzióra

### Kizárólag CPU-val rendelkező rendszerek

**Ajánlott modellek:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Teljesítményre vonatkozó tippek:**
- Használja a legkisebb modelleket
- Csökkentse a max_tokens
- Legyen türelmesebb az első kérésnél

---

## Diagnosztikai parancsok

### Minden ellenőrzése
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

### Pythonban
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

## Segítség kérése

### 1. Naplók ellenőrzése
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-problémák
- Keressen a meglévő problémák között: https://github.com/microsoft/Foundry-Local/issues
- Új probléma bejelentésekor adja meg:
  - Hibaüzenet (teljes szövege)
  - Kimenet `foundry server status`
  - Kimenet `foundry --version`
  - GPU-/NPU-információk (nvidia-smi stb.)
  - A hiba reprodukálásának lépései

### 3. Dokumentáció
- **Fő adattár**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-referencia**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Hibaelhárítás**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Gyorsjavítási ellenőrzőlista

Ha valami nem működik, próbálja ki az alábbiakat ebben a sorrendben:

- [ ] Ellenőrizze, hogy fut-e a szolgáltatás: `foundry server status`
- [ ] Indítsa újra a szolgáltatást: `foundry server stop && foundry server start`
- [ ] Ellenőrizze, hogy létezik-e a modell: `foundry model list | grep phi-4-mini`
- [ ] Töltse be a szükséges modelleket: `foundry run phi-4-mini`
- [ ] Ellenőrizze a GPU-memóriát: `nvidia-smi` (NVIDIA esetén)
- [ ] Használjon CPU-kompatibilis alapaliast, például `qwen3-0.6b`; a változat kiválasztását bízza a katalógusra
- [ ] Indítsa újra a jegyzetfüzet kerneljét
- [ ] Törölje a jegyzetfüzet kimeneteit, és futtassa újra az összes cellát
- [ ] Telepítse újra az SDK-t: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Indítsa újra a rendszert (végső megoldásként)

---

## Megelőzési tippek

### Bevált módszerek

1. **Mindig először a szolgáltatást ellenőrizze:**
   ```bash
   foundry server status
   ```

2. **Alapértelmezés szerint CPU-változatokat használjon:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **A jegyzetfüzetek futtatása előtt töltse be a modelleket:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Hagyja futni a szolgáltatást:**
   - Ne állítsa le és ne/indítsa el feleslegesen a szolgáltatást
   - A munkamenetek között hagyja a háttérben futni

5. **Figyelje az erőforrásokat:**
   - Futtatás előtt ellenőrizze a GPU-memóriát
   - Zárja be a szükségtelen, GPU-t használó alkalmazásokat
   - Használja a Feladatkezelőt / nvidia-smi

6. **Rendszeresen frissítsen:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Utolsó frissítés:** 2025. október 8.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->