# Carnets d’atelier - Guide de démarrage rapide

## Table des matières

- [Prérequis](#prerequisites)
- [Configuration initiale](#initial-setup)
- [Session 04 : Comparaison de modèles](#session-04-model-comparison)
- [Session 05 : Orchestrateur multi-agents](#session-05-multi-agent-orchestrator)
- [Session 06 : Routage de modèles basé sur l’intention](#session-06-intent-based-model-routing)
- [Variables d’environnement](#environment-variables)
- [Commandes courantes](#common-commands)

---

## Prérequis

### 1. Installer Foundry Local

**Windows:**
```bash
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
```

### 2. Installer les dépendances Python

```bash
cd Workshop
pip install -r requirements.txt
```

Ou installez-les individuellement :
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configuration initiale

### Démarrer le service Foundry Local

**Nécessaire avant d’exécuter un notebook:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Sortie attendue :
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Télécharger et charger les modèles

Les notebooks utilisent ces modèles par défaut :

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Vérifier la configuration

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Session 04 : Comparaison de modèles

### Objectif
Comparer les performances des petits modèles de langage (SLM) et des grands modèles de langage (LLM).

### Configuration rapide

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Exécuter le notebook

1. **Ouvrez** `session04_model_compare.ipynb` dans VS Code ou Jupyter
2. **Redémarrez le noyau** (Noyau → Redémarrer le noyau)
3. **Exécutez toutes les cellules** dans l’ordre

### Configuration clé

**Modèles par défaut:**
- **SLM:** `phi-4-mini` (~4 Go de RAM, plus rapide)
- **LLM:** `qwen2.5-1.5b` (~3 Go, optimisé pour la mémoire)

**Variables d’environnement (facultatif):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Sortie attendue

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Personnalisation

**Utiliser d’autres modèles:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Invite personnalisée:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Liste de vérification

- [ ] La cellule 12 affiche les bons modèles (phi-4-mini, qwen2.5-1.5b)
- [ ] La cellule 12 affiche le bon point de terminaison (port <port>)
- [ ] Le diagnostic de la cellule 16 réussit (✅ Le service est en cours d’exécution)
- [ ] La vérification préalable de la cellule 20 réussit (les deux modèles sont OK)
- [ ] La comparaison de la cellule 22 se termine et affiche les valeurs de latence
- [ ] La validation de la cellule 24 affiche 🎉 TOUS LES CONTRÔLES ONT RÉUSSI!

### Durée estimée
- **Première exécution:** 5 à 10 minutes (téléchargement des modèles compris)
- **Exécutions suivantes:** 1 à 2 minutes

---

## Session 05 : Orchestrateur multi-agents

### Objectif
Démontrer la collaboration multi-agents à l’aide du SDK Foundry Local : les agents collaborent pour produire des résultats affinés.

### Configuration rapide

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Exécuter le notebook

1. **Ouvrez** `session05_agents_orchestrator.ipynb`
2. **Redémarrez le noyau**
3. **Exécutez toutes les cellules** dans l’ordre

### Configuration clé

**Configuration par défaut (Même modèle pour les deux agents):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configuration avancée (Modèles différents):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architecture

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Sortie attendue

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Extensions

**Ajouter d’autres agents:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Tests par lots:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Durée estimée
- **Première exécution:** 3 à 5 minutes
- **Exécutions suivantes:** 1 à 2 minutes par question

---

## Session 06 : Routage de modèles basé sur l’intention

### Objectif
Acheminer intelligemment les invites vers des modèles spécialisés en fonction de l’intention détectée.

### Configuration rapide

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Remarque:** Par défaut, la session 06 utilise des modèles CPU pour une compatibilité maximale.

### Exécuter le notebook

1. **Ouvrez** `session06_models_router.ipynb`
2. **Redémarrez le noyau**
3. **Exécutez toutes les cellules** dans l’ordre

### Configuration clé

**Catalogue par défaut (Modèles CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternative (Modèles GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Détection de l’intention

Le routeur utilise des motifs regex pour détecter l’intention :

| Intention | Exemples de motifs | Modèle utilisé |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Tout le reste | qwen3-0.6b |

### Sortie attendue

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Personnalisation

**Ajouter une intention personnalisée:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Activer le suivi des jetons:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Passer aux modèles GPU

Si vous disposez d’au moins 8 Go de VRAM :

1. Dans **la cellule #6**, commentez le catalogue CPU
2. Décommentez le catalogue GPU
3. Chargez les modèles GPU :
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Redémarrez le noyau et réexécutez le notebook

### Durée estimée
- **Première exécution:** 5 à 10 minutes (chargement des modèles)
- **Exécutions suivantes:** 30 à 60 secondes par test

---

## Variables d’environnement

### Configuration globale

À définir avant de démarrer Jupyter/VS Code :

**Windows (Invite de commandes):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Configuration dans le notebook

À définir au début de n’importe quel notebook :

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Commandes courantes

### Gestion du service

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Gestion des modèles

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Test des points de terminaison

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Commandes de diagnostic

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Bonnes pratiques

### Avant de démarrer un notebook

1. **Vérifiez que le service est en cours d’exécution:**
   ```bash
   foundry server status
   ```

2. **Vérifiez que les modèles sont chargés:**
   ```bash
   foundry model list
   ```

3. **Redémarrez le noyau du notebook** en cas de nouvelle exécution

4. **Effacez toutes les sorties** pour repartir sur une exécution propre

### Gestion des ressources

1. **Utilisez les modèles CPU par défaut** pour assurer la compatibilité
2. **Passez aux modèles GPU** uniquement si vous disposez d’au moins 8 Go de VRAM
3. **Fermez les autres applications GPU** avant l’exécution
4. **Laissez le service en cours d’exécution** entre les sessions de notebook
5. **Surveillez l’utilisation des ressources** avec le Gestionnaire des tâches / nvidia-smi

### Dépannage

1. **Vérifiez toujours le service en premier** avant de déboguer le code
2. **Redémarrez le noyau** si vous voyez une configuration obsolète
3. **Réexécutez les cellules de diagnostic** après toute modification
4. **Vérifiez que les noms des modèles** correspondent à ceux qui sont chargés
5. **Vérifiez que le port du point de terminaison** correspond à l’état du service

---

## Référence rapide : alias de modèles

### Modèles courants

| Alias | Taille | Idéal pour | RAM/VRAM | Variantes |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Conversation générale, résumé | 4 à 6 Go | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Génération de code, refactorisation | 3 à 5 Go | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tâches générales, efficace | 3 à 4 Go | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rapide, faible consommation de ressources | 2 à 3 Go | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Classification, ressources minimales | 1 à 2 Go | `-cpu`, `-cuda-gpu` |

### Nommage des variantes

- **Nom de base** (par ex., `phi-4-mini`): sélectionne automatiquement la variante la mieux adaptée à votre matériel
- **`-cpu`**: Optimisé pour le CPU, fonctionne partout
- **`-cuda-gpu`**: Optimisé pour les GPU NVIDIA, nécessite au moins 8 Go de VRAM
- **`-npu`**: Optimisé pour les NPU Qualcomm, nécessite les pilotes NPU

**Recommandation:** Utilisez les noms de base (sans suffixe) et laissez Foundry Local sélectionner automatiquement la variante la mieux adaptée.

---

## Signes de réussite

Vous êtes prêt lorsque vous voyez :

✅ `foundry server status` indique « running »
✅ `foundry model list` affiche les modèles requis
✅ Le service est accessible au point de terminaison approprié
✅ Le contrôle d’état renvoie 200 OK
✅ Les cellules de diagnostic du notebook réussissent
✅ Aucune erreur de connexion dans la sortie

---

## Obtenir de l’aide

### Documentation
- **Dépôt principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Référence CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Dépannage**: Consultez `troubleshooting.md` dans ce répertoire

### Problèmes GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Dernière mise à jour:** 8 octobre 2025
**Version:** Carnets d’atelier 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->