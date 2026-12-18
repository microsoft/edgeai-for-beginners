# Cahiers d’atelier

> **Cahiers Jupyter interactifs pour apprendre l’IA en périphérie de manière pratique**
>
> Des tutoriels progressifs à suivre à votre rythme, des complétions de chat de base aux systèmes multi-agents avancés, avec Microsoft Foundry Local et les petits modèles de langage.

---

## 📖 Introduction

Bienvenue dans la collection de **cahiers d’atelier EdgeAI for Beginners** . Ces cahiers Jupyter interactifs proposent une expérience pratique où vous écrivez, exécutez et testez du code d’IA en périphérie en temps réel.

### Pourquoi des cahiers Jupyter ?

Contrairement aux tutoriels traditionnels, ces cahiers proposent :

- **Apprentissage interactif**: Exécutez des cellules de code et observez immédiatement les résultats
- **Expérimentation**: Modifiez les paramètres et observez les changements en temps réel
- **Documentation**: Des explications intégrées et des cellules Markdown vous guident à travers les concepts
- **Reproductibilité**: Des exemples complets et fonctionnels auxquels vous pouvez vous référer et que vous pouvez réutiliser
- **Visualisation**: Consultez les mesures de performance, les intégrations vectorielles et les résultats directement dans le cahier

### Qu’est-ce qui rend ces cahiers si particuliers ?

Chaque cahier est conçu selon les **bonnes pratiques prêtes pour la production**:

✅ **Gestion complète des erreurs** - Dégradation progressive et messages d’erreur informatifs  
✅ **Annotations de type et documentation** - Signatures de fonctions et docstrings claires  
✅ **Suivi des performances** - Suivi de l’utilisation des jetons et mesure de la latence  
✅ **Conception modulaire** - Modèles réutilisables à adapter à vos projets  
✅ **Complexité progressive** - S’appuie systématiquement sur les sessions précédentes

---

## 🎯 Objectifs pédagogiques

### Compétences de base que vous développerez

En parcourant ces cahiers, vous maîtriserez les compétences suivantes :

1. **Gestion des services d’IA locaux**
   - Configurer et gérer les services Microsoft Foundry Local
   - Sélectionner et charger les modèles adaptés à votre matériel
   - Surveiller l’utilisation des ressources et optimiser les performances
   - Gérer la découverte des services et les contrôles d’état

2. **Développement d’applications d’IA**
   - Implémenter localement des complétions de chat compatibles avec OpenAI
   - Créer des interfaces en continu pour améliorer l’expérience utilisateur
   - Concevoir des invites efficaces pour les petits modèles de langage
   - Intégrer des modèles locaux dans des applications

3. **Génération augmentée par récupération (RAG)**
   - Créer une recherche sémantique à l’aide d’intégrations vectorielles
   - Ancrer les réponses des LLM dans des documents propres à un domaine
   - Évaluer la qualité du RAG avec les métriques RAGAS
   - Passer du prototype à la production

4. **Optimisation des performances**
   - Évaluer systématiquement plusieurs modèles
   - Mesurer la latence, le débit et le délai avant le premier jeton
   - Comparer les petits modèles de langage aux grands modèles de langage
   - Sélectionner les modèles optimaux selon les compromis entre performances/et qualité

5. **Orchestration multi-agents**
   - Concevoir des agents spécialisés pour différentes tâches
   - Mettre en œuvre la mémoire des agents et la gestion du contexte
   - Coordonner plusieurs agents dans des flux de travail complexes
   - Créer des modèles de coordination pour la collaboration entre agents

6. **Routage intelligent des modèles**
   - Mettre en œuvre la détection d’intention et la correspondance de motifs
   - Acheminer automatiquement les requêtes vers les modèles appropriés
   - Créer des pipelines en plusieurs étapes (planifier → exécuter → affiner)
   - Concevoir des architectures évolutives où les modèles sont utilisés comme outils

---

