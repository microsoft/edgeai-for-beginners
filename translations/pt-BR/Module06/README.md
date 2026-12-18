# Capítulo 06: Sistemas Agênticos com SLMs: uma visão geral abrangente

Este capítulo apresenta agentes de IA e modelos de linguagem pequenos (SLMs) por meio de três lições: conceitos de agentes e uma integração local documentada, chamada de funções e o Model Context Protocol (MCP). Os exemplos distinguem código Python executável de comparações conceituais para que você possa conferir cada API na documentação atualizada.

## [Seção 1: Fundamentos de agentes de IA e modelos de linguagem pequenos](./01.IntroduceAgent.md)

A primeira seção apresenta conceitos de agentes, modelos pequenos e as vantagens e desvantagens da implantação na borda. Ela inclui um exemplo documentado em Python usando o Microsoft Agent Framework com o Foundry Local. As comparações com outros ambientes de execução são conceituais, não instruções de instalação nem exemplos de API verificados.

### Principais conceitos abordados:
- **Conceitos de agentes**: Como modelos, ferramentas e aplicativos trabalham em conjunto
- **Fundamentos dos SLMs**: Como o tamanho e os recursos dos modelos locais afetam os requisitos do dispositivo
- **Vantagens e desvantagens da implantação na borda**: Considerações sobre formatos de modelo, hardware e inferência local
- **Integração documentada**: Um exemplo em Python para conectar um agente ao Foundry Local

A lição descreve outras abordagens de ambientes de execução em nível conceitual. Ela não afirma que o processamento local, por si só, garanta privacidade, segurança ou operação offline.

## [Seção 2: Chamada de funções em modelos de linguagem pequenos](./02.FunctionCalling.md)

A segunda seção explora em profundidade os recursos de **chamada de funções**, o mecanismo que transforma modelos de linguagem estáticos em agentes de IA dinâmicos, capazes de interagir com o mundo real. Este aprofundamento técnico aborda o fluxo de trabalho completo, desde a detecção de intenção até a integração da resposta.

### Principais áreas de implementação:
- **Fluxo de trabalho sistemático**: Exploração detalhada da integração de ferramentas, definição de funções, detecção de intenção, geração de saída JSON e execução externa
- **Integração com o Foundry Local**: Um exemplo em Python usando o SDK atual e o formato de solicitação de chamada de ferramentas compatível com OpenAI
- **Padrões conceituais**: Exemplos de ferramentas personalizadas, fluxos de trabalho com várias etapas e validação no lado do aplicativo
- **Considerações para produção**: Limitação de taxa, registro de auditoria, medidas de segurança e estratégias de otimização de desempenho

A lição distingue o exemplo executável com o Foundry Local das integrações conceituais ou hospedadas externamente, que exigem configuração própria e atualizada de pacotes e serviços.

## [Seção 3: Model Context Protocol (MCP) integração](./03.IntroduceMCP.md)

A seção final apresenta o **Model Context Protocol (MCP)**, um padrão aberto para conectar aplicativos de IA a ferramentas e dados. Seus exemplos usam o SDK oficial para Python `mcp` 2.3.0 e abordam stdio e o transporte atual Streamable HTTP.

### Destaques da integração:
- **Arquitetura do protocolo**: Hosts, clientes, servidores e as ferramentas, recursos e prompts que eles disponibilizam
- **Fluxo atual do protocolo**: Metadados de descoberta, solicitações HTTP POST sem estado e respostas associadas à solicitação
- **Transportes**: stdio para subprocessos locais e Streamable HTTP para acesso pela rede; o antigo fluxo GET é legado
- **Segurança**: Validação de origem, vinculação local, autenticação, saídas de ferramentas não confiáveis e isolamento em sandbox

O MCP independe do tamanho do modelo ou do provedor. Conectar um servidor não torna automaticamente seguras as ferramentas dele; o aplicativo host precisa validar as saídas e controlar as permissões.

## Implicações estratégicas

Juntas, estas três seções partem dos fundamentos de agentes, passam pela chamada de funções e chegam à interoperabilidade do MCP:

- **Escolha do modelo** equilibra a qualidade das tarefas com as limitações do dispositivo
- **Ferramentas controladas pelo aplicativo** podem ampliar os recursos de um modelo
- **O MCP** oferece um protocolo compartilhado para conectar clientes e servidores
- **Os controles de segurança** continuam sob a responsabilidade do aplicativo e do servidor

As lições usam uma integração local documentada quando disponível e identificam claramente como conceituais os padrões de código não verificados. Confirme as versões dos pacotes, os recursos do modelo e o comportamento de segurança antes de adaptar os exemplos a um aplicativo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->