# Módulo 08 Exemplos: Guia de Desenvolvimento do Foundry Local

## Descrição geral

Esta coleção abrangente demonstra as abordagens **Foundry Local SDK** e **comandos da shell** para criar aplicações de IA prontas para produção. Cada exemplo demonstra diferentes aspetos do desenvolvimento de IA na periferia, desde a integração REST básica até sistemas multiagente avançados.

Os exemplos Python utilizam o Foundry Local Python SDK 2.5.0. Inicializam
`FoundryLocalManager`, transferem explicitamente/e carregam um modelo do catálogo, iniciam o
serviço HTTP opcional e utilizam `manager.urls[0]` para pedidos compatíveis com a OpenAI.
Os clientes externos podem utilizar o ponto final indicado por `foundry server status`.

## Abordagem de desenvolvimento: SDK vs. comandos da shell

### Utilize o Foundry Local SDK quando:

- **Controlo programático**: Precisar de controlo total sobre o ciclo de vida do agente, a avaliação ou os fluxos de trabalho de implementação
- **Ferramentas personalizadas**: Estiver a criar automatização em torno do Foundry Local (CI/Integração de CD, orquestração multiagente)
- **Acesso detalhado**: Precisar de metadados detalhados do agente, controlo de versões ou controlo do executor de avaliação
- **Integração com Python**: Trabalhar em ambientes com forte utilização de Python ou incorporar a lógica do Foundry em aplicações mais abrangentes
- **Fluxos de trabalho empresariais**: Implementar fluxos de trabalho modulares e pipelines de avaliação reproduzíveis, alinhados com as arquiteturas de referência da Microsoft

### Utilize comandos da shell quando:

- **Testes rápidos**: Efetuar testes locais rápidos, iniciar agentes manualmente ou verificar a configuração
- **Simplicidade da CLI**: Precisar de operações simples da CLI para iniciar/e parar agentes, consultar registos ou efetuar avaliações básicas
- **Automatização leve**: Criar scripts de automatização simples sem precisar de uma integração completa com o SDK
- **Iteração rápida**: Ciclos de depuração e desenvolvimento, especialmente em ambientes com restrições ou implementações ao nível do grupo de recursos
- **Configuração e validação**: Configuração inicial do ambiente e tarefas de verificação rápida

## Práticas recomendadas e fluxo de trabalho sugerido

Com base nos princípios de gestão do ciclo de vida dos agentes, acompanhamento de dependências e reprodutibilidade com privilégios mínimos:

### Fase 1: Fundamentos e configuração
1. **Comece com comandos da shell** para a configuração inicial e a validação rápida
2. **Verifique o ambiente** utilizando ferramentas da CLI e a implementação básica de modelos
3. **Teste a conectividade** com chamadas REST simples e verificações do estado de funcionamento

### Fase 2: Desenvolvimento e integração
1. **Passe para o SDK** para fluxos de trabalho escaláveis e rastreáveis
2. **Implemente o controlo programático** para interações complexas com agentes
3. **Crie ferramentas personalizadas** para modelos prontos para a comunidade e integração com o Azure OpenAI

### Fase 3: Produção e escala
1. **Abordagem híbrida** combinando a CLI para operações e o SDK para a lógica da aplicação
2. **Integração empresarial** com monitorização, registo em log e pipelines de implementação
3. **Contribuição da comunidade** através de modelos reutilizáveis e práticas recomendadas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->