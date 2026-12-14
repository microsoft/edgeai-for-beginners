# Session 1 : Premiers pas avec Foundry Local

## Résumé

Apprenez à installer, configurer et exécuter vos premiers modèles d’IA avec Microsoft Foundry Local. Cette session pratique vous guide pas à pas dans l’inférence locale, de l’installation à la création de votre première application de chat avec des modèles tels que Phi-4, Qwen et DeepSeek.

**État de disponibilité:** Foundry Local est un produit en disponibilité générale, mais le package du SDK Python actuel
est classé Alpha sur PyPI et l’interface de ligne de commande (CLI) est en préversion. Cet atelier
utilise le package du SDK actuel dans ses exemples ; consultez l’ [état du package](https://pypi.org/project/foundry-local-sdk/)
et le [cycle de vie de la CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
avant d’utiliser ces interfaces en production.

## Objectifs d’apprentissage

À la fin de cette session, vous pourrez :

- **Installer et configurer**: Configurer Foundry Local et vérifier correctement son installation
- **Maîtriser les opérations de la CLI**: Utiliser la CLI de Foundry Local pour gérer et déployer des modèles
- **Exécuter votre premier modèle**: Déployer et utiliser avec succès un modèle d’IA local
- **Créer une application de chat**: Créer une application de chat simple avec le SDK Python Foundry Local
- **Comprendre l’IA locale**: Comprendre les principes fondamentaux de l’inférence locale et de la gestion des modèles

## Prérequis

### Configuration requise

- **Windows**: Windows 11 (22H2 ou version ultérieure) OU **macOS**: macOS 11+ (prise en charge limitée)
- **RAM**: 8 Go minimum, 16 Go ou plus recommandés
- **Stockage**: Au moins 10 Go d’espace libre pour les modèles
- **Python**: Version 3.11 ou ultérieure installée
- **Accès administrateur**: Privilèges d’administrateur requis pour l’installation

### Environnement de développement

- Visual Studio Code avec l’extension Python (recommandé)
- Accès à la ligne de commande (PowerShell sous Windows, Terminal sous macOS)
- Git pour cloner des dépôts (facultatif)

## Déroulement de l’atelier (30 minutes)

### Étape 1 : installer Foundry Local (5 minutes)

#### Installation sous Windows

Installez Foundry Local à l’aide du gestionnaire de packages Windows :

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Autre méthode : téléchargez directement depuis [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Installation sous macOS (Prise en charge limitée)

> [!NOTE]
> La prise en charge de macOS est actuellement en préversion. Consultez la documentation officielle pour connaître les dernières disponibilités.

Si cette option est disponible, installez-le avec Homebrew :

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Autres possibilités pour les utilisateurs de macOS:**
- Utiliser une machine virtuelle Windows 11 (Parallels/UTM) et suivre les étapes pour Windows
- L’exécuter dans un conteneur si cette option est disponible et le configurer `FOUNDRY_LOCAL_ENDPOINT`

### Étape 2 : vérifier l’installation (3 minutes)

Après l’installation, redémarrez votre terminal et vérifiez que Foundry Local fonctionne :

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

Le résultat attendu doit afficher des informations de version et les commandes disponibles.

### Étape 3 : configurer l’environnement Python (5 minutes)

Créez un environnement Python dédié à cet atelier :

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

### Étape 4 : exécuter votre premier modèle (7 minutes)

Exécutons maintenant notre premier modèle d’IA localement!

#### Commencez avec Phi-4 Mini (Premier modèle recommandé)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Cette commande télécharge le modèle (la première fois) et démarre automatiquement le service Foundry Local.

#### Vérifier les éléments en cours d’exécution

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Essayer d’autres modèles

Une fois phi-4-mini opérationnel, essayez d’autres modèles :

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Étape 5 : créer votre première application de chat (10 minutes)

Créons maintenant une application Python qui utilise les modèles que nous venons de démarrer.

#### Créer le script de chat

Créez un nouveau fichier nommé `my_first_chat.py` (ou utilisez l’exemple fourni):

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
> **Exemples associés**: Pour une utilisation plus avancée, consultez :
>
> - **Exemple Python**: `Workshop/samples/session01/chat_bootstrap.py` - Comprend les réponses en continu et la gestion des erreurs
> - **Notebook Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Version interactive avec des explications détaillées

#### Tester votre application de chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Autre méthode : utiliser directement les exemples fournis

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

Ou explorer le notebook interactif
Ouvrez le notebook/notebooks/session01_chat_bootstrap.ipynb dans VS Code

Essayez ces exemples de conversation :

- « Qu’est-ce que Microsoft Foundry Local ? »
- « Citez 3 avantages à exécuter des modèles d’IA localement »
- « Aidez-moi à comprendre l’IA en périphérie »

## Ce que vous avez accompli

Félicitations! Vous avez réussi à :

1. ✅ **Installer Foundry Local** et vérifier son bon fonctionnement
2. ✅ **Démarrer votre premier modèle d’IA** (qwen3-0.6b) localement
3. ✅ **Tester différents modèles** à l’aide de la ligne de commande
4. ✅ **Créer une application de chat** qui se connecte à votre IA locale
5. ✅ **Faire l’expérience de l’inférence d’IA locale** sans dépendre du cloud

## Comprendre ce qui s’est passé

### Inférence d’IA locale

- Vos modèles d’IA s’exécutent entièrement sur votre ordinateur
- Aucune donnée n’est envoyée vers le cloud
- Les réponses sont générées localement à l’aide de votre processeur/GPU
- La confidentialité et la sécurité sont préservées

### Gestion des modèles

- `foundry run` télécharge et démarre les modèles
- **SDK Foundry Local 2.5.0** initialise le gestionnaire, le service web facultatif et le modèle du catalogue
- Les modèles sont mis en cache localement pour une utilisation ultérieure
- Il est possible de télécharger plusieurs modèles, mais en général un seul s’exécute à la fois
- Le service gère automatiquement le cycle de vie des modèles

### Approches avec le SDK et la CLI

- **Approche avec la CLI**: Gestion manuelle des modèles avec `foundry run <model>`
- **Approche avec le SDK**: Initialiser `FoundryLocalManager` avec `Configuration`, puis télécharger/charger un modèle du catalogue
- **Recommandation**: Utilisez le SDK pour les applications et la CLI pour les tests et l’exploration

## Référence des commandes courantes

### Commandes CLI essentielles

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

### Modèles recommandés

- **qwen3-0.6b**: Petit modèle de démarrage compatible avec le processeur
- **phi-4-mini**: Modèle généraliste plus volumineux
- **qwen2.5-0.5b**: Inférence la plus rapide, utilisation minimale de la mémoire
- **gpt-oss-20b**: Réponses de meilleure qualité, nécessite davantage de ressources
- **qwen2.5-coder-0.5b**: Optimisé pour la programmation et les tâches liées au code

## Résolution des problèmes

### « Commande Foundry introuvable »

**Solution:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### « Échec du chargement du modèle »

**Solution:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### « Connexion refusée sur localhost »

**Solution:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Étapes suivantes

### Prochaines actions

1. **Expérimentez** avec différents modèles et invites
2. **Modifiez** votre application de chat pour essayer différents modèles
3. **Créez** vos propres invites et testez les réponses
4. **Découvrez** la session 2 : créer des applications RAG

### Parcours d’apprentissage avancé

1. **Session 2**: Créer des solutions d’IA avec RAG (génération augmentée par récupération)
2. **Session 3**: Comparer différents modèles open source
3. **Session 4**: Utiliser des modèles de pointe
4. **Session 5**: Créer des systèmes d’IA multi-agents

## Variables d’environnement (Facultatif)

Pour une utilisation plus avancée, vous pouvez définir les variables d’environnement suivantes :

| Variable | Objectif | Exemple |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modèle par défaut à utiliser | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Remplacer l’URL du point de terminaison | `http://localhost:<port>/v1` |

Créez un fichier `.env` dans le répertoire de votre projet :
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Remplacez `<port>` par le port indiqué par `foundry server status`.

## Ressources supplémentaires

### Documentation

- [Référence du SDK Python Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Guide d’installation de Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catalogue de modèles](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Exemples de code

- **Exemple Python de la session 01**: `Workshop/samples/session01/chat_bootstrap.py` - Application de chat complète avec réponses en continu
- **Notebook de la session 01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutoriel interactif
- [Exemple 01 du module 08](../Module08/samples/01/README.md) - Démarrage rapide du chat REST
- [Exemple 02 du module 08](../Module08/samples/02/README.md) - Intégration du SDK OpenAI
- [Exemple 03 du module 08](../Module08/samples/03/README.md) - Découverte et évaluation comparative des modèles

### Communauté

- [Discussions GitHub sur Foundry Local](https://github.com/microsoft/Foundry-Local/discussions)
- [Communauté Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Durée de la session**: 30 minutes de travaux pratiques + 15 minutes de questions-réponses
**Niveau de difficulté**: Débutant
**Prérequis**: Windows 11/macOS 11+, Python 3.11+, accès administrateur

## Exemple de scénario pour l’atelier

### Contexte réel

**Scénario**: Une équipe informatique d’entreprise doit évaluer l’inférence d’IA sur l’appareil pour traiter les commentaires confidentiels des employés sans envoyer de données à des services externes.

**Votre objectif**: Démontrer que les modèles d’IA locaux peuvent fournir des réponses de qualité en moins d’une seconde, tout en préservant entièrement la confidentialité des données.

### Invites de test

Utilisez ces invites pour vérifier votre configuration :

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Critères de réussite

- ✅ Toutes les invites obtiennent une réponse en moins de 2 secondes
- ✅ Aucune donnée ne quitte votre ordinateur local
- ✅ Les réponses sont pertinentes et utiles
- ✅ Votre application de chat fonctionne correctement

Cette validation garantit que votre configuration Foundry Local est prête pour les ateliers avancés des sessions 2 à 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->