# EdgeAI pour débutants - Atelier

> **Parcours d’apprentissage pratique pour créer des applications Edge AI prêtes pour la production**
>
> Maîtrisez le déploiement local de l’IA avec Microsoft Foundry Local, de la première complétion de chat à l’orchestration multi-agents, en 6 séances progressives.

---

## 🎯 Introduction

Bienvenue à l’ **atelier EdgeAI pour débutants** - votre guide pratique pour créer des applications intelligentes qui s’exécutent entièrement sur du matériel local. Cet atelier transforme les concepts théoriques de l’Edge AI en compétences concrètes grâce à des exercices de difficulté progressive utilisant Microsoft Foundry Local et des petits modèles de langage (SLM).

### Pourquoi cet atelier ?

**La révolution de l’Edge AI est en marche**

Les organisations du monde entier délaissent l’IA dépendante du cloud au profit de l’informatique en périphérie, pour trois raisons essentielles :

1. **Confidentialité et conformité** - Traitez les données sensibles localement, sans transmission au cloud (HIPAA, RGPD, réglementations financières)
2. **Performances** - Éliminez la latence réseau (50 à 500 ms en local contre 500 à 2 000 ms pour un aller-retour dans le cloud)
3. **Maîtrise des coûts** - Éliminez les coûts d’API par jeton et évoluez sans frais liés au cloud

**Mais l’Edge AI est différente**

Exécuter l’IA sur site nécessite de nouvelles compétences :
- Sélection et optimisation des modèles en fonction des contraintes de ressources
- Gestion des services locaux et accélération matérielle
- Ingénierie des invites pour les modèles plus petits
- Modèles de déploiement en production pour les appareils en périphérie

**Cet atelier vous apporte ces compétences**

Au fil de six séances ciblées, vous passerez d’un exemple de chat local de base à la comparaison de modèles, à la récupération d’informations et aux modèles multi-agents. Choisissez les exercices facultatifs en fonction de votre configuration et du temps dont vous disposez.

---

## 📚 Objectifs d’apprentissage

À la fin de cet atelier, vous serez en mesure de :

### Compétences essentielles
1. **Déployer et gérer des services d’IA locaux**
   - Installer et configurer Microsoft Foundry Local
   - Sélectionner les modèles adaptés au déploiement en périphérie
   - Gérer le cycle de vie des modèles (téléchargement, chargement, mise en cache)
   - Surveiller l’utilisation des ressources et optimiser les performances

2. **Créer des applications propulsées par l’IA**
   - Implémenter localement des complétions de chat compatibles avec OpenAI
   - Concevoir des invites efficaces pour les petits modèles de langage
   - Gérer les réponses en continu pour améliorer l’expérience utilisateur
   - Intégrer des modèles locaux aux applications existantes

3. **Créer des systèmes RAG (génération augmentée par récupération) systèmes**
   - Créer une recherche sémantique avec des plongements lexicaux
   - Ancrer les réponses des LLM dans des connaissances propres à un domaine
   - Évaluer la qualité du RAG avec des métriques conformes aux normes du secteur
   - Passer du prototype à la production

4. **Optimiser les performances des modèles**
   - Évaluer plusieurs modèles pour votre cas d’utilisation
   - Mesurer la latence, le débit et le délai avant le premier jeton
   - Sélectionner les modèles optimaux en fonction de la vitesse/et de la qualité
   - Comparer les compromis entre SLM et LLM dans des cas concrets

5. **Orchestrer des systèmes multi-agents**
   - Concevoir des agents spécialisés pour différentes tâches
   - Implémenter la mémoire des agents et la gestion du contexte
   - Coordonner des agents dans des flux de travail complexes
   - Acheminer intelligemment les requêtes entre plusieurs modèles

6. **Déployer des solutions prêtes pour la production**
   - Implémenter la gestion des erreurs et la logique de nouvelle tentative
   - Surveiller l’utilisation des jetons et les ressources système
   - Créer des architectures évolutives avec des modèles utilisant des outils
   - Planifier les parcours de migration de la périphérie vers un modèle hybride (périphérie + cloud)

---

## 🎓 Résultats d’apprentissage

### Ce que vous allez créer

À la fin de cet atelier, vous aurez créé :

| Séance | Livrable | Compétences démontrées |
|---------|-------------|---------------------|
| **1** | Application de chat avec réponses en continu | Configuration du service, complétions de base, expérience utilisateur en continu |
| **2** | Système RAG avec évaluation | Plongements lexicaux, recherche sémantique, métriques de qualité |
| **3** | Suite d’évaluation comparative multi-modèles | Mesure des performances, comparaison de modèles |
| **4** | Comparateur SLM vs LLM | Analyse des compromis, stratégies d’optimisation |
| **5** | Orchestrateur multi-agents | Conception d’agents, gestion de la mémoire, coordination |
| **6** | Système de routage intelligent | Détection d’intention, sélection de modèles, évolutivité |