## 🎓 Résultats d’apprentissage

### Ce que vous allez créer

| Cahier | Livrable | Compétences démontrées | Difficulté |
|----------|-------------|---------------------|------------|
| **Session 01** | Application de chat avec diffusion en continu | Configuration du service, complétions de base, expérience utilisateur en continu | ⭐ Débutant |
| **Session 02 (RAG)** | Pipeline RAG avec évaluation | Intégrations vectorielles, recherche sémantique, métriques de qualité | ⭐⭐ Intermédiaire |
| **Session 02 (Évaluation)** | Évaluateur de qualité RAG | Métriques RAGAS, évaluation systématique | ⭐⭐ Intermédiaire |
| **Session 03** | Évaluation comparative de plusieurs modèles | Mesure des performances, comparaison de modèles | ⭐⭐ Intermédiaire |
| **Session 04** | Comparateur de petits et grands modèles de langage | Analyse des compromis, stratégies d’optimisation | ⭐⭐⭐ Avancé |
| **Session 05** | Orchestrateur multi-agents | Conception d’agents, mémoire, coordination | ⭐⭐⭐ Avancé |
| **Session 06 (Routeur)** | Système de routage intelligent | Détection d’intention, sélection de modèles | ⭐⭐⭐ Avancé |
| **Session 06 (Pipeline)** | Pipeline en plusieurs étapes | Planifier/exécuter/affiner les flux de travail | ⭐⭐⭐ Avancé |

### Progression des compétences

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Programme de l’atelier

### 🚀 Atelier d’une demi-journée (3,5 heures)

**Idéal pour : séances de formation en équipe, hackathons, ateliers de conférence**

| Horaire | Durée | Session | Sujets | Activités |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configuration et introduction | Configuration de l’environnement, installation de Foundry Local | Installer les dépendances, vérifier la configuration |
| **0:30** | 30 min | Session 01 | Complétions de chat de base, diffusion en continu | Exécuter le cahier, modifier les invites |
| **1:00** | 45 min | Session 02 | Pipeline RAG, intégrations vectorielles, évaluation | Créer un système RAG, tester des requêtes |
| **1:45** | 15 min | Pause | ☕ Café et questions | — |
| **2:00** | 30 min | Session 03 | Évaluation comparative de plusieurs modèles | Comparer plus de 3 modèles |
| **2:30** | 30 min | Session 04 | Compromis entre petits et grands modèles de langage | Analyser les performances/et la qualité |
| **3:00** | 30 min | Sessions 05-06 | Systèmes multi-agents et routage | Explorer des modèles avancés |

**Résultat**: Les participants repartent avec 6 applications d’IA en périphérie fonctionnelles et des modèles de code prêts pour la production.

---

### 🎓 Atelier d’une journée complète (6 heures)

**Idéal pour : formations approfondies, bootcamps, cours universitaires**

| Horaire | Durée | Session | Sujets | Activités |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configuration et théorie | Configuration de l’environnement, principes fondamentaux de l’IA en périphérie | Installer, vérifier, discuter des cas d’utilisation |
| **0:45** | 45 min | Session 01 | Approfondissement des complétions de chat | Implémenter le chat de base et en continu |
| **1:30** | 30 min | Pause | ☕ Café et réseautage | — |
| **2:00** | 60 min | Session 02 (Les deux) | Pipeline RAG et évaluation RAGAS | Créer un système RAG complet |
| **3:00** | 30 min | Atelier pratique 1 | RAG personnalisé pour votre domaine | Appliquer à vos propres documents |
| **3:30** | 30 min | Déjeuner | 🍽️ | — |
| **4:00** | 45 min | Session 03 | Méthodologie d’évaluation comparative | Comparaison systématique des modèles |
| **4:45** | 45 min | Session 04 | Stratégies d’optimisation | Analyse des petits et grands modèles de langage |
| **5:30** | 60 min | Sessions 05-06 | Orchestration avancée | Systèmes multi-agents, routage |
| **6:30** | 30 min | Atelier pratique 2 | Créer un système d’agents personnalisé | Concevoir votre propre orchestrateur |

