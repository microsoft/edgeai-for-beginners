# Guide de développement de l’IA Edge pour Windows

## Introduction

Bienvenue dans le développement de l’IA Edge pour Windows : ce guide complet vous accompagne dans la création d’applications intelligentes qui tirent parti de l’IA exécutée sur l’appareil grâce à la plateforme Windows AI Foundry de Microsoft. Il s’adresse tout particulièrement aux développeurs Windows qui souhaitent intégrer des fonctionnalités d’IA Edge de pointe à leurs applications tout en exploitant pleinement l’accélération matérielle Windows.

### Les atouts de l’IA sous Windows

Windows AI Foundry est une plateforme unifiée, fiable et sécurisée qui prend en charge l’ensemble du cycle de vie du développement de l’IA : de la sélection et du réglage fin des modèles à leur optimisation et leur déploiement sur des architectures CPU, GPU, NPU et de cloud hybride. Cette plateforme démocratise le développement de l’IA en proposant :

- **Abstraction matérielle**: Déploiement fluide sur les puces AMD, Intel, NVIDIA et Qualcomm
- **Intelligence sur l’appareil**: IA respectueuse de la confidentialité qui s’exécute entièrement sur le matériel local
- **Performances optimisées**: Modèles préoptimisés pour les configurations matérielles Windows
- **Prêt pour l’entreprise**: Fonctionnalités de sécurité et de conformité de niveau production

### Windows ML 
Windows Machine Learning (ML) permet aux développeurs C#, C++ et Python d’exécuter localement des modèles d’IA ONNX sur des PC Windows via ONNX Runtime, avec une gestion automatique des fournisseurs d’exécution pour différents matériels (CPU, GPU, NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) peut être utilisé avec des modèles provenant de PyTorch, Tensorflow/Keras, TFLite, scikit-learn et d’autres frameworks.


