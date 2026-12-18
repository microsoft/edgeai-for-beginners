# Registo de alterações

Todas as alterações dignas de nota ao EdgeAI for Beginners estão documentadas aqui. Este projeto utiliza entradas baseadas em datas e o estilo Keep a Changelog (Adicionado, Alterado, Corrigido, Removido, Documentação, Movido).

## 2026-12-13

### Alterado
- Migrados os exemplos da cloud do Azure do `2024-08-01-preview` endpoint datado para a API v1 do Microsoft Foundry Models, disponível de forma geral, em `/openai/v1/`.
- Atualizada para 3.68.0 a versão mínima do SDK OpenAI para Python nos requisitos do curso e nos exemplos de instalação.
- Documentado que o Foundry Local é um produto GA, embora o respetivo pacote atual do SDK para Python continue em fase Alpha no PyPI e a CLI continue em fase Preview; o curso mantém a versão mais recente do pacote Python, uma vez que não foi confirmada nenhuma versão GA do SDK para Python.
- Atualizadas as versões fixadas das dependências do Workshop para as mais recentes compatíveis com a versão mínima Python 3.11 do curso: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 e Rich 15.0.0. O NumPy 2.5 e o scikit-learn 1.10 requerem Python 3.12.
- Atualizada a versão de `requests` do Module08 para 2.34.2.
- Migrados o exemplo RAGAS da Sessão 2 do Workshop e o notebook das instâncias `ragas.metrics` obsoletas e da chamada `evaluate()` para `ragas.metrics.collections` com `llm_factory`.
- Atualizados os exemplos de LangChain e Semantic Kernel do exemplo 10 do Module08 para LangChain 1.x `create_agent` e para os argumentos `async_client` e de palavra-chave do Semantic Kernel `kernel.invoke` e aumentadas as versões mínimas correspondentes nos requisitos.

### Removido
- Removido o backport obsoleto do `asyncio` PyPI dos exemplos 09 e 10 do Module08; o `asyncio` é fornecido com Python.
- Removida a dependência `langchain-community` não utilizada do exemplo 10 do Module08.

## 2026-12-12

### Alterado
- Atualizados os exemplos da CLI do Foundry Local para utilizarem os comandos atuais de `foundry run`, `foundry server`e de/cache de modelos.
- Clarificado que o Foundry Local atribui uma porta dinâmica e que os exemplos devem utilizar o endpoint apresentado por `foundry server status`.
- Removidas as alegações não fundamentadas sobre a duração total do curso e o desempenho do Phi Silica.
- Atualizadas as orientações sobre Gemma e Qwen para distinguir os pesos dos modelos disponíveis dos termos de licença e para remeter para os cartões de modelo atuais.

### Corrigido
- Corrigida a correspondência de importações no script de validação do Workshop e um erro de sintaxe em Python.
- Atualizado o executor de testes básicos do Workshop para executar os exemplos como módulos e utilizar os comandos atuais de estado do Foundry Local.
- Corrigido o linter da CLI em Markdown para permitir os comandos `foundry model info`, `download`suportados, e os comandos `unload` ; restaurados os respetivos exemplos em inglês e adicionados testes de regressão.
- Atualizada a dependência Chainlit do exemplo de chat do Module08 para uma versão corrigida recente.

## 2025-10-30

### Adicionado - Melhoria abrangente dos agentes de IA do Module06
- **Integração do Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Secção completa sobre o Microsoft Agent Framework para o desenvolvimento de agentes prontos para produção
  - Padrões de integração detalhados com o Foundry Local para implementação na periferia
  - Exemplos de orquestração multiagente com modelos SLM especializados
  - Padrões de implementação empresarial com gestão de recursos e monitorização
  - Funcionalidades de segurança e conformidade para sistemas de agentes na periferia
  - Exemplos de implementação no mundo real (retalho, cuidados de saúde, serviço ao cliente)

