# 1. alkalom: Ismerkedés a Foundry Local használatával

## Összefoglaló

Ismerje meg, hogyan telepítheti, konfigurálhatja és futtathatja első AI-modelljeit a Microsoft Foundry Local használatával. Ez a gyakorlati alkalom lépésről lépésre mutatja be a helyi következtetést a telepítéstől az első csevegőalkalmazás elkészítéséig, olyan modellek használatával, mint a Phi-4, a Qwen és a DeepSeek.

**Kiadási állapot:** A Foundry Local GA-termék, de a jelenlegi Python SDK
csomag Alpha besorolású a PyPI-n, a CLI pedig Preview állapotú. Ez a workshop
a jelenlegi SDK-csomagot használja a példákhoz; ellenőrizze a [csomag állapotát](https://pypi.org/project/foundry-local-sdk/)
és a [CLI életciklusát](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
mielőtt éles környezetben használná ezeket a felületeket.

## Tanulási célok

Az alkalom végére képes lesz a következőkre:

- **Telepítés és konfigurálás**: A Foundry Local beállítása a telepítés megfelelő ellenőrzésével
- **A CLI-műveletek elsajátítása**: A Foundry Local CLI használata modellek kezelésére és üzembe helyezésére
- **Az első modell futtatása**: Helyi AI-modell sikeres üzembe helyezése és használata
- **Csevegőalkalmazás készítése**: Egyszerű csevegőalkalmazás létrehozása a Foundry Local Python SDK-val
- **A helyi AI megértése**: A helyi következtetés és a modellkezelés alapjainak megismerése

## Előfeltételek

### Rendszerkövetelmények

- **Windows**: Windows 11 (22H2 vagy újabb verzió) VAGY **macOS**: macOS 11 vagy újabb (korlátozott támogatás)
- **RAM**: Legalább 8 GB, 16 GB vagy több ajánlott
- **Tárhely**: Legalább 10 GB szabad hely a modellek számára
- **Python**: 3.11-es vagy újabb verzió telepítve
- **Rendszergazdai hozzáférés**: Rendszergazdai jogosultságok a telepítéshez

### Fejlesztői környezet

- Visual Studio Code a Python-bővítménnyel (ajánlott)
- Parancssori hozzáférés (PowerShell Windows rendszeren, Terminal macOS rendszeren)
- Git a tárolók klónozásához (nem kötelező)

## A workshop menete (30 perc)

### 1. lépés: A Foundry Local telepítése (5 perc)

#### Telepítés Windows rendszeren

Telepítse a Foundry Local alkalmazást a Windows csomagkezelőjével:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Másik lehetőség: Töltse le közvetlenül innen: [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Telepítés macOS rendszeren (Korlátozott támogatás)

> [!NOTE]
> A macOS támogatása jelenleg előzetes verzióban érhető el. A legfrissebb elérhetőségről tekintse meg a hivatalos dokumentációt.

Ha elérhető, telepítse a Homebrew használatával:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternatíva macOS-felhasználóknak:**
- Használjon Windows 11 rendszerű virtuális gépet (Parallels/UTM) és kövesse a Windowsra vonatkozó lépéseket
- Ha elérhető, futtassa konténerben, és konfigurálja `FOUNDRY_LOCAL_ENDPOINT`

### 2. lépés: A telepítés ellenőrzése (3 perc)

A telepítés után indítsa újra a terminált, és ellenőrizze, hogy működik-e a Foundry Local:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

A várt kimenetnek verzióinformációkat és az elérhető parancsokat kell megjelenítenie.

### 3. lépés: Python-környezet beállítása (5 perc)

Hozzon létre egy külön Python-környezetet ehhez a workshophoz:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### 4. lépés: Az első modell futtatása (7 perc)

Most futtassuk helyben az első AI-modellünket!

#### Kezdje a Phi-4 Mini modellel (Első modellként ajánlott)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Ez a parancs letölti a modellt (első alkalommal) és automatikusan elindítja a Foundry Local szolgáltatást.

#### Az éppen futó folyamatok ellenőrzése

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Próbáljon ki különböző modelleket

Ha a phi-4-mini már működik, próbáljon ki más modelleket is:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### 5. lépés: Az első csevegőalkalmazás elkészítése (10 perc)

Most készítsünk egy Python-alkalmazást, amely az imént elindított modelleket használja.

#### A csevegőszkript létrehozása

Hozzon létre egy új fájlt a következő néven: `my_first_chat.py` (vagy használja a mellékelt mintát):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Kapcsolódó példák**: A részletesebb használati példákért tekintse meg a következőket:
>
> - **Python-minta**: `Workshop/samples/session01/chat_bootstrap.py` – Folyamatos válaszokat és hibakezelést is tartalmaz
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktív változat részletes magyarázatokkal

#### A csevegőalkalmazás tesztelése

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Másik lehetőség: használja közvetlenül a mellékelt mintákat

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Vagy tekintse meg az interaktív jegyzetfüzetet
Nyissa meg a workshop/notebooks/session01_chat_bootstrap.ipynb fájlját a VS Code-ban

Próbálja ki ezeket a mintabeszélgetéseket:

- „Mi az a Microsoft Foundry Local?”
- „Soroljon fel 3 előnyt, amelyet az AI-modellek helyi futtatása nyújt.”
- „Segítsen megérteni az edge AI-t.”

## Amit elért

Gratulálunk! Sikeresen elvégezte a következőket:

1. ✅ **Telepítette a Foundry Local alkalmazást** és ellenőrizte, hogy működik
2. ✅ **Elindította az első AI-modelljét** (qwen3-0.6b) helyben
3. ✅ **Különböző modelleket tesztelt** a parancssoron keresztül
4. ✅ **Csevegőalkalmazást készített** amely csatlakozik a helyi AI-hoz
5. ✅ **Megtapasztalta a helyi AI-következtetést** felhőfüggőség nélkül

## A történtek megértése

### Helyi AI-következtetés

- Az AI-modellek teljes egészében a számítógépén futnak
- Nem kerül adat a felhőbe
- A válaszok helyben, a CPU használatával készülnek/GPU
- Az adatvédelem és a biztonság megmarad

### Modellkezelés

- `foundry run` letölti és elindítja a modelleket
- **Foundry Local SDK 2.5.0** inicializálja a kezelőt, az opcionális webszolgáltatást és a katalógusból származó modellt
- A modellek a későbbi használathoz helyben gyorsítótárazódnak
- Több modell is letölthető, de általában egyszerre csak egy fut
- A szolgáltatás automatikusan kezeli a modellek életciklusát

### SDK- és CLI-megközelítés

- **CLI-megközelítés**: Modellek kézi kezelése a következővel: `foundry run <model>`
- **SDK-megközelítés**: Inicializálja a következőt: `FoundryLocalManager` a következővel: `Configuration`, majd töltse le a/katalógusból származó modell betöltése
- **Javaslat**: Alkalmazásokhoz használja az SDK-t, teszteléshez és felfedezéshez pedig a CLI-t

## Gyakori parancsok referenciája

### Alapvető CLI-parancsok

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Ajánlott modellek

- **qwen3-0.6b**: Kis méretű, CPU-val futtatható kezdőmodell
- **phi-4-mini**: Nagyobb, általános célú modell
- **qwen2.5-0.5b**: A leggyorsabb következtetés, minimális memóriahasználat
- **gpt-oss-20b**: Jobb minőségű válaszok, nagyobb erőforrásigény
- **qwen2.5-coder-0.5b**: Programozási és kódolási feladatokra optimalizálva

## Hibaelhárítás

### „A Foundry parancs nem található”

**Megoldás:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „A modell betöltése nem sikerült”

**Megoldás:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „A kapcsolat visszautasítva a localhost címen”

**Megoldás:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Következő lépések

### Azonnali teendők

1. **Kísérletezzen** különböző modellekkel és promptokkal
2. **Módosítsa** a csevegőalkalmazását, és próbáljon ki benne különböző modelleket
3. **Készítsen** saját promptokat, és tesztelje a válaszokat
4. **Ismerkedjen meg** a 2. alkalommal: RAG-alkalmazások készítése

### Haladó tanulási útvonal

1. **2. alkalom**: AI-megoldások készítése RAG használatával (visszakereséssel bővített generálás)
2. **3. alkalom**: Különböző nyílt forráskódú modellek összehasonlítása
3. **4. alkalom**: A legújabb modellek használata
4. **5. alkalom**: Többügynökös AI-rendszerek készítése

## Környezeti változók (Nem kötelező)

A haladóbb használathoz beállíthatja a következő környezeti változókat:

| Változó | Rendeltetés | Példa |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | A használni kívánt alapértelmezett modell | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | A végpont URL-címének felülbírálása | `http://localhost:<port>/v1` |

Hozzon létre egy `.env` fájlt a projektkönyvtárában:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Cserélje le a `<port>` értékét a következő által megadott portra: `foundry server status`.

## További források

### Dokumentáció

- [Foundry Local Python SDK – referencia](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Foundry Local telepítési útmutató](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Modellkatalógus](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Mintakód

- **Session01 Python-minta**: `Workshop/samples/session01/chat_bootstrap.py` – Teljes csevegőalkalmazás folyamatos válaszokkal
- **Session01 Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` – Interaktív oktatóanyag
- [Module08 Sample 01](../Module08/samples/01/README.md) – REST-csevegés gyorsindítási útmutató
- [Module08 Sample 02](../Module08/samples/02/README.md) – OpenAI SDK-integráció
- [Module08 Sample 03](../Module08/samples/03/README.md) – Modellfelderítés és teljesítménymérés

### Közösség

- [Foundry Local – GitHub-beszélgetések](https://github.com/microsoft/Foundry-Local/discussions)
- [Azure AI-közösség](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Az alkalom időtartama**: 30 perc gyakorlati foglalkozás + 15 perc kérdések és válaszok
**Nehézségi szint**: Kezdő
**Előfeltételek**: Windows 11/macOS 11 vagy újabb, Python 3.11 vagy újabb, rendszergazdai hozzáférés

## Példaforgatókönyv a workshophoz

### Valós környezetből vett háttér

**Forgatókönyv**: Egy vállalati IT-csapatnak azt kell felmérnie, hogy az eszközön futó AI-következtetés alkalmas-e az érzékeny dolgozói visszajelzések feldolgozására anélkül, hogy az adatokat külső szolgáltatásoknak küldené.

**Az Ön célja**: Mutassa be, hogy a helyi AI-modellek egy másodperc alatti késleltetéssel képesek megfelelő válaszokat adni, miközben teljes körű adatvédelmet biztosítanak.

### Tesztpromptok

A beállítás ellenőrzéséhez használja ezeket a promptokat:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Sikerkritériumok

- ✅ Minden prompt kevesebb mint 2 másodperc alatt választ kap
- ✅ Egyetlen adat sem hagyja el a helyi gépet
- ✅ A válaszok relevánsak és hasznosak
- ✅ A csevegőalkalmazás zökkenőmentesen működik

Ezzel az ellenőrzéssel meggyőződhet arról, hogy a Foundry Local beállítása készen áll a 2–6. alkalom haladó workshopjaira.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->