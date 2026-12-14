# Boîte à outils IA pour Visual Studio Code – Guide de développement de l’IA en périphérie

## Introduction

Bienvenue dans ce guide complet consacré à l’utilisation de la boîte à outils IA pour Visual Studio Code dans le développement de l’IA en périphérie. À mesure que l’intelligence artificielle passe du cloud centralisé aux appareils distribués en périphérie, les développeurs ont besoin d’outils puissants et intégrés capables de relever les défis propres au déploiement en périphérie, des contraintes de ressources aux exigences de fonctionnement hors ligne.

La boîte à outils IA pour Visual Studio Code comble cet écart en fournissant un environnement de développement complet, spécialement conçu pour créer, tester et optimiser des applications d’IA qui s’exécutent efficacement sur les appareils en périphérie. Que vous développiez pour des capteurs IoT, des appareils mobiles, des systèmes embarqués ou des serveurs en périphérie, cette boîte à outils simplifie l’ensemble de votre flux de développement dans l’environnement familier de VS Code.

Ce guide vous présente les concepts essentiels, les outils et les bonnes pratiques pour tirer parti de la boîte à outils IA dans vos projets d’IA en périphérie, de la sélection initiale des modèles jusqu’au déploiement en production.

## Présentation

La boîte à outils IA pour Visual Studio Code est une extension puissante qui simplifie le développement d’agents et la création d’applications d’IA. Elle fournit des fonctionnalités complètes pour explorer, évaluer et déployer des modèles d’IA proposés par des fournisseurs tels que Microsoft Foundry Models, Anthropic, OpenAI et Google, tout en prenant en charge l’exécution locale de modèles avec ONNX et Ollama.

Ce qui distingue la boîte à outils IA, c’est son approche complète de l’ensemble du cycle de vie du développement de l’IA. Contrairement aux outils de développement d’IA traditionnels, qui se concentrent sur un seul aspect, la boîte à outils IA fournit un environnement intégré couvrant la découverte de modèles, l’expérimentation, le développement d’agents, l’évaluation et le déploiement, le tout dans l’environnement familier de VS Code.

La plateforme est spécialement conçue pour le prototypage rapide et le déploiement en production, avec des fonctionnalités telles que la génération d’invites, les démarrages rapides, l’intégration fluide de MCP (Model Context Protocol) et de nombreux outils, ainsi que de vastes fonctionnalités d’évaluation. Pour le développement de l’IA en périphérie, cela signifie que vous pouvez développer, tester et optimiser efficacement des applications d’IA pour des scénarios de déploiement en périphérie, tout en conservant l’intégralité du flux de développement dans VS Code.

## Objectifs d’apprentissage

À la fin de ce guide, vous serez en mesure de :

### Compétences fondamentales
- **Installer et configurer** la boîte à outils IA pour Visual Studio Code afin de prendre en charge les flux de travail de développement de l’IA en périphérie
- **Naviguer dans** l’interface de la boîte à outils IA et l’utiliser, notamment le catalogue de modèles, l’aire de jeu et le générateur d’agents
- **Sélectionner et évaluer** des modèles d’IA adaptés au déploiement en périphérie en fonction des performances et des contraintes de ressources
- **Convertir et optimiser** des modèles au format ONNX et à l’aide de techniques de quantification pour les appareils en périphérie

### Compétences en développement de l’IA en périphérie
- **Concevoir et implémenter** des applications d’IA en périphérie avec l’environnement de développement intégré
- **Effectuer des tests de modèles** dans des conditions proches de la périphérie, en utilisant l’inférence locale et la surveillance des ressources
- **Créer et personnaliser** des agents d’IA optimisés pour les scénarios de déploiement en périphérie
- **Évaluer les performances des modèles** à l’aide de métriques pertinentes pour l’informatique en périphérie (latence, utilisation de la mémoire, précision)

### Optimisation et déploiement
- **Appliquer la quantification et l’élagage** pour réduire la taille des modèles tout en conservant des performances acceptables
- **Optimiser les modèles** pour des plateformes matérielles en périphérie spécifiques, notamment avec l’accélération CPU, GPU et NPU
- **Mettre en œuvre les bonnes pratiques** de développement de l’IA en périphérie, notamment la gestion des ressources et les stratégies de secours
- **Préparer les modèles et les applications** en vue de leur déploiement en production sur des appareils en périphérie

