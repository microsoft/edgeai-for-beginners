# 6. minta: modellek eszközként

Ez a minta egy minimális útválasztót és eszközregisztert valósít meg, amely a felhasználói prompt alapján kiválaszt egy modellt, és meghívja a Foundry Local OpenAI-kompatibilis végpontját.

## Fájlok
- `router.py`: egyszerű regiszter és heurisztikus útválasztás; végpontfelderítés és állapotellenőrzés.

## Futtatás (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Megjegyzések
- Az útválasztó betölti az összes beállított katalógusmodellt, feloldja a változat azonosítóját, elindítja az opcionális SDK-webszolgáltatást, majd ezekkel az azonosítókkal irányítja a kéréseket.
- Beállítás környezeti változókkal:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Hivatkozások
- Foundry Local (További információ): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integráció inferencia-SDK-kkal: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->