# Foundry Local no Windows e no Mac

Este guia ajuda você a instalar, executar e integrar o Microsoft Foundry Local no Windows e no Mac. Todas as etapas e os comandos foram validados com base na documentação do Microsoft Learn.

- Primeiros passos: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitetura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referência da CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrar SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compilar modelos HF (Traga seu próprio modelo): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- IA do Windows: local ou na nuvem: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalar / Atualizar no Windows

- Instalar:
```cmd
winget install Microsoft.FoundryLocal
```
- Atualizar:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Verificar versão:
```cmd
foundry --version
```
     
**Instalar / Mac**

**macOS**: 
Abra um terminal e execute o seguinte comando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Noções básicas da CLI (Três categorias)

- Modelo:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Serviço:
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

Observações:
- O serviço expõe uma API REST compatível com OpenAI. A porta do endpoint é alocada dinamicamente; use `foundry server status` para descobri-la.
- Use os SDKs por praticidade; quando compatível, eles descobrem o endpoint automaticamente.
- No Foundry Local v2.5.0 para Windows, o alias small-chat `qwen3-0.6b` é mapeado para `qwen3-0.6b-generic-cpu:4`. Use o alias com a CLI e o ID da variante resolvida em solicitações compatíveis com OpenAI. As entradas do catálogo e as variantes disponíveis dependem do dispositivo, do hardware e da disponibilidade do catálogo; verifique `foundry model list` na máquina de destino.
- Consulte as [notas da versão Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [inicializações rápidas do SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)e a [referência atual do SDK.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Descobrir o endpoint local (Porta dinâmica)

O Foundry Local atribui uma porta dinâmica sempre que o serviço é iniciado:
```cmd
foundry server status
```
Use o valor informado de `http://localhost:<PORT>` como seu `base_url` com caminhos compatíveis com OpenAI (por exemplo, `/v1/chat/completions`).

## 4) Teste rápido com o SDK OpenAI para Python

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
Referências:
- Integração do SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Traga seu próprio modelo (Compilar com Olive)

Se precisar de um modelo que não esteja no catálogo, compile-o para ONNX para o Foundry Local usando o Olive.

Fluxo de trabalho em alto nível (consulte a documentação para ver as etapas):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentação:
- Compilação BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Solução de problemas

- Verifique o status e os logs do serviço:
```cmd
foundry server status
foundry status
```
- Limpe ou mova o cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Atualize para a versão prévia mais recente:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Experiência de desenvolvimento do Windows relacionada

- Opções de IA local ou na nuvem no Windows, incluindo o Foundry Local e o Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Kit de ferramentas de IA do VS Code com o Foundry Local (use `foundry server status` para obter a URL do endpoint de chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Próximo: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->