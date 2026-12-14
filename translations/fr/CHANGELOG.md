# Journal des modifications

Toutes les modifications notables apportées à EdgeAI for Beginners sont documentées ici. Ce projet utilise des entrées basées sur les dates et le format Keep a Changelog (Ajouté, Modifié, Corrigé, Supprimé, Documentation, Déplacé).

## 2026-12-13

### Modifié
- Migration des exemples de cloud Azure de l’ `2024-08-01-preview` endpoint daté vers l’API Microsoft Foundry Models v1 généralement disponible à `/openai/v1/`.
- Mise à jour de la version minimale du SDK Python OpenAI vers 3.68.0 dans les exigences du cours et les exemples d’installation.
- Précision que Foundry Local est un produit généralement disponible, tandis que son package SDK Python actuel reste en version Alpha sur PyPI et que son CLI reste en version Preview ; le cours conserve l’épinglage de la dernière version du package Python, car aucune version généralement disponible du SDK Python n’est confirmée.
- Mise à jour des versions épinglées des dépendances Workshop vers les dernières versions compatibles avec Python 3.11, la version minimale du cours : datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 et Rich 15.0.0. NumPy 2.5 et scikit-learn 1.10 nécessitent Python 3.12.
- Mise à jour de l’épinglage `requests` de Module08 vers la version 2.34.2.
- Migration de l’exemple RAGAS de la session 2 du Workshop et du notebook depuis les `ragas.metrics` instances obsolètes et de l’appel `evaluate()` vers `ragas.metrics.collections` avec `llm_factory`.
- Mise à jour des exemples LangChain et Semantic Kernel de l’exemple 10 de Module08 vers LangChain 1.x `create_agent` et les arguments `async_client` et keyword `kernel.invoke` de Semantic Kernel, et augmentation des versions minimales correspondantes dans les exigences.

### Supprimé
- Suppression du backport PyPI `asyncio` obsolète des exemples 09 et 10 de Module08 ; `asyncio` est fourni avec Python.
- Suppression de la dépendance `langchain-community` inutilisée de l’exemple 10 de Module08.

## 2026-12-12

### Modifié
- Mise à jour des exemples du CLI Foundry Local pour utiliser les commandes actuelles `foundry run`, `foundry server`, et les commandes de cache de modèle/.
- Précision que Foundry Local attribue un port dynamique et que les exemples doivent utiliser l’endpoint indiqué par `foundry server status`.
- Suppression des affirmations non étayées concernant la durée totale du cours et les performances de Phi Silica.
- Mise à jour des indications sur Gemma et Qwen afin de distinguer les poids de modèle disponibles des conditions de licence et de renvoyer aux fiches de modèle actuelles.

### Corrigé
- Correction de la correspondance des imports du script de validation Workshop et d’une erreur de syntaxe Python.
- Mise à jour du lanceur de tests rapides Workshop pour exécuter les exemples en tant que modules et utiliser les commandes actuelles d’état de Foundry Local.
- Correction du vérificateur CLI Markdown afin qu’il accepte les commandes `foundry model info`, `download`prises en charge, et `unload` restauration de leurs exemples en anglais et ajout de tests de non-régression.
- Mise à jour de la dépendance Chainlit de l’exemple de chat Module08 vers une version corrigée récente.

## 2025-10-30

### Ajout - Amélioration complète des agents IA de Module06
- **Intégration de Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Section complète sur Microsoft Agent Framework pour le développement d’agents prêts pour la production
  - Modèles d’intégration détaillés avec Foundry Local pour le déploiement en périphérie
  - Exemples d’orchestration multi-agents avec des modèles SLM spécialisés
  - Modèles de déploiement en entreprise avec gestion des ressources et supervision
  - Fonctionnalités de sécurité et de conformité pour les systèmes d’agents en périphérie
  - Exemples de mise en œuvre dans le monde réel (commerce de détail, santé, service client)

