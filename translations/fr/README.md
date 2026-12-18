# EdgeAI pour les débutants 


![Image de couverture du cours](../../translated_images/fr/cover.eb18d1b9605d754b.webp)

[![Contributeurs GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problèmes GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Demandes de tirage GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Les demandes de tirage sont les bienvenues](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forks GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Suivez ces étapes pour commencer à utiliser ces ressources :

1. **Forker le dépôt**: Cliquez sur [![Forks GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Cloner le dépôt**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Rejoignez le Discord Azure AI Foundry pour rencontrer des experts et d’autres développeurs**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Prise en charge multilingue

#### Traductions maintenues avec [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgare](../bg/README.md) | [Birman (Myanmar)](../my/README.md) | [Chinois (Simplifié)](../zh-CN/README.md) | [Chinois (Traditionnel, Hong Kong)](../zh-HK/README.md) | [Chinois (Traditionnel, Macao)](../zh-MO/README.md) | [Chinois (Traditionnel, Taïwan)](../zh-TW/README.md) | [Croate](../hr/README.md) | [Tchèque](../cs/README.md) | [Danois](../da/README.md) | [Néerlandais](../nl/README.md) | [Estonien](../et/README.md) | [Finnois](../fi/README.md) | [Français](./README.md) | [Allemand](../de/README.md) | [Grec](../el/README.md) | [Hébreu](../he/README.md) | [Hindi](../hi/README.md) | [Hongrois](../hu/README.md) | [Indonésien](../id/README.md) | [Italien](../it/README.md) | [Japonais](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coréen](../ko/README.md) | [Lituanien](../lt/README.md) | [Malais](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Népalais](../ne/README.md) | [Pidgin nigérian](../pcm/README.md) | [Norvégien](../no/README.md) | [Persan (Farsi)](../fa/README.md) | [Polonais](../pl/README.md) | [Portugais (Brésil)](../pt-BR/README.md) | [Portugais (Portugal)](../pt-PT/README.md) | [Pendjabi (Gurmukhi)](../pa/README.md) | [Roumain](../ro/README.md) | [Russe](../ru/README.md) | [Serbe (Cyrillique)](../sr/README.md) | [Slovaque](../sk/README.md) | [Slovène](../sl/README.md) | [Espagnol](../es/README.md) | [Swahili](../sw/README.md) | [Suédois](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamoul](../ta/README.md) | [Télougou](../te/README.md) | [Thaï](../th/README.md) | [Turc](../tr/README.md) | [Ukrainien](../uk/README.md) | [Ourdou](../ur/README.md) | [Vietnamien](../vi/README.md)

> **Vous préférez cloner le dépôt localement ??**
>
> Ce dépôt contient plus de 50 traductions, ce qui augmente considérablement la taille du téléchargement. Pour cloner le dépôt sans les traductions, utilisez l’extraction partielle :
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Vous disposerez ainsi de tout le nécessaire pour suivre le cours, avec un téléchargement beaucoup plus rapide.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Si vous souhaitez bénéficier d’autres traductions, les langues prises en charge sont répertoriées [ici](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introduction

Bienvenue dans **EdgeAI pour les débutants** – votre parcours complet dans le monde transformateur de l’intelligence artificielle en périphérie. Ce cours fait le lien entre les puissantes capacités de l’IA et son déploiement concret dans le monde réel sur des appareils en périphérie, afin de vous permettre d’exploiter le potentiel de l’IA là où les données sont générées et où les décisions doivent être prises.

### Ce que vous apprendrez

Ce cours vous mène des concepts fondamentaux aux mises en œuvre prêtes pour la production et aborde :
- **Petits modèles de langage (SLM)** optimisés pour le déploiement en périphérie
- **Optimisation tenant compte du matériel** sur différentes plateformes
- **Inférence en temps réel** avec des capacités de préservation de la confidentialité
- **Déploiement en production** stratégies pour les applications d’entreprise

### Pourquoi l’EdgeAI est important

L’IA en périphérie marque un changement de paradigme qui répond à des enjeux modernes essentiels :
- **Confidentialité et sécurité**: Traitez localement les données sensibles sans les exposer au cloud
- **Performances en temps réel**: Éliminez la latence réseau pour les applications critiques
- **Rentabilité**: Réduisez les coûts de bande passante et d’informatique cloud
- **Opérations résilientes**: Maintenez les fonctionnalités en cas de panne réseau
- **Conformité réglementaire**: Répondez aux exigences de souveraineté des données

### IA en périphérie

L’IA en périphérie consiste à exécuter localement des algorithmes d’IA et des modèles de langage sur du matériel proche de la source des données, sans dépendre de ressources cloud pour l’inférence. Elle réduit la latence, renforce la confidentialité et permet de prendre des décisions en temps réel.

### Principes fondamentaux :
- **Inférence sur l’appareil**: Les modèles d’IA s’exécutent sur des appareils en périphérie (téléphones, routeurs, microcontrôleurs, PC industriels)
- **Fonctionnement hors ligne**: Fonctionne sans connexion Internet permanente
- **Faible latence**: Réponses immédiates adaptées aux systèmes en temps réel
- **Souveraineté des données**: Les données sensibles restent locales, ce qui améliore la sécurité et la conformité

### Petits modèles de langage (SLM)

Les SLM comme Phi-4, Mistral-7B et Gemma sont des versions optimisées de grands LLM, entraînées ou distillées pour offrir :
- **Une empreinte mémoire réduite**: Une utilisation efficace de la mémoire limitée des appareils en périphérie
- **Des besoins de calcul moindres**: Une optimisation pour les performances des processeurs et des GPU de périphérie
- **Des temps de démarrage plus courts**: Une initialisation rapide pour des applications réactives

Ils offrent de puissantes capacités de traitement du langage naturel tout en respectant les contraintes des :
- **Systèmes embarqués**: Appareils IoT et contrôleurs industriels
- **Appareils mobiles**: Smartphones et tablettes capables de fonctionner hors ligne
- **Appareils IoT**: Capteurs et appareils intelligents aux ressources limitées
- **Serveurs en périphérie**: Unités de traitement locales aux ressources GPU limitées
- **Ordinateurs personnels**: Scénarios de déploiement sur ordinateur de bureau et portable

## Modules du cours et navigation

| Module | Sujet | Domaine d’intérêt | Contenu clé | Niveau | Durée |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introduction à EdgeAI](./introduction.md) | Bases et contexte | Présentation d’EdgeAI • Applications sectorielles • Introduction aux SLM • Objectifs d’apprentissage | Débutant | 1 à 2 h |
| [📚 01](../../Module01) | [Principes fondamentaux d’EdgeAI](./Module01/README.md) | Comparaison entre l’IA cloud et l’IA en périphérie | Principes fondamentaux d’EdgeAI • Études de cas réelles • Guide de mise en œuvre • Déploiement en périphérie | Débutant | 3 à 4 h |
| [🧠 02](../../Module02) | [Principes fondamentaux des modèles SLM](./Module02/README.md) | Familles de modèles et architecture | Famille Phi • Famille Qwen • Famille Gemma • BitNET • μModel • Phi-Silica | Débutant | 4 à 5 h |
| [🚀 03](../../Module03) | [Mise en pratique du déploiement des SLM](./Module03/README.md) | Déploiement local et cloud | Approfondissement • Environnement local • Déploiement cloud | Intermédiaire | 4 à 5 h |
| [⚙️ 04](../../Module04) | [Boîte à outils d’optimisation des modèles](./Module04/README.md) | Optimisation multiplateforme | Introduction • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Synthèse des flux de travail | Intermédiaire | 5 à 6 h |
| [🔧 05](../../Module05) | [SLMOps en production](./Module05/README.md) | Opérations en production | Introduction à SLMOps • Distillation de modèles • Ajustement fin • Déploiement en production | Avancé | 5 à 6 h |
| [🤖 06](../../Module06) | [Agents d’IA et appels de fonctions](./Module06/README.md) | Cadres d’agents et MCP | Introduction aux agents • Appels de fonctions • Model Context Protocol | Avancé | 4 à 5 h |
| [💻 07](../../Module07) | [Mise en œuvre sur les plateformes](./Module07/README.md) | Exemples multiplateformes | AI Toolkit • Foundry Local • Développement Windows | Avancé | 3 à 4 h |
| [🏭 08](../../Module08) | [Boîte à outils Foundry Local](./Module08/README.md) | Exemples prêts pour la production | Applications exemples (voir les détails ci-dessous) | Expert | Variable ; voir les estimations par section |

### 🏭 **Module 08 : Applications exemples**

- [01 : Démarrage rapide du chat REST](./Module08/samples/01/README.md)
- [02 : Intégration du SDK OpenAI](./Module08/samples/02/README.md)
- [03 : Découverte et évaluation comparative des modèles](./Module08/samples/03/README.md)
- [04 : Application RAG Chainlit](./Module08/samples/04/README.md)
- [05 : Orchestration multi-agents](./Module08/samples/05/README.md)
- [06 : Routeur de modèles en tant qu’outils](./Module08/samples/06/README.md)
- [07 : Client API direct](./Module08/samples/07/README.md)
- [08 : Application de chat Windows 11](./Module08/samples/08/README.md)
- [09 : Système multi-agents avancé](./Module08/samples/09/README.md)
- [10 : Cadre Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Atelier : parcours pratique d’apprentissage**

Matériel d’atelier complet et pratique, avec des mises en œuvre prêtes pour la production :

- **[Guide de l’atelier](./Workshop/Readme.md)** - Objectifs d’apprentissage, résultats et navigation dans les ressources détaillés
- **Exemples Python** (6 sessions) - Mis à jour avec les bonnes pratiques, la gestion des erreurs et une documentation complète
- **Notebooks Jupyter** (8 interactifs) - Tutoriels pas à pas avec des évaluations comparatives et le suivi des performances
- **Guides des sessions** - Guides Markdown détaillés pour chaque session de l’atelier
- **Outils de validation** - Scripts permettant de vérifier la qualité du code et d’exécuter des tests de vérification rapide

**Ce que vous allez créer:**
- Des applications de chat IA locales avec prise en charge du streaming
- Des pipelines RAG avec évaluation de la qualité (RAGAS)
- Des outils d’évaluation comparative et de comparaison multi-modèles
- Des systèmes d’orchestration multi-agents
- Un routage intelligent des modèles avec sélection selon la tâche

### 🎙️ **Atelier pratique sur les agents : le studio de podcasts IA**

Créez de toutes pièces un pipeline de production de podcasts propulsé par l’IA! Cet atelier immersif vous apprend à créer un système multi-agents complet qui transforme des idées en épisodes de podcast professionnels.

**[🎬 Commencer l’atelier AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Votre mission**: Lancez « Future Bytes », un podcast technologique entièrement propulsé par les agents d’IA que vous allez créer. Aucune dépendance au cloud, aucun coût d’API : tout s’exécute localement sur votre machine.

**Ce qui rend cet atelier unique:**
- **🤖 Orchestration multi-agents réelle** - Créez des agents d’IA spécialisés qui effectuent des recherches, rédigent et produisent du contenu audio
- **🎯 Pipeline de production complet** - De la sélection du sujet à la production du podcast audio final
- **💻 Déploiement 100 % local** - Utilise Ollama et des modèles locaux (Qwen-3-8B) pour une confidentialité et une maîtrise totales
- **🎤 Intégration de la synthèse vocale** - Transformez des scripts en conversations naturelles à plusieurs intervenants
- **✋ Flux de travail avec intervention humaine** - Les étapes d’approbation garantissent la qualité tout en préservant l’automatisation

**Parcours d’apprentissage en trois actes:**

| Acte | Thème | Compétences clés | Durée |
|-----|-------|------------|----------|
| **[Acte 1 : Rencontrez vos assistants IA](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Créez votre premier agent IA | Intégration d’outils • Recherche Web • Résolution de problèmes • Raisonnement agentique | 2 à 3 h |
| **[Acte 2 : Constituez votre équipe de production](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orchestrez plusieurs agents | Coordination d’équipe • Flux d’approbation • Interface DevUI • Supervision humaine | 3 à 4 h |
| **[Acte 3 : Donnez vie à votre podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Générez l’audio de votre podcast | Synthèse vocale • Synthèse à plusieurs intervenants • Audio long format • Automatisation complète | 2 à 3 h |

**Technologies utilisées:**
- **Microsoft Agent Framework** - Orchestration et coordination multi-agents
- **Ollama** - Exécution locale de modèles d’IA (aucun cloud nécessaire)
- **Qwen-3-8B** - Modèle de langage open source optimisé pour les tâches agentiques
- **API de synthèse vocale** - Synthèse vocale naturelle pour la génération de podcasts

**Prise en charge du matériel:**
- ✅ **Mode CPU** - Fonctionne sur tout ordinateur moderne (8 Go de RAM ou plus recommandés)
- 🚀 **Accélération GPU** - Inférence nettement plus rapide avec les GPU NVIDIA/et AMD
- ⚡ **Prise en charge des NPU** - Accélération par unité de traitement neuronal de nouvelle génération

**Idéal pour:**
- Les développeurs qui découvrent les systèmes d’IA multi-agents
- Toute personne intéressée par l’automatisation et les flux de travail avec l’IA
- Les créateurs de contenu qui explorent la production assistée par l’IA
- Les étudiants qui étudient les méthodes pratiques d’orchestration de l’IA

**Commencer à créer**: [🎙️ Atelier du studio de podcast IA →](./WorkshopForAgentic/README.md)

### 📊 **Résumé du parcours d’apprentissage**
- **Parcours débutant**: Modules 01 à 02, sur les principes fondamentaux de l’IA Edge et les familles de modèles SLM
- **Parcours intermédiaire**: Modules 03 à 04, sur le déploiement local et cloud et l’optimisation des modèles
- **Parcours avancé**: Modules 05 à 07, sur SLMOps, les agents IA et la mise en œuvre de plateformes
- **Parcours expert**: Module 08, avec dix exemples Foundry Local

## Ce que vous allez créer

### 🎯 Compétences fondamentales
- **Architecture d’IA Edge**: Concevoir des systèmes d’IA privilégiant le local et intégrant le cloud
- **Optimisation des modèles**: Quantifier et compresser les modèles pour le déploiement en périphérie, puis mesurer la qualité et les performances sur l’appareil cible
- **Déploiement multiplateforme**: Systèmes Windows, mobiles, embarqués et hybrides cloud-périphérie
- **Exploitation en production**: Surveillance, mise à l’échelle et maintenance de l’IA Edge en production

### 🏗️ Projets pratiques
- **Applications de chat Foundry Local**: Application native Windows 11 avec changement de modèle
- **Systèmes multi-agents**: Agent coordinateur et agents spécialisés pour les flux de travail complexes  
- **Applications RAG**: Traitement local de documents avec recherche vectorielle
- **Routeurs de modèles**: Sélection intelligente de modèles en fonction de l’analyse des tâches
- **Frameworks d’API**: Clients prêts pour la production, avec diffusion en continu et surveillance de l’état de santé
- **Outils multiplateformes**: LangChain/Modèles d’intégration de Semantic Kernel

### 🏢 Applications sectorielles
**Fabrication** • **Santé** • **Véhicules autonomes** • **Villes intelligentes** • **Applications mobiles**

## Démarrage rapide

**Parcours d’apprentissage recommandé** (la durée dépend des modules, des exemples et des exercices que vous choisissez):

0. **📖 Introduction** ([Introduction.md](./introduction.md)): Fondements de l’IA Edge + contexte sectoriel + cadre d’apprentissage
1. **📚 Fondamentaux** (Modules 01 à 02): Concepts de l’IA Edge + familles de modèles SLM
2. **⚙️ Optimisation** (Modules 03 à 04): Déploiement + frameworks de quantification  
3. **🚀 Production** (Modules 05 à 06): SLMOps + agents IA + appels de fonctions
4. **💻 Mise en œuvre** (Modules 07 à 08): Exemples de plateformes + boîte à outils Foundry Local

Chaque module comprend de la théorie, des exercices pratiques et des exemples de code prêts pour la production.

## Perspectives de carrière

**Rôles techniques**: Architecte de solutions d’IA Edge • Ingénieur en ML (Edge) • Développeur en IA pour l’IoT • Développeur en IA mobile

**Secteurs d’activité**: Industrie 4.0 • Technologies de la santé • Systèmes autonomes • FinTech • Électronique grand public

**Projets de portfolio**: Systèmes multi-agents • Applications RAG prêtes pour la production • Déploiement multiplateforme • Optimisation des performances

## Structure du dépôt

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Points forts du cours

✅ **Apprentissage progressif**: Théorie → Pratique → Déploiement en production  
✅ **Études de cas réelles**: Microsoft, Japan Airlines, mises en œuvre en entreprise  
✅ **Exemples pratiques**: 10 exemples Foundry Local, 6 séances Python d’atelier et 8 notebooks
✅ **Priorité aux performances**: Mesurez la qualité du modèle, la latence et l’utilisation des ressources sur votre appareil cible
✅ **Multiplateforme**: Windows, mobile, embarqué, hybride cloud-périphérie  
✅ **Prêt pour la production**: Surveillance, mise à l’échelle, sécurité, cadres de conformité

📖 **[Guide d’étude disponible](STUDY_GUIDE.md)**: Parcours d’apprentissage structurés et outils d’autoévaluation ; choisissez des activités adaptées au temps dont vous disposez.

---

**L’IA Edge est l’avenir du déploiement de l’IA**: privilégiant le local, respectueux de la confidentialité et efficace. Maîtrisez ces compétences pour créer la prochaine génération d’applications intelligentes.

## Autres cours

Notre équipe propose d’autres cours! Découvrez :

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pour débutants](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pour débutants](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pour débutants](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD pour débutants](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![L’IA Edge pour débutants](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pour débutants](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Les agents IA pour débutants](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série sur l’IA générative
[![L’IA générative pour débutants](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA générative (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA générative (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA générative (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprentissage fondamental
[![Le ML pour débutants](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![La science des données pour débutants](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![L’IA pour débutants](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![La cybersécurité pour débutants](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Le développement Web pour débutants](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![L’IoT pour débutants](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Le développement XR pour débutants](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Copilot pour la programmation en binôme avec l’IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pour C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventure Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Obtenir de l’aide

Si vous rencontrez un problème ou avez des questions sur la création d’applications d’IA, rejoignez :

[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Si vous avez des commentaires sur le produit ou rencontrez des erreurs lors de la création, rendez-vous sur :

[![Forum des développeurs Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->