# Exemple de la session 6 : les modèles comme outils

Cet exemple implémente un routeur minimal et un registre d’outils qui sélectionnent un modèle en fonction de la requête de l’utilisateur et appellent le point de terminaison compatible avec OpenAI de Foundry Local.

## Fichiers
- `router.py`: registre simple et routage heuristique ; découverte du point de terminaison et vérification de l’état.

## Exécution (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Remarques
- Le routeur charge chaque modèle du catalogue configuré, résout son ID de variante, démarre le service Web SDK facultatif et route les requêtes à l’aide de ces ID.
- Configurez à l’aide de variables d’environnement :
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Références
- Foundry Local (En savoir plus): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Intégrer aux SDK d’inférence : https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->