### Concepts avancés de l’IA en périphérie
- **Intégrer les infrastructures d’IA en périphérie** notamment ONNX Runtime, Windows ML et TensorFlow Lite
- **Mettre en œuvre des architectures multimodèles** et des scénarios d’apprentissage fédéré dans des environnements en périphérie
- **Résoudre les problèmes courants de l’IA en périphérie** notamment les contraintes de mémoire, la vitesse d’inférence et la compatibilité matérielle
- **Concevoir des stratégies de surveillance et de journalisation** pour les applications d’IA en périphérie en production

### Mise en pratique
- **Créer des solutions d’IA en périphérie de bout en bout** de la sélection des modèles jusqu’au déploiement
- **Démontrer sa maîtrise** des flux de développement et des techniques d’optimisation propres à la périphérie
- **Appliquer les concepts appris** à des cas d’utilisation réels de l’IA en périphérie, notamment les applications IoT, mobiles et embarquées
- **Évaluer et comparer** différentes stratégies de déploiement de l’IA en périphérie et leurs compromis

## Fonctionnalités clés pour le développement de l’IA en périphérie

### 1. Catalogue et découverte de modèles
- **Prise en charge de plusieurs fournisseurs**: Parcourez et utilisez les modèles d’IA de Microsoft Foundry Models, Anthropic, OpenAI, Google et d’autres fournisseurs
- **Intégration de modèles locaux**: Découverte simplifiée des modèles ONNX et Ollama pour le déploiement en périphérie
- **Microsoft Foundry Models**: Connectez-vous aux modèles déployés à l’aide d’un point de terminaison de projet Foundry et d’une clé API, ou de l’authentification Microsoft Entra
- **Comparaison de modèles**: Comparez les modèles côte à côte pour trouver le meilleur équilibre en fonction des contraintes des appareils en périphérie

### 2. Aire de jeu interactive
- **Environnement de test interactif**: Expérimentez rapidement les capacités des modèles dans un environnement contrôlé
- **Prise en charge multimodale**: Testez des images, du texte et d’autres entrées courantes dans les scénarios en périphérie
- **Expérimentation en temps réel**: Obtenez un retour immédiat sur les réponses et les performances des modèles
- **Optimisation des paramètres**: Ajustez les paramètres des modèles en fonction des exigences de déploiement en périphérie

### 3. Générateur (d’agents) d’invites
- **Génération en langage naturel**: Générez des invites de départ à l’aide de descriptions en langage naturel
- **Amélioration itérative**: Améliorez les invites en fonction des réponses et des performances des modèles
- **Décomposition des tâches**: Décomposez les tâches complexes à l’aide de chaînes d’invites et de sorties structurées
- **Prise en charge des variables**: Utilisez des variables dans les invites pour définir le comportement dynamique des agents
- **Génération de code de production**: Générez du code prêt pour la production afin de développer rapidement des applications

### 4. Exécution par lots et évaluation
- **Tests multimodèles**: Exécutez simultanément plusieurs invites sur les modèles sélectionnés
- **Tests efficaces à grande échelle**: Testez efficacement diverses entrées et configurations
- **Cas de test personnalisés**: Exécutez des agents avec des cas de test pour valider leur fonctionnement
- **Comparaison des performances**: Comparez les résultats de différents modèles et configurations

### 5. Évaluation des modèles avec des jeux de données
- **Métriques standard**: Testez les modèles d’IA à l’aide des évaluateurs intégrés (score F1, pertinence, similarité, cohérence)
- **Évaluateurs personnalisés**: Créez vos propres métriques d’évaluation pour des cas d’utilisation spécifiques
- **Intégration de jeux de données**: Testez les modèles sur des jeux de données complets
- **Mesure des performances**: Quantifiez les performances des modèles pour guider les décisions de déploiement en périphérie

