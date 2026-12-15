# Capítulo 06: Sistemas Agênticos com SLM: uma visão geral abrangente

Este capítulo apresenta agentes de IA e modelos de linguagem pequenos (SLMs) através de três lições: conceitos de agentes e uma integração local documentada, chamada de funções e o Model Context Protocol (MCP). Os exemplos distinguem código Python executável de comparações conceptuais, para que possa verificar cada API na respetiva documentação atual.

## [Secção 1: Fundamentos dos agentes de IA e dos modelos de linguagem pequenos](./01.IntroduceAgent.md)

A primeira secção apresenta conceitos de agentes, modelos pequenos e compromissos da implementação na periferia. Inclui um exemplo Python documentado que utiliza o Microsoft Agent Framework com o Foundry Local. As comparações com outros ambientes de execução são conceptuais, não são instruções de instalação nem exemplos de API verificados.

### Principais conceitos abordados:
- **Conceitos de agentes**: Como os modelos, as ferramentas e as aplicações funcionam em conjunto
- **Fundamentos dos SLM**: Como o tamanho e as capacidades dos modelos locais afetam os requisitos do dispositivo
- **Compromissos da implementação na periferia**: Considerações sobre formatos de modelos, hardware e inferência local
- **Integração documentada**: Um exemplo Python para ligar um agente ao Foundry Local

A lição descreve outras abordagens de ambientes de execução a nível conceptual. Não afirma que o processamento local, por si só, garante privacidade, segurança ou funcionamento sem ligação à Internet.

## [Secção 2: Chamada de funções em modelos de linguagem pequenos](./02.FunctionCalling.md)

A segunda secção aprofunda as **capacidades de chamada de funções**, o mecanismo que transforma modelos de linguagem estáticos em agentes de IA dinâmicos, capazes de interagir com o mundo real. Esta análise técnica aprofundada abrange todo o fluxo de trabalho, desde a deteção da intenção até à integração da resposta.

### Principais áreas de implementação:
- **Fluxo de trabalho sistemático**: Análise detalhada da integração de ferramentas, definição de funções, deteção de intenção, geração de saída JSON e execução externa
- **Integração com o Foundry Local**: Um exemplo Python que utiliza o SDK atual e a estrutura de pedido de chamada de ferramentas compatível com OpenAI
- **Padrões conceptuais**: Exemplos de ferramentas personalizadas, fluxos de trabalho com várias etapas e validação do lado da aplicação
- **Considerações para produção**: Limitação de taxa, registo de auditoria, medidas de segurança e estratégias de otimização do desempenho

A lição distingue o exemplo executável do Foundry Local das integrações conceptuais ou alojadas externamente, que exigem a respetiva configuração atual de pacotes e serviços.

## [Secção 3: Model Context Protocol (MCP) Integração](./03.IntroduceMCP.md)

A secção final apresenta o **Model Context Protocol (MCP)**, uma norma aberta para ligar aplicações de IA a ferramentas e dados. Os exemplos utilizam o SDK oficial de Python `mcp` 2.3.0 e abrangem stdio e o transporte Streamable HTTP atual.

### Destaques da integração:
- **Arquitetura do protocolo**: Anfitriões, clientes, servidores e as ferramentas, os recursos e os prompts que estes expõem
- **Fluxo atual do protocolo**: Metadados de descoberta, pedidos HTTP POST sem estado e respostas associadas ao pedido
- **Transportes**: stdio para subprocessos locais e Streamable HTTP para acesso pela rede; o fluxo GET antigo é legado
- **Segurança**: Validação da origem, associação local, autenticação, resultados de ferramentas não fidedignos e sandboxing

O MCP é independente do tamanho do modelo ou do fornecedor. Ligar um servidor não torna automaticamente seguras as respetivas ferramentas; a aplicação anfitriã tem de validar os resultados e controlar as permissões.

## Implicações estratégicas

Em conjunto, estas três secções partem dos fundamentos dos agentes, passam pela chamada de funções e chegam à interoperabilidade do MCP:

- **Escolha do modelo** equilibra a qualidade das tarefas com as limitações do dispositivo
- **Ferramentas controladas pela aplicação** podem ampliar as capacidades de um modelo
- **O MCP** fornece um protocolo partilhado para ligar clientes e servidores
- **Os controlos de segurança** continuam a ser da responsabilidade da aplicação e do servidor

As lições utilizam uma integração local documentada quando disponível e identificam claramente como conceptuais os padrões de código não verificados. Confirme as versões dos pacotes, as capacidades do modelo e o comportamento de segurança antes de adaptar os exemplos a uma aplicação.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->