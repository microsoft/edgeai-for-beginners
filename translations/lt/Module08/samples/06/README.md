# 6 sesijos pavyzdys: modeliai kaip įrankiai

Šiame pavyzdyje įgyvendinamas minimalistinis maršrutizatorius ir įrankių registras, kurie pagal naudotojo raginimą parenka modelį ir iškviečia su OpenAI suderinamą Foundry Local galinį punktą.

## Failai
- `router.py`: paprastas registras ir euristinis maršrutizavimas; galinio punkto aptikimas ir būklės patikra.

## Paleidimas (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Pastabos
- Maršrutizatorius įkelia kiekvieną sukonfigūruotą katalogo modelį, nustato jo varianto ID, paleidžia pasirenkamą SDK žiniatinklio paslaugą ir nukreipia užklausas naudodamas tuos ID.
- Konfigūruokite naudodami aplinkos kintamuosius:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Nuorodos
- Foundry Local (Sužinokite): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integruokite su išvadų SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->