# Exemplo da sessão 5: Orquestração multiagente

Este exemplo demonstra um padrão de coordenador e especialistas usando o endpoint compatível com OpenAI do Foundry Local.

## Executar (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

O SDK baixa e carrega o modelo padrão `qwen3-0.6b` e depois inicia seu serviço HTTP opcional.

## Solução de problemas
- Se o VS Code sinalizar `import specialists` como não resolvido em `coordinator.py`, certifique-se de executar como módulo e de que o interpretador aponta para `Module08/.venv`:
	- Executar: `python -m samples.05.agents.coordinator`
	- Selecionar interpretador: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Selecionar interpretador)

## Referências
- Foundry Local (Saiba mais): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Visão geral do Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Exemplo de chamada de função (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->