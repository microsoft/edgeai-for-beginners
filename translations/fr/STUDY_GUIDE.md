# EdgeAI pour débutants : parcours d’apprentissage et programme d’étude

Le cours comprend une introduction et les modules 01 à 08. Utilisez les parcours ci-dessous pour
choisir une séquence adaptée à vos objectifs, puis sélectionnez les exercices et les
exemples associés.

Le dépôt ne définit pas de durée totale validée. Le module 08 indique des estimations
pour chaque section, mais certaines sections réutilisent les mêmes exemples. Considérez ces
estimations comme des repères pour chaque section, et non comme le temps nécessaire pour suivre
un cours complet de bout en bout.

## Introduction

Bienvenue dans le guide d’étude EdgeAI pour débutants! Ce document est conçu pour vous aider à parcourir efficacement les supports de cours et à tirer le meilleur parti de votre apprentissage. Il propose des parcours d’apprentissage structurés, des programmes d’étude suggérés, des résumés des concepts clés et des ressources complémentaires pour approfondir votre compréhension des technologies Edge AI.

Utilisez ce guide pour planifier votre apprentissage, plutôt que comme un cours à durée fixe. Le
temps nécessaire dépend des modules, des exemples facultatifs et des exercices que vous
choisissez de réaliser.

## Présentation du cours

Le cours commence par une introduction, suivie de huit modules :

0. **Introduction à EdgeAI** - Bases et mise en contexte, avec les applications industrielles et les objectifs d’apprentissage
1. **Fondamentaux d’EdgeAI et transformation** - Comprendre les concepts fondamentaux et l’évolution technologique
2. **Fondamentaux des petits modèles de langage** - Découvrir différentes familles de SLM et leurs architectures
3. **Déploiement des petits modèles de langage** - Mettre en œuvre des stratégies pratiques de déploiement
4. **Conversion de formats de modèles et quantification** - Optimisation avancée à l’aide de 6 frameworks, dont OpenVINO
5. **SLMOps – Opérations liées aux petits modèles de langage** - Gestion du cycle de vie en production et déploiement
6. **Systèmes agentiques SLM** - Agents IA, appels de fonctions et Model Context Protocol
7. **Exemples de mise en œuvre d’EdgeAI** - AI Toolkit, développement Windows et mises en œuvre spécifiques aux plateformes
8. **Microsoft Foundry Local – boîte à outils complète pour les développeurs** - Développement privilégiant le local avec intégration hybride à Azure (Module 08)

## Comment utiliser ce guide d’étude

- **Apprentissage progressif**: Suivez les modules dans l’ordre pour bénéficier d’un apprentissage plus cohérent
- **Points de vérification des connaissances**: Répondez aux questions d’autoévaluation après chaque section
- **Mise en pratique**: Réalisez les exercices suggérés pour consolider les concepts théoriques
- **Ressources complémentaires**: Consultez des ressources supplémentaires sur les sujets qui vous intéressent le plus

## Recommandations de programme d’étude

### Parcours d’apprentissage intensif

Suivez l’introduction et les modules 01 à 08 dans l’ordre. Concentrez-vous sur les objectifs d’apprentissage de chaque
module, puis choisissez les exercices adaptés à votre
expérience et à votre environnement disponible.

### Parcours d’apprentissage à temps partiel

| Bloc d’étude | Thème |
|-------------|-------|
| 1 | Modules 01–02 : fondamentaux de l’IA en périphérie et familles de modèles SLM |
| 2 | Modules 03–04 : déploiement local et dans le cloud, et optimisation des modèles |
| 3 | Modules 05–07 : SLMOps, agents IA et mise en œuvre sur différentes plateformes |
| 4 | Module 08 : exemples Foundry Local et sujets avancés facultatifs |

## Module 0 : Introduction à EdgeAI

### Principaux objectifs d’apprentissage

- Comprendre ce qu’est l’Edge AI et son importance dans le paysage technologique actuel
- Identifier les principaux secteurs transformés par l’Edge AI et leurs cas d’utilisation spécifiques
- Comprendre les avantages des petits modèles de langage (SLM) pour le déploiement en périphérie
- Définir clairement les attentes et les résultats d’apprentissage pour l’ensemble du cours
- Repérer les débouchés professionnels et les compétences requises dans le domaine de l’Edge AI

### Axes d’étude

#### Section 1 : paradigme et définition de l’Edge AI
- **Concepts prioritaires**: 
  - Edge AI et traitement traditionnel de l’IA dans le cloud
  - Convergence du matériel, de l’optimisation des modèles et des exigences métier
  - Déploiement de l’IA en temps réel, respectueux de la vie privée et économique

#### Section 2 : applications industrielles
- **Concepts prioritaires**: 
  - Fabrication et industrie 4.0 : maintenance prédictive et contrôle qualité
  - Santé : imagerie diagnostique et suivi des patients
  - Systèmes autonomes : véhicules autonomes et transports
  - Villes intelligentes : gestion de la circulation et sécurité publique
  - Technologies grand public : smartphones, objets connectés et maisons intelligentes