**Résultat**: Compréhension approfondie des modèles d’IA en périphérie et 2 projets personnalisés.

---

### 📚 Apprentissage à votre rythme (2 semaines)

**Idéal pour : apprenants individuels, cours en ligne, apprentissage autonome**

#### Semaine 1 : Fondamentaux (6 heures)

| Jour | Thème | Durée | Cahiers | Travail à faire |
|-----|-------|----------|-----------|----------|
| **Lun.** | Configuration et notions de base | 1,5 h | Session 01 | Modifier les invites, tester la diffusion en continu |
| **Mer.** | Principes fondamentaux du RAG | 2 h | Session 02 (les deux) | Ajouter vos propres documents |
| **Ven.** | Évaluation comparative | 1,5 h | Session 03 | Comparer d’autres modèles |
| **Sam.** | Révision et pratique | 1 h | Toute la semaine 1 | Terminer les exercices, déboguer |

#### Semaine 2 : Avancé (5 heures)

| Jour | Thème | Durée | Cahiers | Travail à faire |
|-----|-------|----------|-----------|----------|
| **Lun.** | Optimisation | 1,5 h | Session 04 | Consigner les compromis |
| **Mer.** | Systèmes multi-agents | 2 h | Session 05 | Concevoir des agents personnalisés |
| **Ven.** | Routage intelligent | 1,5 h | Session 06 (les deux) | Créer la logique de routage |
| **Sam.** | Projet final | 2 h | Intégration | Combiner plusieurs modèles |

**Résultat**: Maîtrise des modèles d’IA en périphérie et projet de portfolio.

---

## 📔 Descriptions des cahiers

### 📘 Session 01 : Démarrage du chat
**Fichier**: `session01_chat_bootstrap.ipynb`  
**Durée**: 20 à 30 minutes  
**Prérequis**: Aucun  
**Difficulté**: ⭐ Débutant

**Ce que vous apprendrez**:
- Installer et configurer le SDK Python Foundry Local
- Utiliser `FoundryLocalManager` pour la découverte automatique des services
- Implémenter des complétions de chat de base avec une API compatible avec OpenAI
- Créer des réponses en continu pour améliorer l’expérience utilisateur
- Gérer avec élégance les erreurs et l’indisponibilité du service

**Concepts clés**: Gestion des services, complétions de chat, diffusion en continu, gestion des erreurs

**Ce que vous allez créer**: Application de chat interactive avec prise en charge de la diffusion en continu

---

### 📗 Session 02 : Pipeline RAG
**Fichier**: `session02_rag_pipeline.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Session 01  
**Difficulté**: ⭐⭐ Intermédiaire

**Ce que vous apprendrez**:
- Implémenter la génération augmentée par récupération (RAG) modèle
- Créer des intégrations vectorielles avec sentence-transformers
- Créer une recherche sémantique avec la similarité cosinus
- Ancrer les réponses des LLM dans des documents propres à un domaine
- Gérer les dépendances facultatives avec des protections à l’importation

**Concepts clés**: Architecture RAG, intégrations vectorielles, recherche sémantique, similarité vectorielle

**Ce que vous allez créer**: Système de questions-réponses ancré dans des documents

---

### 📗 Session 02 : Évaluation du RAG avec RAGAS
**Fichier**: `session02_rag_eval_ragas.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Session 02 : Pipeline RAG  
**Difficulté**: ⭐⭐ Intermédiaire

**Ce que vous apprendrez**:
- Évaluer la qualité du RAG à l’aide de métriques reconnues dans le secteur
- Mesurer la pertinence du contexte, la pertinence des réponses et la fidélité
- Utiliser le cadre RAGAS pour une évaluation systématique
- Repérer et corriger les problèmes de qualité du RAG
- Créer des jeux de données d’évaluation pour votre domaine

