# Guide d’intégration d’Open WebUI et de Foundry Local

Ce guide explique comment connecter Open WebUI à Microsoft Foundry Local pour bénéficier d’une interface professionnelle similaire à ChatGPT, propulsée par vos modèles d’IA locaux.

## Présentation

Open WebUI offre une interface de chat moderne et conviviale, compatible avec toute API compatible avec OpenAI. En la connectant à Foundry Local, vous bénéficiez de :

- **Interface professionnelle**: Interface similaire à ChatGPT au design moderne
- **Confidentialité locale**: Tout le traitement s’effectue sur votre appareil
- **Changement de modèle**: Basculement facile entre différents modèles locaux
- **Historique des conversations**: Historique de chat et contexte conservés
- **Téléversement de fichiers**: Capacités d’analyse de documents et de traitement de fichiers
- **Personas personnalisés**: Personnalisation des invites système et des rôles

## Prérequis

### Logiciels requis

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Charger un modèle

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Configuration rapide (Recommandée)

### Étape 1 : lancer Open WebUI avec Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Étape 2 : configuration initiale

1. **Ouvrir le navigateur**: Accédez à `http://localhost:3000`
2. **Créer un compte**: Configurer un utilisateur administrateur (le premier utilisateur devient administrateur)
3. **Vérifier la connexion**: Les modèles devraient apparaître automatiquement dans la liste déroulante

### Étape 3 : tester la connexion

1. Sélectionnez votre modèle dans la liste déroulante (par ex. « qwen3-0.6b »)
2. Saisissez un message de test : « Bonjour! Pouvez-vous vous présenter ? »
3. Vous devriez voir une réponse en continu de votre modèle local

## Configuration avancée

### Variables d’environnement

| Variable | Rôle | Valeur par défaut | Exemple |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Point de terminaison de Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Clé API (requise, mais non utilisée localement) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Clé de chiffrement de session | générée automatiquement | `your-secret-key` |
| `ENABLE_SIGNUP` | Autoriser l’inscription de nouveaux utilisateurs | `True` | `False` |

### Configuration manuelle (Alternative)

Si les variables d’environnement ne fonctionnent pas, configurez manuellement :

1. **Ouvrir les paramètres**: Cliquez sur Paramètres (icône en forme d’engrenage)
2. **Accéder à Connexions**: Paramètres → Connexions → OpenAI
3. **Définir les détails de l’API**:
   - URL de base de l’API : `http://host.docker.internal:<port>/v1`
   - Clé API : `foundry-local-key` (n’importe quelle valeur convient)
4. **Enregistrer et tester**: Cliquez sur « Enregistrer », puis testez avec un modèle

### Stockage des données persistant

Pour conserver les conversations et les paramètres :

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Dépannage

### Problèmes de connexion

**Problème**: "Connexion refusée » ou modèles qui ne se chargent pas

**Solutions**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Modèle non affiché

**Problème**: Aucun modèle n’apparaît dans la liste déroulante d’Open WebUI

**Étapes de débogage**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Correction**: Vérifiez que le modèle est correctement chargé :
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problèmes de réseau Docker

**Problème**: `host.docker.internal` impossible à résoudre

**Solution pour Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Autre méthode**: Trouvez l’adresse IP de votre machine :
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problèmes de performances

**Réponses lentes**:
1. Vérifiez que le modèle utilise l’accélération GPU : `foundry model ls`
2. Vérifiez que les ressources système sont suffisantes (RAM/mémoire GPU)
3. Envisagez d’utiliser un modèle plus petit pour les tests

**Problèmes de mémoire**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Guide d’utilisation

### Chat de base

1. **Sélectionner un modèle**: Choisissez dans la liste déroulante (affiche les modèles Foundry Local)
2. **Saisir un message**: Utilisez le champ de saisie en bas
3. **Envoyer**: Appuyez sur Entrée ou cliquez sur le bouton Envoyer
4. **Afficher la réponse**: Visualisez la réponse en continu en temps réel

### Fonctionnalités avancées

**Téléversement de fichiers**:
1. Cliquez sur l’icône de trombone
2. Téléversez un document (PDF, TXT, etc.)
3. Posez des questions sur le contenu
4. Le modèle analysera le document et répondra en fonction de son contenu

**Invites système personnalisées**:
1. Paramètres → Personnalisation
2. Définissez une invite système personnalisée
3. Crée une personnalité d’IA et un/comportement cohérents

**Gestion des conversations**:
- **Nouveau chat**: Cliquez sur « + » pour démarrer une nouvelle conversation
- **Historique des chats**: Accédez aux conversations précédentes depuis la barre latérale
- **Exporter**: Télécharger l’historique des chats au format texte/JSON

**Comparaison de modèles**:
1. Ouvrez plusieurs onglets du navigateur sur la même instance d’Open WebUI
2. Sélectionnez différents modèles dans chaque onglet
3. Comparez les réponses aux mêmes invites

### Modèles d’intégration

**Flux de travail de développement**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Déploiement en production

### Configuration sécurisée

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Configuration multi-utilisateur

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Surveillance et journalisation

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Nettoyage

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Étapes suivantes

### Idées d’amélioration

1. **Modèles personnalisés**: Ajoutez vos propres modèles affinés à Foundry Local
2. **Intégration d’API**: Connectez-vous à des API externes via les fonctions d’Open WebUI
3. **Traitement de documents**: Configurez des pipelines RAG avancés
4. **Multimodal**: Configurez des modèles de vision pour l’analyse d’images

### Considérations relatives à la mise à l’échelle

- **Équilibrage de charge**: Plusieurs instances de Foundry Local derrière un proxy inverse
- **Routage des modèles**: Modèles différents selon les cas d’utilisation
- **Gestion des ressources**: Optimisation de la mémoire GPU pour les utilisateurs simultanés
- **Stratégie de sauvegarde**: Sauvegarde régulière des données de conversation et des configurations

## Références

- [Documentation d’Open WebUI](https://docs.openwebui.com/)
- [Dépôt GitHub d’Open WebUI](https://github.com/open-webui/open-webui)
- [Documentation de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Guide d’installation de Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->