- **Estratégias de implementação de agentes SLM em produção**:
  - **Foundry Local**: Documentação abrangente do runtime de IA na periferia de nível empresarial, incluindo instalação, configuração e padrões de produção
  - **Ollama**: Implementação melhorada, orientada para a comunidade, com monitorização abrangente e gestão de modelos
  - **VLLM**: Motor de inferência de elevado desempenho, com técnicas avançadas de otimização e funcionalidades empresariais
  - Listas de verificação de implementação em produção e tabelas de comparação para as três plataformas

- **Melhoria das frameworks SLM otimizadas para a periferia**:
  - **ONNX Runtime**: Nova secção abrangente para a implementação multiplataforma de agentes SLM
  - Padrões de implementação universais em Windows, Linux, macOS, iOS e Android
  - Opções de aceleração por hardware (CPU, GPU, NPU) com deteção automática
  - Funcionalidades prontas para produção e otimizações específicas para agentes
  - Exemplos completos de implementação com integração do Microsoft Agent Framework

- **Referências e leituras adicionais**:
  - Biblioteca abrangente de recursos com mais de 100 fontes fidedignas
  - Artigos de investigação fundamentais sobre agentes de IA e Small Language Models
  - Documentação oficial das principais frameworks e ferramentas
  - Relatórios da indústria, análise de mercado e referências técnicas de desempenho
  - Recursos educativos, conferências e fóruns da comunidade
  - Normas, especificações e frameworks de conformidade

### Alterado - Modernização do conteúdo do Module06
- **Objetivos de aprendizagem melhorados**: Adicionadas competências no Microsoft Agent Framework e capacidades de implementação na periferia
- **Foco na produção**: Orientação conceptual substituída por orientação pronta para implementação, com exemplos de produção
- **Exemplos de código**: Todos os exemplos atualizados para utilizarem padrões modernos de SDK e boas práticas
- **Padrões de arquitetura**: Adicionadas arquiteturas de agentes hierárquicas e coordenação entre a periferia e a cloud
- **Otimização do desempenho**: Melhorada com recomendações de gestão de recursos e dimensionamento automático

### Documentação - Melhoria da estrutura do Module06
- **Cobertura abrangente do Agent Framework**: Dos conceitos básicos à implementação empresarial
- **Estratégias de implementação em produção**: Guias completos para Foundry Local, Ollama e VLLM
- **Otimização multiplataforma**: Adicionado o ONNX Runtime para uma implementação universal
- **Biblioteca de recursos**: Referências abrangentes para aprendizagem e implementação contínuas

### Adicionado - Protocolo de Contexto de Modelo do Module06 (MCP) Atualização da documentação
- **Modernização da introdução ao MCP** (`Module06/03.IntroduceMCP.md`):
  - Atualizada com as especificações MCP mais recentes de modelcontextprotocol.io (versão de 2025-06-18)
  - Adicionada a analogia oficial do USB-C para ligações normalizadas entre aplicações de IA
  - Atualizada a secção de arquitetura com o design oficial de duas camadas (Camada de dados + Camada de transporte)
  - Documentação melhorada das primitivas principais com primitivas de servidor (Ferramentas, recursos, prompts) e primitivas de cliente (Amostragem, elicitação, registo)

