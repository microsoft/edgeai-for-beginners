# Foundry Local comme API : exemple

Cet exemple utilise le SDK Python Foundry Local v2 pour charger des modèles du catalogue et démarrer son service HTTP facultatif, puis présente des modèles d’intégration HTTP directe.

## Vue d’ensemble

Fondé sur les modèles officiels de Microsoft pour Foundry Local, cet exemple propose :
- Intégration directe de l’API REST avec FoundryLocalManager
- Implémentation d’un client HTTP personnalisé
- Gestion des modèles et surveillance de l’état de santé
- Gestion des réponses en continu et sans flux continu
- Gestion des erreurs et logique de nouvelle tentative prêtes pour la production

## Prérequis

1. **Installation de Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dépendances Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Utilisez Python 3.11 à 3.13 avec les exigences partagées de Module08.

## Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Fonctionnalités clés

### 1. **Intégration HTTP directe**
- Appels REST purs, sans dépendances au SDK
- Authentification et en-têtes personnalisés
- Contrôle total du traitement des requêtes/réponses

### 2. **Gestion des modèles**
- Chargement et déchargement dynamiques des modèles
- Surveillance de l’état de santé et vérifications d’état
- Collecte des indicateurs de performance

### 3. **Modèles de production**
- Mécanismes de nouvelle tentative avec temporisation exponentielle
- Disjoncteur pour la tolérance aux pannes
- Journalisation et surveillance complètes

### 4. **Gestion flexible des réponses**
- Réponses en continu pour les applications en temps réel
- Traitement par lots pour les scénarios à haut débit
- Analyse et validation personnalisées des réponses

## Exemples d’utilisation

### Intégration API de base
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Intégration en continu
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Surveillance de l’état de santé
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Structure des fichiers

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Intégration à Microsoft Foundry Local

Cet exemple suit le modèle du SDK Python Foundry Local v2.5.0 :

1. **Intégration au SDK**: Initialise `Configuration` et utilise le `FoundryLocalManager` singleton
2. **Points de terminaison REST**: Appels directs à `/v1/chat/completions` et à d’autres points de terminaison
3. **Authentification**: Utilise la valeur de la clé API du service local `none`
4. **Gestion des modèles**: Recherche dans le catalogue, téléchargement, chargement et déchargement via des handles de modèle
5. **Gestion des erreurs**: Codes d’erreur et réponses recommandés par Microsoft

## Pour commencer

1. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

2. **Exécuter l’exemple de base**
   ```bash
   python examples/basic_usage.py
   ```

3. **Essayer le mode continu**
   ```bash
   python examples/streaming.py
   ```

4. **Configuration de production**
   ```bash
   python examples/production.py
   ```

## Configuration

Variables d’environnement pour la personnalisation :
- `FOUNDRY_MODEL`: Modèle par défaut à utiliser (par défaut : "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Délai d’expiration des requêtes en secondes (par défaut : 30)
- `FOUNDRY_RETRIES`: Nombre de tentatives (par défaut : 3)
- `FOUNDRY_LOG_LEVEL`: Niveau de journalisation (par défaut : "INFO")

## Bonnes pratiques

1. **Gestion des connexions**: Réutilisez les connexions HTTP pour de meilleures performances
2. **Gestion des erreurs**: Mettez en œuvre une logique de nouvelle tentative appropriée avec temporisation exponentielle
3. **Surveillance des ressources**: Suivez l’utilisation de la mémoire par les modèles et leurs performances
4. **Sécurité**: Utilisez une authentification appropriée, même pour les services locaux
5. **Tests**: Incluez des tests unitaires et des tests d’intégration

## Dépannage

### Problèmes courants

**Le service ne répond pas**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problèmes de chargement du modèle**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Erreurs de connexion**
- Vérifiez que l’alias du modèle sélectionné existe dans le catalogue du SDK
- Vérifiez les paramètres du pare-feu
- Vérifiez que les en-têtes d’authentification sont correctement configurés

## Optimisation des performances

1. **Regroupement des connexions**: Utilisez des objets de session pour plusieurs requêtes
2. **Opérations asynchrones**: Utilisez asyncio pour les requêtes simultanées
3. **Mise en cache**: Mettez en cache les réponses des modèles lorsque cela est approprié
4. **Surveillance**: Suivez les temps de réponse et ajustez les délais d’expiration

## Acquis d’apprentissage

À l’issue de cet exemple, vous comprendrez :
- L’intégration directe de l’API REST avec Foundry Local
- Les modèles d’implémentation de clients HTTP personnalisés
- La gestion des erreurs et la surveillance prêtes pour la production
- L’architecture du service Microsoft Foundry Local
- Les techniques d’optimisation des performances des services d’IA locaux

## Étapes suivantes

- Découvrez l’exemple 08 : application de chat Windows 11
- Essayez l’exemple 09 : orchestration multi-agents
- Découvrez l’exemple 10 : Foundry Local comme intégration d’outils

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->