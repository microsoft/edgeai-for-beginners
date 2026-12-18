# 5. munkamenet – minta: többügynökös vezénylés

Ez a minta a koordinátor és specialista ügynökök mintáját mutatja be a Foundry Local OpenAI-kompatibilis végpontjának használatával.

## Futtatás (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Az SDK letölti és betölti az alapértelmezett `qwen3-0.6b` modellt, majd elindítja az opcionális HTTP-szolgáltatását.

## Hibaelhárítás
- Ha a VS Code a `import specialists` elemet fel nem oldottként jelöli a `coordinator.py`, ügyeljen arra, hogy modulusként futtassa, és az értelmező erre mutasson: `Module08/.venv`:
	- Futtatás: `python -m samples.05.agents.coordinator`
	- Értelmező kiválasztása: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Értelmező kiválasztása)

## Hivatkozások
- Foundry Local (További információ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Az Azure AI Agents áttekintése: https://learn.microsoft.com/azure/ai-services/agents/overview
- Függvényhívási minta (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->