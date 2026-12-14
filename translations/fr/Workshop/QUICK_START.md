# Guide de démarrage rapide de l’atelier

## Prérequis

### 1. Installer Foundry Local

Suivez le guide d’installation officiel :
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Installer les dépendances Python

Depuis le répertoire Workshop :

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Exécution des exemples de l’atelier

### Session 01 : Chat de base

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Variables d’environnement:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Session 02 : Pipeline RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Variables d’environnement:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Session 02 : Évaluation RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Remarque**: Nécessite l’installation de dépendances supplémentaires via `requirements.txt`

### Session 03 : Analyse comparative

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Variables d’environnement:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Sortie**: JSON avec les mesures de latence, de débit et de délai avant le premier jeton

### Session 04 : Comparaison de modèles

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Variables d’environnement:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Session 05 : Orchestration multi-agents

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Variables d’environnement:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Session 06 : Routeur de modèles

```bash
cd Workshop/samples
python -m session06.models_router
```

**Teste la logique de routage** avec plusieurs intentions (code, résumé, classification)

### Session 06 : Pipeline

```bash
python -m session06.models_pipeline
```

**Pipeline complexe en plusieurs étapes** avec planification, exécution et amélioration

## Scripts

### Exporter le rapport d’analyse comparative

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Sortie**: Tableau Markdown + mesures JSON

### Vérifier les modèles d’utilisation de la CLI Markdown

```bash
python lint_markdown_cli.py --verbose
```

**Objectif**: Détecter les modèles d’utilisation obsolètes de la CLI dans la documentation

## Tests

### Tests de fumée

```bash
cd Workshop
python -m tests.smoke
```

**Teste**: les fonctionnalités de base des principaux exemples

## Dépannage

### Service non démarré

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Erreurs d’importation de modules

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Erreurs de connexion

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modèle introuvable

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Référence des variables d’environnement

### Configuration principale
| Variable | Valeur par défaut | Description |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varie | Alias du modèle à utiliser |
| `FOUNDRY_LOCAL_ENDPOINT` | (vide) | Se connecter à un service compatible avec OpenAI existant |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL facultative de liaison du service SDK local |
| `SHOW_USAGE` | `0` | Afficher les statistiques d’utilisation des jetons |
| `RETRY_ON_FAIL` | `1` | Activer la logique de nouvelle tentative |
| `RETRY_BACKOFF` | `1.0` | Délai initial avant une nouvelle tentative (secondes) |

### Spécifiques aux sessions
| Variable | Valeur par défaut | Description |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modèle d’intégration |
| `RAG_QUESTION` | Voir l’exemple | Question de test RAG |
| `BENCH_MODELS` | Varie | Modèles séparés par des virgules |
| `BENCH_ROUNDS` | `3` | Itérations de l’analyse comparative |
| `BENCH_PROMPT` | Voir l’exemple | Invite pour l’analyse comparative |
| `BENCH_STREAM` | `0` | Mesurer la latence avant le premier jeton |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modèle de l’agent principal |
| `AGENT_MODEL_EDITOR` | Principal | Modèle de l’agent éditeur |
| `SLM_ALIAS` | `qwen3-0.6b` | Petit modèle de langage |
| `LLM_ALIAS` | `qwen2.5-7b` | Grand modèle de langage |
| `COMPARE_PROMPT` | Voir l’exemple | Invite de comparaison |

## Modèles recommandés

### Développement et tests
- **qwen3-0.6b** - Petit modèle pouvant fonctionner sur CPU, idéal pour commencer
- **phi-4-mini** - Bon équilibre entre qualité et rapidité
- **qwen2.5-0.5b** - Très rapide pour la classification
- **qwen3-1.7b** - Option Qwen 3 plus grande

### Scénarios de production
- **phi-4-mini** - Usage général
- **qwen2.5-coder-0.5b** - Génération de code
- **qwen2.5-7b** - Réponses de haute qualité

## Documentation du SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Obtenir de l’aide

1. Vérifiez l’état du service : `foundry server status`
2. Afficher les journaux : consultez les journaux du service Foundry Local
3. Consultez la documentation du SDK : https://github.com/microsoft/Foundry-Local
4. Examinez le code d’exemple : tous les exemples comportent des docstrings détaillées

## Étapes suivantes

1. Suivez toutes les sessions de l’atelier dans l’ordre
2. Essayez différents modèles
3. Modifiez les exemples en fonction de vos cas d’utilisation

---

**Dernière mise à jour**: 2025-01-08  
**Version de l’atelier**: Dernière version  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->