### 6. Fonctionnalités de réglage fin
- **Personnalisation des modèles**: Personnalisez les modèles en fonction de cas d’utilisation et de domaines spécifiques
- **Adaptation spécialisée**: Adaptez les modèles à des domaines et des exigences spécialisés
- **Optimisation pour la périphérie**: Ajustez les modèles spécifiquement en fonction des contraintes de déploiement en périphérie
- **Entraînement spécifique au domaine**: Créez des modèles adaptés à des cas d’utilisation spécifiques de l’IA en périphérie

### 7. Intégration des outils MCP
- **Connexion aux outils externes**: Connectez les agents à des outils externes via des serveurs Model Context Protocol
- **Actions dans le monde réel**: Permettez aux agents d’interroger des bases de données, d’accéder à des API ou d’exécuter une logique personnalisée
- **Serveurs MCP existants**: Utilisez des outils via les protocoles (stdio) ou HTTP (server-sent event) existants
- **Développement MCP personnalisé**: Créez et échafaudez de nouveaux serveurs MCP, puis testez-les dans le générateur d’agents

### 8. Développement et test d’agents
- **Prise en charge des appels de fonction**: Permettez aux agents d’appeler dynamiquement des fonctions externes
- **Tests d’intégration en temps réel**: Testez les intégrations avec des exécutions en temps réel et l’utilisation d’outils
- **Gestion des versions des agents**: Gérez les versions des agents et comparez les résultats d’évaluation
- **Débogage et traçage**: Fonctionnalités de traçage et de débogage local pour le développement d’agents

## Flux de développement de l’IA en périphérie

### Phase 1 : Découverte et sélection des modèles
1. **Explorer le catalogue de modèles**: Utilisez le catalogue de modèles pour trouver ceux qui conviennent au déploiement en périphérie
2. **Comparer les performances**: Évaluez les modèles en fonction de leur taille, de leur précision et de leur vitesse d’inférence
3. **Tester localement**: Utilisez des modèles Ollama ou ONNX pour effectuer des tests locaux avant le déploiement en périphérie
4. **Évaluer les besoins en ressources**: Déterminez les besoins en mémoire et en puissance de calcul des appareils en périphérie ciblés

### Phase 2 : Optimisation des modèles
1. **Convertir au format ONNX**: Convertissez les modèles sélectionnés au format ONNX pour assurer leur compatibilité avec la périphérie
2. **Appliquer la quantification**: Réduisez la taille des modèles grâce à la quantification INT8 ou INT4
3. **Optimisation matérielle**: Optimisez les modèles pour le matériel en périphérie ciblé (ARM, x86, accélérateurs spécialisés)
4. **Validation des performances**: Vérifiez que les modèles optimisés conservent une précision acceptable

### Phase 3 : Développement de l’application
1. **Conception d’agents**: Utilisez le générateur d’agents pour créer des agents d’IA optimisés pour la périphérie
2. **Ingénierie des invites**: Élaborez des invites qui fonctionnent efficacement avec des modèles plus petits exécutés en périphérie
3. **Tests d’intégration**: Testez les agents dans des conditions simulées de périphérie
4. **Génération de code**: Générez du code de production optimisé pour le déploiement en périphérie

### Phase 4 : Évaluation et tests
1. **Évaluation par lots**: Testez plusieurs configurations pour déterminer les paramètres optimaux pour la périphérie
2. **Profilage des performances**: Analysez la vitesse d’inférence, l’utilisation de la mémoire et la précision
3. **Simulation de périphérie**: Effectuez des tests dans des conditions similaires à l’environnement de déploiement en périphérie ciblé
4. **Tests de résistance**: Évaluez les performances sous différentes charges

### Phase 5 : Préparation du déploiement
1. **Optimisation finale**: Appliquez les dernières optimisations en fonction des résultats des tests
2. **Préparation du package de déploiement**: Empaquetez les modèles et le code pour le déploiement en périphérie
3. **Documentation**: Documentez les exigences de déploiement et la configuration
4. **Configuration de la surveillance**: Préparez la surveillance et la journalisation pour le déploiement en périphérie

## Public cible du développement de l’IA en périphérie