#### Section 3 : fondamentaux des petits modèles de langage
- **Concepts prioritaires**: 
  - Caractéristiques des SLM et comparaison de leurs performances
  - Compromis entre efficacité des paramètres et capacités
  - Contraintes liées au déploiement en périphérie et stratégies d’optimisation

#### Section 4 : cadre d’apprentissage et parcours professionnel
- **Concepts prioritaires**: 
  - Architecture du cours et approche progressive de la maîtrise
  - Compétences techniques et objectifs de mise en œuvre pratique
  - Possibilités d’évolution professionnelle et applications industrielles

### Questions d’autoévaluation

1. Quelles sont les trois principales tendances technologiques qui ont rendu l’Edge AI possible ?
2. Comparez les avantages et les difficultés de l’Edge AI et de l’IA basée sur le cloud.
3. Citez trois secteurs où l’Edge AI apporte une valeur métier essentielle et expliquez pourquoi.
4. Comment les petits modèles de langage rendent-ils l’Edge AI pratique pour un déploiement dans le monde réel ?
5. Quelles sont les principales compétences techniques que vous développerez au cours de cette formation ?
6. Décrivez l’approche d’apprentissage en quatre phases utilisée dans ce cours.

### Exercices pratiques

1. **Recherche sectorielle**: Choisissez une application sectorielle et recherchez une mise en œuvre réelle de l’Edge AI (30 minutes)
2. **Exploration de modèles**: Parcourez les petits modèles de langage disponibles sur Hugging Face et comparez leur nombre de paramètres et leurs capacités (30 minutes)
3. **Planification de l’apprentissage**: Examinez la structure complète du cours et créez votre programme d’étude personnel (15 minutes)

### Ressources complémentaires

