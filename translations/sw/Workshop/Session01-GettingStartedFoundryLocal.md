# Kipindi cha 1: Kuanza kutumia Foundry Local

## Muhtasari

Jifunze kusakinisha, kusanidi na kuendesha modeli zako za kwanza za AI ukitumia Microsoft Foundry Local. Kipindi hiki cha vitendo kinakupa utangulizi wa hatua kwa hatua wa uendeshaji wa modeli ndani ya kifaa, kuanzia usakinishaji hadi kuunda programu yako ya kwanza ya mazungumzo kwa kutumia modeli kama Phi-4, Qwen na DeepSeek.

**Hali ya toleo:** Foundry Local ni bidhaa inayopatikana kwa jumla (GA), lakini kifurushi cha sasa cha Python SDK
kimeainishwa kuwa Alpha kwenye PyPI na CLI iko katika hali ya Preview. Warsha hii
inatumia kifurushi cha sasa cha SDK kwa mifano yake; angalia [hali ya kifurushi](https://pypi.org/project/foundry-local-sdk/)
na [mzunguko wa maisha wa CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
kabla ya kutumia violesura hivyo katika mazingira ya uzalishaji.

## Malengo ya Kujifunza

Mwisho wa kipindi hiki, utaweza:

- **Kusakinisha na Kusanidi**: Kusanidi Foundry Local na kuthibitisha usakinishaji ipasavyo
- **Kumudu Utumiaji wa CLI**: Kutumia CLI ya Foundry Local kwa usimamizi na uwekaji wa modeli
- **Kuendesha Modeli Yako ya Kwanza**: Kuweka na kuwasiliana kwa mafanikio na modeli ya AI ya ndani
- **Kuunda Programu ya Mazungumzo**: Kuunda programu ya msingi ya mazungumzo kwa kutumia Python SDK ya Foundry Local
- **Kuelewa AI ya Ndani**: Kuelewa misingi ya uendeshaji wa modeli ndani ya kifaa na usimamizi wa modeli

## Masharti ya Awali

### Mahitaji ya Mfumo

- **Windows**: Windows 11 (22H2 au matoleo ya baadaye) AU **macOS**: macOS 11+ (usaidizi wenye mipaka)
- **RAM**: 8GB kiwango cha chini, 16GB+ inapendekezwa
- **Nafasi ya Hifadhi**: Nafasi ya bure ya 10GB+ kwa ajili ya modeli
- **Python**: Toleo la 3.11 au la baadaye limesakinishwa
- **Ufikiaji wa Msimamizi**: Haki za msimamizi kwa ajili ya usakinishaji

### Mazingira ya Uendelezaji

- Visual Studio Code yenye kiendelezi cha Python (inapendekezwa)
- Ufikiaji wa mstari wa amri (PowerShell kwenye Windows, Terminal kwenye macOS)
- Git kwa ajili ya kunakili hazina (si lazima)

## Mtiririko wa Warsha (dakika 30)

### Hatua ya 1: Sakinisha Foundry Local (dakika 5)

#### Usakinishaji wa Windows

Sakinisha Foundry Local kwa kutumia meneja wa vifurushi wa Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Njia mbadala: Pakua moja kwa moja kutoka [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Usakinishaji wa macOS (Usaidizi wenye Mipaka)

> [!NOTE]
> Usaidizi wa macOS kwa sasa uko katika hali ya Preview. Angalia nyaraka rasmi ili kupata taarifa za hivi punde kuhusu upatikanaji.

Ikiwa inapatikana, isakinishe kwa kutumia Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Njia mbadala kwa watumiaji wa macOS:**
- Tumia mashine pepe ya Windows 11 (Parallels/UTM) na ufuate hatua za Windows
- Endesha kupitia kontena ikiwa inapatikana na ulisanidi `FOUNDRY_LOCAL_ENDPOINT`

### Hatua ya 2: Thibitisha Usakinishaji (dakika 3)

Baada ya usakinishaji, anzisha upya terminal yako na uthibitishe kuwa Foundry Local inafanya kazi:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Matokeo yanayotarajiwa yanapaswa kuonyesha maelezo ya toleo na amri zinazopatikana.

### Hatua ya 3: Sanidi Mazingira ya Python (dakika 5)

Unda mazingira maalumu ya Python kwa ajili ya warsha hii:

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

### Hatua ya 4: Endesha Modeli Yako ya Kwanza (dakika 7)

Sasa tuendeshe modeli yetu ya kwanza ya AI ndani ya kifaa!

#### Anza na Phi-4 Mini (Modeli ya Kwanza Inayopendekezwa)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Amri hii hupakua modeli (mara ya kwanza) na kuanzisha huduma ya Foundry Local kiotomatiki.

#### Angalia Kinachoendelea

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Jaribu Modeli Tofauti

Mara phi-4-mini inapofanya kazi, jaribu modeli nyingine:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Hatua ya 5: Unda Programu Yako ya Kwanza ya Mazungumzo (dakika 10)

Sasa tuunde programu ya Python inayotumia modeli tulizoanzisha hivi punde.

#### Unda Hati ya Mazungumzo

Unda faili jipya linaloitwa `my_first_chat.py` (au tumia sampuli iliyotolewa):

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
> **Mifano Husika**: Kwa matumizi ya kina zaidi, tazama:
>
> - **Sampuli ya Python**: `Workshop/samples/session01/chat_bootstrap.py` - Inajumuisha majibu ya utiririshaji na ushughulikiaji wa hitilafu
> - **Daftari la Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Toleo shirikishi lenye maelezo ya kina

#### Jaribu Programu Yako ya Mazungumzo

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Njia mbadala: Tumia sampuli zilizotolewa moja kwa moja

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Au chunguza daftari shirikishi
Fungua daftari la warsha/notebooks/session01_chat_bootstrap.ipynb katika VS Code

Jaribu mazungumzo haya ya mfano:

- "Microsoft Foundry Local ni nini?"
- "Orodhesha faida 3 za kuendesha modeli za AI ndani ya kifaa"
- "Nisaidie kuelewa AI ya ukingoni"

## Ulichofanikiwa Kufanya

Hongera! Umefanikiwa:

1. ✅ **Kusakinisha Foundry Local** na kuthibitisha kuwa inafanya kazi
2. ✅ **Kuanzisha modeli yako ya kwanza ya AI** (qwen3-0.6b) ndani ya kifaa
3. ✅ **Kujaribu modeli tofauti** kupitia mstari wa amri
4. ✅ **Kuunda programu ya mazungumzo** inayounganishwa na AI yako ya ndani
5. ✅ **Kujaribu uendeshaji wa AI ndani ya kifaa** bila kutegemea huduma za wingu

## Kuelewa Kilichotokea

### Uendeshaji wa AI Ndani ya Kifaa

- Modeli zako za AI huendeshwa kikamilifu kwenye kompyuta yako
- Hakuna data inayotumwa kwenye wingu
- Majibu huzalishwa ndani ya kifaa kwa kutumia CPU yako/GPU
- Faragha na usalama hudumishwa

### Usimamizi wa Modeli

- `foundry run` hupakua na kuanzisha modeli
- **Foundry Local SDK 2.5.0** huanzisha meneja, huduma ya wavuti ya hiari na modeli ya katalogi
- Modeli huhifadhiwa akiba ndani ya kifaa ili zitumike baadaye
- Modeli nyingi zinaweza kupakuliwa, lakini kwa kawaida moja tu huendeshwa kwa wakati mmoja
- Huduma husimamia mzunguko wa maisha wa modeli kiotomatiki

### Mbinu za SDK dhidi ya CLI

- **Mbinu ya CLI**: Usimamizi wa modeli kwa mikono kwa kutumia `foundry run <model>`
- **Mbinu ya SDK**: Anzisha `FoundryLocalManager` kwa kutumia `Configuration`, kisha pakua/na upakie modeli ya katalogi
- **Pendekezo**: Tumia SDK kwa programu, na CLI kwa majaribio na uchunguzi

## Marejeleo ya Amri za Kawaida

### Amri Muhimu za CLI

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

### Mapendekezo ya Modeli

- **qwen3-0.6b**: Modeli ndogo ya kuanzia inayoweza kutumia CPU
- **phi-4-mini**: Modeli kubwa ya matumizi ya jumla
- **qwen2.5-0.5b**: Uendeshaji wa haraka zaidi, matumizi madogo ya kumbukumbu
- **gpt-oss-20b**: Majibu ya ubora wa juu zaidi, inahitaji rasilimali zaidi
- **qwen2.5-coder-0.5b**: Imeboreshwa kwa ajili ya programu na kazi za msimbo

## Utatuzi wa Matatizo

### "Amri ya Foundry haipatikani"

**Suluhisho:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### "Imeshindwa kupakia modeli"

**Suluhisho:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### "Muunganisho umekataliwa kwenye localhost"

**Suluhisho:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Hatua Zinazofuata

### Hatua za Haraka Zinazofuata

1. **Jaribu** modeli na vidokezo tofauti
2. **Rekebisha** programu yako ya mazungumzo ili kujaribu modeli tofauti
3. **Unda** vidokezo vyako na ujaribu majibu
4. **Chunguza** Kipindi cha 2: Kuunda programu za RAG

### Njia ya Juu ya Kujifunza

1. **Kipindi cha 2**: Jenga suluhisho za AI kwa kutumia RAG (Uzalishaji Ulioboreshwa kwa Urejeshaji)
2. **Kipindi cha 3**: Linganisha modeli tofauti za chanzo huria
3. **Kipindi cha 4**: Fanya kazi na modeli za kisasa zaidi
4. **Kipindi cha 5**: Jenga mifumo ya AI yenye mawakala wengi

## Vigezo vya Mazingira (Si lazima)

Kwa matumizi ya kina zaidi, unaweza kuweka vigezo hivi vya mazingira:

| Kigezo | Madhumuni | Mfano |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modeli chaguomsingi ya kutumia | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Batilisha URL ya endpoint | `http://localhost:<port>/v1` |

Unda faili ya `.env` katika saraka ya mradi wako:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Badilisha `<port>` kwa kutumia mlango unaoonyeshwa na `foundry server status`.

## Rasilimali Zaidi

### Nyaraka

- [Rejeleo la Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Mwongozo wa Usakinishaji wa Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Katalogi ya Modeli](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Msimbo wa Sampuli

- **Sampuli ya Python ya Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Programu kamili ya mazungumzo yenye utiririshaji
- **Daftari la Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Mafunzo shirikishi
- [Sampuli ya Module08 01](../Module08/samples/01/README.md) - Mwongozo wa Haraka wa REST Chat
- [Sampuli ya Module08 02](../Module08/samples/02/README.md) - Muunganisho wa OpenAI SDK
- [Sampuli ya Module08 03](../Module08/samples/03/README.md) - Ugunduzi na Upimaji wa Utendaji wa Modeli

### Jumuiya

- [Majadiliano ya GitHub ya Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Jumuiya ya Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Muda wa Kipindi**: dakika 30 za mazoezi + dakika 15 za maswali na majibu
**Kiwango cha Ugumu**: Mwanzo
**Masharti ya Awali**: Windows 11/macOS 11+, Python 3.11+, ufikiaji wa msimamizi

## Mfano wa Tukio la Warsha

### Muktadha wa Ulimwengu Halisi

**Tukio**: Timu ya TEHAMA ya kampuni inahitaji kutathmini uendeshaji wa AI kwenye kifaa kwa ajili ya kuchakata maoni nyeti ya wafanyakazi bila kutuma data kwa huduma za nje.

**Lengo Lako**: Onyesha kuwa modeli za AI za ndani zinaweza kutoa majibu bora kwa muda wa chini ya sekunde moja huku zikidumisha faragha kamili ya data.

### Vidokezo vya Kujaribu

Tumia vidokezo hivi kuthibitisha usanidi wako:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Vigezo vya Mafanikio

- ✅ Vidokezo vyote vinapata majibu ndani ya sekunde 2
- ✅ Hakuna data inayotoka kwenye kompyuta yako ya ndani
- ✅ Majibu yanafaa na yanasaidia
- ✅ Programu yako ya mazungumzo inafanya kazi vizuri

Uthibitishaji huu unahakikisha kuwa usanidi wako wa Foundry Local uko tayari kwa warsha za kina katika Vipindi vya 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->