### Matrice de compétences

| Niveau de compétence | Séances 1 à 2 | Séances 3 à 4 | Séances 5 à 6 |
|-------------|-------------|-------------|-------------|
| **Débutant** | ✅ Configuration et notions de base | ⚠️ Difficile | ❌ Trop avancé |
| **Intermédiaire** | ✅ Révision rapide | ✅ Apprentissage essentiel | ⚠️ Objectifs ambitieux |
| **Avancé** | ✅ Facile | ✅ Perfectionnement | ✅ Modèles de production |

### Compétences utiles à votre carrière

**À la fin de cet atelier, vous serez prêt à:**

✅ **Créer des applications axées sur la confidentialité**
- Applications de santé traitant des informations de santé protégées/des informations personnelles identifiables localement
- Services financiers soumis à des exigences de conformité
- Systèmes gouvernementaux nécessitant la souveraineté des données

✅ **Optimiser pour les environnements en périphérie**
- Appareils IoT aux ressources limitées
- Applications mobiles fonctionnant d’abord hors ligne
- Systèmes en temps réel à faible latence

✅ **Concevoir des architectures intelligentes**
- Systèmes multi-agents pour des flux de travail complexes
- Déploiements hybrides entre périphérie et cloud
- Infrastructure d’IA optimisée en termes de coûts

✅ **Diriger des initiatives d’Edge AI**
- Évaluer la faisabilité de l’Edge AI pour des projets
- Sélectionner les modèles et frameworks adaptés
- Concevoir des solutions d’IA locale évolutives

---

## 🗺️ Structure de l’atelier

### Aperçu des séances (6 séances × 30 minutes = 3 heures)

| Séance | Sujet | Thème | Durée |
|---------|-------|-------|----------|
| **1** | Premiers pas avec Foundry Local | Installation, validation, premières complétions | 30 min |
| **2** | Créer des solutions d’IA avec le RAG | Ingénierie des invites, plongements lexicaux, évaluation | 30 min |
| **3** | Modèles open source | Découverte, évaluation comparative et sélection de modèles | 30 min |
| **4** | Modèles de pointe | SLM vs LLM, optimisation, frameworks | 30 min |
| **5** | Agents propulsés par l’IA | Conception d’agents, orchestration, mémoire | 30 min |
| **6** | Les modèles comme outils | Routage, chaînage, stratégies de mise à l’échelle | 30 min |

---

## 🚀 Démarrage rapide

### Prérequis

**Configuration système requise:**
- **Système d’exploitation**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: 8 Go minimum, 16 Go ou plus recommandés
- **Stockage**: 10 Go d’espace libre ou plus pour les modèles
- **Processeur**: Processeur récent prenant en charge AVX2
- **GPU** (facultatif): compatible CUDA ou NPU Qualcomm pour l’accélération