![WindowsML Schéma illustrant un modèle ONNX passant par Windows ML avant d’atteindre les NPU, GPU et CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML fournit une copie partagée d’ONNX Runtime à l’échelle de Windows, ainsi que la possibilité de télécharger dynamiquement des fournisseurs d’exécution (EP).

### Pourquoi choisir Windows pour l’IA Edge ?

**Prise en charge universelle du matériel**
Windows ML optimise automatiquement le matériel dans l’ensemble de l’écosystème Windows, afin que vos applications d’IA offrent des performances optimales, quelle que soit l’architecture de la puce sous-jacente.

**Environnement d’exécution de l’IA intégré**
Le moteur d’inférence Windows ML intégré élimine les configurations complexes et permet aux développeurs de se concentrer sur la logique de l’application plutôt que sur les questions d’infrastructure.

**Optimisation pour les PC Copilot+**
API spécialement conçues pour les appareils Windows de nouvelle génération dotés d’unités de traitement neuronal dédiées (NPU) offrant des performances par watt exceptionnelles.

**Écosystème de développement**
Des outils complets, notamment l’intégration à Visual Studio, une documentation exhaustive et des exemples d’applications qui accélèrent les cycles de développement.

## Objectifs d’apprentissage

À l’issue de ce guide de développement de l’IA Edge pour Windows, vous maîtriserez les compétences essentielles à la création d’applications d’IA prêtes pour la production sur la plateforme Windows.

### Compétences techniques fondamentales

**Maîtrise de Windows AI Foundry**
- Comprendre l’architecture et les composants de la plateforme Windows AI Foundry
- Parcourir l’ensemble du cycle de développement de l’IA dans l’écosystème Windows
- Appliquer les bonnes pratiques de sécurité aux applications d’IA exécutées sur l’appareil
- Optimiser les applications pour différentes configurations matérielles Windows

**Maîtrise de l’intégration des API**
- Maîtriser les API Windows AI pour les applications de texte, de vision et multimodales
- Intégrer le modèle linguistique Phi Silica pour la génération de texte et le raisonnement
- Déployer des fonctionnalités de vision par ordinateur à l’aide des API intégrées de traitement d’images
- Personnaliser des modèles préentraînés à l’aide de LoRA (adaptation de bas rang) techniques

**Mise en œuvre de Foundry Local**
- Parcourir, évaluer et déployer des modèles linguistiques open source à l’aide de l’interface CLI Foundry Local
- Comprendre l’optimisation et la quantification des modèles pour un déploiement local
- Mettre en œuvre des fonctionnalités d’IA hors ligne, utilisables sans connexion Internet
- Gérer le cycle de vie et les mises à jour des modèles dans les environnements de production

**Déploiement avec Windows ML**
- Intégrer des modèles ONNX personnalisés dans des applications Windows à l’aide de Windows ML
- Tirer parti de l’accélération matérielle automatique sur les architectures CPU, GPU et NPU
- Mettre en œuvre l’inférence en temps réel avec une utilisation optimale des ressources
- Concevoir des applications d’IA évolutives pour différentes catégories d’appareils Windows

### Compétences en développement d’applications

**Développement Windows multiplateforme**
- Créer des applications basées sur l’IA avec .NET MAUI pour un déploiement universel sous Windows
- Intégrer des fonctionnalités d’IA dans des applications Win32, UWP et des applications Web progressives
- Mettre en œuvre des interfaces adaptatives qui tiennent compte de l’état du traitement de l’IA
- Gérer les opérations d’IA asynchrones en offrant une expérience utilisateur adaptée

**Optimisation des performances**
- Évaluer et optimiser les performances d’inférence de l’IA sur différentes configurations matérielles
- Mettre en œuvre une gestion efficace de la mémoire pour les grands modèles linguistiques
- Concevoir des applications qui s’adaptent de façon élégante aux capacités matérielles disponibles
- Appliquer des stratégies de mise en cache aux opérations d’IA fréquemment utilisées

**Préparation à la production**
- Mettre en œuvre une gestion complète des erreurs et des mécanismes de repli
- Concevoir la télémétrie et la surveillance des performances des applications d’IA
- Appliquer les bonnes pratiques de sécurité au stockage et à l’exécution locaux des modèles d’IA
- Planifier des stratégies de déploiement pour les applications d’entreprise et grand public

### Compréhension commerciale et stratégique

**Architecture des applications d’IA**
- Concevoir des architectures hybrides qui optimisent le traitement local et le traitement de l’IA dans le cloud
- Évaluer les compromis entre la taille du modèle, la précision et la vitesse d’inférence
- Planifier des architectures de flux de données qui préservent la confidentialité tout en permettant l’intelligence
- Mettre en œuvre des solutions d’IA économiques qui évoluent avec les besoins des utilisateurs

**Positionnement sur le marché**
- Comprendre les avantages concurrentiels des applications d’IA natives Windows
- Déterminer les cas d’usage où l’IA exécutée sur l’appareil offre une expérience utilisateur supérieure
- Élaborer des stratégies de mise sur le marché pour les applications Windows enrichies par l’IA
- Positionner les applications de façon à tirer parti des avantages de l’écosystème Windows

## Exemples d’IA du Windows App SDK

Le Windows App SDK propose de nombreux exemples illustrant l’intégration de l’IA dans différents frameworks et scénarios de déploiement. Ces exemples constituent des références essentielles pour comprendre les modèles de développement de l’IA sous Windows.

### Exemples de Windows AI Foundry

| Exemple | Framework | Domaine ciblé | Fonctionnalités principales |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Intégration des API Windows AI | Application WinUI complète illustrant les API Windows AI, l’optimisation ARM64 et le déploiement empaqueté |

**Technologies clés:**
- API Windows AI
- Framework WinUI 3
- Optimisation de la plateforme ARM64
- Compatibilité avec les PC Copilot+
- Déploiement d’applications empaquetées

**Prérequis:**
- Windows 11 ; PC Copilot+ recommandé
- Visual Studio 2022
- Configuration de build ARM64
- Windows App SDK 1.8.1 ou version ultérieure

### Exemples Windows ML

#### Exemples C++

| Exemple | Type | Domaine ciblé | Fonctionnalités principales |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Application console | Windows ML de base | Détection des EP, options de ligne de commande, compilation du modèle |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Application console | Déploiement dépendant du framework | Environnement d’exécution partagé, empreinte de déploiement réduite |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Application console | Déploiement autonome | Déploiement autonome, sans dépendances d’environnement d’exécution |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Utilisation de bibliothèque | WindowsML dans une bibliothèque partagée, gestion de la mémoire |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Démo | Tutoriel ResNet | Conversion de modèle, compilation EP, tutoriel Build 2025 |

#### C# Exemples

**Applications console**

| Exemple | Type | Domaine ciblé | Fonctionnalités principales |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Application console | Intégration C# de base | Utilisation d’assistants partagés, interface en ligne de commande |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Démo | Tutoriel ResNet | Conversion de modèle, compilation EP, tutoriel Build 2025 |

**Applications avec interface graphique**

| Exemple | Framework | Domaine ciblé | Fonctionnalités principales |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Interface graphique de bureau | Classification d’images avec une interface WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Interface graphique classique | Classification d’images avec Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Interface graphique moderne | Classification d’images avec une interface WinUI 3 |

#### Exemples Python

| Exemple | Langage | Domaine ciblé | Fonctionnalités principales |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Classification d’images | Liaisons Python WinML, traitement d’images par lots |

### Prérequis des exemples

**Configuration système requise:**
- PC Windows 11 exécutant la version 24H2 (build 26100) ou version ultérieure
- Visual Studio 2022 avec les charges de travail C++ et .NET
- Windows App SDK 1.8.1 ou version ultérieure
- Python 3.10-3.13 pour les exemples Python sur les appareils x64 et ARM64

**Prérequis spécifiques à Windows AI Foundry:**
- PC Copilot+ recommandé pour des performances optimales
- Configuration de build ARM64 pour les exemples Windows AI
- Identité de package requise (les applications non empaquetées ne sont plus prises en charge)

### Flux de travail courant des exemples

La plupart des exemples Windows ML suivent ce modèle standard :

1. **Initialiser l’environnement** - Créer l’environnement ONNX Runtime
2. **Inscrire les fournisseurs d’exécution** - Détecter et inscrire les accélérateurs matériels disponibles (CPU, GPU, NPU)
3. **Charger le modèle** - Charger le modèle ONNX et, facultativement, le compiler pour le matériel cible
4. **Prétraiter l’entrée** - Convertir les images/les données au format d’entrée du modèle
5. **Exécuter l’inférence** - Exécuter le modèle et obtenir les prédictions
6. **Traiter les résultats** - Appliquer softmax et afficher les prédictions les mieux classées

### Fichiers de modèle utilisés

| Modèle | Objectif | Inclus | Remarques |
|-------|---------|----------|-------|
| SqueezeNet | Classification d’images légère | ✅ Inclus | Préentraîné, prêt à l’emploi |
| ResNet-50 | Classification d’images de haute précision | ❌ Conversion requise | Utiliser [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) pour la conversion |

### Prise en charge matérielle

Tous les exemples détectent et utilisent automatiquement le matériel disponible :
- **CPU** - Prise en charge universelle sur tous les appareils Windows
- **GPU** - Détection et optimisation automatiques du matériel graphique disponible
- **NPU** - Exploite les unités de traitement neuronal des appareils compatibles (PC Copilot+)

## Composants de la plateforme Windows AI Foundry

### 1. API Windows AI

Les API Windows AI fournissent des fonctionnalités d’IA prêtes à l’emploi, propulsées par des modèles exécutés sur l’appareil et optimisées pour l’efficacité et les performances sur les PC Copilot+, avec une configuration minimale.

#### Catégories principales d’API

**Modèle linguistique Phi Silica**
- Modèle linguistique compact mais puissant pour la génération de texte et le raisonnement
- Optimisé pour l’inférence en temps réel avec une consommation d’énergie minimale
- Prise en charge du réglage fin personnalisé à l’aide des techniques LoRA
- Intégration à la recherche sémantique et à la récupération de connaissances de Windows

**API de vision par ordinateur**
- **Reconnaissance de texte (OCR)**: Extraire du texte des images avec une grande précision
- **Super-résolution d’image**: Agrandir les images à l’aide de modèles d’IA locaux
- **Segmentation d’image**: Identifier et isoler des objets précis dans les images
- **Description d’image**: Générer des descriptions textuelles détaillées de contenus visuels
- **Effacement d’objets**: Supprimer les objets indésirables des images grâce à une complétion d’image assistée par l’IA

**Fonctionnalités multimodales**
- **Intégration vision-langage**: Combiner la compréhension du texte et des images
- **Recherche sémantique**: Permettre des requêtes en langage naturel dans les contenus multimédias
- **Récupération de connaissances**: Créer des expériences de recherche intelligentes à partir de données locales

### 2. Foundry Local

Foundry Local permet aux développeurs d’accéder rapidement à des modèles linguistiques open source prêts à l’emploi sur le silicium Windows, et de les parcourir, les tester, interagir avec eux et les déployer dans des applications locales.

#### Exemples d’applications Foundry Local

Le [dépôt Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) propose des exemples complets dans plusieurs langages de programmation et frameworks, illustrant divers modèles d’intégration et cas d’usage.

| Exemple | Langage/Framework | Domaine ciblé | Fonctionnalités principales |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implémentation RAG | Intégration de Semantic Kernel, magasin vectoriel Qdrant, embeddings JINA, ingestion de documents, conversation en continu |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Application de conversation de bureau | Conversation multiplateforme, modèles locaux/et dans le cloud interchangeables, intégration du SDK OpenAI, diffusion en continu en temps réel |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Intégration de base | Utilisation simple du SDK, initialisation du modèle, fonctionnalités de conversation de base |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Intégration de base | Utilisation du SDK Python, réponses en continu, API compatible avec OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Intégration système | Utilisation de bas niveau du SDK, opérations asynchrones, client HTTP reqwest |

#### Catégories d’exemples par cas d’usage

**RAG (Génération augmentée par récupération)**
- **dotNET/rag**: Implémentation RAG complète avec Semantic Kernel, la base de données vectorielle Qdrant et les embeddings JINA
- **Architecture**: Ingestion de documents → Découpage du texte → Embeddings vectoriels → Recherche de similarité → Réponses tenant compte du contexte
- **Technologies**: Microsoft.SemanticKernel, Qdrant.Client, embeddings BERT ONNX, complétion de conversation en continu

**Applications de bureau**
- **electron/foundry-chat**: Application de conversation prête pour la production avec modèles locaux/et modèles cloud interchangeables
- **Fonctionnalités**: Sélecteur de modèle, réponses en continu, gestion des erreurs, déploiement multiplateforme
- **Architecture**: Processus principal Electron, communication IPC, scripts de préchargement sécurisés

**Exemples d’intégration du SDK**
- **JavaScript (Node.js)**: Interaction de base avec le modèle et réponses en continu
- **Python**: Utilisation d’une API compatible avec OpenAI avec diffusion asynchrone en continu
- **Rust**: Intégration de bas niveau avec reqwest et tokio pour les opérations asynchrones

#### Prérequis des exemples Foundry Local

**Configuration système requise:**
- Windows 11 avec Foundry Local installé
- Node.js v16+ pour les exemples JavaScript/Exemples Electron
- .NET 8.0+ pour les exemples C# exemples
- Python 3.10+ pour les exemples Python
- Rust 1.70+ pour les exemples Rust

**Installation:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configuration propre à l’exemple

**Exemple RAG .NET:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Exemple de chat Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Exemples Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Fonctionnalités clés

**Catalogue de modèles**
- Collection complète de modèles open source préoptimisés
- Modèles optimisés pour les processeurs, les GPU et les NPU, prêts à être déployés
- Prise en charge des familles de modèles populaires, notamment Llama, Mistral, Phi, et de modèles spécialisés par domaine

**Intégration à l’interface CLI**
- Interface en ligne de commande pour la gestion et le déploiement des modèles
- Flux de travail automatisés d’optimisation et de quantification
- Intégration avec les environnements de développement et les pipelines d’intégration continue les plus répandus/de livraison continue

**Déploiement local**
- Fonctionnement entièrement hors ligne, sans dépendances au cloud
- Prise en charge de formats et de configurations de modèles personnalisés
- Exécution efficace des modèles avec optimisation automatique du matériel

### 3. Windows ML

Windows ML sert de plateforme d’IA centrale et de runtime d’inférence intégré à Windows, permettant aux développeurs de déployer efficacement des modèles personnalisés sur l’ensemble de l’écosystème matériel Windows.

#### Avantages de l’architecture

**Prise en charge universelle du matériel**
- Optimisation automatique pour les puces AMD, Intel, NVIDIA et Qualcomm
- Prise en charge de l’exécution sur processeur, GPU et NPU, avec basculement transparent
- Abstraction matérielle qui élimine le travail d’optimisation propre à chaque plateforme

**Flexibilité des modèles**
- Prise en charge du format de modèle ONNX avec conversion automatique à partir des frameworks les plus répandus
- Déploiement de modèles personnalisés avec des performances de niveau production
- Intégration aux architectures d’applications Windows existantes

**Intégration en entreprise**
- Compatible avec les cadres de sécurité et de conformité Windows
- Prise en charge des outils de déploiement et de gestion en entreprise
- Intégration aux systèmes de gestion et de surveillance des appareils Windows

## Flux de travail de développement

### Phase 1 : configuration de l’environnement et des outils

**Préparation de l’environnement de développement**
1. Installer Visual Studio 2022 avec les charges de travail C++ et .NET
2. Installer Windows App SDK 1.8.1 ou version ultérieure
3. Configurer les outils CLI de Windows AI Foundry
4. Configurer l’extension AI Toolkit pour Visual Studio Code
5. Mettre en place des outils de profilage et de surveillance des performances
6. S’assurer que la configuration de compilation ARM64 est prête pour l’optimisation des Copilot+ PC

**Configuration du dépôt d’exemples**
1. Cloner le dépôt [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Accéder à `Samples/WindowsAIFoundry/cs-winui` pour consulter les exemples d’API Windows AI
3. Accéder à `Samples/WindowsML` pour consulter des exemples complets de Windows ML
4. Consulter les [exigences de compilation](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) pour vos plateformes cibles

**Exploration d’AI Dev Gallery**
- Explorer les exemples d’applications et les implémentations de référence
- Tester les API Windows AI à l’aide de démonstrations interactives
- Consulter le code source pour découvrir les bonnes pratiques et les modèles de conception
- Repérer les exemples pertinents pour votre cas d’utilisation

### Phase 2 : sélection et intégration des modèles

**Analyse des exigences**
- Définir les exigences fonctionnelles des fonctionnalités d’IA
- Établir les contraintes de performances et les objectifs d’optimisation
- Évaluer les exigences en matière de confidentialité et de sécurité
- Planifier l’architecture de déploiement et les stratégies de mise à l’échelle

**Évaluation des modèles**
- Utiliser Foundry Local pour tester des modèles open source adaptés à votre cas d’utilisation
- Comparer les API Windows AI aux exigences de vos modèles personnalisés
- Évaluer les compromis entre la taille du modèle, sa précision et sa vitesse d’inférence
- Réaliser un prototype des approches d’intégration avec les modèles sélectionnés

### Phase 3 : développement de l’application

**Intégration de base**
- Intégrer les API Windows AI en gérant correctement les erreurs
- Concevoir des interfaces utilisateur adaptées aux flux de traitement de l’IA
- Mettre en œuvre des stratégies de mise en cache et d’optimisation pour l’inférence des modèles
- Ajouter la télémétrie et la surveillance des performances des opérations d’IA

**Tests et validation**
- Tester les applications sur différentes configurations matérielles Windows
- Valider les mesures de performances sous différentes charges
- Mettre en place des tests automatisés pour assurer la fiabilité des fonctionnalités d’IA
- Effectuer des tests d’expérience utilisateur avec les fonctionnalités enrichies par l’IA

### Phase 4 : optimisation et déploiement

**Optimisation des performances**
- Profiler les performances de l’application sur les configurations matérielles cibles
- Optimiser l’utilisation de la mémoire et les stratégies de chargement des modèles
- Mettre en œuvre un comportement adaptatif en fonction des capacités matérielles disponibles
- Affiner l’expérience utilisateur selon les différents scénarios de performances

**Déploiement en production**
- Empaqueter les applications avec les dépendances requises pour les modèles d’IA
- Mettre en place des mécanismes de mise à jour des modèles et de la logique applicative
- Configurer la surveillance et l’analyse des environnements de production
- Planifier les stratégies de déploiement pour les entreprises et les particuliers

## Exemples pratiques de mise en œuvre

### Exemple 1 : application intelligente de traitement de documents

Créer une application Windows qui traite des documents à l’aide de plusieurs fonctionnalités d’IA :

**Technologies utilisées:**
- Phi Silica pour le résumé de documents et les réponses aux questions
- API OCR pour extraire le texte de documents numérisés
- API de description d’images pour analyser les graphiques et les diagrammes
- Modèles ONNX personnalisés pour la classification de documents

**Approche de mise en œuvre:**
- Concevoir une architecture modulaire avec des composants d’IA interchangeables
- Mettre en œuvre un traitement asynchrone pour les grands lots de documents
- Ajouter des indicateurs de progression et la possibilité d’annuler les opérations de longue durée
- Inclure un mode hors ligne pour le traitement de documents sensibles

### Exemple 2 : système de gestion des stocks pour le commerce de détail

Créer un système de gestion des stocks optimisé par l’IA pour les applications de vente au détail :

**Technologies utilisées:**
- Segmentation d’images pour l’identification des produits
- Modèles de vision personnalisés pour la classification des marques et des catégories
- Déploiement de modèles linguistiques spécialisés dans le commerce de détail avec Foundry Local
- Intégration aux systèmes de point de vente et de gestion des stocks existants

**Approche de mise en œuvre:**
- Créer une intégration de caméra pour la lecture des produits en temps réel
- Mettre en œuvre la reconnaissance des codes-barres et des produits par image
- Ajouter des requêtes en langage naturel sur les stocks à l’aide de modèles linguistiques locaux
- Concevoir une architecture évolutive pour un déploiement dans plusieurs magasins

### Exemple 3 : assistant de documentation médicale

Développer un outil de documentation médicale qui protège la confidentialité :

**Technologies utilisées:**
- Phi Silica pour générer des notes médicales et faciliter la prise de décision clinique
- OCR pour numériser les dossiers médicaux manuscrits
- Modèles linguistiques médicaux personnalisés déployés via Windows ML
- Stockage vectoriel local pour la recherche d’informations médicales

**Approche de mise en œuvre:**
- Garantir un fonctionnement entièrement hors ligne pour protéger la confidentialité des patients
- Mettre en œuvre la validation et la suggestion de terminologie médicale
- Ajouter la journalisation d’audit pour assurer la conformité réglementaire
- Concevoir une intégration aux systèmes de dossiers médicaux électroniques existants

## Stratégies d’optimisation des performances

### Développement adapté au matériel

**Optimisation du NPU**
- Concevoir des applications qui exploitent les capacités du NPU des Copilot+ PC
- Mettre en œuvre un repli fluide vers le GPU/ou le processeur sur les appareils sans NPU
- Optimiser les formats de modèle pour l’accélération propre aux NPU
- Surveiller l’utilisation du NPU et les caractéristiques thermiques

**Gestion de la mémoire**
- Mettre en œuvre des stratégies efficaces de chargement et de mise en cache des modèles
- Utiliser le mappage mémoire pour les modèles volumineux afin de réduire le temps de démarrage
- Concevoir des applications économes en mémoire pour les appareils aux ressources limitées
- Mettre en œuvre la quantification des modèles pour optimiser l’utilisation de la mémoire

**Autonomie de la batterie**
- Optimiser les opérations d’IA pour réduire au minimum la consommation d’énergie
- Mettre en œuvre un traitement adaptatif selon l’état de la batterie
- Concevoir un traitement en arrière-plan efficace pour les opérations d’IA continues
- Utiliser des outils de profilage énergétique pour optimiser la consommation

### Considérations relatives à l’évolutivité

**Multithreading**
- Concevoir des opérations d’IA thread-safe pour le traitement concurrent
- Répartir efficacement les tâches entre les cœurs disponibles
- Utiliser les modèles/async/await pour des opérations d’IA non bloquantes
- Planifier l’optimisation du pool de threads selon les différentes configurations matérielles

**Stratégies de mise en cache**
- Mettre en œuvre une mise en cache intelligente des opérations d’IA fréquemment utilisées
- Concevoir des stratégies d’invalidation du cache pour les mises à jour de modèles
- Utiliser la mise en cache persistante pour les opérations de prétraitement coûteuses
- Mettre en œuvre une mise en cache distribuée pour les scénarios multi-utilisateurs

## Bonnes pratiques en matière de sécurité et de confidentialité

### Protection des données

**Traitement local**
- S’assurer que les données sensibles ne quittent jamais l’appareil local
- Mettre en œuvre un stockage sécurisé des modèles d’IA et des données temporaires
- Utiliser les fonctionnalités de sécurité Windows pour isoler les applications
- Chiffrer les modèles stockés et les résultats intermédiaires du traitement

**Sécurité des modèles**
- Valider l’intégrité des modèles avant leur chargement et leur exécution
- Mettre en œuvre des mécanismes sécurisés de mise à jour des modèles
- Utiliser des modèles signés pour empêcher toute falsification
- Appliquer des contrôles d’accès aux fichiers de modèles et aux configurations

### Considérations relatives à la conformité

**Conformité réglementaire**
- Concevoir des applications conformes au RGPD, à HIPAA et aux autres exigences réglementaires
- Mettre en œuvre la journalisation d’audit des processus de prise de décision de l’IA
- Fournir des fonctionnalités de transparence pour les résultats générés par l’IA
- Permettre aux utilisateurs de contrôler le traitement des données par l’IA

**Sécurité des entreprises**
- Intégrer les stratégies de sécurité d’entreprise Windows
- Prendre en charge le déploiement géré via des outils de gestion d’entreprise
- Mettre en œuvre des contrôles d’accès aux fonctionnalités d’IA selon les rôles
- Fournir des contrôles administratifs des fonctionnalités d’IA

## Dépannage et débogage

### Défis courants du développement

**Problèmes de configuration de compilation**
- S’assurer que la plateforme ARM64 est configurée pour les exemples d’API Windows AI
- Vérifier la compatibilité de la version de Windows App SDK (version 1.8.1 ou ultérieure requise)
- Vérifier que l’identité du package est correctement configurée (requise pour les API Windows AI)
- Vérifier que les outils de compilation prennent en charge la version du framework cible

**Problèmes de chargement des modèles**
- Valider la compatibilité des modèles ONNX avec Windows ML
- Vérifier l’intégrité des fichiers de modèles et les exigences de format
- Vérifier les exigences de capacité matérielle propres aux modèles
- Déboguer les problèmes d’allocation de mémoire lors du chargement des modèles
- S’assurer que le fournisseur d’exécution est enregistré pour l’accélération matérielle

**Considérations relatives au mode de déploiement**
- **Mode autonome**: Entièrement pris en charge, mais avec une taille de déploiement plus importante
- **Mode dépendant du framework**: Empreinte plus faible, mais nécessite un runtime partagé
- **Applications non empaquetées**: N’est plus pris en charge pour les API Windows AI
- Utiliser `dotnet run -p:Platform=ARM64 -p:SelfContained=true` pour un déploiement ARM64 autonome

**Problèmes de performances**
- Profiler les performances de l’application sur différentes configurations matérielles
- Repérer les goulots d’étranglement des pipelines de traitement de l’IA
- Optimiser les opérations de prétraitement et de post-traitement des données
- Mettre en œuvre la surveillance des performances et les alertes

**Difficultés d’intégration**
- Déboguer les problèmes d’intégration des API en gérant correctement les erreurs
- Valider les formats des données d’entrée et les exigences de prétraitement
- Tester soigneusement les cas limites et les conditions d’erreur
- Mettre en œuvre une journalisation complète pour déboguer les problèmes en production

### Outils et techniques de débogage

**Intégration à Visual Studio**
- Utiliser le débogueur AI Toolkit pour analyser l’exécution des modèles
- Mettre en œuvre le profilage des performances des opérations d’IA
- Déboguer les opérations d’IA asynchrones en gérant correctement les exceptions
- Utiliser des outils de profilage mémoire pour optimiser les performances

**Outils Windows AI Foundry**
- Exploiter la CLI Foundry Local pour tester et valider les modèles
- Utiliser les outils de test des API Windows AI pour vérifier l’intégration
- Mettre en œuvre une journalisation personnalisée pour surveiller les opérations d’IA
- Créer des tests automatisés pour assurer la fiabilité des fonctionnalités d’IA

## Pérenniser vos applications

### Technologies émergentes

**Matériel de nouvelle génération**
- Concevoir des applications capables d’exploiter les futures capacités des NPU
- Prévoir l’augmentation de la taille et de la complexité des modèles
- Mettre en œuvre des architectures adaptatives pour les évolutions matérielles
- Envisager des algorithmes prêts pour l’informatique quantique afin d’assurer la compatibilité future

**Capacités avancées de l’IA**
- Se préparer à l’intégration de l’IA multimodale prenant en charge davantage de types de données
- Prévoir une collaboration en temps réel entre l’IA de plusieurs appareils
- Concevoir des solutions compatibles avec l’apprentissage fédéré
- Envisager des architectures d’intelligence hybrides entre périphérie et cloud

### Apprentissage et adaptation continus

**Mises à jour des modèles**
- Mettre en œuvre des mécanismes fluides de mise à jour des modèles
- Concevoir des applications qui s’adaptent aux capacités améliorées des modèles
- Prévoir la compatibilité ascendante avec les modèles existants
- Mettre en œuvre des tests/A/B pour évaluer les performances des modèles

**Évolution des fonctionnalités**
- Concevoir des architectures modulaires qui peuvent accueillir de nouvelles capacités d’IA
- Planifier l’intégration des nouvelles API Windows AI
- Mettre en œuvre des indicateurs de fonctionnalité pour déployer progressivement les capacités
- Concevoir des interfaces utilisateur qui s’adaptent aux nouvelles fonctionnalités d’IA

## Conclusion

Le développement de l’IA en périphérie sous Windows réunit des capacités d’IA puissantes et la plateforme Windows, robuste, sécurisée et évolutive. En maîtrisant l’écosystème Windows AI Foundry, les développeurs peuvent créer des applications intelligentes offrant une expérience utilisateur exceptionnelle, tout en respectant les normes les plus exigeantes en matière de confidentialité, de sécurité et de performances.

La combinaison des API Windows AI, de Foundry Local et de Windows ML offre une base inégalée pour créer la prochaine génération d’applications Windows intelligentes. À mesure que l’IA évolue, la plateforme Windows garantit que vos applications pourront tirer parti des technologies émergentes tout en préservant leur compatibilité et leurs performances sur le vaste écosystème matériel Windows.

Que vous développiez des applications grand public, des solutions d’entreprise ou des outils spécialisés par secteur, le développement de l’IA en périphérie sous Windows vous permet de créer des expériences intelligentes, réactives et étroitement intégrées, qui exploitent tout le potentiel des appareils Windows modernes.

## Ressources supplémentaires

### Documentation et apprentissage
- [Documentation Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Référence des API Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Commencer à créer une application avec les API Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Bien démarrer avec Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Présentation de Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Configuration système requise pour Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configurer l’environnement de développement Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Dépôts d’exemples et code
- [Exemples Windows App SDK - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Exemples Windows App SDK - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Exemples d’inférence ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Dépôt d’exemples Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Outils de développement
- [AI Toolkit pour Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Exemples Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Outils de conversion de modèles](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Assistance technique
- [Documentation Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentation ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentation Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Signaler des problèmes - Exemples Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Communauté et assistance
- [Communauté des développeurs Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Formation Microsoft Learn sur l’IA](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Ce guide est conçu pour évoluer avec l’écosystème Windows AI, qui progresse rapidement. Des mises à jour régulières garantissent sa conformité avec les dernières capacités de la plateforme et les bonnes pratiques de développement.*

[08. Prise en main de Microsoft Foundry Local - Boîte à outils complète pour les développeurs](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->