# Foundry Local no Windows e no Mac

Este guia ajuda a instalar, executar e integrar o Microsoft Foundry Local no Windows e no Mac. Todos os passos e comandos foram validados com base na documentação do Microsoft Learn.

- Introdução: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitetura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referência da CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrar SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compilar modelos HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- IA do Windows: local vs. cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalar / Atualizar no Windows

- Instalação:
```cmd
winget install Microsoft.FoundryLocal
```
- Atualização:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Verificação da versão:
```cmd
foundry --version
```
     
**Instalar / no Mac**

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

Notas:
- O serviço disponibiliza uma API REST compatível com OpenAI. A porta do ponto de extremidade é atribuída dinamicamente; use `foundry server status` para a descobrir.
- Utilize os SDKs por conveniência; estes tratam automaticamente da deteção do ponto de extremidade, quando suportado.
- No Foundry Local v2.5.0 para Windows, o alias small-chat `qwen3-0.6b` é resolvido para `qwen3-0.6b-generic-cpu:4`. Utilize o alias com a CLI e o ID da variante resolvida em pedidos compatíveis com OpenAI. As entradas do catálogo e as variantes utilizáveis dependem do dispositivo, do hardware e da disponibilidade do catálogo; verifique `foundry model list` na máquina de destino.
- Consulte as [notas de lançamento do Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [introduções rápidas aos SDKs v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md)e a [referência atual dos SDKs](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Detetar o ponto de extremidade local (Porta dinâmica)

O Foundry Local atribui uma porta dinâmica sempre que o serviço é iniciado:
```cmd
foundry server status
```
Utilize o `http://localhost:<PORT>` indicado como `base_url` com caminhos compatíveis com OpenAI (por exemplo, `/v1/chat/completions`).

## 4) Teste rápido com o SDK Python da OpenAI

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
- Integração com SDKs: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Traga o seu próprio modelo (Compilar com Olive)

Se precisar de um modelo que não esteja no catálogo, compile-o para ONNX para o Foundry Local utilizando o Olive.

Fluxo de alto nível (consulte a documentação para ver os passos):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentação:
- Compilação BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Resolução de problemas

- Verifique o estado do serviço e os registos:
```cmd
foundry server status
foundry status
```
- Limpe ou mova a cache:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Atualize para a versão de pré-visualização mais recente:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Experiência de programador relacionada no Windows

- Opções de IA local e na cloud no Windows, incluindo o Foundry Local e o Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- AI Toolkit do VS Code com o Foundry Local (utilize `foundry server status` para obter o URL do ponto de extremidade de chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Próximo: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->