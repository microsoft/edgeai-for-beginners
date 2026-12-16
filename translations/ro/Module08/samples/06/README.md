# Exemplul sesiunii 6: Modele ca instrumente

Acest exemplu implementează un router minimal și un registru de instrumente care selectează un model pe baza solicitării utilizatorului și apelează endpointul compatibil cu OpenAI al Foundry Local.

## Fișiere
- `router.py`: registru simplu și rutare euristică; descoperirea endpointului și verificarea stării de funcționare.

## Rulare (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Note
- Routerul încarcă fiecare model din catalogul configurat, îi determină ID-ul variantei, pornește serviciul web SDK opțional și direcționează solicitările folosind acele ID-uri.
- Configurați prin variabile de mediu:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referințe
- Foundry Local (Aflați mai multe): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integrați-vă cu SDK-urile de inferență: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->