- **Stratégies de déploiement d’agents SLM en production**:
  - **Foundry Local**: Documentation complète d’un environnement d’exécution d’IA en périphérie de niveau entreprise, avec installation, configuration et modèles de production
  - **Ollama**: Déploiement enrichi axé sur la communauté, avec supervision complète et gestion des modèles
  - **VLLM**: Moteur d’inférence hautes performances avec techniques d’optimisation avancées et fonctionnalités d’entreprise
  - Listes de contrôle pour le déploiement en production et tableaux comparatifs pour les trois plateformes

- **Amélioration des frameworks SLM optimisés pour la périphérie**:
  - **ONNX Runtime**: Nouvelle section complète consacrée au déploiement multiplateforme d’agents SLM
  - Modèles de déploiement universels sur Windows, Linux, macOS, iOS et Android
  - Options d’accélération matérielle (CPU, GPU, NPU) avec détection automatique
  - Fonctionnalités prêtes pour la production et optimisations propres aux agents
  - Exemples complets de mise en œuvre intégrant Microsoft Agent Framework

- **Références et lectures complémentaires**:
  - Bibliothèque de ressources complète comprenant plus de 100 sources faisant autorité
  - Articles de recherche fondamentaux sur les agents IA et les petits modèles de langage
  - Documentation officielle de tous les principaux frameworks et outils
  - Rapports sectoriels, analyses de marché et benchmarks techniques
  - Ressources pédagogiques, conférences et forums communautaires
  - Normes, spécifications et cadres de conformité

### Modifié - Actualisation du contenu de Module06
- **Objectifs pédagogiques enrichis**: Ajout de la maîtrise de Microsoft Agent Framework et des capacités de déploiement en périphérie
- **Orientation production**: Passage d’un contenu conceptuel à des conseils prêts à mettre en œuvre, avec des exemples de production
- **Exemples de code**: Mise à jour de tous les exemples pour utiliser les modèles modernes des SDK et les bonnes pratiques
- **Modèles d’architecture**: Ajout d’architectures d’agents hiérarchiques et de coordination entre périphérie et cloud
- **Optimisation des performances**: Enrichissement par des recommandations de gestion des ressources et de mise à l’échelle automatique

### Documentation - Amélioration de la structure de Module06
- **Couverture complète d’Agent Framework**: Des concepts de base au déploiement en entreprise
- **Stratégies de déploiement en production**: Guides complets pour Foundry Local, Ollama et VLLM
- **Optimisation multiplateforme**: Ajout d’ONNX Runtime pour un déploiement universel
- **Bibliothèque de ressources**: Références détaillées pour poursuivre l’apprentissage et la mise en œuvre

### Ajout - Mise à jour de la documentation du Model Context Protocol de Module06 (MCP) 96
- **Actualisation de l’introduction à MCP** (`Module06/03.IntroduceMCP.md`):
  - Mise à jour selon les dernières spécifications MCP de modelcontextprotocol.io (version du 2025-06-18)
  - Ajout de l’analogie officielle USB-C pour illustrer les connexions standardisées entre applications d’IA
  - Mise à jour de la section sur l’architecture avec la conception officielle à deux couches (couche de données + couche de transport)
  - Amélioration de la documentation des primitives de base avec les primitives serveur (Outils, ressources, prompts) et les primitives client (Échantillonnage, sollicitation, journalisation)