### Développeurs de l’IA en périphérie
- Développeurs d’applications créant des appareils en périphérie dotés d’IA et des solutions IoT
- Développeurs de systèmes embarqués intégrant des fonctionnalités d’IA à des appareils aux ressources limitées
- Développeurs mobiles créant des applications d’IA exécutées sur les appareils, pour smartphones et tablettes

### Ingénieurs en IA en périphérie
- Ingénieurs en IA optimisant les modèles pour le déploiement en périphérie et gérant les pipelines d’inférence
- Ingénieurs DevOps déployant et gérant des modèles d’IA sur une infrastructure distribuée en périphérie
- Ingénieurs des performances optimisant les charges de travail d’IA en fonction des contraintes du matériel en périphérie

### Chercheurs et enseignants
- Chercheurs en IA développant des modèles et des algorithmes efficaces pour l’informatique en périphérie
- Enseignants présentant les concepts de l’IA en périphérie et les techniques d’optimisation
- Étudiants découvrant les défis et les solutions liés au déploiement de l’IA en périphérie

## Cas d’utilisation de l’IA en périphérie

### Appareils IoT intelligents
- **Reconnaissance d’images en temps réel**: Déployez des modèles de vision par ordinateur sur des caméras et des capteurs IoT
- **Traitement de la voix**: Mettez en œuvre la reconnaissance vocale et le traitement du langage naturel sur des enceintes connectées
- **Maintenance prédictive**: Exécutez des modèles de détection des anomalies sur des appareils industriels en périphérie
- **Surveillance environnementale**: Déployez des modèles d’analyse des données de capteurs pour des applications environnementales

### Applications mobiles et embarquées
- **Traduction sur l’appareil**: Mettez en œuvre des modèles de traduction linguistique fonctionnant hors ligne
- **Réalité augmentée**: Déployez la reconnaissance et le suivi d’objets en temps réel pour les applications de réalité augmentée
- **Surveillance de la santé**: Exécutez des modèles d’analyse de la santé sur des appareils portables et du matériel médical
- **Systèmes autonomes**: Mettez en œuvre des modèles décisionnels pour les drones, les robots et les véhicules

### Infrastructure informatique en périphérie
- **Centres de données en périphérie**: Déployez des modèles d’IA dans des centres de données en périphérie pour les applications à faible latence
- **Intégration CDN**: Intégrez des capacités de traitement de l’IA aux réseaux de diffusion de contenu
- **Périphérie 5G**: Tirez parti de l’informatique en périphérie 5G pour les applications basées sur l’IA
- **Informatique en brouillard**: Mettez en œuvre le traitement de l’IA dans des environnements d’informatique en brouillard

## Installation et configuration

### Installation de l’extension
Installez directement l’extension AI Toolkit à partir du Visual Studio Code Marketplace :

**ID de l’extension**: `ms-windows-ai-studio.windows-ai-studio`

