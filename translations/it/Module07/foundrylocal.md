# Foundry Local su Windows e Mac

Questa guida ti aiuta a installare, eseguire e integrare Microsoft Foundry Local su Windows e Mac. Tutti i passaggi e i comandi sono verificati rispetto alla documentazione di Microsoft Learn.

- Per iniziare: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architettura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Riferimento CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrare gli SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compilare modelli HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: locale o cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installazione / Aggiornamento su Windows

- Installazione:
```cmd
winget install Microsoft.FoundryLocal
```
- Aggiornamento:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Verifica della versione:
```cmd
foundry --version
```
     
**Installazione / Mac**

**macOS**: 
Apri un terminale ed esegui il seguente comando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Nozioni di base della CLI (Tre categorie)

- Modello:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Servizio:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Note:
- Il servizio espone un'API REST compatibile con OpenAI. La porta dell'endpoint viene assegnata dinamicamente; usa `foundry server status` per individuarla.
- Usa gli SDK per comodità: quando supportato, individuano automaticamente l'endpoint.
- Per Foundry Local v2.5.0 su Windows, l'alias small-chat `qwen3-0.6b` si risolve in `qwen3-0.6b-generic-cpu:4`. Usa l'alias con la CLI e l'ID della variante risolta nelle richieste compatibili con OpenAI. Le voci del catalogo e le varianti utilizzabili dipendono dal dispositivo, dall'hardware e dalla disponibilità del catalogo; verifica `foundry model list` sul computer di destinazione.
- Consulta le [note sulla versione di Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [guide rapide degli SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)e il [riferimento aggiornato degli SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Individuare l'endpoint locale (Porta dinamica)

Foundry Local assegna una porta dinamica ogni volta che il servizio si avvia:
```cmd
foundry server status
```
Usa il valore riportato di `http://localhost:<PORT>` come tuo `base_url` con percorsi compatibili con OpenAI (ad esempio, `/v1/chat/completions`).

## 4) Test rapido con l'SDK Python di OpenAI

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
Riferimenti:
- Integrazione degli SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Usare il proprio modello (Compilare con Olive)

Se ti serve un modello non presente nel catalogo, compilalo in ONNX per Foundry Local usando Olive.

Flusso generale (consulta la documentazione per i passaggi):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentazione:
- Compilazione BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Risoluzione dei problemi

- Verifica lo stato del servizio e i log:
```cmd
foundry server status
foundry status
```
- Svuota o sposta la cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Aggiorna all'ultima versione di anteprima:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Esperienza di sviluppo Windows correlata

- Scelte tra AI locale e cloud su Windows, tra cui Foundry Local e Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit per VS Code con Foundry Local (usa `foundry server status` per ottenere l'URL dell'endpoint di chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Prossimo: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->