# Exemplo da sessão 6: modelos como ferramentas

Este exemplo implementa um roteador mínimo + um registro de ferramentas que seleciona um modelo com base no prompt do usuário e chama o endpoint compatível com OpenAI do Foundry Local.

## Arquivos
- `router.py`: registro simples e roteamento heurístico; descoberta do endpoint + verificação de integridade.

## Executar (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Observações
- O roteador carrega cada modelo do catálogo configurado, resolve seu ID de variante, inicia o serviço Web opcional do SDK e encaminha as solicitações usando esses IDs.
- Configure por meio de variáveis de ambiente:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referências
- Foundry Local (Saiba mais): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integre com SDKs de inferência: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->