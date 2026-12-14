# Module 08 : Pratique avec Microsoft Foundry Local – boîte à outils complète pour les développeurs

## Présentation

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) représente la nouvelle génération du développement de l’IA en périphérie, en fournissant aux développeurs des outils puissants pour créer, déployer et faire évoluer des applications d’IA localement, tout en maintenant une intégration transparente avec Azure AI Foundry. Ce module couvre Foundry Local de manière exhaustive, de l’installation au développement avancé d’agents.

**Technologies clés:**
- CLI et SDK Microsoft Foundry Local
- Intégration d’Azure AI Foundry
- Inférence de modèles sur l’appareil
- Mise en cache et optimisation des modèles locaux
- Architectures basées sur des agents

## Objectifs d’apprentissage

À la fin de ce module, vous pourrez :

- **Maîtriser Foundry Local**: Installer, configurer et optimiser l’environnement de développement Windows 11
- **Déployer divers modèles**: Exécuter localement des modèles phi, qwen, deepseek et GPT à l’aide de commandes CLI
- **Créer des solutions prêtes pour la production**: Créer des applications d’IA avec des techniques avancées de conception de prompts et d’intégration des données
- **Tirer parti de l’écosystème open source**: Intégrer des modèles Hugging Face et des contributions de la communauté
- **Développer des agents d’IA**: Créer des agents intelligents dotés de capacités d’ancrage et d’orchestration
- **Mettre en œuvre des modèles d’entreprise**: Créer des solutions d’IA modulaires et évolutives pour un déploiement en production

## Structure des sessions

### [1 : Bien démarrer avec Foundry Local](./01.FoundryLocalSetup.md)
**Objectif**: Installation, configuration de la CLI, déploiement des modèles et optimisation matérielle

**Sujets clés**: Installation complète • Commandes CLI • Mise en cache des modèles • Accélération matérielle • Déploiement multi-modèle

**Exemple**: [Démarrage rapide de REST Chat](./samples/01/README.md) • [Intégration du SDK OpenAI](./samples/02/README.md) • [Découverte et analyse comparative des modèles](./samples/03/README.md)

**Durée**: 2 à 3 heures | **Niveau**: Débutant

---

### [2 : Créer des solutions d’IA avec Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Objectif**: Conception avancée de prompts, intégration des données et connectivité cloud

**Sujets clés**: Conception de prompts • Intégration des données • Flux de travail Azure • Optimisation des performances • Surveillance

**Exemple**: [Application RAG Chainlit](./samples/04/README.md)

**Durée**: 2 à 3 heures | **Niveau**: Intermédiaire

---

### [3 : Modèles open source avec Foundry Local](./03.OpenSourceModels.md)
**Objectif**: Intégration de Hugging Face, stratégies BYOM et modèles communautaires

**Sujets clés**: Intégration de Hugging Face • Apportez votre propre modèle • Analyses de Model Mondays • Contributions de la communauté • Sélection des modèles

**Exemple**: [Orchestration multi-agent](./samples/05/README.md)

**Durée**: 2 à 3 heures | **Niveau**: Intermédiaire

---

### [4 : Explorer des modèles de pointe](./04.CuttingEdgeModels.md)
**Objectif**: LLM et SLM, mise en œuvre d’EdgeAI et démonstrations avancées

**Sujets clés**: Comparaison des modèles • Inférence en périphérie ou dans le cloud • Phi + ONNX Runtime • Application RAG Chainlit • Optimisation WebGPU

**Exemple**: [Routeur Models-as-Tools](./samples/06/README.md)

**Durée**: 3 à 4 heures | **Niveau**: Avancé

---

### [5 : Créer rapidement des agents propulsés par l’IA](./05.AIPoweredAgents.md)
**Objectif**: Architectures d’agents, prompts système, ancrage et orchestration

**Sujets clés**: Modèles de conception d’agents • Conception de prompts système • Techniques d’ancrage • Systèmes multi-agents • Déploiement en production

**Exemple**: [Orchestration multi-agent](./samples/05/README.md) • [Système multi-agent avancé](./samples/09/README.md)

**Durée**: 3 à 4 heures | **Niveau**: Avancé

---

### [6 : Foundry Local – Modèles comme outils](./06.ModelsAsTools.md)
**Objectif**: Solutions d’IA modulaires, mise à l’échelle en entreprise et modèles de production

**Sujets clés**: Modèles comme outils • Déploiement sur l’appareil • SDK/Intégration d’API • Architectures d’entreprise • Stratégies de mise à l’échelle

**Exemple**: [Routeur Models-as-Tools](./samples/06/README.md) • [Cadre Foundry Tools](./samples/10/README.md)

**Durée**: 3 à 4 heures | **Niveau**: Expert

---

### [7 : Modèles d’intégration directe d’API](./samples/07/README.md)
**Objectif**: Intégration pure par REST API, sans dépendance au SDK, pour un contrôle maximal

**Sujets clés**: Implémentation d’un client HTTP • Authentification personnalisée • Surveillance de l’état des modèles • Réponses en continu • Gestion des erreurs en production

