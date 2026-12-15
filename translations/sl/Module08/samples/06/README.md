# Vzorec za 6. sejo: Modeli kot orodja

Ta primer implementira minimalni usmerjevalnik in register orodij, ki izbere model glede na uporabnikov poziv in pokliče končno točko Foundry Local, združljivo z OpenAI.

## Datoteke
- `router.py`: preprost register in usmerjanje na podlagi hevristik; odkrivanje končne točke in preverjanje stanja.

## Zaženi (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Opombe
- Usmerjevalnik naloži vsak konfigurirani model iz kataloga, pridobi njegov ID različice, zažene izbirno spletno storitev SDK in usmerja zahteve z uporabo teh ID-jev.
- Konfigurirajte z uporabo spremenljivk okolja:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Viri
- Foundry Local (Več informacij): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integracija s SDK-ji za sklepanje: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->