- [Aperçu du marché de l’Edge AI – McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [Présentation des petits modèles de langage – Hugging Face](https://huggingface.co/blog/small-language-models)
- [Edge Computing Foundation](https://www.edgecomputing.org/)

## Module 1 : Fondamentaux d’EdgeAI et transformation

### Principaux objectifs d’apprentissage

- Comprendre les différences entre l’IA basée sur le cloud et l’IA basée sur la périphérie
- Maîtriser les principales techniques d’optimisation pour les environnements aux ressources limitées
- Analyser des applications réelles des technologies EdgeAI
- Configurer un environnement de développement pour les projets EdgeAI

### Axes d’étude

#### Section 1 : fondamentaux d’EdgeAI
- **Concepts prioritaires**: 
  - Paradigmes de l’informatique en périphérie et dans le cloud
  - Techniques de quantification des modèles
  - Options d’accélération matérielle (NPU, GPU, CPU)
  - Avantages en matière de confidentialité et de sécurité

- **Ressources complémentaires**:
  - [Documentation TensorFlow Lite](https://www.tensorflow.org/lite)
  - [Dépôt GitHub ONNX Runtime](https://github.com/microsoft/onnxruntime)
  - [Documentation Edge Impulse](https://docs.edgeimpulse.com)

#### Section 2 : études de cas réels
- **Concepts prioritaires**: 
  - Écosystème des modèles Microsoft Phi et Mu
  - Mises en œuvre pratiques dans différents secteurs
  - Considérations relatives au déploiement

#### Section 3 : guide pratique de mise en œuvre
- **Concepts prioritaires**: 
  - Configuration de l’environnement de développement
  - Outils de quantification et d’optimisation
  - Méthodes d’évaluation des mises en œuvre EdgeAI

#### Section 4 : matériel de déploiement en périphérie
- **Concepts prioritaires**: 
  - Comparaison des plateformes matérielles
  - Stratégies d’optimisation pour du matériel spécifique
  - Considérations relatives au déploiement

### Questions d’autoévaluation

1. Comparez et opposez les mises en œuvre d’IA basée sur le cloud et d’IA en périphérie.
2. Expliquez trois techniques essentielles pour optimiser les modèles en vue d’un déploiement en périphérie.
3. Quels sont les principaux avantages de l’exécution de modèles d’IA en périphérie ?
4. Décrivez le processus de quantification d’un modèle et son effet sur les performances.
5. Expliquez comment les différents accélérateurs matériels (NPU, GPU, CPU) influent sur le déploiement d’EdgeAI.

### Exercices pratiques

1. **Configuration rapide de l’environnement**: Configurez un environnement de développement minimal avec les packages essentiels (30 minutes)
2. **Exploration de modèles**: Téléchargez et examinez un petit modèle de langage pré-entraîné (1 heure)
3. **Quantification de base**: Essayez une quantification simple sur un petit modèle (1 heure)

## Module 2 : Fondamentaux des petits modèles de langage

### Principaux objectifs d’apprentissage

- Comprendre les principes architecturaux des différentes familles de SLM
- Comparer les capacités des modèles selon différentes tailles de paramètres
- Évaluer les modèles en fonction de leur efficacité, de leurs capacités et des exigences de déploiement
- Identifier les cas d’utilisation adaptés aux différentes familles de modèles

### Axes d’étude

#### Section 1 : famille de modèles Microsoft Phi
- **Concepts prioritaires**: 
  - Évolution de la philosophie de conception
  - Architecture privilégiant l’efficacité
  - Capacités spécialisées

#### Section 2 : famille Qwen
- **Concepts prioritaires**: 
  - Contributions open source
  - Options de déploiement évolutives
  - Architecture de raisonnement avancée

#### Section 3 : famille Gemma
- **Concepts prioritaires**: 
  - Innovation issue de la recherche
  - Capacités multimodales
  - Optimisation pour les appareils mobiles

#### Section 4 : famille BitNET
- **Concepts prioritaires**: 
  - Technologie de quantification 1 bit
  - Framework d’optimisation de l’inférence
  - Considérations relatives à la durabilité

#### Section 5 : modèle Microsoft Mu
- **Concepts prioritaires**: 
  - Architecture privilégiant l’appareil
  - Intégration système avec Windows
  - Fonctionnement respectueux de la vie privée

#### Section 6 : Phi-Silica
- **Concepts prioritaires**: 
  - Architecture optimisée pour les NPU
  - Indicateurs de performance
  - Intégration pour les développeurs

### Questions d’autoévaluation

1. Comparez les approches architecturales des familles de modèles Phi et Qwen.
2. Expliquez en quoi la technologie de quantification de BitNET diffère de la quantification traditionnelle.
3. Quels sont les avantages spécifiques du modèle Mu pour l’intégration à Windows ?
4. Décrivez comment Phi-Silica exploite le matériel NPU pour optimiser les performances.
5. Pour une application mobile à connectivité limitée, quelle famille de modèles serait la plus adaptée et pourquoi ?

### Exercices pratiques

1. **Comparaison de modèles**: Effectuez un test de performances rapide sur deux modèles SLM différents (1 heure)
2. **Génération de texte simple**: Mise en œuvre de base de la génération de texte avec un petit modèle (1 heure)
3. **Optimisation rapide**: Appliquez une technique d’optimisation pour accélérer l’inférence (1 heure)

## Module 3 : Déploiement des petits modèles de langage

### Principaux objectifs d’apprentissage

- Choisir les modèles adaptés aux contraintes de déploiement
- Maîtriser les techniques d’optimisation pour différents scénarios de déploiement
- Mettre en œuvre des SLM dans des environnements locaux et cloud
- Concevoir des configurations prêtes pour la production pour les applications EdgeAI

### Axes d’étude

#### Section 1 : apprentissage avancé des SLM
- **Concepts prioritaires**: 
  - Cadre de classification des paramètres
  - Techniques d’optimisation avancées
  - Stratégies d’acquisition des modèles

#### Section 2 : déploiement dans un environnement local
- **Concepts prioritaires**: 
  - Déploiement sur la plateforme Ollama
  - Solutions Microsoft Foundry Local
  - Analyse comparative des frameworks

#### Section 3 : déploiement cloud conteneurisé
- **Concepts prioritaires**: 
  - Inférence haute performance avec vLLM
  - Orchestration des conteneurs
  - Mise en œuvre d’ONNX Runtime

### Questions d’autoévaluation

1. Quels facteurs faut-il prendre en compte pour choisir entre un déploiement local et un déploiement dans le cloud ?
2. Comparez Ollama et Microsoft Foundry Local comme options de déploiement.
3. Expliquez les avantages de la conteneurisation pour le déploiement des SLM.
4. Quels sont les principaux indicateurs de performance à surveiller pour un SLM déployé en périphérie ?
5. Décrivez un processus de déploiement complet, de la sélection du modèle à sa mise en production.

### Exercices pratiques

1. **Déploiement local de base**: Déployez un SLM simple avec Ollama (1 heure)
2. **Vérification des performances**: Effectuez un test de performances rapide sur votre modèle déployé (30 minutes)
3. **Intégration simple**: Créez une application minimale qui utilise votre modèle déployé (1 heure)

## Module 4 : Conversion des formats de modèles et quantification

### Principaux objectifs d’apprentissage

- Maîtriser les techniques avancées de quantification, de la précision 1 bit à 8 bits
- Comprendre les stratégies de conversion de formats (GGUF, ONNX)
- Mettre en œuvre l’optimisation à l’aide de six frameworks (Llama.cpp, Olive, OpenVINO, MLX, synthèse des workflows)
- Déployer des modèles optimisés en production dans des environnements périphériques sur du matériel Intel, Apple et multiplateforme

### Axes d’étude

#### Section 1 : fondamentaux de la quantification
- **Concepts prioritaires**: 
  - Cadre de classification de la précision
  - Compromis entre performances et précision
  - Optimisation de l’empreinte mémoire

#### Section 2 : mise en œuvre de Llama.cpp
- **Concepts prioritaires**: 
  - Déploiement multiplateforme
  - Optimisation du format GGUF
  - Techniques d’accélération matérielle

#### Section 3 : suite Microsoft Olive
- **Concepts prioritaires**: 
  - Optimisation tenant compte du matériel
  - Déploiement de niveau entreprise
  - Workflows d’optimisation automatisés

#### Section 4 : boîte à outils OpenVINO
- **Concepts prioritaires**: 
  - Optimisation du matériel Intel
  - Neural Network Compression Framework (NNCF)
  - Déploiement de l’inférence multiplateforme
  - OpenVINO GenAI pour le déploiement des LLM

#### Section 5 : framework Apple MLX
- **Concepts prioritaires**: 
  - Optimisation pour Apple Silicon
  - Architecture à mémoire unifiée
  - Capacités de fine-tuning LoRA

#### Section 6 : synthèse des workflows de développement Edge AI
- **Concepts prioritaires**: 
  - Architecture de workflow unifiée
  - Arbres de décision pour le choix des frameworks
  - Validation de l’aptitude à la production
  - Stratégies d’anticipation des évolutions futures

### Questions d’autoévaluation

1. Comparez les stratégies de quantification selon différents niveaux de précision (de 1 bit à 8 bits).
2. Expliquez les avantages du format GGUF pour le déploiement en périphérie.
3. Comment l’optimisation tenant compte du matériel dans Microsoft Olive améliore-t-elle l’efficacité du déploiement ?
4. Quels sont les principaux avantages de NNCF d’OpenVINO pour la compression des modèles ?
5. Décrivez comment Apple MLX exploite l’architecture à mémoire unifiée pour optimiser les modèles.
6. Comment la synthèse des workflows aide-t-elle à choisir les frameworks d’optimisation les plus adaptés ?

### Exercices pratiques

1. **Quantification de modèles**: Appliquez différents niveaux de quantification à un modèle et comparez les résultats (1 heure)
2. **Optimisation avec OpenVINO**: Utilisez NNCF pour compresser un modèle destiné au matériel Intel (1 heure)
3. **Comparaison des frameworks**: Tester le même modèle avec trois frameworks d’optimisation différents (1 heure)
4. **Évaluation comparative des performances**: Mesurer l’impact de l’optimisation sur la vitesse d’inférence et l’utilisation de la mémoire (1 heure)

## Module 5 : SLMOps – Opérations liées aux petits modèles de langage

### Objectifs d’apprentissage clés

- Comprendre les principes de gestion du cycle de vie SLMOps
- Maîtriser les techniques de distillation et de réglage fin pour le déploiement en périphérie
- Mettre en œuvre des stratégies de déploiement en production avec surveillance
- Élaborer des flux de travail de gestion et de maintenance SLMOps de niveau entreprise

### Axes d’étude

#### Section 1 : Introduction à SLMOps
- **Concepts prioritaires**: 
  - Changement de paradigme SLMOps dans les opérations d’IA
  - Rentabilité et architecture axée sur la confidentialité
  - Impact stratégique sur l’entreprise et avantages concurrentiels

#### Section 2 : Distillation de modèles
- **Concepts prioritaires**: 
  - Techniques de transfert des connaissances
  - Mise en œuvre d’un processus de distillation en deux étapes
  - Flux de travail de distillation Azure ML

#### Section 3 : Stratégies de réglage fin
- **Concepts prioritaires**: 
  - Réglage fin efficace en paramètres (PEFT)
  - Méthodes avancées LoRA et QLoRA
  - Entraînement multi-adaptateurs et optimisation des hyperparamètres

#### Section 4 : Déploiement en production
- **Concepts prioritaires**: 
  - Conversion et quantification des modèles pour la production
  - Configuration du déploiement Foundry Local
  - Évaluation comparative des performances et validation de la qualité

### Questions d’autoévaluation

1. En quoi SLMOps diffère-t-il de MLOps traditionnel ?
2. Expliquez les avantages de la distillation de modèles pour le déploiement en périphérie.
3. Quels sont les principaux éléments à prendre en compte pour régler finement des SLM dans des environnements à ressources limitées ?
4. Décrivez un pipeline complet de déploiement en production pour les applications d’IA en périphérie.

### Exercices pratiques

1. **Distillation de base**: Créer un modèle plus petit à partir d’un modèle enseignant plus grand (1 heure)
2. **Expérience de réglage fin**: Régler finement un modèle pour un domaine précis (1 heure)
3. **Pipeline de déploiement**: Configurer un pipeline CI/CD de base pour le déploiement de modèles (1 heure)

## Module 6 : Systèmes agentiques SLM – Agents d’IA et appels de fonctions

### Objectifs d’apprentissage clés

- Créer des agents d’IA intelligents pour les environnements de périphérie à l’aide de petits modèles de langage
- Mettre en œuvre des capacités d’appel de fonctions avec des flux de travail systématiques
- Maîtriser le protocole Model Context (MCP) pour une interaction normalisée avec les outils
- Créer des systèmes agentiques sophistiqués avec une intervention humaine minimale

### Axes d’étude

#### Section 1 : Agents d’IA et fondements des SLM
- **Concepts prioritaires**: 
  - Cadre de classification des agents (agents réflexes, à base de modèles, axés sur les objectifs et apprenants)
  - Analyse des compromis entre SLM et LLM
  - Modèles de conception d’agents spécifiques à la périphérie
  - Optimisation des ressources pour les agents

#### Section 2 : Appel de fonctions dans les petits modèles de langage
- **Concepts prioritaires**: 
  - Mise en œuvre d’un flux de travail systématique (détection d’intention, sortie JSON, exécution externe)
  - Implémentations propres aux plateformes (Phi-4-mini, certains modèles Qwen, Microsoft Foundry Local)
  - Exemples avancés (collaboration multi-agents, sélection dynamique des outils)
  - Considérations liées à la production (limitation du débit, journalisation d’audit, mesures de sécurité)

#### Section 3 : Protocole Model Context (MCP) Intégration
- **Concepts prioritaires**: 
  - Architecture de protocole et conception de système en couches
  - Prise en charge de plusieurs backends (Ollama pour le développement, vLLM pour la production)
  - Protocoles de connexion (Modes STDIO et SSE)
  - Applications concrètes (automatisation Web, traitement des données, intégration d’API)

### Questions d’autoévaluation

1. Quels sont les principaux éléments architecturaux à prendre en compte pour les agents d’IA en périphérie ?
2. Comment l’appel de fonctions améliore-t-il les capacités des agents ?
3. Expliquez le rôle du protocole Model Context dans la communication entre agents.

### Exercices pratiques

1. **Agent simple**: Créer un agent d’IA de base avec appel de fonctions (1 heure)
2. **Intégration MCP**: Mettre en œuvre MCP dans une application d’agent (30 minutes)

## Atelier : parcours d’apprentissage pratique

### Objectifs d’apprentissage clés

- Créer des applications d’IA prêtes pour la production à l’aide du SDK Foundry Local et des bonnes pratiques
- Mettre en œuvre une gestion complète des erreurs et des mécanismes de retour d’information utilisateur
- Créer des pipelines RAG avec évaluation de la qualité et surveillance des performances
- Développer des systèmes multi-agents avec des modèles de coordination
- Maîtriser le routage intelligent des modèles pour sélectionner un modèle en fonction de la tâche
- Déployer des solutions d’IA locales en priorité avec des architectures préservant la confidentialité

### Axes d’étude

#### Séance 01 : Prise en main de Foundry Local
- **Concepts prioritaires**:
  - Intégration du SDK FoundryLocalManager et découverte automatique des services
  - Implémentations de clavardage de base et en continu
  - Modèles de gestion des erreurs et de retour d’information utilisateur
  - Configuration basée sur l’environnement

#### Séance 02 : Création de solutions d’IA avec RAG
- **Concepts prioritaires**:
  - Incorporation vectorielle en mémoire avec sentence-transformers
  - Mise en œuvre d’un pipeline RAG (récupérer → générer)
  - Évaluation de la qualité avec les métriques RAGAS
  - Compatibilité d’importation pour les dépendances facultatives

#### Séance 03 : Modèles open source
- **Concepts prioritaires**:
  - Stratégies d’évaluation comparative multi-modèles
  - Mesures de latence et de débit
  - Dégradation progressive et reprise après erreur
  - Comparaison des performances entre familles de modèles

#### Séance 04 : Modèles de pointe
- **Concepts prioritaires**:
  - Méthodologie de comparaison entre SLM et LLM
  - Indications de type et formatage complet de la sortie
  - Gestion des erreurs par modèle
  - Résultats structurés pour l’analyse

#### Séance 05 : Agents optimisés par l’IA
- **Concepts prioritaires**:
  - Orchestration multi-agents avec un modèle de coordination
  - Gestion de la mémoire des agents et suivi de l’état
  - Gestion des erreurs de pipeline et journalisation des étapes
  - Surveillance des performances et statistiques

#### Séance 06 : Modèles utilisés comme outils
- **Concepts prioritaires**:
  - Détection d’intention et correspondance de modèles
  - Algorithmes de routage des modèles fondés sur des mots-clés
  - Pipelines à plusieurs étapes (planifier → exécuter → affiner)
  - Documentation complète des fonctions

### Questions d’autoévaluation

1. Comment FoundryLocalManager simplifie-t-il la gestion des services par rapport aux appels REST manuels ?
2. Expliquez l’importance des protections à l’importation pour les dépendances facultatives comme sentence-transformers.
3. Quelles stratégies garantissent une dégradation progressive dans l’évaluation comparative multi-modèles ?
4. Comment le modèle de coordination orchestre-t-il plusieurs agents spécialisés ?
5. Décrivez les composants d’un routeur de modèles intelligent.
6. Quels sont les éléments clés d’une gestion des erreurs prête pour la production ?

### Exercices pratiques

1. **Application de clavardage**: Mettre en œuvre le clavardage en continu avec gestion des erreurs (45 minutes)
2. **Pipeline RAG**: Créer un RAG minimal avec évaluation de la qualité (1 heure)
3. **Évaluation comparative des modèles**: Comparer au moins 3 modèles en matière de performances (1 heure)
4. **Système multi-agents**: Créer un coordinateur avec 2 agents spécialisés (1,5 heure)
5. **Routeur intelligent**: Créer une sélection de modèles fondée sur les tâches (1 heure)
6. **Déploiement en production**: Ajouter la surveillance et une gestion complète des erreurs (45 minutes)

### Répartition du temps

**Apprentissage intensif (1 semaine)**:
- Jour 1 : séances 01-02 (Clavardage + RAG) - 3 heures
- Jour 2 : séances 03-04 (Évaluation comparative + comparaison) - 3 heures
- Jour 3 : séances 05-06 (Agents + routage) - 3 heures
- Jour 4 : exercices pratiques et validation - 2 heures

**Étude à temps partiel (2 semaines)**:
- Semaine 1 : séances 01–03
- Semaine 2 : séances 04–06 et exercices choisis

## Module 7 : Exemples d’implémentation EdgeAI

### Objectifs d’apprentissage clés

- Maîtriser AI Toolkit for Visual Studio Code pour des flux de travail complets de développement EdgeAI
- Acquérir une expertise de la plateforme Windows AI Foundry et des stratégies d’optimisation NPU
- Mettre en œuvre EdgeAI sur plusieurs plateformes matérielles et scénarios de déploiement
- Créer des applications EdgeAI prêtes pour la production avec des optimisations propres à chaque plateforme

### Axes d’étude

#### Section 1 : AI Toolkit for Visual Studio Code
- **Concepts prioritaires**: 
  - Environnement complet de développement Edge AI dans VS Code
  - Catalogue et découverte de modèles pour le déploiement en périphérie
  - Flux de travail de test local, d’optimisation et de développement d’agents
  - Surveillance et évaluation des performances pour les scénarios de périphérie

#### Section 2 : Guide de développement Windows EdgeAI
- **Concepts prioritaires**: 
  - Présentation complète de la plateforme Windows AI Foundry
  - API Phi Silica pour une inférence NPU efficace
  - API de vision par ordinateur pour le traitement d’images et l’OCR
  - CLI Foundry Local pour le développement et les tests locaux

#### Section 3 : Implémentations propres aux plateformes
- **Concepts prioritaires**: 
  - Déploiement sur NVIDIA Jetson Orin Nano (Performances d’IA de 67 TOPS)
  - Applications mobiles avec .NET MAUI et ONNX Runtime GenAI
  - Solutions Azure EdgeAI avec architecture hybride cloud-périphérie
  - Optimisation de Windows ML avec prise en charge matérielle universelle
  - Applications Foundry Local avec implémentation RAG axée sur la confidentialité

### Questions d’autoévaluation

1. Comment AI Toolkit rationalise-t-il le flux de travail de développement EdgeAI ?
2. Comparez les stratégies de déploiement sur différentes plateformes matérielles.
3. Quels sont les avantages de Windows AI Foundry pour le développement en périphérie ?
4. Expliquez le rôle de l’optimisation NPU dans les applications modernes d’IA en périphérie.
5. Comment l’API Phi Silica exploite-t-elle le matériel NPU pour optimiser les performances ?
6. Comparez les avantages du déploiement local et du déploiement cloud pour les applications sensibles à la confidentialité.

### Exercices pratiques

1. **Configuration d’AI Toolkit**: Configurer AI Toolkit et optimiser un modèle (1 heure)
2. **Windows AI Foundry**: Créer une application Windows simple à l’aide de l’API Phi Silica (1 heure)
3. **Déploiement multiplateforme**: Déployer le même modèle sur deux plateformes différentes (1 heure)
4. **Optimisation NPU**: Tester les performances NPU avec les outils Windows AI Foundry (30 minutes)

## Module 8 : Microsoft Foundry Local – boîte à outils complète pour les développeurs (Modernisé)

### Objectifs d’apprentissage clés

- Installer et configurer Foundry Local avec une intégration moderne du SDK
- Mettre en œuvre des systèmes multi-agents avancés avec des modèles de coordination
- Créer des routeurs de modèles intelligents avec sélection automatique fondée sur les tâches
- Déployer des solutions d’IA prêtes pour la production avec une surveillance complète
- Intégrer Azure AI Foundry pour des scénarios de déploiement hybride
- Maîtriser les modèles modernes du SDK avec FoundryLocalManager et le client OpenAI

### Axes d’étude

#### Section 1 : Installation et configuration modernes
- **Concepts prioritaires**: 
  - Intégration du SDK FoundryLocalManager
  - Découverte automatique des services et surveillance de l’intégrité
  - Modèles de configuration fondés sur l’environnement
  - Considérations relatives au déploiement en production

#### Section 2 : Systèmes multi-agents avancés
- **Concepts prioritaires**: 
  - Modèle de coordination avec agents spécialisés
  - Spécialisation des agents en récupération, raisonnement et exécution
  - Mécanismes de boucle de rétroaction pour l’amélioration
  - Surveillance des performances et suivi des statistiques

#### Section 3 : Routage intelligent des modèles
- **Concepts prioritaires**: 
  - Algorithmes de sélection de modèles fondés sur des mots-clés
  - Prise en charge de plusieurs modèles (général, raisonnement, code, créativité)
  - Configuration des variables d’environnement pour plus de souplesse
  - Vérification de l’intégrité des services et gestion des erreurs

#### Section 4 : Implémentation prête pour la production
- **Concepts prioritaires**: 
  - Gestion complète des erreurs et mécanismes de repli
  - Surveillance des requêtes et suivi des performances
  - Exemples interactifs de notebooks Jupyter avec évaluations comparatives
  - Modèles d’intégration avec les applications existantes

### Questions d’autoévaluation

1. En quoi l’approche moderne FoundryLocalManager diffère-t-elle des appels REST manuels ?
2. Expliquez le modèle de coordination et la façon dont il orchestre des agents spécialisés.
3. Comment le routeur intelligent sélectionne-t-il les modèles appropriés selon le contenu de la requête ?
4. Quels sont les composants clés d’un système d’agent d’IA prêt pour la production ?
5. Comment mettre en œuvre une surveillance complète de l’intégrité des services Foundry Local ?
6. Comparez les avantages de l’approche modernisée et des modèles d’implémentation traditionnels.

### Exercices pratiques

1. **Configuration du SDK moderne**: Configurer FoundryLocalManager avec la découverte automatique des services (30 minutes)
2. **Système multi-agents**: Exécuter le coordinateur avancé avec des agents spécialisés (30 minutes)
3. **Routage intelligent**: Tester le routeur de modèles avec différents types de requêtes (30 minutes)
4. **Exploration interactive**: Utiliser les notebooks Jupyter pour explorer les fonctionnalités avancées (45 minutes)
5. **Déploiement en production**: Mettre en œuvre des modèles de surveillance et de gestion des erreurs (30 minutes)
6. **Intégration hybride**: Configurer des scénarios de repli Azure AI Foundry (30 minutes)


## Guide de répartition du temps

Répartissez votre temps entre les sujets et les activités pratiques que vous choisissez. Le dépôt ne
fournit pas de durée totale validée pour le cours et l’atelier réunis.

| Activité | Orientation suggérée |
|----------|-----------------|
| Contenu principal | Lisez les modules correspondant à vos objectifs d’apprentissage. |
| Exercices pratiques | Choisissez des exercices adaptés aux environnements d’exécution et au matériel dont vous disposez. |
| Autoévaluation | Utilisez les questions à la fin de chaque section pour vérifier votre compréhension. |
| Mini-projet | Appliquez un ou plusieurs concepts du cours à un petit projet pratique. |

### Choisir un parcours d’apprentissage

**Pour une brève introduction:**
- Lisez l’introduction et sélectionnez les concepts principaux des modules 01–03.
- Réalisez un exercice qui fonctionne dans l’environnement dont vous disposez.

**Pour un aperçu du cours:**
- Parcourez les objectifs d’apprentissage des modules 01–08.
- Choisissez des exercices pratiques et un mini-projet selon vos intérêts.

**Pour approfondir la pratique:**
- Réalisez des exemples et des notebooks facultatifs en complément des leçons des modules.
- Incluez les ressources Workshop ou WorkshopForAgentic, le cas échéant.

## Ressources essentielles

Ces ressources soigneusement sélectionnées vous apporteront le plus de valeur si votre temps d’étude est limité :

### Documentation à lire absolument
- [Prise en main d’ONNX Runtime](https://onnxruntime.ai/docs/get-started/with-python.html) - L’outil d’optimisation de modèles le plus efficace
- [Démarrage rapide d’Ollama](https://github.com/ollama/ollama#get-started) - Le moyen le plus rapide de déployer des SLM localement
- [Modèles Microsoft Phi](https://ai.azure.com/explore/models?q=phi) - Parcourir le catalogue actuel de modèles Phi
- [Documentation OpenVINO](https://docs.openvino.ai/2025/index.html) - La boîte à outils complète d’optimisation d’Intel
- [AI Toolkit pour VS Code](https://code.visualstudio.com/docs/intelligentapps/overview) - Environnement de développement intégré EdgeAI
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - Plateforme de développement EdgeAI propre à Windows

### Outils pour gagner du temps
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - Accès rapide aux modèles et déploiement
- [Gradio](https://www.gradio.app/docs/interface) - Développement rapide d’interfaces pour les démonstrations d’IA
- [Microsoft Olive](https://github.com/microsoft/Olive) - Optimisation simplifiée des modèles
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - Inférence efficace sur CPU
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - Framework de compression des réseaux neuronaux
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - Boîte à outils de déploiement des grands modèles de langage

## Modèle de suivi de la progression

Utilisez ce modèle pour suivre votre progression d’apprentissage :

| Module | Date de fin | Heures consacrées | Principaux enseignements |
|--------|----------------|-------------|---------------|
| Module 0 : Introduction à EdgeAI | | | |
| Module 1 : Fondamentaux d’EdgeAI | | | |
| Module 2 : Fondements des SLM | | | |
| Module 3 : Déploiement des SLM | | | |
| Module 4 : Optimisation des modèles | | | |
| Module 5 : SLMOps | | | |
| Module 6 : Agents d’IA | | | |
| Module 7 : Outils de développement | | | |
| Atelier : mise en pratique | | | |
| Module 8 : Boîte à outils Foundry Local | | | |
| Exercices pratiques | | | |
| Mini-projet | | | |

## Idées de mini-projets

Envisagez de réaliser l’un de ces projets pour mettre en pratique les concepts d’EdgeAI (chacun étant conçu pour durer de 2 à 4 heures):

### Projets pour débutants (2 à 3 heures chacun)
1. **Assistant de texte Edge**: Créez un outil simple de complétion de texte hors ligne à l’aide d’un petit modèle de langage
2. **Tableau de bord de comparaison de modèles**: Créez une visualisation de base des indicateurs de performance de différents SLM
3. **Expérience d’optimisation**: Mesurez l’impact de différents niveaux de quantification sur un même modèle de base

### Projets de niveau intermédiaire (3 à 4 heures chacun)
4. **Flux de travail AI Toolkit**: Utilisez AI Toolkit pour VS Code afin d’optimiser et de déployer un modèle de bout en bout
5. **Application Windows AI Foundry**: Créez une application Windows à l’aide de l’API Phi Silica et de l’optimisation NPU
6. **Déploiement multiplateforme**: Déployez le même modèle optimisé sur Windows (OpenVINO) et sur mobile (.NET MAUI)
7. **Agent avec appel de fonctions**: Créez un agent d’IA doté de capacités d’appel de fonctions pour des scénarios Edge

### Projets d’intégration avancée (4 à 5 heures chacun)
8. **Pipeline d’optimisation OpenVINO**: Mettez en œuvre une optimisation complète des modèles à l’aide de NNCF et de la boîte à outils GenAI
9. **Pipeline SLMOps**: Mettez en œuvre le cycle de vie complet d’un modèle, de l’entraînement au déploiement Edge
10. **Système Edge mult modèle**: Déployez plusieurs modèles spécialisés qui collaborent sur du matériel Edge
11. **Système d’intégration MCP**: Créez un système agentique utilisant le Model Context Protocol pour interagir avec des outils

## Références

- Microsoft Learn (Foundry Local)
  - Présentation : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - Pour commencer : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - Référence de l’interface CLI : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - Intégration aux SDK d’inférence : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Guide pratique d’Open WebUI : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - Compiler des modèles Hugging Face : https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - Présentation : https://learn.microsoft.com/en-us/azure/ai-foundry/
  - Agents (présentation): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- Outils d’optimisation et d’inférence
  - Microsoft Olive (documentation): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (guide de démarrage): https://onnxruntime.ai/docs/get-started/with-python.html
  - Intégration d’ONNX Runtime Olive : https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (documentation): https://docs.openvino.ai/2025/index.html
  - Apple MLX (documentation): https://ml-explore.github.io/mlx/build/html/index.html
- Frameworks et modèles de déploiement
  - Llama.cpp : https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers : https://huggingface.co/docs/transformers/index
  - vLLM (documentation): https://docs.vllm.ai/
  - Ollama (guide de démarrage rapide): https://github.com/ollama/ollama#get-started
- Outils de développement (Windows et VS Code)
  - AI Toolkit pour VS Code : https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (présentation): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## Communauté d’apprentissage

Participez à la discussion et échangez avec d’autres apprenants :
- Discussions GitHub sur le dépôt [EdgeAI pour les débutants](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## Conclusion

EdgeAI rapproche les capacités de l’IA des appareils et des services qui les utilisent. Ce guide vous aide à acquérir des bases, à vous exercer avec des exemples sélectionnés et à explorer des sujets avancés à votre rythme.

Ce cours est volontairement concis et axé sur les concepts les plus importants, afin de vous permettre d’acquérir rapidement une expertise précieuse sans y consacrer un temps excessif. N’oubliez pas que la pratique, même avec des exemples simples, est essentielle pour consolider vos apprentissages.

Bon apprentissage!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->