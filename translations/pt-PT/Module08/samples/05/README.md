# Exemplo da sessão 5: Orquestração multiagente

Este exemplo demonstra um padrão de coordenador + especialistas que utiliza o endpoint compatível com OpenAI do Foundry Local.

## Executar (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

O SDK transfere e carrega o modelo predefinido `qwen3-0.6b` modelo e, em seguida, inicia o serviço HTTP opcional.

## Resolução de problemas
- Se o VS Code assinalar `import specialists` como não resolvido em `coordinator.py`, certifique-se de que executa como módulo e de que o interpretador aponta para `Module08/.venv`:
	- Executar: `python -m samples.05.agents.coordinator`
	- Selecionar interpretador: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Referências
- Foundry Local (Saiba mais): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Descrição geral do Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Exemplo de chamada de função (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->