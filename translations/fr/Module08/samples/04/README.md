# Exemple 04 : applications de chat en production avec Chainlit

Un exemple complet présentant différentes approches pour créer des applications de chat prêtes pour la production avec Microsoft Foundry Local, avec des interfaces Web modernes, des réponses en flux continu et des technologies de navigateur de pointe.

## Contenu de l’exemple

- **🚀 Application de chat Chainlit** (`app.py`): application de chat prête pour la production avec réponses en flux continu
- **🌐 Démo WebGPU** (`webgpu-demo/`): inférence IA dans le navigateur avec accélération matérielle
- **🎨 Intégration Open WebUI** (`open-webui-guide.md`): interface professionnelle similaire à ChatGPT
- **📚 Bloc-notes pédagogique** (`chainlit_app.ipynb`): supports d’apprentissage interactifs

## Démarrage rapide

### 1. Application de chat Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

S’ouvre à l’adresse : `http://localhost:8080`

### 2. Démo WebGPU dans le navigateur

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

S’ouvre à l’adresse : `http://localhost:5173`

### 3. Configuration d’Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

S’ouvre à l’adresse : `http://localhost:3000`

## Modèles d’architecture

### Matrice de décision : local ou cloud

| Scénario | Recommandation | Motif |
|----------|----------------|--------|
| **Données sensibles pour la confidentialité** | 🏠 Local (Foundry) | Les données ne quittent jamais l’appareil |
| **Raisonnement complexe** | ☁️ Cloud (Azure OpenAI) | Accès à des modèles plus volumineux |
| **Chat en temps réel** | 🏠 Local (Foundry) | Latence réduite, réponses plus rapides |
| **Analyse de documents** | 🔄 Hybride | Local pour l’extraction, cloud pour l’analyse |
| **Génération de code** | 🏠 Local (Foundry) | Confidentialité et modèles spécialisés |
| **Tâches de recherche** | ☁️ Cloud (Azure OpenAI) | Nécessite une vaste base de connaissances |

### Comparaison des technologies

| Technologie | Cas d’utilisation | Avantages | Inconvénients |
|------------|----------|------|------|
| **Chainlit** | Développeurs Python, prototypage rapide | Configuration facile, prise en charge du flux continu | Python uniquement |
| **WebGPU** | Confidentialité maximale, fonctionnement hors ligne | Natif du navigateur, aucun serveur nécessaire | Taille de modèle limitée |
| **Open WebUI** | Déploiement en production, équipes | Interface professionnelle, gestion des utilisateurs | Docker requis |

## Prérequis