- **Références et ressources MCP complètes**:
  - Ajout de **MCP pour les débutants** lien (https://aka.ms/mcp-for-beginners) 
  - Documentation et spécifications officielles de MCP (modelcontextprotocol.io)
  - Ressources de développement, notamment MCP Inspector et des implémentations de référence
  - Normes techniques (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Ajout - Intégration de Qualcomm QNN à Module04
- **Nouvelle section 7 : suite d’optimisation Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Guide complet de plus de 400 lignes couvrant le framework unifié d’inférence IA de Qualcomm
  - Présentation détaillée de l’informatique hétérogène (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Optimisation tenant compte du matériel pour les plateformes Snapdragon, avec répartition intelligente de la charge de travail
  - Techniques avancées de quantification (INT8, INT16, précision mixte) pour le déploiement mobile
  - Optimisation de l’inférence économe en énergie pour les appareils alimentés par batterie et les applications en temps réel
  - Guide d’installation complet comprenant la configuration du SDK QNN et de l’environnement
  - Exemples pratiques : conversion de PyTorch vers QNN, optimisation multi-backend, génération de fichiers binaires de contexte
  - Modèles d’utilisation avancés : configuration personnalisée des backends, quantification dynamique, profilage des performances
  - Section complète de dépannage et ressources communautaires

- **Structure de Module04 améliorée**:
  - Mise à jour de README.md pour inclure 7 sections progressives (il y en avait 6)
  - Ajout de Qualcomm QNN au tableau des benchmarks de performances (Amélioration de la vitesse de 5 à 15 fois, réduction de la mémoire de 50 à 80 %)
  - Résultats d’apprentissage complets sur le déploiement de l’IA mobile et l’optimisation énergétique

### Modifié - Mises à jour de la documentation de Module04
- **Amélioration de la documentation Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Ajout d’une section complète « Référentiel de recettes Olive » couvrant plus de 100 recettes d’optimisation prédéfinies
  - Présentation détaillée des familles de modèles prises en charge (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Exemples pratiques de personnalisation des recettes et de contributions de la communauté
  - Enrichissement avec des benchmarks de performances et des conseils d’intégration

- **Réorganisation des sections de Module04**:
  - Déplacement d’Apple MLX à la section 5 (auparavant en section 6)
  - Déplacement de la synthèse du workflow à la section 6 (auparavant en section 7)  
  - Positionnement de Qualcomm QNN en section 7 (spécialisation mobile/orientation périphérie)
  - Mise à jour de toutes les références de fichiers et des liens de navigation en conséquence

### Corrigé - Validation des exemples Workshop
- **chat_bootstrapValidation et réparation de .py**:
  - Correction d’une instruction d’import corrompue (`util.util.workshop_utils` → `util.workshop_utils`)
  - Création du fichier `__init__.py` manquant dans le package util pour assurer la résolution correcte des modules Python
  - Installation des dépendances requises (openai, foundry-local-sdk) dans l’environnement conda
  - Validation réussie de l’exécution de l’exemple avec les prompts par défaut et personnalisés
  - Confirmation de l’intégration au service Foundry Local et du chargement du modèle (phi-4-mini avec optimisation CUDA)

### Documentation - Mises à jour complètes du guide
- **Restructuration complète du fichier README.md de Module04**:
  - Ajout de Qualcomm QNN comme framework d’optimisation majeur aux côtés d’OpenVINO, Olive et MLX
  - Mise à jour des objectifs pédagogiques du chapitre pour inclure le déploiement de l’IA mobile et l’optimisation énergétique
  - Amélioration du tableau comparatif des performances avec les métriques QNN et les cas d’utilisation/mobiles en périphérie
  - Maintien d’une progression logique des solutions d’entreprise aux optimisations propres aux plateformes

- **Références croisées et navigation**:
  - Mise à jour de tous les liens internes et références de fichiers pour la nouvelle numérotation des sections
  - Description enrichie de la synthèse du workflow pour inclure les environnements mobiles, de bureau et cloud
  - Ajout de liens vers des ressources complètes de l’écosystème des développeurs Qualcomm

## 2025-10-08

### Ajout - Mise à jour complète de Workshop
- **Réécriture complète du README.md de Workshop**:
  - Ajout d’une introduction détaillée présentant la proposition de valeur de l’IA en périphérie (confidentialité, performances, coût)
  - Création de 6 objectifs pédagogiques fondamentaux avec compétences détaillées
  - Ajout d’un tableau des résultats d’apprentissage avec livrables et matrice de compétences
  - Ajout d’une section sur les compétences valorisantes pour une carrière dans le secteur
  - Ajout d’un guide de démarrage rapide avec prérequis et configuration en 3 étapes
  - Création de tableaux de ressources pour les exemples Python (8 fichiers avec leurs durées d’exécution)
  - Ajout d’un tableau des notebooks Jupyter (8 notebooks avec niveaux de difficulté)
  - Création d’un tableau de documentation (7 documents clés avec des indications « À utiliser quand »)
  - Ajout de recommandations de parcours d’apprentissage selon les différents niveaux de compétence

- **Infrastructure de validation et de test de Workshop**:
  - Création de `scripts/validate_samples.py` - Outil complet de validation de la syntaxe, des imports et des bonnes pratiques
  - Création de `scripts/test_samples.py` - Lanceur de tests rapides pour tous les exemples Python
  - Ajout de la documentation de validation à `scripts/README.md`

- **Documentation complète**:
  - Création de `SAMPLES_UPDATE_SUMMARY.md` - Guide détaillé de plus de 400 lignes couvrant toutes les améliorations
  - Création de `UPDATE_COMPLETE.md` - Résumé exécutif de l’achèvement de la mise à jour
  - Création de `QUICK_REFERENCE.md` - Fiche de référence rapide pour Workshop

### Modifié - Modernisation des exemples Python de Workshop
- **Mise à jour des 8 exemples Python selon les bonnes pratiques**:
  - Amélioration de la gestion des erreurs avec des blocs try-except autour de toutes les opérations d’/E/S
  - Ajout d’annotations de type et de docstrings détaillées
  - Mise en œuvre d’un modèle de [INFO]/[ERROR]/[RESULT] journalisation cohérent
  - Protection des imports facultatifs avec des indications d’installation
  - Amélioration des retours fournis à l’utilisateur dans tous les exemples

- **session01/chat_bootstrap.py**:
  - Amélioration de l’initialisation du client avec des messages d’erreur détaillés
  - Amélioration de la gestion des erreurs de streaming avec validation des segments
  - Ajout d’une meilleure gestion des exceptions en cas d’indisponibilité du service

- **session02/rag_pipeline.py**:
  - Ajout de protections pour les imports de sentence-transformers avec des indications d’installation
  - Amélioration de la gestion des erreurs pour les opérations d’incorporation et de génération
  - Amélioration du formatage des sorties avec des résultats structurés

- **session02/rag_eval_ragas.py**:
  - Protection des imports facultatifs (ragas, datasets) avec des messages d’erreur conviviaux
  - Ajout de la gestion des erreurs pour les métriques d’évaluation
  - Amélioration du formatage des résultats d’évaluation

- **session03/benchmark_oss_models.py**:
  - Mise en œuvre d’une dégradation progressive (poursuite de l’exécution en cas d’échec des modèles)
  - Ajout de rapports d’avancement détaillés et de la gestion des erreurs pour chaque modèle
  - Amélioration du calcul des statistiques avec une récupération complète après erreur

- **session04/model_compare.py**:
  - Ajout d’annotations de type (types de retour Tuple)
  - Amélioration du formatage des sorties avec des résultats JSON structurés
  - Mise en œuvre de la gestion des erreurs par modèle avec récupération

- **session05/agents_orchestrator.py**:
  - Amélioration de Agent.act() avec des docstrings détaillées
  - Ajout de la gestion des erreurs du pipeline avec journalisation étape par étape
  - Amélioration de la gestion de la mémoire et du suivi de l’état

- **session06/models_router.py**:
  - Amélioration de la documentation des fonctions pour tous les composants de routage
  - Ajout d’une journalisation détaillée dans la fonction() route
  - Amélioration des sorties de test avec des résultats structurés

- **session06/models_pipeline.py**:
  - Ajout de la gestion des erreurs à la fonction chat() helper
  - Amélioration du pipeline() avec journalisation des étapes et rapports d’avancement
  - Amélioration de la fonction main() avec une récupération complète après erreur

### Documentation - Amélioration de la documentation Workshop
- Mise à jour du README.md principal avec une section Workshop mettant en avant le parcours d’apprentissage pratique
- Amélioration de STUDY_GUIDE.md avec une section Workshop complète comprenant :
  - Objectifs pédagogiques et domaines d’étude
  - Questions d’autoévaluation
  - Exercices pratiques avec estimations de durée
  - Répartition du temps pour une étude intensive ou à temps partiel
  - Ajout de Workshop au modèle de suivi de progression
- Mise à jour du guide de répartition du temps : de 20 à 30 heures (Workshop inclus)
- Ajout au README des descriptions des exemples Workshop et des résultats d’apprentissage

### Corrigé
- Résolution des incohérences dans les modèles de gestion des erreurs des exemples Workshop
- Correction des erreurs d’import de dépendances facultatives grâce à des protections appropriées
- Correction des annotations de type manquantes dans les fonctions essentielles
- Prise en compte des retours insuffisants à l’utilisateur dans les scénarios d’erreur
- Correction des problèmes de validation grâce à une infrastructure de test complète

---

## 2025-09-23

### Modifications – modernisation majeure du module 08
- **Alignement complet sur les modèles du dépôt Microsoft Foundry-Local**
  - Mise à jour de tous les exemples de code pour utiliser les API modernes `FoundryLocalManager` et l’intégration du SDK OpenAI
  - Remplacement des appels manuels obsolètes `requests` par une utilisation appropriée du SDK
  - Alignement des modèles d’implémentation sur la documentation et les exemples officiels de Microsoft

- **Modernisation de 05.AIPoweredAgents.md**:
  - Mise à jour de l’orchestration multi-agents pour utiliser les modèles modernes du SDK
  - Amélioration de l’implémentation du coordinateur avec des fonctionnalités avancées (boucles de rétroaction, surveillance des performances)
  - Ajout d’une gestion complète des erreurs et de la vérification de l’état des services
  - Intégration de références appropriées aux exemples locaux (`samples/05/multi_agent_orchestration.ipynb`)
  - Mise à jour des exemples d’appel de fonctions pour utiliser le paramètre moderne `tools` à la place du paramètre obsolète `functions`
  - Ajout de modèles prêts pour la production, avec surveillance et suivi des statistiques

- **Réécriture complète de 06.ModelsAsTools.md**:
  - Remplacement du registre d’outils élémentaire par une implémentation de routeur de modèles intelligent
  - Ajout de la sélection de modèles par mots-clés selon différents types de tâches (général, raisonnement, code, création)
  - Intégration d’une configuration basée sur l’environnement, avec attribution flexible des modèles
  - Amélioration de la surveillance complète de l’état des services et de la gestion des erreurs
  - Ajout de modèles de déploiement en production, avec surveillance des requêtes et suivi des performances
  - Alignement sur l’implémentation locale dans `samples/06/router.py` et `samples/06/model_router.ipynb`

- **Améliorations de la structure de la documentation**:
  - Ajout de sections de présentation mettant en évidence la modernisation et l’alignement sur le SDK
  - Amélioration avec des émojis et une meilleure mise en forme pour une lisibilité accrue
  - Ajout de références appropriées aux fichiers d’exemples locaux dans toute la documentation
  - Ajout de conseils d’implémentation prêts pour la production et de bonnes pratiques

### Ajout de
- Sections de présentation complètes dans les fichiers du module 08, mettant en évidence l’intégration du SDK moderne
- Points saillants de l’architecture présentant les fonctionnalités avancées (systèmes multi-agents, routage intelligent)
- Références directes aux exemples d’implémentations locales pour une mise en pratique
- Conseils de déploiement en production, avec des modèles de surveillance et de gestion des erreurs
- Exemples interactifs de notebooks Jupyter, avec des fonctionnalités avancées et des tests de performance

### Correction de
- Écarts entre la documentation et les implémentations réelles des exemples
- Modèles d’utilisation du SDK obsolètes dans l’ensemble du module 08
- Absence de références à la bibliothèque complète d’exemples locaux
- Approches d’implémentation incohérentes entre les différentes sections

---

## 2025-09-18

### Ajout de
- Module 08 : Microsoft Foundry Local – boîte à outils complète pour les développeurs
  - Six séances : configuration, intégration d’Azure AI Foundry, modèles open source, démonstrations de pointe, agents et modèles comme outils
  - Exemples exécutables dans `Module08/samples/01`–`06` avec des instructions pour Windows cmd
    - `01` Conversation rapide via REST (`chat_quickstart.py`)
    - `02` Démarrage rapide du SDK avec OpenAI/Prise en charge de Foundry Local et d’Azure OpenAI (`sdk_quickstart.py`)
    - `03` Liste et tests de performance via la CLI (`list_and_bench.cmd`)
    - `04` Démonstration Chainlit (`app.py`)
    - `05` Orchestration multi-agents (`python -m samples.05.agents.coordinator`)
    - `06` Routeur de modèles comme outils (`router.py`)
- Prise en charge d’Azure OpenAI dans l’exemple du SDK de la session 2, avec configuration par variable d’environnement
- `.vscode/settings.json` pour pointer vers `Module08/.venv` et améliorer la résolution de l’analyse Python
- `.env` avec `PYTHONPATH` indice pour VS Code/compatibilité avec Pylance

### Modification
- Modèle par défaut remplacé par `phi-4-mini` dans la documentation et les exemples du module 08 ; suppression des dernières occurrences de `phi-3.5` dans le module 08
- Améliorations du routeur (`Module08/samples/06/router.py`) :
  - Découverte du point de terminaison via `foundry service status` avec analyse par expression régulière
  - `/v1/models` vérification de l’état au démarrage
  - Registre des modèles configurable via l’environnement (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Mise à jour des dépendances : `Module08/requirements.txt` inclut désormais `openai` (en plus de `requests`, `chainlit`)
- Précisions sur les instructions relatives à l’exemple Chainlit et ajout de dépannage ; résolution des imports via les paramètres de l’espace de travail

### Correction de
- Résolution des problèmes d’importation :
  - Le routeur ne dépend plus d’un module `utils` inexistant ; les fonctions sont intégrées directement
  - Le coordinateur utilise un import relatif (`from .specialists import ...`) et est appelé via le chemin du module
  - Configuration de VS Code/et de Pylance pour résoudre `chainlit` et les imports de packages
- Correction d’une petite faute de frappe dans `STUDY_GUIDE.md` et ajout de la couverture du module 08

### Suppression de
- Suppression de `Module08/infra/obs.py` et retrait du répertoire vide `infra/` ; les modèles d’observabilité sont conservés dans la documentation en tant qu’option

### Déplacement de
- Regroupement des démonstrations du module 08 sous `Module08/samples` dans des dossiers numérotés par session
  - Déplacement de l’application Chainlit vers `samples/04`
  - Déplacement des agents vers `samples/05` et ajout de fichiers `__init__.py` pour la résolution des packages

### Documentation
- Les documents des sessions du module 08 et tous les fichiers README des exemples ont été enrichis de références à Microsoft Learn et à des fournisseurs reconnus
- `Module08/README.md` mis à jour avec une vue d’ensemble des exemples, la configuration du routeur et des conseils de validation
- `Module07/README.md` Section Foundry Local pour Windows vérifiée par rapport à la documentation Learn
- `STUDY_GUIDE.md` mis à jour :
  - Ajout du module 08 à la présentation générale, aux calendriers et au suivi de progression
  - Ajout d’une section Références complète (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Historique (résumé)
- Architecture du cours et modules établis (Modules 01–07)
- Modernisation itérative du contenu, standardisation de la mise en forme et ajout d’études de cas
- Couverture élargie des frameworks d’optimisation (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Non publié / Arriéré (propositions)
- Tests de fumée facultatifs pour chaque exemple afin de vérifier la disponibilité de Foundry Local
- Vérifier les traductions pour harmoniser les références aux modèles (par ex., `phi-4-mini`) le cas échéant
- Ajouter une configuration pyright minimale si les équipes préfèrent un mode strict à l’échelle de l’espace de travail

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->