**Concepts clés**: Évaluation du RAG, métriques RAGAS, mesure de la qualité, tests systématiques

**Ce que vous allez créer**: Cadre d’évaluation de la qualité du RAG

---

### 📙 Session 03 : Évaluation comparative des modèles OSS
**Fichier**: `session03_benchmark_oss_models.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Session 01  
**Difficulté**: ⭐⭐ Intermédiaire

**Ce que vous apprendrez**:
- Évaluer systématiquement plusieurs modèles
- Mesurer la latence, le débit et le délai avant le premier jeton
- Mettre en œuvre une dégradation progressive en cas de défaillance des modèles
- Comparer les performances de différentes familles de modèles
- Visualiser et analyser les résultats de l’évaluation comparative

**Concepts clés**: Évaluation comparative des performances, mesure de la latence, comparaison de modèles, analyse statistique

**Ce que vous allez créer**: Suite d’évaluation comparative de plusieurs modèles

---

### 📙 Session 04 : Comparaison de modèles (petits modèles de langage contre grands modèles de langage)
**Fichier**: `session04_model_compare.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Sessions 01 et 03  
**Difficulté**: ⭐⭐⭐ Avancé

**Ce que vous apprendrez**:
- Comparer les petits modèles de langage aux grands modèles de langage
- Analyser les compromis entre performances et qualité
- Mesurer les métriques d’adéquation à l’IA en périphérie
- Sélectionner les modèles optimaux selon les contraintes de déploiement
- Documenter les critères de décision pour la sélection des modèles

**Concepts clés**: Sélection de modèles, analyse des compromis, stratégies d’optimisation, planification du déploiement

**Ce que vous allez créer**: Cadre de comparaison des petits et grands modèles de langage

---

### 📕 Session 05 : Orchestrateur multi-agents
**Fichier**: `session05_agents_orchestrator.ipynb`  
**Durée**: 45 à 60 minutes  
**Prérequis**: Sessions 01 et 02  
**Difficulté**: ⭐⭐⭐ Avancé

**Ce que vous apprendrez**:
- Concevoir des agents spécialisés pour différentes tâches
- Mettre en œuvre la mémoire des agents et la gestion du contexte
- Créer des modèles de coordination pour la collaboration entre agents
- Gérer la communication et le transfert entre agents
- Surveiller les performances du système multi-agents

**Concepts clés**: Architecture des agents, modèles de coordination, gestion de la mémoire, orchestration des agents

**Ce que vous allez créer**: Système multi-agents avec coordinateur et agents spécialisés

---

