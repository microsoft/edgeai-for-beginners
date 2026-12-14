# Guide de configuration de l’environnement

## Vue d’ensemble

Les exemples Workshop utilisent des variables d’environnement pour la configuration, centralisées dans le `.env` fichier à la racine du dépôt. Cela permet de personnaliser facilement la configuration sans modifier le code.

## Démarrage rapide

### 1. Vérifier les prérequis

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Configurer l’environnement

Le fichier `.env` est déjà configuré avec des valeurs par défaut adaptées. La plupart des utilisateurs n’auront rien à modifier.

**Facultatif**: Vérifiez et personnalisez les paramètres :
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Appliquer la configuration

**Pour les scripts Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Pour les notebooks:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Référence des variables d’environnement

### Configuration principale

| Variable | Valeur par défaut | Description |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Modèle par défaut pour les exemples |
| `FOUNDRY_LOCAL_ENDPOINT` | (vide) | Se connecter à un service existant compatible avec OpenAI |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL de liaison facultative du service web du SDK local |
| `PYTHONPATH` | Chemins Workshop | Chemin de recherche des modules Python |

**Quand le définir FOUNDRY_LOCAL_ENDPOINT:**
- Instance Foundry Local distante
- Utilisez HTTPS pour les hôtes autres que loopback ; HTTP est accepté uniquement pour localhost ou une adresse IP loopback.

**Exemple:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variables propres à chaque session

#### Session 02 : pipeline RAG
| Variable | Valeur par défaut | Objectif |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modèle d’incorporation |
| `RAG_QUESTION` | Préconfiguré | Question de test |

#### Session 03 : évaluation comparative
| Variable | Valeur par défaut | Objectif |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modèles à évaluer |
| `BENCH_ROUNDS` | `3` | Itérations par modèle |
| `BENCH_PROMPT` | Préconfiguré | Invite de test |
| `BENCH_STREAM` | `0` | Mesurer la latence avant le premier jeton |

#### Session 04 : comparaison de modèles
| Variable | Valeur par défaut | Objectif |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Petit modèle de langage |
| `LLM_ALIAS` | `qwen2.5-7b` | Grand modèle de langage |
| `COMPARE_PROMPT` | Préconfiguré | Invite de comparaison |
| `COMPARE_RETRIES` | `2` | Tentatives de nouvelle exécution |

#### Session 05 : orchestration multi-agent
| Variable | Valeur par défaut | Objectif |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modèle de l’agent de recherche |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modèle de l’agent de révision |
| `AGENT_QUESTION` | Préconfiguré | Question de test |

### Configuration de fiabilité

| Variable | Valeur par défaut | Objectif |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Afficher l’utilisation des jetons |
| `RETRY_ON_FAIL` | `1` | Activer la logique de nouvelle tentative |
| `RETRY_BACKOFF` | `1.0` | Délai avant une nouvelle tentative (secondes) |

## Configurations courantes

### Configuration de développement (Itération rapide)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Configuration de production (Priorité à la qualité)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Configuration pour l’évaluation comparative
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Spécialisation multi-agent
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Développement à distance
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Modèles recommandés

### Selon le cas d’utilisation

**Usage général:**
- `phi-4-mini` - Équilibre entre qualité et vitesse

**Réponses rapides:**
- `qwen2.5-0.5b` - Très rapide, adapté à la classification
- `phi-4-mini` - Rapide et de bonne qualité

**Haute qualité:**
- `qwen2.5-7b` - Meilleure qualité, consommation de ressources plus élevée
- `phi-4-mini` - Bonne qualité, consommation de ressources moindre

**Génération de code:**
- `qwen2.5-coder-0.5b` - Spécialisé dans le code
- `phi-4-mini` - Codage à usage général

### Selon les ressources disponibles

**Ressources limitées (< 8 Go de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Ressources moyennes (8 à 16 Go de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Ressources importantes (16 Go de RAM ou plus):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Configuration avancée

### Points de terminaison personnalisés

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Température et échantillonnage (Remplacer dans le code)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Configuration hybride Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Les exemples Azure Cloud utilisent l’API Foundry Models v1 généralement disponible à l’adresse
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; aucun paramètre daté `api-version` n’est nécessaire.
Consultez le [cycle de vie de l’API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Dépannage

### Variables d’environnement non chargées

**Symptômes:**
- Les scripts utilisent les mauvais modèles
- Erreurs de connexion
- Variables non reconnues

**Solutions:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Problèmes de connexion au service

**Symptômes:**
- Erreurs « Connexion refusée »
- « Service indisponible »
- Erreurs de délai d’attente

**Solutions:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modèle introuvable

**Symptômes:**
- Erreurs « Modèle introuvable »
- « Alias non reconnu »

**Solutions:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Erreurs d’importation

**Symptômes:**
- Erreurs « Module introuvable »

**Solutions:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Tester la configuration

### Vérifier le chargement de l’environnement

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Tester la connexion à Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Bonnes pratiques de sécurité

### 1. Ne validez jamais de secrets dans le dépôt

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Utilisez des fichiers .env distincts

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Renouvelez les clés API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Utilisez une configuration propre à chaque environnement

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Documentation du SDK

- **Dépôt principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Documentation de l’API**: Consultez le dépôt du SDK pour obtenir les dernières informations

## Ressources supplémentaires

- `QUICK_START.md` - Guide de démarrage
- `Workshop/samples/*/README.md` - Guides propres aux exemples

---

**Dernière mise à jour**: 2025-01-08  
**Version**: 2.0  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->