**Méthodes d’installation**:
1. **Visual Studio Code Marketplace**: Recherchez « AI Toolkit » dans la vue Extensions
2. **Ligne de commande**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Installation directe**: Téléchargez depuis le [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Prérequis au développement de l’IA en périphérie
- **Visual Studio Code**: La dernière version est recommandée
- **Environnement Python**: Python 3.8+ avec les bibliothèques d’IA requises
- **ONNX Runtime** (Facultatif): pour l’inférence de modèles ONNX
- **Ollama** (Facultatif): pour l’hébergement local de modèles
- **Outils d’accélération matérielle**: CUDA, OpenVINO ou des accélérateurs propres à la plateforme

### Configuration initiale
1. **Activation de l’extension**: Ouvrez VS Code et vérifiez que AI Toolkit apparaît dans la barre d’activité
2. **Configuration des fournisseurs de modèles**: Configurez l’accès à Microsoft Foundry Models, OpenAI, Anthropic ou à d’autres fournisseurs de modèles
3. **Environnement local**: Configurez l’environnement Python et installez les packages requis
4. **Accélération matérielle**: Configurez l’accélération GPU/et NPU si disponible
5. **Intégration MCP**: Configurez des serveurs Model Context Protocol si nécessaire

### Liste de contrôle de la première configuration
- [ ] L’extension AI Toolkit est installée et activée
- [ ] Le catalogue de modèles est accessible et permet de découvrir des modèles
- [ ] L’aire de jeu fonctionne pour tester les modèles
- [ ] Le générateur d’agents est accessible pour élaborer des invites
- [ ] L’environnement de développement local est configuré
- [ ] L’accélération matérielle (si disponible,) est correctement configurée

## Prise en main d’AI Toolkit

### Guide de démarrage rapide

Microsoft Foundry Models est le chemin recommandé pour utiliser des modèles cloud dans ce guide. GitHub Models a été retiré le 30 juillet 2026 ; son aire de jeu, son catalogue et son API d’inférence ne sont donc plus disponibles. Utilisez plutôt le point de terminaison du projet Foundry et une clé API ou l’authentification Microsoft Entra.

1. **Installation**: Suivez le [guide d’installation](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) pour configurer AI Toolkit sur votre appareil
2. **Découverte des modèles**: Dans l’arborescence de l’extension, sélectionnez **CATALOG > Models** pour parcourir les modèles disponibles
3. **Se connecter à Foundry**: Dans la vue Chat, sélectionnez **Manage Language Models**, choisissez **Add Models** > **Azure**, et saisissez le point de terminaison du projet Foundry et la clé API, comme indiqué dans le guide de migration.
4. **Tester dans l’aire de jeu**: Sur une fiche de modèle, sélectionnez **Try in Playground** pour commencer à expérimenter avec les capacités du modèle

Le point de terminaison du projet Foundry et le point de terminaison de ressource compatible avec OpenAI sont deux URL différentes. Un point de terminaison de projet a la forme suivante `https://<resource>.services.ai.azure.com/api/projects/<project>` et s’utilise avec le SDK de projet Foundry. Le SDK OpenAI se connecte plutôt à `https://<resource>.openai.azure.com/openai/v1/`.

Par exemple, le SDK de projet Foundry peut utiliser l’authentification Microsoft Entra :

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Pour les applications qui utilisent directement le SDK OpenAI, définissez `model` sur le nom du déploiement. Définissez `AZURE_INFERENCE_CREDENTIAL` sur la clé API Foundry, ou utilisez plutôt un fournisseur de jetons Microsoft Entra.

**Politique de vérification du déploiement:** Cette vérification exige une marge de trésorerie d’au moins huit mois à compter du 12 décembre 2026. Déployez uniquement une offre de modèle Microsoft Foundry en disponibilité générale exacte/version/offre/région si les informations officielles sur son cycle de vie indiquent qu’elle ne sera pas déconseillée avant le 12 août 2027. Consultez le [calendrier de retrait des modèles Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) et la [disponibilité régionale](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Une date de retrait postérieure à la date limite ne prouve pas que le modèle ne sera pas déconseillé avant cette date. Si les sources ne prouvent pas la marge requise, laissez le déploiement en tant qu’espace réservé et ne prétendez pas être conforme.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Cette approche conserve le flux de travail habituel du SDK OpenAI : le point de terminaison de la ressource identifie la ressource Foundry, la variable d’environnement fournit la clé et `model` indique le déploiement. Pour en savoir plus sur la migration, consultez [Migrer de GitHub Models vers Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Premiers pas avec le SDK Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)et [Migrer vers le SDK OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Développement de l’IA en périphérie, étape par étape

#### Étape 1 : Exploration et sélection de modèles
1. Ouvrez la vue AI Toolkit dans la barre d’activité de VS Code
2. Parcourez le catalogue de modèles pour trouver ceux qui conviennent au déploiement en périphérie
3. Filtrez par fournisseur (Microsoft Foundry Models, ONNX, Ollama) en fonction de vos exigences pour la périphérie
4. Utilisez **Essayer dans le Playground** pour tester immédiatement les capacités des modèles

#### Étape 2 : Développement d’agents
1. Utilisez le **Prompt (Agent) Builder** pour créer des agents d’IA optimisés pour la périphérie
2. Générez des prompts de démarrage à l’aide de descriptions en langage naturel
3. Faites évoluer et affinez les prompts en fonction des réponses des modèles
4. Intégrez des outils MCP pour améliorer les capacités des agents

#### Étape 3 : Tests et évaluation
1. Utilisez **Exécution en bloc** pour tester plusieurs prompts sur les modèles sélectionnés
2. Exécutez les agents avec des cas de test pour valider leur fonctionnement
3. Évaluez la précision et les performances à l’aide de métriques intégrées ou personnalisées
4. Comparez différents modèles et différentes configurations

#### Étape 4 : Ajustement fin et optimisation
1. Personnalisez les modèles pour des cas d’utilisation spécifiques en périphérie
2. Appliquez un ajustement fin spécifique au domaine
3. Optimisez les modèles en fonction des contraintes du déploiement en périphérie
4. Gérez les versions et comparez différentes configurations d’agents

#### Étape 5 : Préparation du déploiement
1. Générez du code prêt pour la production à l’aide de l’Agent Builder
2. Configurez les connexions aux serveurs MCP pour une utilisation en production
3. Préparez des packages de déploiement pour les appareils en périphérie
4. Configurez les métriques de surveillance et d’évaluation

## Exemples pour AI Toolkit 

Essayez nos exemples
Les [exemples d’AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) sont conçus pour aider les développeurs et les chercheurs à explorer et à mettre en œuvre efficacement des solutions d’IA. 

Nos exemples comprennent :

Exemple de code : exemples prédéfinis illustrant des fonctionnalités d’IA, telles que l’entraînement, le déploiement ou l’intégration de modèles dans des applications.
Documentation : guides et tutoriels permettant de comprendre les fonctionnalités d’AI Toolkit et d’apprendre à les utiliser.
Prérequis

- Visual Studio Code
- AI Toolkit pour Visual Studio Code
- Point de terminaison du projet Microsoft Foundry
- Clé API Foundry ou authentification Microsoft Entra
- Foundry Local

## Bonnes pratiques pour le développement de l’IA en périphérie

### Sélection des modèles
- **Contraintes de taille**: Choisissez des modèles qui respectent les limites de mémoire des appareils cibles
- **Vitesse d’inférence**: Privilégiez les modèles dont l’inférence est rapide pour les applications en temps réel
- **Compromis en matière de précision**: Trouvez un équilibre entre la précision du modèle et les contraintes de ressources
- **Compatibilité des formats**: Privilégiez ONNX ou les formats optimisés pour le matériel lors du déploiement en périphérie

### Techniques d’optimisation
- **Quantification**: Utilisez une quantification INT8 ou INT4 pour réduire la taille du modèle et améliorer sa vitesse
- **Élagage**: Supprimez les paramètres de modèle inutiles pour réduire les besoins en calcul
- **Distillation des connaissances**: Créez des modèles plus petits qui conservent les performances des modèles plus grands
- **Accélération matérielle**: Tirez parti des NPU, des GPU ou des accélérateurs spécialisés lorsqu’ils sont disponibles

### Flux de travail de développement
- **Tests itératifs**: Effectuez fréquemment des tests dans des conditions semblables à celles de la périphérie pendant le développement
- **Surveillance des performances**: Surveillez en continu l’utilisation des ressources et la vitesse d’inférence
- **Contrôle de version**: Suivez les versions des modèles et les paramètres d’optimisation
- **Documentation**: Documentez toutes les décisions d’optimisation et les compromis en matière de performances

### Considérations relatives au déploiement
- **Surveillance des ressources**: Surveillez l’utilisation de la mémoire, du processeur et de l’énergie en production
- **Stratégies de secours**: Mettez en œuvre des mécanismes de secours en cas de défaillance des modèles
- **Mécanismes de mise à jour**: Planifiez les mises à jour des modèles et la gestion des versions
- **Sécurité**: Mettez en œuvre des mesures de sécurité appropriées pour les applications d’IA en périphérie

## Intégration aux infrastructures d’IA en périphérie

### ONNX Runtime
- **Déploiement multiplateforme**: Déployez des modèles ONNX sur différentes plateformes de périphérie
- **Optimisation matérielle**: Tirez parti des optimisations matérielles spécifiques d’ONNX Runtime
- **Prise en charge des appareils mobiles**: Utilisez ONNX Runtime Mobile pour les applications sur smartphones et tablettes
- **Intégration de l’IoT**: Déployez sur des appareils IoT à l’aide des distributions légères d’ONNX Runtime

### Windows ML
- **Appareils Windows**: Optimisez pour les appareils et les PC Windows en périphérie
- **Accélération par NPU**: Tirez parti des unités de traitement neuronal sur les appareils Windows
- **DirectML**: Utilisez DirectML pour l’accélération GPU sur les plateformes Windows
- **Intégration UWP**: Intégrez aux applications de la plateforme Windows universelle

### TensorFlow Lite
- **Optimisation pour appareils mobiles**: Déployez des modèles TensorFlow Lite sur des appareils mobiles et embarqués
- **Délégués matériels**: Utilisez des délégués matériels spécialisés pour accélérer les traitements
- **Microcontrôleurs**: Déployez sur des microcontrôleurs à l’aide de TensorFlow Lite Micro
- **Prise en charge multiplateforme**: Déployez sur Android, iOS et les systèmes Linux embarqués

### Azure IoT Edge
- **Approche hybride cloud-périphérie**: Combinez l’entraînement dans le cloud et l’inférence en périphérie
- **Déploiement de modules**: Déployez des modèles d’IA sous forme de modules IoT Edge
- **Gestion des appareils**: Gérez à distance les appareils en périphérie et les mises à jour des modèles
- **Télémétrie**: Collectez les données de performance et les métriques des modèles déployés en périphérie

## Scénarios avancés d’IA en périphérie

### Déploiement de plusieurs modèles
- **Ensembles de modèles**: Déployez plusieurs modèles pour améliorer la précision ou assurer la redondance
- **A/test B**: Testez différents modèles simultanément sur des appareils en périphérie
- **Sélection dynamique**: Choisissez des modèles en fonction des conditions actuelles de l’appareil
- **Partage des ressources**: Optimisez l’utilisation des ressources entre plusieurs modèles déployés

### Apprentissage fédéré
- **Entraînement distribué**: Entraînez des modèles sur plusieurs appareils en périphérie
- **Protection de la confidentialité**: Conservez les données d’entraînement localement tout en partageant les améliorations apportées aux modèles
- **Apprentissage collaboratif**: Permettez aux appareils d’apprendre à partir des expériences collectives
- **Coordination entre la périphérie et le cloud**: Coordonnez l’apprentissage entre les appareils en périphérie et l’infrastructure cloud

### Traitement en temps réel
- **Traitement de flux**: Traitez des flux de données continus sur des appareils en périphérie
- **Inférence à faible latence**: Optimisez pour obtenir une latence d’inférence minimale
- **Traitement par lots**: Traitez efficacement des lots de données sur des appareils en périphérie
- **Traitement adaptatif**: Adaptez le traitement aux capacités actuelles de l’appareil

## Résolution des problèmes de développement de l’IA en périphérie

### Problèmes courants
- **Contraintes de mémoire**: Le modèle est trop volumineux pour la mémoire de l’appareil cible
- **Vitesse d’inférence**: L’inférence du modèle est trop lente pour les exigences du temps réel
- **Dégradation de la précision**: L’optimisation réduit la précision du modèle de manière inacceptable
- **Compatibilité matérielle**: Le modèle n’est pas compatible avec le matériel cible

### Stratégies de débogage
- **Profilage des performances**: Utilisez les fonctionnalités de traçage d’AI Toolkit pour repérer les goulots d’étranglement
- **Surveillance des ressources**: Surveillez l’utilisation de la mémoire et du processeur pendant le développement
- **Tests incrémentiels**: Testez les optimisations par étapes afin d’isoler les problèmes
- **Simulation matérielle**: Utilisez des outils de développement pour simuler le matériel cible

### Solutions d’optimisation
- **Quantification plus poussée**: Appliquez des techniques de quantification plus agressives
- **Architecture du modèle**: Envisagez différentes architectures de modèles optimisées pour la périphérie
- **Optimisation du prétraitement**: Optimisez le prétraitement des données en fonction des contraintes de la périphérie
- **Optimisation de l’inférence**: Utilisez des optimisations d’inférence spécifiques au matériel

## Ressources et prochaines étapes

### Documentation officielle
- [Documentation destinée aux développeurs d’AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Guide d’installation et de configuration](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentation des applications intelligentes de VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrer de GitHub Models vers Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Points de terminaison de Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Calendrier de retrait des modèles Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrer du SDK Azure AI Inference vers le SDK OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Premiers pas avec le SDK Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Protocole de contexte de modèle (MCP) Documentation](https://modelcontextprotocol.io/)

### Communauté et assistance
- [Dépôt GitHub d’AI Toolkit](https://github.com/microsoft/vscode-ai-toolkit)
- [Problèmes et demandes de fonctionnalités sur GitHub](https://aka.ms/AIToolkit/feedback)
- [Communauté Discord Azure AI Foundry](https://aka.ms/azureaifoundry/discord)
- [Place de marché des extensions VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Ressources techniques
- [Documentation d’ONNX Runtime](https://onnxruntime.ai/)
- [Documentation d’Ollama](https://ollama.ai/)
- [Documentation de Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentation d’Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Parcours d’apprentissage
- [Cours sur les principes fondamentaux de l’IA en périphérie](../Module01/README.md)
- [Guide des petits modèles de langage](../Module02/README.md)
- [Stratégies de déploiement en périphérie](../Module03/README.md)
- [Développement de l’IA en périphérie pour Windows](./windowdeveloper.md)

### Ressources supplémentaires
- **Statistiques du dépôt**: Plus de 1,8 k étoiles, plus de 150 forks, plus de 18 contributeurs
- **Licence**: Licence MIT
- **Sécurité**: Les politiques de sécurité de Microsoft s’appliquent
- **Télémétrie**: Respecte les paramètres de télémétrie de VS Code

## Conclusion

AI Toolkit pour Visual Studio Code constitue une plateforme complète pour le développement moderne de l’IA. Il offre des fonctionnalités simplifiées de développement d’agents, particulièrement utiles pour les applications d’IA en périphérie. Grâce à son catalogue de modèles prenant en charge des fournisseurs tels que Microsoft Foundry Models, Anthropic, OpenAI et Google, ainsi qu’à l’exécution locale avec ONNX et Ollama, la boîte à outils offre la flexibilité nécessaire à divers scénarios de déploiement en périphérie.

La force de cette boîte à outils réside dans son approche intégrée : de la découverte et de l’expérimentation de modèles dans le Playground au développement avancé d’agents avec le Prompt Builder, en passant par des fonctionnalités complètes d’évaluation et une intégration transparente des outils MCP. Pour les développeurs d’IA en périphérie, cela permet de prototyper et de tester rapidement des agents d’IA avant leur déploiement en périphérie, tout en offrant la possibilité d’itérer rapidement et d’optimiser les solutions pour des environnements aux ressources limitées.

Les principaux avantages pour le développement de l’IA en périphérie sont les suivants :
- **Expérimentation rapide**: Testez rapidement les modèles et les agents avant de vous engager dans un déploiement en périphérie
- **Flexibilité multi-fournisseurs**: Accédez à des modèles de différentes sources pour trouver les solutions optimales en périphérie
- **Développement local**: Effectuez des tests avec ONNX et Ollama pour développer hors ligne et préserver la confidentialité
- **Prêt pour la production**: Générez du code prêt pour la production et intégrez des outils externes via MCP
- **Évaluation complète**: Utilisez des métriques intégrées ou personnalisées pour valider les performances de l’IA en périphérie

À mesure que l’IA s’oriente vers des scénarios de déploiement en périphérie, AI Toolkit pour VS Code fournit l’environnement et le flux de travail nécessaires pour créer, tester et optimiser des applications intelligentes destinées à des environnements aux ressources limitées. Que vous développiez des solutions IoT, des applications d’IA mobiles ou des systèmes intelligents embarqués, les fonctionnalités complètes et le flux de travail intégré de la boîte à outils prennent en charge l’ensemble du cycle de développement de l’IA en périphérie.

Grâce à son développement continu et à une communauté active (plus de 1,8 k étoiles sur GitHub), AI Toolkit reste à la pointe des outils de développement de l’IA et évolue constamment pour répondre aux besoins des développeurs qui conçoivent des solutions pour des scénarios de déploiement en périphérie.

[Prochaine étape : Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->