### 📕 Session 06 : Routeur de modèles
**Fichier**: `session06_models_router.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Sessions 01 et 03  
**Difficulté**: ⭐⭐⭐ Avancé

**Ce que vous apprendrez**:
- Mettre en œuvre la détection d’intention et la correspondance de motifs
- Créer un routage de modèles fondé sur des mots-clés
- Acheminer automatiquement les requêtes vers les modèles appropriés
- Configurer des registres multi-modèles
- Surveiller les décisions de routage et les performances

**Concepts clés**: Détection d’intention, routage de modèles, correspondance de motifs, sélection intelligente

**Ce que vous allez créer**: Système intelligent de routage des modèles

---

### 📕 Session 06 : Pipeline en plusieurs étapes
**Fichier**: `session06_models_pipeline.ipynb`  
**Durée**: 30 à 45 minutes  
**Prérequis**: Sessions 01 et 06 : Routeur  
**Difficulté**: ⭐⭐⭐ Avancé

**Ce que vous apprendrez**:
- Créer des pipelines d’IA en plusieurs étapes (planifier → exécuter → affiner)
- Intégrer un routeur pour une sélection intelligente des modèles
- Mettre en œuvre la gestion des erreurs et la récupération du pipeline
- Surveiller les performances et les étapes du pipeline
- Concevoir des architectures évolutives où les modèles sont utilisés comme outils

**Concepts clés**: Architecture de pipeline, traitement en plusieurs étapes, récupération après erreur, modèles d’évolutivité

**Ce que vous allez créer**: Pipeline intelligent en plusieurs étapes avec routage

---

## 🚀 Pour commencer

### Prérequis

**Configuration système requise**:
- **Système d’exploitation**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: 8 Go minimum, 16 Go ou plus recommandés
- **Stockage**: 10 Go ou plus d’espace libre pour les modèles
- **Matériel**: CPU avec AVX2 ; GPU (CUDA, NPU Qualcomm) facultatif

**Configuration logicielle requise**:
- **Python 3.11+** avec pip
- **Jupyter Notebook** ou **VS Code** avec l’extension Jupyter
- **Microsoft Foundry Local** installé et configuré
- **Git** (pour cloner le dépôt)

### Étapes d’installation

#### 1. Installer Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Vérifier l’installation**:
```bash
foundry --version
```

#### 2. Configurer l’environnement Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Démarrer Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Lancer Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Vérification rapide

Exécutez ceci dans une cellule Python pour vérifier la configuration :

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Résultat attendu**: Une réponse de bienvenue du modèle local.

---

## 📝 Bonnes pratiques pour l’atelier

### Pour les formateurs

**Avant l’atelier**:
- ✅ Envoyez les instructions d’installation une semaine à l’avance
- ✅ Testez tous les notebooks sur le matériel cible
- ✅ Préparez un guide de dépannage pour les problèmes courants
- ✅ Préparez des modèles de secours (phi-3.5-mini si phi-4-mini ne fonctionne pas)
- ✅ Configurez un canal de discussion partagé pour les questions

**Pendant l’atelier**:
- ✅ Commencez par une vérification rapide de l’environnement (5 minutes)
- ✅ Partagez immédiatement les ressources de dépannage
- ✅ Encouragez l’expérimentation et les modifications
- ✅ Planifiez les pauses stratégiquement (après toutes les 2 sessions)
- ✅ Prévoyez des assistants pédagogiques disponibles pour une aide individuelle

**Après l’atelier**:
- ✅ Partagez les notebooks fonctionnels complets et leurs solutions
- ✅ Fournissez des liens vers des ressources supplémentaires
- ✅ Créez un sondage de satisfaction pour améliorer l’atelier
- ✅ Proposez des permanences pour les questions de suivi

### Pour les apprenants

**Optimisez votre apprentissage**:
- ✅ Terminez la configuration avant le début de l’atelier
- ✅ Exécutez vous-même chaque cellule de code (ne vous contentez pas de lire)
- ✅ Expérimentez avec les paramètres et les invites
- ✅ Prenez des notes sur les observations et les pièges à éviter
- ✅ Posez des questions si vous êtes bloqué (d’autres personnes se posent probablement la même question)

**Pièges courants à éviter**:
- ❌ Ne pas respecter l’ordre d’exécution des cellules (exécutez-les séquentiellement)
- ❌ Ne pas lire attentivement les messages d’erreur
- ❌ Se précipiter sans comprendre
- ❌ Ignorer les explications en Markdown
- ❌ Ne pas enregistrer les notebooks modifiés

**Conseils de débogage**:
1. **Service non démarré**: Vérifiez `foundry server status`
2. **Erreurs d’importation**: Vérifiez que l’environnement virtuel est activé
3. **Modèle introuvable**: Exécutez `foundry model list` pour répertorier les modèles chargés
4. **Performances lentes**: Vérifiez l’utilisation de la RAM et fermez les autres applications
5. **Résultats inattendus**: Redémarrez le noyau et exécutez toutes les cellules depuis le début

---

## 🔗 Ressources supplémentaires

### Supports de l’atelier

- **[Guide principal de l’atelier](../Readme.md)** - Vue d’ensemble, objectifs d’apprentissage et résultats professionnels
- **[Exemples Python](../../../../Workshop/samples)** - Scripts Python correspondants pour chaque session
- **[Guides des sessions](../../../../Workshop)** - Guides détaillés en Markdown (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Utilitaires de validation et de test
- **[Dépannage](./TROUBLESHOOTING.md)** - Problèmes courants et solutions
- **[Démarrage rapide](./quickstart.md)** - Guide de prise en main accélérée

### Documentation

- **[Documentation Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentation officielle de Microsoft
- **[SDK Python OpenAI](https://github.com/openai/openai-python)** - Référence du SDK OpenAI
- **[Sentence Transformers](https://www.sbert.net/)** - Documentation sur les modèles d’embeddings
- **[Framework RAGAS](https://docs.ragas.io/)** - Métriques d’évaluation RAG

### Communauté

- **[Discussions GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Posez des questions et partagez vos projets
- **[Discord Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Assistance communautaire en temps réel
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Questions-réponses techniques

---

## 🎯 Parcours d’apprentissage recommandés

### Parcours débutant (Commencez ici)

1. **Session 01** - Démarrage du chat
2. **Session 02** - Pipeline RAG
3. **Session 03** - Comparaison des modèles

**Durée**: ~2 heures | **Objectif**: Modèles fondamentaux

---

### Parcours intermédiaire

1. Terminez le parcours débutant
2. **Session 02** - Évaluation RAG
3. **Session 04** - Comparaison des modèles

**Durée**: ~4 heures | **Objectif**: Qualité et optimisation

---

### Parcours avancé (Atelier complet)

1. Terminez le parcours intermédiaire
2. **Session 05** - Orchestrateur multi-agents
3. **Session 06** - Routeur de modèles
4. **Session 06** - Pipeline à plusieurs étapes

**Durée**: ~6 heures | **Objectif**: Modèles de mise en production

---

### Parcours de projet personnalisé

1. Terminez le parcours débutant (Sessions 01-03)
2. Choisissez UNE session avancée en fonction de votre objectif :
   - **Créer une application RAG?** → Évaluation de la session 02
   - **Optimiser les performances?** → Comparaison de la session 04
   - **Flux de travail complexes?** → Orchestrateur de la session 05
   - **Architecture évolutive?** → Routeur + pipeline de la session 06

**Durée**: ~3 heures | **Objectif**: Compétences propres au projet

---

## 📊 Indicateurs de réussite

Suivez votre progression à l’aide de ces jalons :

- [ ] **Configuration terminée** - Foundry Local en cours d’exécution, toutes les dépendances installées
- [ ] **Premier chat** - Session 01 terminée, chat en continu opérationnel
- [ ] **RAG créé** - Session 02 terminée, système de questions-réponses sur les documents fonctionnel
- [ ] **Modèles évalués** - Session 03 terminée, données de performance collectées
- [ ] **Compromis analysés** - Session 04 terminée, critères de sélection des modèles documentés
- [ ] **Agents orchestrés** - Session 05 terminée, système multi-agents opérationnel
- [ ] **Routage mis en œuvre** - Session 06 terminée, sélection intelligente des modèles fonctionnelle
- [ ] **Projet personnalisé** - Application des méthodes de l’atelier à votre propre cas d’utilisation

---

## 🤝 Contribution

Vous avez repéré un problème ou une suggestion ? Vos contributions sont les bienvenues!

- **Signaler un problème**: [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Suggérer des améliorations**: [Discussions GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Soumettre des demandes de tirage**: Suivez [les consignes de contribution](../../AGENTS.md)

---

## 📄 Licence

Cet atelier fait partie du dépôt [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) et est distribué sous la licence [MIT](../../../../LICENSE).

---

**Prêt à créer des applications Edge AI prêtes pour la production?**  
**Commencez par [Session 01 : Démarrage du chat](./session01_chat_bootstrap.ipynb) →**

---

*Dernière mise à jour : 8 octobre 2025 | Version de l’atelier : 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->