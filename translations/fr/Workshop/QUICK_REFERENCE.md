# Exemples d’atelier - Fiche de référence rapide

**Dernière mise à jour**: 8 octobre 2025

---

## 🚀 Démarrage rapide

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Présentation des exemples

| Session | Exemple | Objectif | Durée |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Conversation de base + diffusion en continu | ~30 s |
| 02 | `rag_pipeline.py` | RAG avec embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | Évaluation du RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Évaluation comparative des modèles | ~2 min |
| 04 | `model_compare.py` | SLM vs LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Système multi-agents | ~60 s |
| 06 | `models_router.py` | Routage des intentions | ~45 s |
| 06 | `models_pipeline.py` | Pipeline en plusieurs étapes | ~60 s |

---

## 🛠️ Variables d’environnement

### Essentielles
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Spécifiques à la session
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Validation et tests

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Dépannage

### Erreur de connexion
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Erreur d’importation
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modèle introuvable
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Performances lentes
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Modèles courants

### Conversation de base
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Obtenir le client
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Gestion des erreurs
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Diffusion en continu
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Sélection du modèle

| Modèle | Taille | Idéal pour | Vitesse |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0.5B | Classification rapide | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0.5B | Génération rapide de code | ⚡⚡⚡ |
| `qwen3-1.7b` | 1.7B | Écriture créative | ⚡⚡ |
| `phi-3.5-mini` | 3.5B | Code, refactorisation | ⚡⚡ |
| `qwen3-0.6b` | 0.6B | Usage général, résumé | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Usage général, résumé | ⚡⚡ |
| `qwen2.5-7b` | 7B | Raisonnement complexe | ⚡ |

---

## 🔗 Ressources

- **Documentation du SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Référence rapide**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Conseils

1. **Mettre les clients en cache**: `workshop_utils` met en cache pour vous
2. **Utilisez des modèles plus petits**: Commencez avec `qwen3-0.6b` pour les tests
3. **Activer les statistiques d’utilisation**: Définissez `SHOW_USAGE=1` pour suivre les jetons
4. **Traitement par lots**: Traitez plusieurs invites de manière séquentielle
5. **Réduisez max_tokens**: Réduit la latence pour des réponses rapides

---

## 🎯 Flux de travail des exemples

### Tout tester
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Évaluer les modèles
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Pipeline RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Système multi-agents
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Aide rapide**: Exécutez n’importe quel exemple avec `--help` du répertoire `samples` ou consultez la docstring :
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Tous les exemples ont été mis à jour en octobre 2025 selon les bonnes pratiques du SDK Foundry Local ✨** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->