# AGENTS.md

> **Guide du développeur pour contribuer à EdgeAI for Beginners**
> 
> Ce document fournit des informations complètes aux développeurs, aux agents d’IA et aux contributeurs qui travaillent sur ce dépôt. Il couvre la configuration, les flux de travail de développement, les tests et les bonnes pratiques.
> 
> **Dernière mise à jour**: 12 décembre 2026 | **Version du document**: 3.1

## Table des matières

- [Présentation du projet](#project-overview)
- [Structure du dépôt](#repository-structure)
- [Prérequis](#prerequisites)
- [Commandes de configuration](#setup-commands)
- [Flux de travail de développement](#development-workflow)
- [Instructions de test](#testing-instructions)
- [Conventions de style du code](#code-style-guidelines)
- [Consignes relatives aux demandes de tirage](#pull-request-guidelines)
- [Système de traduction](#translation-system)
- [Intégration de Foundry Local](#foundry-local-integration)
- [Génération et déploiement](#build-and-deployment)
- [Problèmes fréquents et dépannage](#common-issues-and-troubleshooting)
- [Ressources supplémentaires](#additional-resources)
- [Notes propres au projet](#project-specific-notes)
- [Obtenir de l’aide](#getting-help)

## Présentation du projet

EdgeAI for Beginners est un dépôt pédagogique complet consacré au développement de l’IA en périphérie avec des petits modèles de langage (SLM). Le cours présente les principes fondamentaux de l’IA en périphérie, le déploiement de modèles, les techniques d’optimisation et des implémentations prêtes pour la production avec Microsoft Foundry Local et divers frameworks d’IA.

**Technologies clés:**
- Python 3.8+ pour les exemples généraux ; Python 3.11+ pour les exemples utilisant le SDK Foundry Local
- .NET C# (AI/Exemples ML)
- JavaScript/Node.js avec Electron (pour les applications de bureau)
- SDK Microsoft Foundry Local
- Microsoft Windows ML 
- VSCode AI Toolkit
- SDK OpenAI
- Frameworks d’IA : LangChain, Semantic Kernel, Chainlit
- Optimisation des modèles : Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Type de dépôt:** Dépôt de contenu pédagogique comprenant 8 modules et 10 exemples d’applications complets

**Architecture:** Parcours d’apprentissage en plusieurs modules avec des exemples pratiques illustrant les modèles de déploiement de l’IA en périphérie

## Structure du dépôt

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Prérequis

### Outils requis

- **Python 3.11+** - Pour les exemples utilisant Foundry Local SDK 2.5.0 ; les autres exemples peuvent avoir leurs propres exigences
- **Node.js 16+** - Pour l’application exemple Electron
- **Git** - Pour le contrôle de version
- **Microsoft Foundry Local** - Pour exécuter des modèles d’IA localement

### Outils recommandés

- **Visual Studio Code** - Avec les extensions Python, Jupyter et Pylance
- **Windows Terminal** - Pour une meilleure expérience en ligne de commande (pour les utilisateurs de Windows)
- **Docker** - Pour le développement conteneurisé (facultatif)

### Configuration requise

- **RAM**: 8 Go minimum, 16 Go ou plus recommandés pour les scénarios utilisant plusieurs modèles
- **Stockage**: 10 Go ou plus d’espace libre pour les modèles et les dépendances
- **Système d’exploitation**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **Matériel**: Processeur avec prise en charge d’AVX2 ; GPU (CUDA, NPU Qualcomm) facultatifs, mais recommandés

### Connaissances préalables

- Connaissances de base en programmation Python
- Familiarité avec les interfaces de ligne de commande
- Compréhension des concepts d’IA/et de ML (pour le développement d’exemples)
- Flux de travail Git et processus de demande de tirage

## Commandes de configuration

### Configuration du dépôt

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configuration des exemples Python (Exemples Module08 et Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Configuration des exemples Node.js (Exemple 08 - Application de clavardage Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Configuration de Foundry Local

Foundry Local est nécessaire pour exécuter les exemples. Téléchargez-le et installez-le depuis le dépôt officiel :

**Installation:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manuel**: Télécharger depuis la [page des versions](https://github.com/microsoft/Foundry-Local/releases)

**Démarrage rapide:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Remarque**: Foundry Local sélectionne automatiquement la variante de modèle la mieux adaptée à votre matériel (GPU CUDA, NPU Qualcomm ou processeur).

### État GA et recommandations relatives à l’API

- Microsoft a annoncé la disponibilité générale de Foundry Local, mais ne supposez pas que tous les SDK ou outils ont le même cycle de vie. Au 13/12/2026, le dernier paquet Python, `foundry-local-sdk` 2.5.0, est classé Alpha sur PyPI ; le paquet précédent 1.2.4 est également classé Alpha. Utilisez le paquet 2.5.0 épinglé pour ces exemples, mais décrivez son API Python comme étant en version Alpha jusqu’à ce que les métadonnées officielles du paquet indiquent une version GA.
- L’interface CLI de Foundry Local est en préversion dans Microsoft Learn. La dernière version de l’interface CLI est `cli-preview-0.14.0`; décrivez les instructions de l’interface CLI comme étant en préversion, et non en disponibilité générale.
- Les exemples cloud Azure du cours utilisent l’API compatible OpenAI v1 de Microsoft Foundry Models, en disponibilité générale. Définissez l’URL de base sur `<resource-endpoint>/openai/v1/`; n’ajoutez pas de paramètre `api-version` daté. Le cours n’utilise pas actuellement `azure-ai-projects`; ne l’ajoutez donc pas comme dépendance inutilisée.
- La version minimale du client OpenAI pour Python dans les environnements de cours est `3.68.0`. Veillez à ce que cette version minimale soit cohérente dans les fichiers requirements et les cellules d’installation des notebooks.

Références officielles sur l’état :

- [Annonce de disponibilité générale de Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [SDK Foundry Local pour Python sur PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Référence de l’interface CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Cycle de vie de l’API v1 de Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [SDK OpenAI pour Python sur PyPI](https://pypi.org/project/openai/)

## Flux de travail de développement

### Développement du contenu

Ce dépôt contient principalement du contenu pédagogique en **Markdown**. Lors de modifications :

1. Modifiez les fichiers `.md` dans les répertoires de module appropriés
2. Suivez les conventions de mise en forme existantes
3. Vérifiez l’exactitude et le fonctionnement des exemples de code
4. Mettez à jour le contenu traduit correspondant si nécessaire (ou laissez l’automatisation s’en charger)

### Développement des applications exemples

Pour les exemples Python du Module08 (exemples 01-07, 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Pour les exemples Python du Workshop :
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Pour l’exemple Electron (exemple 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Tester les applications exemples

Les exemples Python ne disposent pas de tests automatisés, mais vous pouvez les valider en les exécutant :
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

L’exemple Electron dispose d’une infrastructure de test :
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instructions de test

### Validation du contenu

Le dépôt utilise des flux de traduction automatisés. Aucun test manuel n’est nécessaire pour les traductions.

**Validation manuelle des modifications de contenu:**
1. Vérifiez le rendu Markdown en prévisualisant les fichiers `.md` fichiers
2. Vérifiez que tous les liens pointent vers des cibles valides
3. Testez les extraits de code inclus dans la documentation
4. Vérifiez que les images s’affichent correctement

### Tests des applications exemples

**Les exemples du/Module08/08 (pour l’application Electron) font l’objet de tests complets:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Les exemples Python doivent être testés manuellement:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Conventions de style du code

### Contenu Markdown

- Utilisez une hiérarchie de titres cohérente (# pour le titre, ## pour les sections principales, ### pour les sous-sections)
- Incluez des blocs de code avec les identifiants de langage : ```python, ```bash, ```javascript
- Respectez la mise en forme existante des tableaux, listes et mises en évidence
- Veillez à la lisibilité des lignes (visez ~80 à 100 caractères, sans que ce soit une règle stricte)
- Utilisez des liens relatifs pour les références internes

### Conventions de style du code Python

- Respectez les conventions PEP 8
- Utilisez des annotations de type lorsque c’est pertinent
- Ajoutez des docstrings aux fonctions et aux classes
- Utilisez des noms de variables explicites
- Veillez à ce que les fonctions soient ciblées et concises

### JavaScript/Conventions de style du code Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Conventions principales:**
- Configuration ESLint fournie dans l’exemple 08
- Prettier pour la mise en forme du code
- Utilisez la syntaxe moderne ES6+
- Respectez les conventions existantes dans la base de code

## Consignes relatives aux demandes de tirage

### Processus de contribution

1. **Créez un fork du dépôt** et créez une branche à partir de `main`
2. **Effectuez vos modifications** en respectant les conventions de style du code
3. **Effectuez des tests approfondis** en suivant les instructions de test ci-dessus
4. **Créez des commits avec des messages clairs** en respectant le format Conventional Commits
5. **Poussez vos modifications vers votre fork** et créez une demande de tirage
6. **Répondez aux commentaires** des responsables de la maintenance pendant la revue

### Convention de nommage des branches

- `feature/<module>-<description>` - Pour les nouvelles fonctionnalités ou le nouveau contenu
- `fix/<module>-<description>` - Pour les corrections de bogues
- `docs/<description>` - Pour les améliorations de la documentation
- `refactor/<description>` - Pour la refactorisation du code

### Format des messages de commit

Respectez [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Exemples:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Format du titre
```
[ModuleXX] Brief description of change
```
ou
```
[Module08/samples/XX] Description for sample changes
```

### Code de conduite

Tous les contributeurs doivent respecter le [Code de conduite de Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/). Veuillez consulter le fichier [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) avant de contribuer.

### Avant de soumettre

**Pour les modifications de contenu:**
- Prévisualisez tous les fichiers Markdown modifiés
- Vérifiez que les liens et les images fonctionnent
- Vérifiez la présence de fautes de frappe et d’erreurs grammaticales

**Pour les modifications apportées aux exemples de code (Exemples du/Module08/08):**
```bash
npm run lint
npm test
```

**Pour les modifications apportées aux exemples Python:**
- Vérifiez que l’exemple s’exécute correctement
- Vérifiez que la gestion des erreurs fonctionne
- Vérifiez la compatibilité avec Foundry Local

### Processus de revue

- Les modifications du contenu pédagogique sont examinées pour en vérifier l’exactitude et la clarté
- Le bon fonctionnement des exemples de code est testé
- Les mises à jour des traductions sont traitées automatiquement par GitHub Actions

## Système de traduction

**IMPORTANT:** Ce dépôt utilise la traduction automatisée via GitHub Actions.

- Les traductions se trouvent dans le `/translations/` répertoire (plus de 50 langues)
- Automatisées via le flux de travail `co-op-translator.yml` workflow
- **NE modifiez PAS manuellement les fichiers de traduction** - ils seront écrasés
- Modifiez uniquement les fichiers source anglais à la racine et dans les répertoires de module
- Les traductions sont générées automatiquement lors d’un push vers la branche `main` branche

## Intégration de Foundry Local

La plupart des exemples du Module08 nécessitent que Microsoft Foundry Local soit en cours d’exécution.

### Installation et configuration

**Installer Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installer le SDK Python:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Démarrer Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Utilisation du SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Vérification de Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variables d’environnement pour les exemples

La plupart des exemples utilisent ces variables d’environnement :
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Remarque**: Foundry Local SDK 2.5.0 effectue l’inférence dans le processus par défaut. Les exemples qui utilisent HTTP compatible OpenAI doivent démarrer explicitement le service web facultatif et utiliser l’URL indiquée par celui-ci. Les alias du catalogue et les variantes disponibles dépendent du matériel et peuvent évoluer au fil du temps. Le paquet Python est classé Alpha ; l’interface CLI est en préversion.

## Génération et déploiement

### Déploiement du contenu

Ce dépôt est principalement constitué de documentation : aucun processus de génération n’est nécessaire pour le contenu.

### Génération des applications exemples

**Application Electron (Exemples du/Module08/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Exemples Python:**
Aucun processus de génération : les exemples s’exécutent directement avec l’interpréteur Python.

## Problèmes fréquents et dépannage

> **Conseil**: Consultez les [problèmes GitHub](https://github.com/microsoft/edgeai-for-beginners/issues) pour connaître les problèmes et solutions répertoriés.

### Problèmes critiques (Bloquant)

#### Foundry Local n’est pas en cours d’exécution
**Problème:** Les exemples échouent avec des erreurs de connexion

**Solution:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Problèmes fréquents (Modéré)

#### Problèmes liés à l’environnement virtuel Python
**Problème:** Erreurs d’importation de modules

**Solution:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problèmes de génération Electron
**Problème:** Échec de npm install ou de la génération

**Solution:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problèmes de flux de travail (Mineur)

#### Conflits liés au flux de traduction
**Problème:** Une demande de tirage de traduction entre en conflit avec vos modifications

**Solution:**
- Modifiez uniquement les fichiers source anglais
- Laissez le flux de traduction automatisé gérer les traductions
- En cas de conflit, fusionnez `main` dans votre branche après la fusion des traductions

#### Échecs de téléchargement de modèles
**Problème:** Foundry Local ne parvient pas à télécharger les modèles

**Solution:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Ressources supplémentaires

### Parcours d’apprentissage
- **Parcours débutant:** Modules 01-02 (7 à 9 heures)
- **Parcours intermédiaire:** Modules 03-04 (9 à 11 heures)
- **Parcours avancé:** Modules 05-07 (12 à 15 heures)
- **Parcours expert:** Module 08 (8 à 10 heures)
- **Atelier pratique:** Matériel de l’atelier (6 à 8 heures)

### Contenu clé des modules
- **Module01:** Principes fondamentaux de l’IA en périphérie et études de cas réelles
- **Module02:** Petits modèles de langage (SLM) familles et architectures
- **Module03:** Stratégies de déploiement local et dans le cloud
- **Module04:** Optimisation des modèles avec plusieurs frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps - opérations de production
- **Module06:** Agents IA et appels de fonctions
- **Module07:** Implémentations spécifiques aux plateformes
- **Module08:** Boîte à outils Foundry Local avec 10 exemples complets

### Dépendances externes
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Environnement d’exécution de modèles d’IA locaux avec une API compatible avec OpenAI
  - [Documentation](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework d’optimisation
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Boîte à outils d’optimisation de modèles
- [OpenVINO](https://docs.openvino.ai/) - Boîte à outils d’optimisation d’Intel

## Notes propres au projet

### Applications d’exemple du Module08

Le dépôt comprend 10 applications d’exemple complètes :

1. **01-Démarrage rapide du chat REST** - Intégration de base du SDK OpenAI
2. **02-Intégration du SDK OpenAI** - Fonctionnalités avancées du SDK
3. **03-Découverte et évaluation comparative des modèles** - Outils de comparaison de modèles
4. **04-Application RAG Chainlit** - Génération augmentée par récupération
5. **05-Orchestration multi-agents** - Coordination de base des agents
6. **06-Routeur de modèles en tant qu’outils** - Routage intelligent des modèles
7. **07-Client API direct** - Intégration de bas niveau de l’API
8. **08-Application de chat pour Windows 11** - Application de bureau Electron native
9. **09-Système multi-agents avancé** - Orchestration complexe des agents
10. **10-Framework Foundry Tools** - LangChain/intégration de Semantic Kernel

### Applications d’exemple de l’atelier

L’atelier comprend 6 sessions progressives avec des implémentations pratiques :

1. **Session 01** - Démarrage du chat avec intégration de Foundry Local
2. **Session 02** - Pipeline RAG et évaluation avec RAGAS
3. **Session 03** - Évaluation comparative de modèles open source
4. **Session 04** - Comparaison et sélection de modèles
5. **Session 05** - Systèmes d’orchestration multi-agents
6. **Session 06** - Routage des modèles et gestion des pipelines

Chaque exemple présente différents aspects du développement de l’IA en périphérie avec Foundry Local.

### Considérations relatives aux performances

- Les petits modèles de langage (SLM) sont optimisés pour le déploiement en périphérie (2 à 16 Go de RAM)
- L’inférence locale offre des temps de réponse de 50 à 500 ms
- Les techniques de quantification permettent de réduire la taille de 75 % tout en conservant 85 % des performances
- Fonctionnalités de conversation en temps réel avec des modèles locaux

### Sécurité et confidentialité

- Tout le traitement s’effectue localement : aucune donnée n’est envoyée vers le cloud
- Convient aux applications sensibles en matière de confidentialité (santé, finance)
- Répond aux exigences de souveraineté des données
- Foundry Local fonctionne entièrement sur du matériel local

## Obtenir de l’aide

### Documentation

- **README principal**: [README.md](README.md) - Présentation du dépôt et parcours d’apprentissage
- **Guide d’étude**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Ressources d’apprentissage et calendrier
- **Assistance**: [SUPPORT.md](SUPPORT.md) - Comment obtenir de l’aide
- **Sécurité**: [SECURITY.md](SECURITY.md) - Signaler des problèmes de sécurité

### Assistance de la communauté

- **Problèmes GitHub**: [Signaler des bogues ou demander des fonctionnalités](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Discussions GitHub**: [Poser des questions et partager des idées](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problèmes Foundry Local**: [Problèmes techniques liés à Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contact

- **Responsables de maintenance**: Consultez [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problèmes de sécurité**: Suivez la procédure de divulgation responsable décrite dans [SECURITY.md](SECURITY.md)
- **Assistance Microsoft**: Pour obtenir de l’assistance aux entreprises, contactez le service clientèle de Microsoft

### Ressources supplémentaires

- **Microsoft Learn**: [Parcours d’apprentissage sur l’IA et l’apprentissage automatique](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentation de Foundry Local**: [Documentation officielle](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Exemples de la communauté**: Consultez [Discussions GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) pour découvrir les contributions de la communauté

---

**Ce dépôt pédagogique a pour objectif d’enseigner le développement de l’IA en périphérie. La principale façon de contribuer consiste à améliorer le contenu pédagogique et à ajouter/à améliorer les applications d’exemple qui illustrent les concepts de l’IA en périphérie.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->