- **Foundry Local**: Installé et en cours d’exécution ([Télécharger](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 à 3.13 avec environnement virtuel
- **Chainlit**: 2.12.0, installé depuis `Module08/requirements.txt`
- **Modèle**: Un modèle local compatible, comme `qwen3-0.6b`
- **Navigateur**: Chrome/Edge avec prise en charge de WebGPU pour les démos
- **Docker**: Pour Open WebUI (facultatif)

## Installation et configuration

### 1. Configuration de l’environnement Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuration de Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Exemples d’applications

### Application de chat Chainlit

**Fonctionnalités:**
- 🚀 **Flux continu en temps réel**: Les jetons s’affichent au fur et à mesure de leur génération
- 🛡️ **Gestion robuste des erreurs**: Dégradation progressive et récupération
- 🎨 **Interface moderne**: Interface de chat professionnelle prête à l’emploi
- 🔧 **Configuration flexible**: Variables d’environnement et détection automatique
- 📱 **Conception adaptative**: Fonctionne sur ordinateur et appareil mobile

**Démarrage rapide:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Démo WebGPU dans le navigateur

**Fonctionnalités:**
- 🌐 **IA native du navigateur**: Aucun serveur requis, tout s’exécute dans le navigateur
- ⚡ **Accélération WebGPU**: Accélération matérielle lorsqu’elle est disponible
- 🔒 **Confidentialité maximale**: Aucune donnée ne quitte jamais votre appareil
- 🎯 **Aucune installation**: Fonctionne dans tout navigateur compatible
- 🔄 **Solution de repli transparente**: Utilise le processeur si WebGPU n’est pas disponible

**Exécution:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Intégration Open WebUI

**Fonctionnalités:**
- 🎨 **Interface similaire à ChatGPT**: Interface professionnelle et familière
- 👥 **Prise en charge de plusieurs utilisateurs**: Comptes utilisateur et historique des conversations
- 📁 **Traitement des fichiers**: Téléverser et analyser des documents
- 🔄 **Changement de modèle**: Passage facile d’un modèle à un autre
- 🐳 **Déploiement Docker**: Configuration conteneurisée prête pour la production

**Configuration rapide:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Référence de configuration

### Variables d’environnement

| Variable | Description | Valeur par défaut | Exemple |
|----------|-------------|---------|----------|
| `MODEL` | Alias du modèle à utiliser | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Point de terminaison Foundry Local | Détecté automatiquement | `http://localhost:<port>` |
| `API_KEY` | Clé API (facultative en local) | `""` | `your-api-key` |

## Dépannage

### Problèmes courants

**Application Chainlit:**

1. **Service indisponible:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflits de ports:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problèmes liés à l’environnement Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Démo WebGPU:**

1. **WebGPU n’est pas pris en charge:**
   - Passez à Chrome/Edge 113+
   - Activer WebGPU : `chrome://flags/#enable-unsafe-webgpu`
   - Vérifier l’état du GPU : `chrome://gpu`
   - La démo utilisera automatiquement le processeur comme solution de repli

2. **Erreurs de chargement du modèle:**
   - Vérifiez que la connexion Internet fonctionne pour télécharger le modèle
   - Recherchez les erreurs CORS dans la console du navigateur
   - Vérifiez que le site est servi via HTTP (et non file://)

**Open WebUI:**

1. **Connexion refusée:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Les modèles ne s’affichent pas:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Liste de vérification

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Utilisation avancée

### Optimisation des performances

**Chainlit:**
- Utilisez le flux continu pour améliorer les performances perçues
- Mettez en œuvre le regroupement des connexions pour gérer une forte concurrence
- Mettez en cache les réponses du modèle pour les requêtes répétées
- Surveillez l’utilisation de la mémoire lorsque l’historique des conversations est volumineux

**WebGPU:**
- Utilisez WebGPU pour une confidentialité et une rapidité maximales
- Mettez en œuvre la quantification des modèles pour utiliser des modèles plus petits
- Utilisez des Web Workers pour le traitement en arrière-plan
- Mettez en cache les modèles compilés dans le stockage du navigateur

**Open WebUI:**
- Utilisez des volumes persistants pour l’historique des conversations
- Configurez les limites de ressources du conteneur Docker
- Mettez en œuvre des stratégies de sauvegarde des données utilisateur
- Configurez un proxy inverse pour gérer la terminaison SSL

### Modèles d’intégration

**Hybride : local/et cloud:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Pipeline multimodal:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Déploiement en production

### Considérations de sécurité

- **Clés API**: Utilisez des variables d’environnement, ne les inscrivez jamais en dur dans le code
- **Réseau**: Utilisez HTTPS en production et envisagez un VPN pour l’accès de l’équipe
- **Contrôle d’accès**: Mettez en œuvre l’authentification pour Open WebUI
- **Confidentialité des données**: Vérifiez quelles données restent en local et lesquelles sont envoyées vers le cloud
- **Mises à jour**: Maintenez Foundry Local et les conteneurs à jour

### Surveillance et maintenance

- **Vérifications de l’état de santé**: Mettez en œuvre la surveillance des points de terminaison
- **Journalisation**: Centralisez les journaux de tous les composants
- **Métriques**: Suivez les temps de réponse, les taux d’erreur et l’utilisation des ressources
- **Sauvegarde**: Sauvegardez régulièrement les données de conversation et les configurations

## Références et ressources

### Documentation
- [Documentation Chainlit](https://docs.chainlit.io/) - Guide complet du framework
- [Documentation Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentation officielle de Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Intégration WebGPU
- [Documentation Open WebUI](https://docs.openwebui.com/) - Configuration avancée

### Fichiers d’exemple
- [`app.py`](../../../../../Module08/samples/04/app.py) - Application Chainlit prête pour la production
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Bloc-notes pédagogique
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inférence IA dans le navigateur
- [`open-webui-guide.md`](./open-webui-guide.md) - Configuration complète d’Open WebUI

### Exemples connexes
- [Documentation de la session 4](../../04.CuttingEdgeModels.md) - Guide complet de la session
- [Exemples Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Exemples officiels

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->