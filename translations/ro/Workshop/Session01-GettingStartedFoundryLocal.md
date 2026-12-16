# Sesiunea 1: Primii pași cu Foundry Local

## Rezumat

Învață să instalezi, să configurezi și să rulezi primele modele AI folosind Microsoft Foundry Local. Această sesiune practică oferă o introducere pas cu pas în inferența locală, de la instalare până la crearea primei aplicații de chat cu modele precum Phi-4, Qwen și DeepSeek.

**Starea versiunii:** Foundry Local este un produs GA, dar pachetul actual Python SDK
este clasificat ca Alpha pe PyPI, iar CLI este în versiune Preview. Acest atelier
folosește pachetul SDK actual pentru exemplele sale; verifică [starea pachetului](https://pypi.org/project/foundry-local-sdk/)
și [ciclul de viață al CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
înainte de a utiliza aceste interfețe în producție.

## Obiective de învățare

La sfârșitul acestei sesiuni, vei putea:

- **Instalare și configurare**: Să configurezi Foundry Local și să verifici corect instalarea
- **Stăpânirea operațiilor CLI**: Să folosești CLI-ul Foundry Local pentru gestionarea și implementarea modelelor
- **Rulează primul model**: Să implementezi și să interacționezi cu succes cu un model AI local
- **Creează o aplicație de chat**: Să creezi o aplicație de chat de bază folosind Python SDK-ul Foundry Local
- **Înțelegerea AI-ului local**: Să înțelegi elementele de bază ale inferenței locale și ale gestionării modelelor

## Cerințe preliminare

### Cerințe de sistem

- **Windows**: Windows 11 (22H2 sau versiuni ulterioare) SAU **macOS**: macOS 11+ (suport limitat)
- **RAM**: Minimum 8 GB, se recomandă 16 GB sau mai mult
- **Spațiu de stocare**: Cel puțin 10 GB de spațiu liber pentru modele
- **Python**: Versiunea 3.11 sau mai recentă, instalată
- **Acces de administrator**: Privilegii de administrator pentru instalare

### Mediu de dezvoltare

- Visual Studio Code cu extensia Python (recomandat)
- Acces la linia de comandă (PowerShell pe Windows, Terminal pe macOS)
- Git pentru clonarea depozitelor (opțional)

## Desfășurarea atelierului (30 de minute)

### Pasul 1: Instalează Foundry Local (5 minute)

#### Instalarea pe Windows

Instalează Foundry Local folosind managerul de pachete Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativă: descarcă direct de la [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalarea pe macOS (Suport limitat)

> [!NOTE]
> Suportul pentru macOS este momentan în versiune Preview. Consultă documentația oficială pentru cele mai recente informații despre disponibilitate.

Dacă este disponibil, instalează folosind Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativă pentru utilizatorii de macOS:**
- Folosește o mașină virtuală cu Windows 11 (Parallels/UTM) și urmează pașii pentru Windows
- Rulează într-un container, dacă este disponibil, și configurează-l `FOUNDRY_LOCAL_ENDPOINT`

### Pasul 2: Verifică instalarea (3 minute)

După instalare, repornește terminalul și verifică dacă Foundry Local funcționează:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Rezultatul așteptat ar trebui să afișeze informații despre versiune și comenzile disponibile.

### Pasul 3: Configurează mediul Python (5 minute)

Creează un mediu Python dedicat pentru acest atelier:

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

### Pasul 4: Rulează primul model (7 minute)

Acum să rulăm primul nostru model AI local!

#### Începe cu Phi-4 Mini (Primul model recomandat)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Această comandă descarcă modelul (prima dată) și pornește automat serviciul Foundry Local.

#### Verifică ce rulează

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Încearcă alte modele

După ce phi-4-mini funcționează, experimentează cu alte modele:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Pasul 5: Creează prima aplicație de chat (10 minute)

Acum vom crea o aplicație Python care folosește modelele pe care tocmai le-am pornit.

#### Creează scriptul de chat

Creează un fișier nou numit `my_first_chat.py` (sau folosește exemplul furnizat):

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
> **Exemple similare**: Pentru utilizări mai avansate, consultă:
>
> - **Exemplu Python**: `Workshop/samples/session01/chat_bootstrap.py` - Include răspunsuri în flux și gestionarea erorilor
> - **Jupyter Notebook**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versiune interactivă cu explicații detaliate

#### Testează aplicația de chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativă: folosește direct exemplele furnizate

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Sau explorează notebookul interactiv
Deschide atelierul/notebooks/session01_chat_bootstrap.ipynb în VS Code

Încearcă aceste conversații de exemplu:

- „Ce este Microsoft Foundry Local?”
- „Enumeră 3 beneficii ale rulării locale a modelelor AI”
- „Ajută-mă să înțeleg AI-ul la marginea rețelei”

## Ce ai realizat

Felicitări! Ai reușit să:

1. ✅ **Instalezi Foundry Local** și să verifici că funcționează
2. ✅ **Pornești primul model AI** (qwen3-0.6b) local
3. ✅ **Testezi diferite modele** prin linia de comandă
4. ✅ **Creezi o aplicație de chat** care se conectează la AI-ul tău local
5. ✅ **Experimentezi inferența AI locală** fără dependențe de cloud

## Ce s-a întâmplat

### Inferență AI locală

- Modelele tale AI rulează în întregime pe computerul tău
- Nu se trimite nicio dată în cloud
- Răspunsurile sunt generate local folosind procesorul/GPU-ul
- Confidențialitatea și securitatea sunt menținute

### Gestionarea modelelor

- `foundry run` descarcă și pornește modelele
- **Foundry Local SDK 2.5.0** inițializează managerul, serviciul web opțional și modelul din catalog
- Modelele sunt stocate local în cache pentru utilizare ulterioară
- Se pot descărca mai multe modele, dar de obicei rulează câte unul
- Serviciul gestionează automat ciclul de viață al modelului

### Abordări SDK și CLI

- **Abordarea CLI**: Gestionarea manuală a modelelor cu `foundry run <model>`
- **Abordarea SDK**: Inițializează `FoundryLocalManager` cu `Configuration`, apoi descarcă/și încarcă un model din catalog
- **Recomandare**: Folosește SDK pentru aplicații și CLI pentru testare și explorare

## Referință pentru comenzile uzuale

### Comenzi CLI esențiale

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

### Recomandări de modele

- **qwen3-0.6b**: Model inițial mic, capabil să ruleze pe CPU
- **phi-4-mini**: Model mai mare, cu utilizare generală
- **qwen2.5-0.5b**: Inferență rapidă, consum minim de memorie
- **gpt-oss-20b**: Răspunsuri de calitate superioară, necesită mai multe resurse
- **qwen2.5-coder-0.5b**: Optimizat pentru programare și sarcini de codare

## Depanare

### „Comanda Foundry nu a fost găsită”

**Soluție:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### „Modelul nu s-a încărcat”

**Soluție:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### „Conexiunea la localhost a fost refuzată”

**Soluție:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Pașii următori

### Acțiuni imediate

1. **Experimentează** cu diferite modele și solicitări
2. **Modifică** aplicația de chat pentru a încerca diferite modele
3. **Creează** propriile solicitări și testează răspunsurile
4. **Explorează** Sesiunea 2: Crearea aplicațiilor RAG

### Parcurs de învățare avansată

1. **Sesiunea 2**: Creează soluții AI cu RAG (Generare augmentată prin regăsire (RAG))
2. **Sesiunea 3**: Compară diferite modele cu cod sursă deschis
3. **Sesiunea 4**: Lucrează cu modele de ultimă generație
4. **Sesiunea 5**: Creează sisteme AI cu mai mulți agenți

## Variabile de mediu (Opțional)

Pentru utilizări mai avansate, poți configura aceste variabile de mediu:

| Variabilă | Scop | Exemplu |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Model implicit de utilizat | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Suprascrie URL-ul punctului final | `http://localhost:<port>/v1` |

Creează un fișier `.env` în directorul proiectului tău:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Înlocuiește `<port>` cu portul afișat de `foundry server status`.

## Resurse suplimentare

### Documentație

- [Referință pentru Foundry Local Python SDK](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Ghid de instalare Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catalog de modele](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Cod exemplu

- **Exemplu Python Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplicație de chat completă, cu răspunsuri în flux
- **Notebook Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interactiv
- [Exemplul 01 din Module08](../Module08/samples/01/README.md) - Ghid rapid pentru chat REST
- [Exemplul 02 din Module08](../Module08/samples/02/README.md) - Integrare OpenAI SDK
- [Exemplul 03 din Module08](../Module08/samples/03/README.md) - Descoperirea și evaluarea comparativă a modelelor

### Comunitate

- [Discuții GitHub despre Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Comunitatea Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Durata sesiunii**: 30 de minute de activități practice + 15 minute de întrebări și răspunsuri
**Nivel de dificultate**: Începător
**Cerințe preliminare**: Windows 11/macOS 11+, Python 3.11+, acces de administrator

## Scenariu de exemplu pentru atelier

### Context din lumea reală

**Scenariu**: O echipă IT dintr-o companie trebuie să evalueze inferența AI pe dispozitiv pentru procesarea feedbackului sensibil al angajaților, fără a trimite date către servicii externe.

**Obiectivul tău**: Demonstrează că modelele AI locale pot oferi răspunsuri de calitate cu o latență sub o secundă, menținând în același timp confidențialitatea completă a datelor.

### Solicitări de testare

Folosește aceste solicitări pentru a-ți valida configurarea:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Criterii de succes

- ✅ Toate solicitările primesc răspunsuri în mai puțin de 2 secunde
- ✅ Nicio dată nu părăsește computerul local
- ✅ Răspunsurile sunt relevante și utile
- ✅ Aplicația ta de chat funcționează fără probleme

Această validare confirmă că instalarea Foundry Local este pregătită pentru atelierele avansate din sesiunile 2-6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->