**Exemple**: [Client API direct](./samples/07/README.md)

**Durée**: 2 à 3 heures | **Niveau**: Intermédiaire

---

### [8 : Application de chat native pour Windows 11](./samples/08/README.md)
**Objectif**: Création d’applications de chat natives modernes intégrant Foundry Local

**Sujets clés**: Développement Electron • Fluent Design System • Intégration native à Windows • Flux en temps réel • Conception d’interface de chat

**Exemple**: [Application de chat Windows 11](./samples/08/README.md)

**Durée**: 3 à 4 heures | **Niveau**: Avancé

---

### [9 : Orchestration multi-agent avancée](./samples/09/README.md)
**Objectif**: Coordination sophistiquée des agents, délégation de tâches spécialisées et flux de travail collaboratifs d’IA

**Sujets clés**: Coordination intelligente des agents • Modèles d’appel de fonctions • Communication entre agents • Orchestration des flux de travail • Mécanismes d’assurance qualité

**Exemple**: [Système multi-agent avancé](./samples/09/README.md)

**Durée**: 4 à 5 heures | **Niveau**: Expert

---

### [10 : Foundry Local comme cadre d’outils](./samples/10/README.md)
**Objectif**: Architecture axée sur les outils pour intégrer Foundry Local aux applications et aux cadres existants

**Sujets clés**: Intégration de LangChain • Fonctions Semantic Kernel • Cadres REST API • Outils CLI • Intégration Jupyter • Modèles de déploiement en production

**Exemple**: [Cadre Foundry Tools](./samples/10/README.md)

**Durée**: 4 à 5 heures | **Niveau**: Expert

## Prérequis

Par défaut, Foundry Local attribue un port dynamique. Les exemples Python qui utilisent le v2
SDK démarrent le service HTTP facultatif et lisent son URL à partir de `manager.urls`; les clients externes
peuvent avoir besoin du port indiqué par `foundry server status`.

### Configuration système requise
- **Système d’exploitation**: Windows 11 (22H2 ou version ultérieure)
- **Mémoire**: 16 Go de RAM (32 Go recommandés pour les modèles plus volumineux)
- **Stockage**: 50 Go d’espace libre pour la mise en cache des modèles
- **Matériel**: Appareil doté d’un NPU recommandé (PC Copilot+), GPU facultatif
- **Réseau**: Connexion Internet haut débit pour le téléchargement initial des modèles

### Environnement de développement
- Visual Studio Code avec l’extension AI Toolkit
- Python 3.11–3.13 et pip (compatible avec le fichier requirements partagé du Module08)
- Git pour le contrôle de version
- PowerShell ou Invite de commandes
- Azure CLI (facultatif pour l’intégration au cloud)

### Connaissances préalables
- Compréhension de base de l’IA/concepts d’apprentissage automatique
- Familiarité avec la ligne de commande
- Notions de base de la programmation Python
- Concepts des REST API
- Connaissances de base en conception de prompts et en inférence de modèles

## Calendrier du module

**Estimation totale des sections**: 28 à 38 heures en additionnant les estimations des dix sections. Plusieurs sections réutilisent les mêmes exemples ; cette somme ne représente donc pas le temps nécessaire pour réaliser une seule fois chaque exemple distinct.

| Session | Domaine principal | Exemples | Durée | Complexité |
|---------|------------|---------|------|------------|
|  1 | Configuration et notions de base | 01, 02, 03 | 2 à 3 heures | Débutant |
|  2 | Solutions d’IA | 04 | 2 à 3 heures | Intermédiaire |
|  3 | Open source | 05 | 2 à 3 heures | Intermédiaire |
|  4 | Modèles avancés | 06 | 3 à 4 heures | Avancé |
|  5 | Agents d’IA | 05, 09 | 3 à 4 heures | Avancé |
|  6 | Outils d’entreprise | 06, 10 | 3 à 4 heures | Expert |
|  7 | Intégration directe d’API | 07 | 2 à 3 heures | Intermédiaire |
|  8 | Application de chat Windows 11 | 08 | 3 à 4 heures | Avancé |
|  9 | Multi-agent avancé | 09 | 4 à 5 heures | Expert |
| 10 | Cadre d’outils | 10 | 4 à 5 heures | Expert |

## Ressources clés

