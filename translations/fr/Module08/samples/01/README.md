# Exemple 01 : discussion rapide avec le SDK OpenAI

Un exemple simple de discussion montrant comment utiliser le SDK OpenAI avec Microsoft Foundry Local pour effectuer une inférence IA en local.

## Présentation

Cet exemple montre comment :
- utiliser le SDK Python OpenAI avec Foundry Local
- gérer les configurations Azure OpenAI et Foundry local
- mettre en œuvre une gestion appropriée des erreurs et des stratégies de repli
- utiliser FoundryLocalManager pour gérer le service

## Prérequis

- **Foundry Local**: installé et disponible dans PATH
- **Python**: 3.11–3.13 (les exigences partagées de Module08)
- **Modèle**: un alias de modèle disponible dans Foundry Local (par défaut : `qwen3-0.6b`)

## Installation

1. **Configurer l’environnement Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Installer les dépendances:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Choisir un modèle (facultatif):** définissez `MODEL` sur un alias du catalogue Foundry Local. Le SDK le télécharge et le charge.

## Utilisation

### Foundry Local (Par défaut)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

Le chemin cloud utilise l’API Microsoft Foundry Models v1 généralement disponible à l’adresse
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; aucun paramètre de version d’API daté n’est nécessaire.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Fonctionnalités du code

### Intégration de FoundryLocalManager

L’exemple utilise le SDK officiel Foundry Local pour assurer une gestion appropriée du service :

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Gestion des erreurs

L’exemple signale les erreurs de chargement du modèle et de requête. Azure OpenAI reste disponible lorsque son point de terminaison et sa clé sont configurés.

## Variables d’environnement

| Variable | Description | Valeur par défaut | Obligatoire |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local ou nom du déploiement Azure | `qwen3-0.6b` | Non |
| `AZURE_OPENAI_ENDPOINT` | Point de terminaison de la ressource Azure OpenAI, sans `/openai/v1/` | - | Pour Azure |
| `AZURE_OPENAI_API_KEY` | Clé API Azure OpenAI | - | Pour Azure |

## Dépannage

### Problèmes courants

1. **Erreur d’importation du SDK:** installez les exigences Module08 épinglées.

2. **Connexion refusée:**
   - Vérifiez que l’alias de catalogue sélectionné est disponible et que l’environnement d’exécution local est installé.

3. **Modèle introuvable:**
   - Répertoriez les modèles disponibles : `foundry model ls`
   - Vérifiez l’alias avec `manager.catalog.list_models()` puis réessayez le téléchargement.

### Vérification

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Références

- [Documentation Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [SDK Python OpenAI](https://github.com/openai/openai-python)
- [GitHub Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Référence de l’API compatible avec OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->