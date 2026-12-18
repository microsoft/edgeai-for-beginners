# 6. seansi näidis: mudelid tööriistadena

See näidis rakendab minimaalset suunajat ja tööriistaregistrit, mis valib kasutaja viiba põhjal mudeli ja kutsub välja Foundry Locali OpenAI-ga ühilduva lõpp-punkti.

## Failid
- `router.py`: lihtne register ja heuristiline suunamine; lõpp-punkti tuvastamine ja tervisekontroll.

## Käivitamine (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Märkused
- Suunaja laadib iga seadistatud kataloogimudeli, leiab selle variandi ID, käivitab valikulise SDK veebiteenuse ja suunab päringud neid ID-sid kasutades.
- Seadista keskkonnamuutujate kaudu:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Viited
- Foundry Local (Õpi): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integreerimine järeldus-SDK-dega: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->