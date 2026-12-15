# Exemplos do Módulo 08: Guia de Desenvolvimento do Foundry Local

## Visão geral

Esta coleção abrangente demonstra tanto as abordagens do **SDK do Foundry Local** quanto dos **comandos do shell** para criar aplicativos de IA prontos para produção. Cada exemplo apresenta diferentes aspectos do desenvolvimento de IA na borda, desde a integração REST básica até sistemas avançados multiagente.

Os exemplos em Python usam o Foundry Local Python SDK 2.5.0. Eles inicializam
`FoundryLocalManager`, baixam explicitamente/e carregam um modelo do catálogo, iniciam o
serviço HTTP opcional e usam `manager.urls[0]` para fazer solicitações compatíveis com OpenAI.
Clientes externos podem usar o endpoint informado por `foundry server status`.

## Abordagem de desenvolvimento: SDK versus comandos do shell

### Use o SDK do Foundry Local quando:

- **Controle programático**: Você precisar de controle total sobre o ciclo de vida do agente, a avaliação ou os fluxos de trabalho de implantação
- **Ferramentas personalizadas**: Estiver criando automações em torno do Foundry Local (CI/integração de CD e orquestração multiagente)
- **Acesso granular**: For necessário controlar metadados detalhados do agente, versionamento ou o executor de avaliação
- **Integração com Python**: Você estiver trabalhando em ambientes com uso intensivo de Python ou incorporando a lógica do Foundry em aplicativos mais amplos
- **Fluxos de trabalho empresariais**: Você estiver implementando fluxos de trabalho modulares e pipelines de avaliação reproduzíveis, alinhados às arquiteturas de referência da Microsoft

### Use comandos do shell quando:

- **Testes rápidos**: Você estiver fazendo testes locais rápidos, iniciando agentes manualmente ou verificando a configuração
- **Simplicidade da CLI**: Precisar de operações diretas da CLI para iniciar/e parar agentes, verificar logs ou realizar avaliações básicas
- **Automação leve**: Você estiver criando scripts para automações simples, sem precisar de integração completa com o SDK
- **Iteração rápida**: Você estiver depurando e desenvolvendo, especialmente em ambientes restritos ou implantações no nível do grupo de recursos
- **Configuração e validação**: Configuração inicial do ambiente e tarefas de verificação rápida

## Práticas recomendadas e fluxo de trabalho recomendado

Com base no gerenciamento do ciclo de vida dos agentes, no rastreamento de dependências e nos princípios de reprodutibilidade com privilégio mínimo:

### Fase 1: Fundamentos e configuração
1. **Comece com comandos do shell** para a configuração inicial e a validação rápida
2. **Verifique o ambiente** usando ferramentas de CLI e a implantação básica de modelos
3. **Teste a conectividade** com chamadas REST simples e verificações de integridade

### Fase 2: Desenvolvimento e integração
1. **Faça a transição para o SDK** para fluxos de trabalho escaláveis e rastreáveis
2. **Implemente o controle programático** para interações complexas com agentes
3. **Crie ferramentas personalizadas** para modelos prontos para a comunidade e integração com o Azure OpenAI

### Fase 3: Produção e escala
1. **Abordagem híbrida** combinando a CLI para operações e o SDK para a lógica do aplicativo
2. **Integração empresarial** com monitoramento, registro em log e pipelines de implantação
3. **Contribuição da comunidade** por meio de modelos reutilizáveis e práticas recomendadas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->