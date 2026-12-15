# 02. minta: OpenAI SDK-integráció

A minta bemutatja az OpenAI Python SDK-val való fejlett integrációt, amely támogatja a Microsoft Foundry Local és az Azure OpenAI használatát, a streamelt válaszokat és a megfelelő hibakezelést.

## Áttekintés

A minta bemutatja a következőket:
- Zökkenőmentes váltás a Foundry Local és az Azure OpenAI között
- Streamelt csevegés-befejezések a jobb felhasználói élmény érdekében
- A FoundryLocalManager SDK megfelelő használata
- Megbízható hibakezelés és tartalékmechanizmusok
- Éles környezetben használható kódminták

Az Azure-felhőútvonal a Microsoft Foundry Models v1 GA API-t használja. Állítsa be az
erőforrás-végpontot útvonal nélkül; a minta hozzáfűzi a `/openai/v1/` és nem
igényel `api-version` beállítást.

## Előfeltételek

- **Foundry Local**: Telepítve (az SDK betölti a kiválasztott modellt, és el tudja indítani az opcionális HTTP-szolgáltatást)
- **Python**: 3.11–3.13, a megosztott Module08 követelményeivel és az OpenAI SDK-val
- **Azure OpenAI**: Érvényes végpont és API-kulcs (felhőbeli következtetéshez)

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

3. **Helyi modell kiválasztása (opcionális):** állítsa `MODEL` katalógusbeli aliashoz; az alapértelmezett érték `qwen3-0.6b`.

A streamelési példa figyelmeztet, ha a modell nem ad vissza látható szöveget, vagy eléri a
kimeneti korlátot. A sikeres HTTP-válasz nem mindig jelenti azt, hogy a válasz teljes.
Az alapértelmezett Foundry Local Qwen3 modellel a gyorsindítás hozzáadja a dokumentált
`/no_think` kapcsolót, és legalább 512 kimeneti tokent használ, hogy a rövid demóban elegendő hely legyen
a látható szöveg számára. Más szolgáltatók és modellaliasok megtartják a meglévő beállításaikat.

## Használati esetek

### Foundry Local (Alapértelmezett)

**1. lehetőség: FoundryLocalManager használata (Ajánlott)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Kódarchitektúra

### Ügyfélgyár-minta

A minta gyármintát használ a megfelelő ügyfelek létrehozásához:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Streamelt válaszok

A minta bemutatja a valós idejű válaszgeneráláshoz szükséges streamelést:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Környezeti változók

### Foundry Local konfiguráció

| Változó | Leírás | Alapértelmezett | Kötelező |
|----------|-------------|---------|----------|
| `MODEL` | Foundry Local-alias vagy Azure-telepítés neve | `qwen3-0.6b` | Nem |

### Azure OpenAI-konfiguráció

| Változó | Leírás | Alapértelmezett | Kötelező |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI-erőforrás végpontja | - | Igen |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API-kulcs | - | Igen |
| `MODEL` | Azure-telepítés neve | `your-deployment-name` | Igen |

## Speciális funkciók

### Automatikus szolgáltatásfelderítés

A minta a környezeti változók alapján automatikusan felismeri a megfelelő szolgáltatást:

1. **Azure-mód**: Ha `AZURE_OPENAI_ENDPOINT` és `AZURE_OPENAI_API_KEY` be vannak állítva
2. **Foundry Local**: Alapértelmezés szerint ezt használja, ha nincsenek konfigurálva Azure-hitelesítő adatok

### Hibakezelés

- Egyértelmű hibaüzenetek a hibaelhárításhoz
- Egyértelmű hibaüzenetek a hibaelhárításhoz
- Hálózati problémák megfelelő kivételkezelése
- A kötelező környezeti változók ellenőrzése

## Teljesítménnyel kapcsolatos szempontok

### Helyi és felhőbeli használat közötti kompromisszumok

**A Foundry Local előnyei:**
- ✅ Nincsenek API-költségek
- ✅ Adatvédelem (az adatok nem hagyják el az eszközt)
- ✅ Alacsony késleltetés a támogatott modelleknél
- ✅ Offline is működik

**Az Azure OpenAI előnyei:**
- ✅ Hozzáférés a legújabb nagy méretű modellekhez
- ✅ Nagyobb átviteli sebesség
- ✅ Nincs szükség helyi számítási kapacitásra
- ✅ Vállalati szintű SLA

## Hibaelhárítás

### Gyakori problémák

1. **SDK-importálási hiba:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Azure-hitelesítési hibák:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **A modell nem érhető el:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Állapotellenőrzések

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Következő lépések

- **03. minta**: Modellfelderítés és teljesítménytesztelés
- **04. minta**: Chainlit RAG-alkalmazás készítése
- **05. minta**: Többügynökös vezérlés
- **06. minta**: Modellek eszközként történő útválasztása

## Hivatkozások

- [Azure OpenAI-dokumentáció](https://learn.microsoft.com/azure/ai-services/openai/)
- [A Microsoft Foundry Models v1 API életciklusa](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Foundry Local SDK-referencia](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK-dokumentáció](https://github.com/openai/openai-python)
- [Útmutató a streamelt befejezésekhez](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->