**Documentation officielle:**
- [GitHub de Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Code source et exemples officiels
- [Documentation Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Guide complet d’installation et d’utilisation
- [Série Model Mondays](https://aka.ms/model-mondays) - Présentations hebdomadaires de modèles et tutoriels

**Communauté et assistance:**
- [Discussions Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Questions-réponses de la communauté et demandes de fonctionnalités
- [Communauté des développeurs Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Actualités récentes et bonnes pratiques

## Résultats d’apprentissage

À la fin de ce module, vous serez en mesure de :

### Maîtrise technique
- **Déployer et gérer**: des installations de Foundry Local dans des environnements de développement et de production
- **Intégrer des modèles**: Utiliser facilement diverses familles de modèles de Microsoft, Hugging Face et de la communauté
- **Créer des applications**: Créer des applications d’IA prêtes pour la production, dotées de fonctionnalités et d’optimisations avancées
- **Développer des agents**: Mettre en œuvre des agents d’IA sophistiqués dotés d’ancrage, de raisonnement et d’intégration d’outils

### Compréhension stratégique
- **Décisions d’architecture**: Faire des choix éclairés entre un déploiement local et un déploiement dans le cloud
- **Optimisation des performances**: Optimiser les performances d’inférence selon différentes configurations matérielles
- **Mise à l’échelle en entreprise**: Concevoir des applications évoluant des prototypes locaux aux déploiements en entreprise
- **Confidentialité et sécurité**: Mettre en œuvre des solutions d’IA respectueuses de la confidentialité grâce à l’inférence locale

### Capacités d’innovation
- **Prototypage rapide**: Créer et tester rapidement des concepts d’applications d’IA à travers les 10 modèles d’exemple
- **Intégration à la communauté**: Tirer parti des modèles open source et contribuer à l’écosystème
- **Modèles avancés**: Mettre en œuvre des modèles d’IA de pointe, notamment RAG, les agents et l’intégration d’outils
- **Maîtrise des cadres**: Intégration de niveau expert avec LangChain, Semantic Kernel, Chainlit et Electron
- **Déploiement en production**: Déployer des solutions d’IA évolutives, des prototypes locaux aux systèmes d’entreprise
- **Développement prêt pour l’avenir**: Créer des applications adaptées aux technologies et aux modèles d’IA émergents

## Pour commencer

1. **Configuration de l’environnement**: Vérifiez que vous disposez de Windows 11 et du matériel recommandé (voir Prérequis)
2. **Installer Foundry Local**: Suivez la session 1 pour effectuer l’installation et la configuration complètes
3. **Exécuter l’exemple 01**: Commencez par l’intégration REST API de base pour vérifier la configuration
4. **Parcourir les exemples**: Réalisez les exemples 01 à 10 pour acquérir une maîtrise complète

## Indicateurs de réussite

Suivez votre progression dans les 10 exemples complets :

### Niveau fondamental (Exemples 01 à 03)
- [ ] Installer et configurer Foundry Local avec succès
- [ ] Terminer l’intégration REST API (Exemple 01)
- [ ] Mettre en œuvre la compatibilité avec le SDK OpenAI (Exemple 02)
- [ ] Effectuer la découverte et l’analyse comparative des modèles (Exemple 03)

### Niveau applicatif (Exemples 04 à 06)
- [ ] Déployer et exécuter au moins 4 familles de modèles différentes
- [ ] Créer une application de clavardage RAG fonctionnelle (Exemple 04)
- [ ] Créer un système d’orchestration multi-agent (Exemple 05)
- [ ] Mettre en œuvre un routage intelligent des modèles (Exemple 06)

### Niveau d’intégration avancée (Exemples 07 à 10)
- [ ] Créer un client API prêt pour la production (Exemple 07)
- [ ] Développer une application de chat native pour Windows 11 (Exemple 08)
- [ ] Mettre en œuvre un système multi-agent avancé (Exemple 09)
- [ ] Créer un cadre d’outils complet (Exemple 10)

### Indicateurs de maîtrise
- [ ] Exécuter correctement les 10 exemples sans erreur
- [ ] Personnaliser au moins 3 exemples pour des cas d’utilisation précis
- [ ] Déployer au moins 2 exemples dans des environnements proches de la production
- [ ] Apporter des améliorations ou des extensions au code des exemples
- [ ] Intégrer les modèles Foundry Local à vos projets/personnels et professionnels

## Guide de démarrage rapide – Les 10 exemples

### Configuration de l’environnement (Requis pour tous les exemples)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Exemples fondamentaux (01-06)

**Exemple 01 : Démarrage rapide de REST Chat**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Exemple 02 : Intégration du SDK OpenAI**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Exemple 03 : Découverte et analyse comparative des modèles**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Exemple 04 : Application RAG Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Exemple 05 : Orchestration multi-agent**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Exemple 06 : Routeur Models-as-Tools**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Exemples d’intégration avancée (07-10)

**Exemple 07 : Client API direct**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Exemple 08 : Application de chat Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Exemple 09 : Système multi-agent avancé**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Exemple 10 : Framework Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Résolution des problèmes courants

**Erreurs de connexion à Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problèmes de chargement des modèles**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problèmes de dépendances**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Résumé

Ce module représente la pointe du développement de l’IA en périphérie, en combinant les outils Microsoft de niveau entreprise avec la flexibilité et l’innovation de l’écosystème open source. En maîtrisant Foundry Local à travers les 10 exemples complets, vous serez à l’avant-garde du développement d’applications d’IA.

**Parcours d’apprentissage complet:**
- **Fondamentaux** (Exemples 01 à 03): intégration d’API et gestion des modèles
- **Applications** (Exemples 04 à 06): RAG, agents et routage intelligent 
- **Avancé** (Exemples 07 à 10): frameworks de production et intégration en entreprise

Pour l’intégration d’Azure OpenAI (Session 2), consultez les fichiers README des exemples individuels pour connaître les variables d’environnement requises et les paramètres de version de l’API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->