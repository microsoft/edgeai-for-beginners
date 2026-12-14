# Foundry Local sous Windows et Mac

Ce guide vous aide à installer, exécuter et intégrer Microsoft Foundry Local sous Windows et Mac. Toutes les étapes et commandes ont été vérifiées à l’aide de la documentation Microsoft Learn.

- Démarrer : https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architecture : https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Référence de la CLI : https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Intégrer les SDK : https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compiler des modèles HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- IA Windows : local ou cloud : https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installation / Mise à niveau sous Windows

- Installation :
```cmd
winget install Microsoft.FoundryLocal
```
- Mise à niveau :
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Vérification de la version :
```cmd
foundry --version
```
     
**Installation / Mac**

**macOS**: 
Ouvrez un terminal et exécutez la commande suivante :
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Notions de base de la CLI (Trois catégories)

- Modèle :
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Service :
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache :
```cmd
foundry cache --help
foundry cache list
```

Remarques :
- Le service expose une API REST compatible avec OpenAI. Le port du point de terminaison est attribué dynamiquement ; utilisez `foundry server status` pour le découvrir.
- Utilisez les SDK pour plus de commodité ; lorsqu’ils le prennent en charge, ils détectent automatiquement le point de terminaison.
- Pour Foundry Local v2.5.0 sous Windows, l’alias small-chat `qwen3-0.6b` correspond à `qwen3-0.6b-generic-cpu:4`. Utilisez l’alias avec la CLI et l’ID de variante résolu dans les requêtes compatibles avec OpenAI. Les entrées du catalogue et les variantes utilisables dépendent de l’appareil, du matériel et de la disponibilité du catalogue ; vérifiez `foundry model list` sur la machine cible.
- Consultez les [notes de publication de Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [guides de démarrage rapide des SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), ainsi que la [référence actuelle des SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Découvrir le point de terminaison local (Port dynamique)

Foundry Local attribue un port dynamique à chaque démarrage du service :
```cmd
foundry server status
```
Utilisez le `http://localhost:<PORT>` comme votre `base_url` avec les chemins compatibles avec OpenAI (par exemple, `/v1/chat/completions`).

## 4) Test rapide avec le SDK Python d’OpenAI

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Références :
- Intégration des SDK : https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Apportez votre propre modèle (Compiler avec Olive)

Si vous avez besoin d’un modèle qui ne figure pas dans le catalogue, compilez-le au format ONNX pour Foundry Local à l’aide d’Olive.

Vue d’ensemble du processus (consultez la documentation pour connaître les étapes):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentation :
- Compilation BYOM : https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Dépannage

- Vérifiez l’état du service et les journaux :
```cmd
foundry server status
foundry status
```
- Videz ou déplacez le cache :
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Passez à la version préliminaire la plus récente :
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Expérience de développement Windows associée

- Options d’IA locale ou cloud sous Windows, notamment Foundry Local et Windows ML :
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit de VS Code avec Foundry Local (utilisez `foundry server status` pour obtenir l’URL du point de terminaison de chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Développement Windows : la suite](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->