- **Referências e recursos abrangentes sobre MCP**:
  - Adicionada a ligação **MCP para principiantes** para (https://aka.ms/mcp-for-beginners) 
  - Documentação e especificações oficiais do MCP (modelcontextprotocol.io)
  - Recursos de desenvolvimento, incluindo o MCP Inspector e implementações de referência
  - Normas técnicas (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Adicionado - Integração Qualcomm QNN do Module04
- **Nova Secção 7: Suite de otimização Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Guia abrangente com mais de 400 linhas sobre a framework unificada de inferência de IA da Qualcomm
  - Cobertura detalhada da computação heterogénea (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Otimização sensível ao hardware para plataformas Snapdragon, com distribuição inteligente de cargas de trabalho
  - Técnicas avançadas de quantização (INT8, INT16, precisão mista) para implementação em dispositivos móveis
  - Otimização da inferência energeticamente eficiente para dispositivos alimentados por bateria e aplicações em tempo real
  - Guia de instalação completo com configuração do QNN SDK e do ambiente
  - Exemplos práticos: conversão de PyTorch para QNN, otimização de vários backends, geração de binários de contexto
  - Padrões de utilização avançados: configuração personalizada de backend, quantização dinâmica, criação de perfis de desempenho
  - Secção abrangente de resolução de problemas e recursos da comunidade

- **Estrutura do Module04 melhorada**:
  - README.md atualizado para incluir 7 secções progressivas (eram 6)
  - Qualcomm QNN adicionado à tabela de referências de desempenho (melhoria de velocidade de 5 a 15 vezes, redução da memória de 50 a 80%)
  - Resultados de aprendizagem abrangentes para implementação de IA móvel e otimização energética

### Alterado - Atualizações da documentação do Module04
- **Documentação do Microsoft Olive melhorada** (`Module04/03.MicrosoftOlive.md`):
  - Adicionada uma secção abrangente «Repositório de receitas do Olive», que abrange mais de 100 receitas de otimização pré-criadas
  - Cobertura detalhada das famílias de modelos suportadas (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Exemplos práticos de personalização de receitas e contribuições da comunidade
  - Melhorado com referências de desempenho e orientações de integração

- **Reordenação de secções no Module04**:
  - Apple MLX movido para a Secção 5 (era a Secção 6)
  - Síntese do fluxo de trabalho movida para a Secção 6 (era a Secção 7)  
  - Qualcomm QNN colocado na Secção 7 (especializado em dispositivos móveis/foco na periferia)
  - Todas as referências a ficheiros e ligações de navegação foram atualizadas em conformidade

### Corrigido - Validação dos exemplos do Workshop
- **chat_bootstrapValidação e reparação de .py**:
  - Corrigida uma instrução de importação danificada (`util.util.workshop_utils` → `util.workshop_utils`)
  - Criado o `__init__.py` em falta no pacote util para a resolução correta de módulos Python
  - Dependências necessárias instaladas (openai, foundry-local-sdk) no ambiente conda
  - Execução dos exemplos validada com êxito, tanto com prompts predefinidos como personalizados
  - Integração com o serviço Foundry Local e carregamento de modelos confirmados (phi-4-mini com otimização CUDA)

### Documentação - Atualizações abrangentes dos guias
- **Reestruturação completa do README.md do Module04**:
  - Qualcomm QNN adicionado como framework de otimização principal, a par de OpenVINO, Olive e MLX
  - Resultados de aprendizagem dos capítulos atualizados para incluir a implementação de IA móvel e a otimização energética
  - Tabela de comparação do desempenho melhorada com métricas QNN e casos de utilização móvel/na periferia
  - Progressão lógica mantida, das soluções empresariais às otimizações específicas de plataforma

- **Referências cruzadas e navegação**:
  - Todas as ligações internas e referências a ficheiros atualizadas para a nova numeração das secções
  - Descrição da síntese do fluxo de trabalho melhorada para incluir ambientes móveis, de computador e cloud
  - Adicionadas ligações abrangentes para o ecossistema de programadores da Qualcomm

## 2025-10-08

### Adicionado - Atualização abrangente do Workshop
- **Reescrita completa do README.md do Workshop**:
  - Adicionada uma introdução abrangente que explica a proposta de valor da IA na periferia (privacidade, desempenho, custo)
  - Criados 6 objetivos de aprendizagem fundamentais com competências detalhadas
  - Adicionada uma tabela de resultados de aprendizagem com entregáveis e matriz de competências
  - Incluída uma secção sobre competências relevantes para o mercado de trabalho
  - Adicionado um guia de início rápido com pré-requisitos e configuração em 3 passos
  - Criadas tabelas de recursos para exemplos Python (8 ficheiros com tempos de execução)
  - Adicionada uma tabela de notebooks Jupyter (8 notebooks com classificações de dificuldade)
  - Criada uma tabela de documentação (7 documentos essenciais com orientações «Quando utilizar»)
  - Adicionadas recomendações de percursos de aprendizagem para diferentes níveis de competências

- **Infraestrutura de validação e testes do Workshop**:
  - Criado o `scripts/validate_samples.py` - Ferramenta de validação abrangente de sintaxe, importações e boas práticas
  - Criado o `scripts/test_samples.py` - Executor de testes básicos para todos os exemplos Python
  - Adicionada documentação de validação a `scripts/README.md`

- **Documentação abrangente**:
  - Criado o `SAMPLES_UPDATE_SUMMARY.md` - Guia detalhado com mais de 400 linhas, que abrange todas as melhorias
  - Criado o `UPDATE_COMPLETE.md` - Resumo executivo da conclusão da atualização
  - Criado o `QUICK_REFERENCE.md` - Guia de referência rápida do Workshop

### Alterado - Modernização dos exemplos Python do Workshop
- **Todos os 8 exemplos Python atualizados com boas práticas**:
  - Tratamento de erros melhorado com blocos try-except em torno de todas as operações de E/S/de E/S
  - Adicionadas anotações de tipo e docstrings abrangentes
  - Implementado um padrão uniforme de [INFO]/[ERROR]/[RESULT] registo
  - Importações opcionais protegidas com sugestões de instalação
  - Melhorado o feedback para o utilizador em todos os exemplos

- **session01/chat_bootstrap.py**:
  - Inicialização do cliente melhorada com mensagens de erro abrangentes
  - Tratamento de erros de transmissão melhorado com validação de blocos
  - Tratamento de exceções melhorado para situações de indisponibilidade do serviço

- **session02/rag_pipeline.py**:
  - Adicionadas proteções de importação para sentence-transformers, com sugestões de instalação
  - Tratamento de erros melhorado nas operações de incorporação e geração
  - Formatação da saída melhorada com resultados estruturados

- **session02/rag_eval_ragas.py**:
  - Importações opcionais protegidas (ragas, datasets) com mensagens de erro intuitivas
  - Adicionado tratamento de erros para as métricas de avaliação
  - Formatação da saída melhorada para os resultados da avaliação

- **session03/benchmark_oss_models.py**:
  - Implementada degradação elegante (continua perante falhas do modelo)
  - Adicionados relatórios detalhados de progresso e tratamento de erros por modelo
  - Cálculo de estatísticas melhorado com recuperação abrangente de erros

- **session04/model_compare.py**:
  - Adicionadas anotações de tipo (tipos de retorno Tuple)
  - Formatação da saída melhorada com resultados JSON estruturados
  - Implementado tratamento de erros por modelo, com recuperação

- **session05/agents_orchestrator.py**:
  - Melhorado Agent.act() com docstrings abrangentes
  - Adicionado tratamento de erros do pipeline com registo etapa a etapa
  - Gestão da memória e acompanhamento do estado melhorados

- **session06/models_router.py**:
  - Documentação das funções melhorada para todos os componentes de encaminhamento
  - Adicionado registo detalhado na função() route
  - Saída dos testes melhorada com resultados estruturados

- **session06/models_pipeline.py**:
  - Adicionado tratamento de erros ao chat() função auxiliar
  - Pipeline melhorado() com registo de etapas e relatórios de progresso
  - Função principal melhorada() com recuperação abrangente de erros

### Documentação - Melhoria da documentação do Workshop
- README.md principal atualizado com uma secção do Workshop que destaca o percurso de aprendizagem prática
- Melhorado o STUDY_GUIDE.md com uma secção abrangente sobre o Workshop, incluindo:
  - Objetivos de aprendizagem e áreas de estudo prioritárias
  - Perguntas de autoavaliação
  - Exercícios práticos com estimativas de tempo
  - Distribuição do tempo para estudo intensivo e a tempo parcial
  - Workshop adicionado ao modelo de acompanhamento do progresso
- Guia de distribuição do tempo atualizado de 20 para 30 horas (incluindo o Workshop)
- Adicionadas ao README descrições dos exemplos do Workshop e resultados de aprendizagem

### Corrigido
- Resolvidos padrões inconsistentes de tratamento de erros nos exemplos do Workshop
- Corrigidos erros de importação de dependências opcionais com as proteções adequadas
- Corrigidas anotações de tipo em falta em funções críticas
- Corrigido o feedback insuficiente para o utilizador em situações de erro
- Corrigidos problemas de validação com uma infraestrutura abrangente de testes

---

## 2025-09-23

### Alterações - Modernização principal do Módulo 08
- **Alinhamento abrangente com os padrões do repositório Microsoft Foundry-Local**
  - Atualizados todos os exemplos de código para utilizarem o moderno `FoundryLocalManager` e a integração do SDK do OpenAI
  - Substituídas as chamadas manuais obsoletas a `requests` por utilização adequada do SDK
  - Alinhados os padrões de implementação com a documentação e os exemplos oficiais da Microsoft

- **Modernização de 05.AIPoweredAgents.md**:
  - Atualizada a orquestração multiagente para utilizar padrões modernos do SDK
  - Implementação do coordenador melhorada com funcionalidades avançadas (ciclos de feedback, monitorização do desempenho)
  - Adicionada gestão abrangente de erros e verificação do estado de funcionamento do serviço
  - Integradas referências adequadas aos exemplos locais (`samples/05/multi_agent_orchestration.ipynb`)
  - Atualizados os exemplos de chamadas a funções para utilizarem o moderno `tools` parâmetro em vez do obsoleto `functions`
  - Adicionados padrões prontos para produção, com monitorização e registo de estatísticas

- **06.ModelsAsTools.md completamente reescrito**:
  - Substituído o registo básico de ferramentas por uma implementação inteligente de encaminhador de modelos
  - Adicionada seleção de modelos baseada em palavras-chave para diferentes tipos de tarefas (geral, raciocínio, código, criatividade)
  - Integrada configuração baseada no ambiente, com atribuição flexível de modelos
  - Melhorado com monitorização abrangente do estado de funcionamento do serviço e gestão de erros
  - Adicionados padrões de implementação em produção, com monitorização de pedidos e acompanhamento do desempenho
  - Alinhado com a implementação local em `samples/06/router.py` e `samples/06/model_router.ipynb`

- **Melhorias na estrutura da documentação**:
  - Adicionadas secções de visão geral que destacam a modernização e o alinhamento com o SDK
  - Melhorada com emojis e formatação mais clara para facilitar a leitura
  - Adicionadas referências adequadas a ficheiros de exemplos locais ao longo da documentação
  - Incluídas orientações e práticas recomendadas para implementações prontas para produção

### Adicionado
- Secções de visão geral abrangentes nos ficheiros do Módulo 08, destacando a integração com o SDK moderno
- Destaques da arquitetura que apresentam funcionalidades avançadas (sistemas multiagente, encaminhamento inteligente)
- Referências diretas a implementações de exemplos locais para facilitar a experimentação prática
- Orientações para implementação em produção com padrões de monitorização e gestão de erros
- Exemplos interativos de blocos de notas Jupyter com funcionalidades avançadas e testes de desempenho

### Corrigidos
- Desalinhamentos entre a documentação e as implementações reais dos exemplos
- Padrões de utilização do SDK desatualizados em todo o Módulo 08
- Referências em falta à abrangente biblioteca local de exemplos
- Abordagens de implementação inconsistentes entre diferentes secções

---

## 2025-09-18

### Adicionado
- Módulo 08: Microsoft Foundry Local – Kit de ferramentas completo para programadores
  - Seis sessões: configuração, integração com Azure AI Foundry, modelos de código aberto, demonstrações de ponta, agentes e modelos como ferramentas
  - Exemplos executáveis em `Module08/samples/01`–`06` com instruções para Windows cmd
    - `01` Conversa rápida por REST (`chat_quickstart.py`)
    - `02` Guia de introdução rápido ao SDK com OpenAI/Compatibilidade com Foundry Local e Azure OpenAI (`sdk_quickstart.py`)
    - `03` Listagem e testes de desempenho através da CLI (`list_and_bench.cmd`)
    - `04` Demonstração com Chainlit (`app.py`)
    - `05` Orquestração multiagente (`python -m samples.05.agents.coordinator`)
    - `06` Encaminhador de modelos como ferramentas (`router.py`)
- Adicionado suporte para Azure OpenAI no exemplo do SDK da Sessão 2, com configuração através de variável de ambiente
- `.vscode/settings.json` para apontar para `Module08/.venv` e melhorar a resolução da análise de Python
- `.env` com `PYTHONPATH` sugestão para o VS Code/compatibilidade com Pylance

### Alterado
- Modelo predefinido atualizado para `phi-4-mini` em toda a documentação e nos exemplos do Módulo 08; removidas as restantes `phi-3.5` menções no Módulo 08
- Encaminhador (`Module08/samples/06/router.py`) melhorias:
  - Descoberta de pontos finais através de `foundry service status` com análise por expressões regulares
  - `/v1/models` verificação do estado de funcionamento no arranque
  - Registo de modelos configurável através de variáveis de ambiente (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Requisitos atualizados: `Module08/requirements.txt` agora inclui `openai` (juntamente com `requests`, `chainlit`)
- Clarificadas as orientações para o exemplo Chainlit e adicionada resolução de problemas; resolução de importações através das definições da área de trabalho

### Corrigidos
- Resolvidos os problemas de importação:
  - O encaminhador já não depende de um módulo `utils` inexistente; as funções foram incorporadas diretamente
  - O coordenador utiliza uma importação relativa (`from .specialists import ...`) e é executado através do caminho do módulo
  - VS Code/Configuração do Pylance para resolver `chainlit` e importações de pacotes
- Corrigido um pequeno erro tipográfico em `STUDY_GUIDE.md` e adicionada cobertura do Módulo 08

### Removidos
- Eliminado o ficheiro não utilizado `Module08/infra/obs.py` e removido o diretório vazio `infra/` ; os padrões de observabilidade foram mantidos como opcionais na documentação

### Movidos
- Consolidadas as demonstrações do Módulo 08 em `Module08/samples` com pastas numeradas por sessão
  - Aplicação Chainlit movida para `samples/04`
  - Agentes movidos para `samples/05` e adicionados ficheiros `__init__.py` para resolução de pacotes

### Documentação
- Documentação das sessões do Módulo 08 e todos os ficheiros README dos exemplos enriquecidos com referências do Microsoft Learn e de fornecedores de confiança
- `Module08/README.md` atualizado com uma visão geral dos exemplos, configuração do encaminhador e sugestões de validação
- `Module07/README.md` Secção do Windows Foundry Local validada com base na documentação do Learn
- `STUDY_GUIDE.md` atualizado:
  - Adicionado o Módulo 08 à visão geral, aos calendários e ao registo de progresso
  - Adicionada uma secção de referências abrangente (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Histórico (resumo)
- Arquitetura do curso e módulos definidos (Módulos 01–07)
- Modernização iterativa do conteúdo, normalização da formatação e adição de estudos de caso
- Cobertura alargada das estruturas de otimização (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Não lançados / Lista de pendências (propostas)
- Testes rápidos opcionais por exemplo para validar a disponibilidade do Foundry Local
- Rever as traduções para alinhar as referências aos modelos (por exemplo, `phi-4-mini`) quando adequado
- Adicionar uma configuração pyright mínima caso as equipas prefiram rigor estrito em toda a área de trabalho

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->