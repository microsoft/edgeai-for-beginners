# Carnets d’atelier - Guide de dépannage

## Table des matières

- [Problèmes courants et solutions](#common-issues-and-solutions)
- [Problèmes spécifiques à la session 04](#session-04-specific-issues)
- [Problèmes spécifiques à la session 05](#session-05-specific-issues)
- [Problèmes spécifiques à la session 06](#session-06-specific-issues)
- [Problèmes spécifiques au matériel](#hardware-specific-issues)
- [Commandes de diagnostic](#diagnostic-commands)
- [Obtenir de l’aide](#getting-help)

---

## Problèmes courants et solutions

### 🔴 Mémoire CUDA insuffisante

**Message d’erreur:**
```
CUDA failure 2: out of memory
```

**Cause première:** La VRAM du GPU est insuffisante pour charger le modèle.

**Solutions:**

#### Option 1 : utiliser des variantes CPU (Recommandé)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Option 2 : utiliser des modèles plus petits sur le GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Option 3 : libérer la mémoire du GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Option 4 : augmenter la mémoire du GPU (si possible)
- Fermez les onglets du navigateur, les éditeurs vidéo ou les autres applications utilisant le GPU
- Réduisez les effets visuels de Windows
- Utilisez le GPU dédié si vous disposez d’un GPU intégré et d’un GPU dédié

---

### 🔴 APIConnectionError : erreur de connexion

**Message d’erreur:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Cause première:** Le service Foundry Local n’est pas en cours d’exécution ou n’est pas accessible.

**Solutions:**

#### Étape 1 : vérifier l’état du service
```bash
foundry server status
```

#### Étape 2 : démarrer le service s’il est arrêté
```bash
foundry server start
```

#### Étape 3 : vérifier le point de terminaison
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Étape 4 : charger les modèles requis
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Étape 5 : redémarrer le noyau du notebook
Après avoir démarré le service et chargé les modèles, redémarrez le noyau du notebook et réexécutez toutes les cellules.

---

### 🔴 Modèle introuvable dans le catalogue

**Message d’erreur:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Cause première:** Le modèle n’est pas téléchargé ou chargé dans Foundry Local.

**Solutions:**

#### Option 1 : télécharger et charger des modèles
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Option 2 : utiliser le mode de sélection automatique
Modifiez votre CATALOG pour utiliser les noms de modèles de base (sans `-cpu` suffixe):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Le SDK Foundry Local sélectionnera automatiquement la meilleure variante (CPU, GPU ou NPU) pour votre matériel.

---

### 🔴 HttpResponseError : 500 - Échec du chargement du modèle

**Message d’erreur:**
```
HttpResponseError: 500 - Failed loading model
```

**Cause première:** Le fichier du modèle est corrompu ou incompatible avec le matériel.

**Solutions:**

#### Télécharger à nouveau le modèle
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Utiliser une autre variante
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError : aucun module trouvé

**Message d’erreur:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Cause première:** Le package foundry-local-sdk n’est pas installé.

**Solutions:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Première requête lente

**Symptôme:** La première complétion prend plus de 30 secondes, les requêtes suivantes sont rapides.

**Cause première:** Ce comportement est normal : le service charge le modèle en mémoire lors de la première requête.

**Solutions:**

#### Précharger les modèles
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Laisser le service en cours d’exécution
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problèmes spécifiques à la session 04

### Configuration incorrecte du port

**Problème:** Le notebook utilise un point de terminaison obsolète ou incorrect.

**Solution:**

1. Vérifiez le point de terminaison utilisé par Foundry Local :
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Mettez à jour la cellule 10 du notebook :
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Redémarrez le noyau et réexécutez les cellules 6, 8, 10, 12, 16, 20, 22

---

### Sélection incorrecte du modèle

**Problème:** Le notebook affiche gpt-oss-20b ou qwen2.5-7b au lieu de qwen2.5-1.5b

**Solution:**

1. Redémarrez le noyau du notebook (cela efface l’ancien état des variables)
2. Réexécutez la cellule 10 (Définissez les alias de modèle)
3. Réexécutez la cellule 12 (Affichez la configuration)
4. **Vérifiez:** La cellule 12 devrait afficher `LLM Model: qwen2.5-1.5b`

---

### Échec de la cellule de diagnostic

**Problème:** La cellule 16 affiche « ❌ Service Foundry Local introuvable!"

**Solution:**

1. Vérifiez que le service est en cours d’exécution :
```bash
foundry server status
```

2. Testez manuellement le point de terminaison :
```bash
curl http://localhost:<port>/v1/models
```

3. Si curl fonctionne, mais pas le notebook :
   - Redémarrez le noyau du notebook
   - Réexécutez les cellules dans l’ordre : 6, 8, 10, 12, 14, 16

4. Si curl échoue :
   - Démarrez le service : `foundry server start`
   - Chargez les modèles : `foundry run phi-4-mini` et `foundry run qwen2.5-1.5b`

---

### Échec de la vérification préalable

**Problème:** La cellule 20 affiche des erreurs de connexion alors que le diagnostic a réussi

**Solution:**

1. Vérifiez que les modèles sont chargés :
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Si des modèles sont manquants :
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Réexécutez la cellule 20 une fois les modèles chargés

---

### La comparaison échoue avec des valeurs None

**Problème:** La cellule 22 s’exécute, mais la latence est indiquée comme None

**Solution:**

1. Vérifiez d’abord que la vérification préalable a réussi (Cellule 20)
2. Réexécutez la cellule 22 : les modèles peuvent avoir besoin de chauffer lors de la première requête
3. Vérifiez que les deux modèles sont chargés : `foundry model list`

---

## Problèmes spécifiques à la session 05

### L’agent utilise le mauvais modèle

**Problème:** L’agent n’utilise pas le modèle attendu

**Solution:**

Vérifiez la configuration :
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Redémarrez le noyau si les modèles ne sont pas corrects.

---

### Dépassement de la mémoire de contexte

**Problème:** Les réponses de l’agent se dégradent au fil du temps

**Solution:** La gestion est déjà automatique : les agents ne conservent en mémoire que les 6 derniers messages.

---

## Problèmes spécifiques à la session 06

### Confusion entre modèles CPU et GPU

**Problème:** Des erreurs CUDA surviennent avec la configuration par défaut

**Solution:** La configuration par défaut utilise désormais des modèles CPU. Si vous voyez des erreurs CUDA :

1. Vérifiez que vous utilisez le catalogue CPU par défaut :
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Redémarrez le noyau et réexécutez toutes les cellules

---

### La détection de l’intention ne fonctionne pas

**Problème:** Les invites sont dirigées vers les mauvais modèles

**Solution:**

Testez la détection de l’intention :
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Mettez à jour RULES si les modèles doivent être ajustés.

---

## Problèmes spécifiques au matériel

### GPU NVIDIA

**Vérifier l’état du GPU:**
```bash
nvidia-smi
```

**Problèmes courants:**
- **Pilote obsolète**: Mettez à jour les pilotes NVIDIA
- **Incompatibilité de version de CUDA**: Réinstallez Foundry Local
- **Mémoire du GPU fragmentée**: Redémarrez le système

### NPU Qualcomm

**Vérifier l’état du NPU:**
```bash
foundry device info
```

**Problèmes courants:**
- **Pilotes NPU non installés**: Installez les pilotes NPU Qualcomm
- **Variante NPU indisponible**: Utilisez une variante CPU
- **Version de Windows trop ancienne**: Mettez à jour vers la dernière version de Windows 11

### Systèmes utilisant uniquement le CPU

**Modèles recommandés:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Conseils de performances:**
- Utilisez les modèles les plus petits
- Réduisez max_tokens
- Faites preuve de patience lors de la première requête

---

## Commandes de diagnostic

### Tout vérifier
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### En Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Obtenir de l’aide

### 1. Consulter les journaux
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problèmes sur GitHub
- Recherchez parmi les problèmes existants : https://github.com/microsoft/Foundry-Local/issues
- Créez un nouveau problème en indiquant :
  - Le message d’erreur (le texte intégral)
  - La sortie de `foundry server status`
  - La sortie de `foundry --version`
  - les informations sur le GPU/et le NPU (nvidia-smi, etc.)
  - Les étapes pour reproduire le problème

### 3. Documentation
- **Dépôt principal**: https://github.com/microsoft/Foundry-Local
- **SDK Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Référence de l’interface CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Dépannage**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Liste de vérification des solutions rapides

En cas de problème, essayez ces solutions dans l’ordre :

- [ ] Vérifiez que le service est en cours d’exécution : `foundry server status`
- [ ] Redémarrez le service : `foundry server stop && foundry server start`
- [ ] Vérifiez que le modèle existe : `foundry model list | grep phi-4-mini`
- [ ] Chargez les modèles requis : `foundry run phi-4-mini`
- [ ] Vérifiez la mémoire du GPU : `nvidia-smi` (si NVIDIA)
- [ ] Utilisez un alias de base compatible avec le CPU, tel que `qwen3-0.6b`; laissez le catalogue sélectionner la variante
- [ ] Redémarrez le noyau du notebook
- [ ] Effacez les sorties du notebook et réexécutez toutes les cellules
- [ ] Réinstallez le SDK : `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Redémarrez le système (en dernier recours)

---

## Conseils de prévention

### Bonnes pratiques

1. **Vérifiez toujours le service en premier:**
   ```bash
   foundry server status
   ```

2. **Utilisez les variantes CPU par défaut:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Préchargez les modèles avant d’exécuter les notebooks:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Laissez le service en cours d’exécution:**
   - Ne l’arrêtez pas et ne/ne redémarrez pas le service inutilement
   - Laissez-le s’exécuter en arrière-plan entre les sessions

5. **Surveillez les ressources:**
   - Vérifiez la mémoire du GPU avant de lancer l’exécution
   - Fermez les applications utilisant le GPU dont vous n’avez pas besoin
   - Utilisez le Gestionnaire des tâches / nvidia-smi

6. **Mettez à jour régulièrement:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Dernière mise à jour:** 8 octobre 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->