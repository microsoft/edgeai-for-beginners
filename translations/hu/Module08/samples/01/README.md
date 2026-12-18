# 01. példa: Gyors csevegés az OpenAI SDK-val

Egyszerű csevegési példa, amely bemutatja az OpenAI SDK használatát a Microsoft Foundry Local szolgáltatással helyi AI-következtetéshez.

## Áttekintés

Ez a példa bemutatja, hogyan lehet:
- A Foundry Local használata az OpenAI Python SDK-val
- Az Azure OpenAI- és a helyi Foundry-konfigurációk kezelése
- Megfelelő hibakezelési és tartalékstratégiák megvalósítása
- A FoundryLocalManager használata a szolgáltatás kezeléséhez

## Előfeltételek

- **Foundry Local**: Telepítve van, és elérhető a PATH útvonalon
- **Python**: 3.11–3.13 (a shared Module08 követelményei)
- **Modell**: A Foundry Localban elérhető modellalias (alapértelmezett: `qwen3-0.6b`)

## Telepítés

1. **Python-környezet beállítása:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Függőségek telepítése:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Modell kiválasztása (nem kötelező):** állítsa be `MODEL` egy Foundry Local-katalógusaliasra. Az SDK letölti és betölti.

## Használat

### Foundry Local (Alapértelmezett)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

A felhőalapú útvonal a Microsoft Foundry Models általánosan elérhető v1 API-ját használja a következő címen:
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; nincs szükség dátummal ellátott API-verzióbeállításra.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## A kód jellemzői

### FoundryLocalManager-integráció

A példa a hivatalos Foundry Local SDK-t használja a szolgáltatás megfelelő kezeléséhez:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Hibakezelés

A példa jelzi a modellbetöltési és kérési hibákat. Az Azure OpenAI továbbra is használható, ha be van állítva a végpontja és a kulcsa.

## Környezeti változók

| Változó | Leírás | Alapértelmezett | Kötelező |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias vagy Azure-üzembehelyezés neve | `qwen3-0.6b` | Nem |
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-erőforrás végpontja, a következő nélkül: `/openai/v1/` | - | Azure esetén |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-kulcs | - | Azure esetén |

## Hibaelhárítás

### Gyakori problémák

1. **SDK-importálási hiba:** Telepítse a rögzített Module08-követelményeket.

2. **A kapcsolat visszautasítva:**
   - Ellenőrizze, hogy a kiválasztott katalógusalias elérhető-e, és hogy telepítve van-e a helyi futtatókörnyezet.

3. **A modell nem található:**
   - Az elérhető modellek listázása: `foundry model ls`
   - Ellenőrizze az aliast ezzel: `manager.catalog.list_models()` majd próbálja meg újra a letöltést.

### Ellenőrzés

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Hivatkozások

- [Foundry Local dokumentáció](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [Foundry Local a GitHubon](https://github.com/microsoft/Foundry-Local)
- [OpenAI-kompatibilis API-referencia](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->