**Logiciels requis:**
- **Python 3.11+** ([Télécharger](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Guide d’installation](#1-install-foundry-local))
- **Git** ([Télécharger](https://git-scm.com/downloads))
- **Visual Studio Code** (recommandé) ([Télécharger](https://code.visualstudio.com/))

### Configuration en 3 étapes

#### 1. Installer Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Vérifier l’installation:**
```bash
foundry --version
foundry server status
```

**Démarrez Foundry Local pour cet exemple en spécifiant explicitement un port**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Vérifier que tout fonctionne:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Recherche des modèles disponibles**
Pour voir quels modèles sont disponibles dans votre instance Foundry Local, vous pouvez interroger le point de terminaison des modèles :

```bash
# cmd/bash/powershell
foundry model list
```

Utilisation du point de terminaison web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Cloner le dépôt et installer les dépendances

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Exécuter votre premier exemple

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ Réussite!** Une réponse en continu au sujet de l’Edge AI devrait s’afficher.

---

## 📦 Ressources de l’atelier

### Exemples Python

Exemples pratiques progressifs illustrant chaque concept :

| Séance | Exemple | Description | Durée d’exécution |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat de base et en continu | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG avec plongements lexicaux | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Évaluation de la qualité du RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Évaluation comparative multi-modèles | ~2 à 3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Comparaison SLM vs LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Système multi-agents | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Routage fondé sur l’intention | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Pipeline à plusieurs étapes | ~60 s |

### Notebooks Jupyter

Exploration interactive avec explications et visualisations :

| Séance | Notebook | Description | Difficulté |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Notions de base du chat et réponses en continu | ⭐ Débutant |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Créer un système RAG | ⭐⭐ Intermédiaire |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Évaluer la qualité du RAG | ⭐⭐ Intermédiaire |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Évaluation comparative des modèles | ⭐⭐ Intermédiaire |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Comparaison de modèles | ⭐⭐ Intermédiaire |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orchestration d’agents | ⭐⭐⭐ Avancé |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Routage par intention | ⭐⭐⭐ Avancé |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orchestration de pipelines | ⭐⭐⭐ Avancé |

### Documentation

Guides détaillés et références :

| Document | Description | À utiliser quand |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Guide de configuration accélérée | Vous partez de zéro |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Aide-mémoire des commandes et de l’API | Vous cherchez des réponses rapides |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Modèles et exemples du SDK | Vous écrivez du code |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guide des variables d’environnement | Vous configurez les exemples |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Problèmes courants et solutions | Vous déboguez des problèmes |

---

## 🎓 Recommandations de parcours d’apprentissage

### Pour les débutants (3 à 4 heures)
1. ✅ Séance 1 : Premiers pas (concentrez-vous sur la configuration et le chat de base)
2. ✅ Séance 2 : Notions de base du RAG (ignorez d’abord l’évaluation)
3. ✅ Séance 3 : Évaluation comparative simple (2 modèles uniquement)
4. ⏭️ Ignorez les séances 4 à 6 pour le moment
5. 🔄 Revenez aux séances 4 à 6 après avoir créé votre première application

### Pour les développeurs de niveau intermédiaire (3 heures)
1. ⚡ Séance 1 : Validation rapide de la configuration
2. ✅ Séance 2 : Pipeline RAG complet avec évaluation
3. ✅ Séance 3 : Suite complète d’évaluation comparative
4. ✅ Séance 4 : Optimisation des modèles
5. ✅ Séances 5 à 6 : Concentrez-vous sur les modèles d’architecture

### Pour les praticiens avancés (2 à 3 heures)
1. ⚡ Séances 1 à 3 : Révision et validation rapides
2. ✅ Séance 4 : Analyse approfondie de l’optimisation
3. ✅ Séance 5 : Architecture multi-agents
4. ✅ Séance 6 : Modèles de production et mise à l’échelle
5. 🚀 Approfondissement : créez une logique de routage personnalisée et des déploiements hybrides

---

## Pack de séances de l’atelier (Laboratoires ciblés de 30 minutes)

Si vous suivez le format condensé de l’atelier en 6 séances, utilisez ces guides dédiés (chacun correspond aux documents de modules plus généraux ci-dessus et les complète):

| Séance de l’atelier | Guide | Thème principal |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Installer, valider, exécuter phi et GPT-OSS-20B, accélération |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Ingénierie des invites, modèles RAG, ancrage sur des fichiers CSV et des documents, migration |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Intégration Hugging Face, évaluation comparative, sélection de modèles |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM vs LLM, WebGPU, RAG avec Chainlit, accélération ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Rôles des agents, mémoire, outils, orchestration |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Routage, chaînage, parcours de mise à l’échelle vers Azure |

Chaque fichier de session comprend : un résumé, des objectifs d’apprentissage, le déroulement d’une démonstration de 30 minutes, un projet de départ, une liste de vérification, des conseils de dépannage et des références au SDK Python officiel de Foundry Local.

### Exemples de scripts

Installer les dépendances de l’atelier (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux :

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Si le service Foundry Local s’exécute sur un autre ordinateur (Windows) ou une autre machine virtuelle que celle sous macOS, exportez le point de terminaison :

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Session | Script(s) | Description |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Initialisation du service et chat en continu |
| 2 | `samples/session02/rag_pipeline.py` | RAG minimal (intégrations en mémoire) |
|   | `samples/session02/rag_eval_ragas.py` | Évaluation RAG avec les métriques ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Évaluation comparative de la latence et du débit de plusieurs modèles |
| 4 | `samples/session04/model_compare.py` | Comparaison SLM et LLM (latence et exemple de sortie) |
| 5 | `samples/session05/agents_orchestrator.py` | Pipeline de recherche à deux agents → rédaction |
| 6 | `samples/session06/models_router.py` | Démonstration du routage fondé sur l’intention |
|   | `samples/session06/models_pipeline.py` | Plan en plusieurs étapes/exécuter/chaîne d’affinage |

### Variables d’environnement (Communes à tous les exemples)

| Variable | Objectif | Exemple |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias de modèle unique par défaut pour les exemples de base | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM explicite comparé à un modèle plus grand | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Liste d’alias séparés par des virgules à évaluer | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Répétitions de l’évaluation par modèle | `3` |
| `BENCH_PROMPT` | Invite utilisée pour l’évaluation comparative | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modèle d’intégration Sentence Transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Remplacer la requête de test du pipeline RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Remplacer la requête du pipeline d’agents | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias du modèle de l’agent de recherche | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias du modèle de l’agent de rédaction (peuvent être différents) | `gpt-oss-20b` |
| `SHOW_USAGE` | Lorsque `1`, affiche l’utilisation des jetons pour chaque complétion | `1` |
| `RETRY_ON_FAIL` | Lorsque `1`, réessaie une fois en cas d’erreur temporaire de chat | `1` |
| `RETRY_BACKOFF` | Secondes à attendre avant de réessayer | `1.0` |

Si une variable n’est pas définie, les scripts utilisent des valeurs par défaut raisonnables. Pour les démonstrations avec un seul modèle, vous n’avez généralement besoin que de `FOUNDRY_LOCAL_ALIAS`.

### Module utilitaire

Tous les exemples utilisent désormais un assistant commun `samples/workshop_utils.py` qui fournit :

* Mise en cache `FoundryLocalManager` et création d’un client OpenAI
* `chat_once()` fonction d’assistance avec nouvelle tentative facultative et affichage de l’utilisation
* Rapport simple sur l’utilisation des jetons (à activer avec `SHOW_USAGE=1`)

Cela réduit les répétitions et met en valeur les bonnes pratiques pour orchestrer efficacement des modèles locaux.

## Améliorations facultatives (Transversales aux sessions)

| Thème | Amélioration | Sessions | Variable d’environnement / Activation |
|-------|-------------|----------|--------------|
| Déterminisme | Température fixe et ensembles d’invites stables | 1–6 | Définir `temperature=0`, `top_p=1` |
| Visibilité de l’utilisation des jetons | Enseignement cohérent de l’efficacité en matière de coûts/enseignement de l’efficacité | 1–6 | `SHOW_USAGE=1` |
| Premier jeton en continu | Mesure de la latence perçue | 1,3,4,6 | `BENCH_STREAM=1` (évaluation comparative) |
| Résilience aux nouvelles tentatives | Gère les démarrages à froid temporaires | Toutes | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agents multi-modèles | Spécialisation hétérogène des rôles | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Routage adaptatif | Heuristiques d’intention et de coût | 6 | Étendre le routeur avec une logique d’escalade |
| Mémoire vectorielle | Rappel sémantique à long terme | 2,5,6 | Intégrer FAISS/Index d’intégration Chroma |
| Export des traces | Audit et évaluation | 2,5,6 | Ajouter des lignes JSON pour chaque étape |
| Grilles d’évaluation de la qualité | Suivi qualitatif | 3–6 | Invites d’évaluation secondaire |
| Tests de fumée | Validation rapide avant l’atelier | Toutes | `python Workshop/tests/smoke.py` |

### Démarrage rapide déterministe

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Les nombres de jetons devraient rester stables pour des entrées identiques répétées.

### Évaluation RAG (Session 2)

Utilisez `rag_eval_ragas.py` pour calculer la pertinence des réponses, la fidélité et la précision du contexte sur un petit jeu de données synthétiques :

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Étendez l’exemple en fournissant un fichier JSONL plus volumineux contenant des questions, des contextes et des réponses de référence, puis en le convertissant au format Hugging Face `Dataset`.

## Annexe sur l’exactitude des commandes CLI

L’atelier utilise délibérément uniquement les commandes CLI de Foundry Local / stables et actuellement documentées.

### Commandes stables mentionnées

| Catégorie | Commande | Objectif |
|----------|---------|---------|
| Essentiel | `foundry --version` | Afficher la version installée |
| Service | `foundry server start` | Démarrer le service local (s’il ne démarre pas automatiquement) |
| Service | `foundry server status` | Afficher l’état du service |
| Modèles | `foundry model list` | Répertorier le catalogue / modèles disponibles |
| Modèles | `foundry model download <alias>` | Télécharger les poids du modèle dans le cache |
| Modèles | `foundry run <alias>` | Exécuter un modèle ; la CLI le télécharge si nécessaire |
| Modèles | `foundry model unload <alias>` | Décharger un modèle de la mémoire |
| Modèles | `foundry complete <model> "<prompt>"` | Envoyer une invite ponctuelle |
| Service | `foundry server stop` | Arrêter le serveur Foundry Local |
| Cache | `foundry cache remove <alias>` | Supprimer un modèle du cache |
| Cache | `foundry cache list` | Répertorier les modèles téléchargés (téléchargés) modèles |

### Modèle d’invite ponctuelle

Au lieu d’une sous-commande obsolète `model chat` utilisez :

```powershell
foundry complete <alias> "Your question here"
```

Cette commande exécute un cycle de réponse à une seule invite/puis se termine.

### Modèles supprimés / Modèles à éviter

| Obsolète / Non documenté | Remplacement / Conseil |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Utilisez du texte brut `foundry model list` |
| `foundry model list --cached` | Utilisez `foundry cache list` |
| `foundry model stats <model>` | Utilisez le script Python d’évaluation comparative et les outils du système d’exploitation (Gestionnaire des tâches / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Évaluation comparative et télémétrie

- Latence, p95, jetons/s : `samples/session03/benchmark_oss_models.py`
- Latence du premier jeton (en continu): définissez `BENCH_STREAM=1`
- Utilisation des ressources : outils de surveillance du système d’exploitation (Gestionnaire des tâches, Moniteur d’activité, `nvidia-smi`).

À mesure que les commandes de télémétrie de la CLI se stabilisent en amont, elles pourront être intégrées en modifiant à peine les fichiers Markdown des sessions.

### Vérification automatisée par lint

Un outil d’analyse statique automatisé empêche la réintroduction de modèles de commandes CLI obsolètes dans les blocs de code clôturés des fichiers Markdown :

Script : `Workshop/scripts/lint_markdown_cli.py`

Les modèles obsolètes sont bloqués dans les blocs de code.

Remplacements recommandés :
| Obsolète | Remplacement |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script d’évaluation comparative et outils système |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Exécuter localement :
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Action GitHub : `.github/workflows/markdown-cli-lint.yml` s’exécute à chaque push et demande de tirage.

Hook pre-commit facultatif :
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tableau de migration rapide de la CLI vers le SDK

| Tâche | Commande CLI en une ligne | Équivalent SDK (Python) équivalent | Remarques |
|------|---------------|-------------------------|-------|
| Exécuter un modèle une fois (invite) | `foundry complete qwen3-0.6b "Hello"` | Initialiser `FoundryLocalManager` avec `Configuration`, utiliser `manager.catalog.get_model("qwen3-0.6b")`, télécharger/le charger, appeler `manager.start_web_service()`, puis utiliser `manager.urls[0] + "/v1"` | Singleton du SDK 2.5.0 et modèle facultatif de service web |
| Télécharger (le cache) modèle | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Résoudre le modèle à partir du catalogue du SDK |
| Répertorier le catalogue | `foundry model list` | `# use manager for each alias or maintain known list` | La CLI agrège les résultats ; le SDK instancie actuellement chaque alias séparément |
| Répertorier les modèles en cache | `foundry cache list` | Utiliser la CLI Foundry Local pour examiner les modèles téléchargés | Le SDK 2.5.0 gère les modèles par le biais du catalogue |
| Obtenir l’URL du point de terminaison | (implicite) | `manager.urls[0] + "/v1"` | Nécessite de configurer le service web facultatif |
| Précharger un modèle | `foundry run <alias>` puis première invite | `chat_once(alias, messages=[...])` (utilitaire) | Les utilitaires gèrent le préchauffage de la latence initiale à froid |
| Mesurer la latence | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ou nouveau script d’exportation) | Préférer le script pour obtenir des métriques cohérentes |
| Arrêter / décharger le modèle | `foundry model unload <alias>` | (Non disponible — redémarrer le processus du service / processus) | Généralement inutile dans le déroulement de l’atelier |
| Récupérer l’utilisation des jetons | (consulter la sortie) | `resp.usage.total_tokens` | Fourni si le serveur renvoie un objet d’utilisation |

## Export Markdown de l’évaluation comparative

Utilisez le script `Workshop/scripts/export_benchmark_markdown.py` pour lancer une nouvelle évaluation comparative (la même logique que `samples/session03/benchmark_oss_models.py`) et générer un tableau Markdown compatible avec GitHub ainsi qu’un fichier JSON brut.

### Exemple

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Fichiers générés :
| Fichier | Contenu |
|------|----------|
| `benchmark_report.md` | Tableau Markdown et indications d’interprétation |
| `benchmark_report.json` | Tableau des métriques brutes (pour comparer les différences / suivi des tendances) |

Définissez `BENCH_STREAM=1` dans l’environnement pour inclure la latence du premier jeton, si elle est prise en charge.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->