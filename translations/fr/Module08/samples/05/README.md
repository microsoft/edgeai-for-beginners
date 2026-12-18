# Exemple de la session 5 : orchestration multi-agents

Cet exemple présente un modèle de coordination avec des spécialistes qui utilise le point de terminaison compatible avec OpenAI de Foundry Local.

## Exécuter (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Le SDK télécharge et charge le modèle par défaut `qwen3-0.6b` puis démarre son service HTTP facultatif.

## Dépannage
- Si VS Code signale `import specialists` comme non résolu dans `coordinator.py`, veillez à exécuter en tant que module et à ce que l’interpréteur pointe vers `Module08/.venv`:
	- Exécuter : `python -m samples.05.agents.coordinator`
	- Sélectionner l’interpréteur : `Module08/.venv/Scripts/python.exe` (Ctrl+Maj+P → Python : Sélectionner l’interpréteur)

## Références
- Foundry Local (En savoir plus): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Présentation des agents Azure AI : https://learn.microsoft.com/azure/ai-services/agents/overview
- Exemple d’appel de fonction (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->