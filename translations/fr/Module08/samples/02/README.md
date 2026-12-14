# Exemple 02 : intégration du SDK OpenAI

Présente une intégration avancée avec le SDK Python OpenAI, compatible avec Microsoft Foundry Local et Azure OpenAI, avec des réponses en continu et une gestion appropriée des erreurs.

## Vue d’ensemble

Cet exemple présente :
- Le passage fluide entre Foundry Local et Azure OpenAI
- Les complétions de chat en continu pour une meilleure expérience utilisateur
- L’utilisation appropriée du SDK FoundryLocalManager
- Une gestion robuste des erreurs et des mécanismes de secours
- Des modèles de code prêts pour la production

Le chemin Azure Cloud utilise l’API Microsoft Foundry Models v1 en disponibilité générale. Définissez le
point de terminaison de la ressource sans chemin ; l’exemple ajoute `/openai/v1/` et ne
nécessite pas de paramètre `api-version` setting.

## Prérequis

- **Foundry Local**: Installé (le SDK charge le modèle sélectionné et peut démarrer le service HTTP facultatif)
- **Python**: 3.11–3.13 avec les exigences partagées de Module08 et le SDK OpenAI
- **Azure OpenAI**: Point de terminaison et clé API valides (pour l’inférence dans le cloud)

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

3. **Choisir un modèle local (facultatif):** définissez `MODEL` sur un alias du catalogue ; la valeur par défaut est `qwen3-0.6b`.

L’exemple de diffusion en continu avertit lorsque le modèle ne renvoie aucun texte visible ou atteint sa limite de
sortie. Une réponse HTTP réussie ne signifie pas toujours que la réponse est complète.
Avec le modèle Foundry Local Qwen3 par défaut, le guide de démarrage rapide ajoute le paramètre
`/no_think` documenté et utilise au moins 512 jetons de sortie afin de laisser suffisamment de place
pour afficher du texte. Les autres fournisseurs et alias de modèles conservent leurs paramètres existants.

## Scénarios d’utilisation

### Foundry Local (Par défaut)

**Option 1 : utiliser FoundryLocalManager (Recommandé)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Architecture du code

### Modèle de fabrique de clients

L’exemple utilise un modèle de fabrique pour créer les clients appropriés :

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Réponses en continu

L’exemple présente la diffusion en continu pour générer des réponses en temps réel :

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Variables d’environnement

### Configuration de Foundry Local

| Variable | Description | Valeur par défaut | Obligatoire |
|----------|-------------|---------|----------|
| `MODEL` | Alias Foundry Local ou nom du déploiement Azure | `qwen3-0.6b` | Non |

### Configuration d’Azure OpenAI

| Variable | Description | Valeur par défaut | Obligatoire |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Point de terminaison de la ressource Azure OpenAI | - | Oui |
| `AZURE_OPENAI_API_KEY` | Clé API Azure OpenAI | - | Oui |
| `MODEL` | Nom du déploiement Azure | `your-deployment-name` | Oui |

## Fonctionnalités avancées

### Découverte automatique du service

L’exemple détecte automatiquement le service approprié en fonction des variables d’environnement :

1. **Mode Azure**: Si `AZURE_OPENAI_ENDPOINT` et `AZURE_OPENAI_API_KEY` sont définis
2. **Foundry Local**: Utilisé par défaut lorsque les informations d’identification Azure ne sont pas configurées

### Gestion des erreurs

- Messages d’erreur clairs pour faciliter le dépannage
- Messages d’erreur clairs pour faciliter le dépannage
- Gestion appropriée des exceptions liées aux problèmes réseau
- Validation des variables d’environnement obligatoires

## Considérations relatives aux performances

### Compromis entre le local et le cloud

**Avantages de Foundry Local:**
- ✅ Aucun coût d’API
- ✅ Confidentialité des données (aucune donnée ne quitte l’appareil)
- ✅ Faible latence pour les modèles pris en charge
- ✅ Fonctionne hors ligne

**Avantages d’Azure OpenAI:**
- ✅ Accès aux modèles de grande taille les plus récents
- ✅ Débit supérieur
- ✅ Aucun besoin de calcul local
- ✅ SLA de niveau entreprise

## Dépannage

### Problèmes courants

1. **Erreur d’importation du SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Erreurs d’authentification Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modèle indisponible:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Vérifications de l’état de santé

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Étapes suivantes

- **Exemple 03**: Découverte et évaluation comparative des modèles
- **Exemple 04**: Créer une application RAG avec Chainlit
- **Exemple 05**: Orchestration multi-agent
- **Exemple 06**: Routage des modèles comme outils

## Références

- [Documentation d’Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Cycle de vie de l’API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Référence du SDK Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentation du SDK Python OpenAI](https://github.com/openai/openai-python)
- [Guide des complétions en continu](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->