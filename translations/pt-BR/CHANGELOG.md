# Registro de alterações

Todas as mudanças significativas no EdgeAI for Beginners estão documentadas aqui. Este projeto usa entradas organizadas por data e o estilo Keep a Changelog (Adicionado, Alterado, Corrigido, Removido, Documentação, Movido).

## 2026-12-13

### Alterado
- Migrados os exemplos de nuvem do Azure do endpoint `2024-08-01-preview` datado para a API v1 do Microsoft Foundry Models, que está disponível ao público em geral, em `/openai/v1/`.
- Atualizado o requisito mínimo do SDK do OpenAI para Python para 3.68.0 nos requisitos do curso e nos exemplos de instalação.
- Documentado que o Foundry Local é um produto GA, enquanto seu pacote atual do SDK Python permanece Alpha no PyPI e sua CLI permanece em Preview; o curso mantém a versão mais recente do pacote Python, pois não há uma versão GA do SDK Python confirmada.
- Atualizados os requisitos de dependência do Workshop para as versões mais recentes compatíveis com a versão mínima Python 3.11 do curso: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 e Rich 15.0.0. NumPy 2.5 e scikit-learn 1.10 exigem Python 3.12.
- Atualizado o `requests` requisito do Module08 para 2.34.2.
- Migrados o exemplo e o notebook RAGAS da sessão 2 do Workshop das instâncias obsoletas `ragas.metrics` e da chamada `evaluate()` para `ragas.metrics.collections` com `llm_factory`.
- Atualizados os exemplos de LangChain e Semantic Kernel do exemplo 10 do Module08 para LangChain 1.x `create_agent` e os argumentos de palavra-chave `async_client` do `kernel.invoke` Semantic Kernel, além de elevar os requisitos mínimos correspondentes.

### Removido
- Removido o backport obsoleto do `asyncio` PyPI dos exemplos 09 e 10 do Module08; `asyncio` vem com o Python.
- Removida a dependência `langchain-community` não utilizada do exemplo 10 do Module08.

## 2026-12-12

### Alterado
- Atualizados os exemplos da CLI do Foundry Local para usar os comandos atuais de `foundry run`, `foundry server`e de/cache de modelos.
- Esclarecido que o Foundry Local atribui uma porta dinâmica e que os exemplos devem usar o endpoint mostrado por `foundry server status`.
- Removidas alegações não comprovadas sobre a duração total do curso e o desempenho do Phi Silica.
- Atualizadas as orientações sobre Gemma e Qwen para diferenciar os pesos de modelos disponíveis dos termos de licença e fazer referência aos cartões de modelo atuais.

### Corrigido
- Corrigida a correspondência de importações no script de validação do Workshop e um erro de sintaxe do Python.
- Atualizado o executor de testes rápidos do Workshop para executar exemplos como módulos e usar os comandos atuais de status do Foundry Local.
- Corrigido o linter de CLI do Markdown para permitir comandos `foundry model info`, `download`compatíveis, e `unload` restaurados seus exemplos em inglês e adicionados testes de regressão.
- Atualizada a dependência Chainlit do exemplo de chat do Module08 para uma versão corrigida mais recente.

## 2025-10-30

### Adicionado - Aprimoramento abrangente de agentes de IA do Module06
- **Integração com o Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Seção completa sobre o Microsoft Agent Framework para o desenvolvimento de agentes prontos para produção
  - Padrões detalhados de integração com o Foundry Local para implantação na borda
  - Exemplos de orquestração multiagente com modelos SLM especializados
  - Padrões de implantação empresarial com gerenciamento e monitoramento de recursos
  - Recursos de segurança e conformidade para sistemas de agentes de borda
  - Exemplos de implementação no mundo real (varejo, saúde, atendimento ao cliente)

- **Estratégias de implantação de agentes SLM em produção**:
  - **Foundry Local**: Documentação completa de runtime de IA de borda de nível empresarial, incluindo instalação, configuração e padrões de produção
  - **Ollama**: Implantação aprimorada com foco na comunidade, monitoramento abrangente e gerenciamento de modelos
  - **VLLM**: Mecanismo de inferência de alto desempenho com técnicas avançadas de otimização e recursos empresariais
  - Listas de verificação para implantação em produção e tabelas comparativas para as três plataformas

- **Aprimoramento de frameworks SLM otimizados para a borda**:
  - **ONNX Runtime**: Nova seção abrangente para implantação multiplataforma de agentes SLM
  - Padrões universais de implantação em Windows, Linux, macOS, iOS e Android
  - Opções de aceleração de hardware (CPU, GPU, NPU) com detecção automática
  - Recursos prontos para produção e otimizações específicas para agentes
  - Exemplos completos de implementação com integração ao Microsoft Agent Framework

- **Referências e leituras complementares**:
  - Biblioteca abrangente de recursos com mais de 100 fontes confiáveis
  - Artigos de pesquisa fundamentais sobre agentes de IA e Small Language Models
  - Documentação oficial de todos os principais frameworks e ferramentas
  - Relatórios do setor, análises de mercado e benchmarks técnicos
  - Recursos educacionais, conferências e fóruns da comunidade
  - Padrões, especificações e frameworks de conformidade

### Alterado - Modernização do conteúdo do Module06
- **Objetivos de aprendizagem aprimorados**: Adicionadas competências no Microsoft Agent Framework e recursos de implantação na borda
- **Foco em produção**: Orientações conceituais substituídas por orientações prontas para implementação, com exemplos de produção
- **Exemplos de código**: Todos os exemplos atualizados para usar padrões modernos de SDK e boas práticas
- **Padrões de arquitetura**: Adicionadas arquiteturas hierárquicas de agentes e coordenação entre a borda e a nuvem
- **Otimização de desempenho**: Aprimorada com recomendações de gerenciamento de recursos e escalabilidade automática

### Documentação - Aprimoramento da estrutura do Module06
- **Cobertura abrangente do Agent Framework**: Dos conceitos básicos à implantação empresarial
- **Estratégias de implantação em produção**: Guias completos para Foundry Local, Ollama e VLLM
- **Otimização multiplataforma**: Adicionado o ONNX Runtime para implantação universal
- **Biblioteca de recursos**: Referências abrangentes para aprendizado e implementação contínuos

### Adicionado - Atualização da documentação do Model Context Protocol do Module06 (MCP) Atualização da documentação
- **Modernização da introdução ao MCP** (`Module06/03.IntroduceMCP.md`):
  - Atualizada com as especificações mais recentes do MCP de modelcontextprotocol.io (versão de 2025-06-18)
  - Adicionada a analogia oficial do USB-C para conexões padronizadas de aplicativos de IA
  - Seção de arquitetura atualizada com o design oficial de duas camadas (Camada de dados + camada de transporte)
  - Documentação aprimorada das primitivas principais, incluindo as primitivas de servidor (Ferramentas, recursos, prompts) e primitivas de cliente (Amostragem, elicitação, registro em log)

- **Referências e recursos abrangentes do MCP**:
  - Adicionado **MCP para iniciantes** link (https://aka.ms/mcp-for-beginners) 
  - Documentação e especificações oficiais do MCP (modelcontextprotocol.io)
  - Recursos de desenvolvimento, incluindo MCP Inspector e implementações de referência
  - Padrões técnicos (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Adicionado - Integração do Qualcomm QNN ao Module04
- **Nova seção 7: conjunto de otimização Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Guia abrangente com mais de 400 linhas sobre o framework unificado de inferência de IA da Qualcomm
  - Cobertura detalhada de computação heterogênea (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Otimização com reconhecimento de hardware para plataformas Snapdragon e distribuição inteligente de cargas de trabalho
  - Técnicas avançadas de quantização (INT8, INT16, precisão mista) para implantação em dispositivos móveis
  - Otimização de inferência com eficiência energética para dispositivos alimentados por bateria e aplicativos em tempo real
  - Guia completo de instalação com configuração do QNN SDK e do ambiente
  - Exemplos práticos: conversão de PyTorch para QNN, otimização multibackend, geração de binários de contexto
  - Padrões avançados de uso: configuração personalizada de backend, quantização dinâmica, criação de perfis de desempenho
  - Seção abrangente de solução de problemas e recursos da comunidade

- **Estrutura do Module04 aprimorada**:
  - README.md atualizado para incluir 7 seções progressivas (eram 6)
  - Qualcomm QNN adicionado à tabela de benchmarks de desempenho (melhoria de velocidade de 5 a 15 vezes, redução de memória de 50 a 80%)
  - Resultados de aprendizagem abrangentes sobre implantação de IA móvel e otimização de energia

### Alterado - Atualizações da documentação do Module04
- **Documentação do Microsoft Olive aprimorada** (`Module04/03.MicrosoftOlive.md`):
  - Adicionada a seção abrangente "Repositório de receitas do Olive", que aborda mais de 100 receitas de otimização pré-criadas
  - Cobertura detalhada das famílias de modelos compatíveis (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Exemplos práticos de personalização de receitas e contribuições da comunidade
  - Aprimorada com benchmarks de desempenho e orientações de integração

- **Reordenação das seções do Module04**:
  - Apple MLX movido para a seção 5 (era a seção 6)
  - Síntese do fluxo de trabalho movida para a seção 6 (era a seção 7)  
  - Qualcomm QNN definido como seção 7 (foco especializado em dispositivos móveis/e na borda)
  - Todas as referências a arquivos e links de navegação foram atualizados de acordo

### Corrigido - Validação de exemplos do Workshop
- **chat_bootstrapValidação e reparo de .py**:
  - Corrigida instrução de importação corrompida (`util.util.workshop_utils` → `util.workshop_utils`)
  - Criado o arquivo `__init__.py` ausente no pacote util para permitir a resolução correta de módulos Python
  - Dependências necessárias instaladas (openai, foundry-local-sdk) no ambiente conda
  - Execução dos exemplos validada com sucesso com prompts padrão e personalizados
  - Integração com o serviço Foundry Local e carregamento de modelos confirmados (phi-4-mini com otimização CUDA)

### Documentação - Atualizações abrangentes dos guias
- **Reestruturação completa do README.md do Module04**:
  - Qualcomm QNN adicionado como framework de otimização importante, ao lado de OpenVINO, Olive e MLX
  - Resultados de aprendizagem dos capítulos atualizados para incluir implantação de IA móvel e otimização de energia
  - Tabela comparativa de desempenho aprimorada com métricas do QNN e casos de uso móvel/na borda
  - Mantida a progressão lógica das soluções empresariais às otimizações específicas de cada plataforma

- **Referências cruzadas e navegação**:
  - Todos os links internos e as referências a arquivos foram atualizados para a nova numeração das seções
  - Descrição da síntese do fluxo de trabalho aprimorada para incluir ambientes móveis, desktop e de nuvem
  - Adicionados links abrangentes para recursos do ecossistema de desenvolvedores da Qualcomm

## 2025-10-08

### Adicionado - Atualização abrangente do Workshop
- **Reescrita completa do README.md do Workshop**:
  - Adicionada introdução abrangente que explica a proposta de valor da IA de borda (privacidade, desempenho, custo)
  - Criados 6 objetivos principais de aprendizagem com competências detalhadas
  - Adicionada tabela de resultados de aprendizagem com entregáveis e matriz de competências
  - Incluída seção de competências profissionais relevantes para o mercado
  - Adicionado guia de início rápido com pré-requisitos e configuração em 3 etapas
  - Criadas tabelas de recursos para exemplos em Python (8 arquivos com tempos de execução)
  - Adicionada tabela de notebooks Jupyter (8 notebooks com níveis de dificuldade)
  - Criada tabela de documentação (7 documentos principais com orientações "Quando usar")
  - Adicionadas recomendações de trilhas de aprendizagem para diferentes níveis de conhecimento

- **Infraestrutura de validação e testes do Workshop**:
  - Criado `scripts/validate_samples.py` - Ferramenta abrangente de validação de sintaxe, importações e boas práticas
  - Criado `scripts/test_samples.py` - Executor de testes rápidos para todos os exemplos Python
  - Documentação de validação adicionada a `scripts/README.md`

- **Documentação abrangente**:
  - Criado `SAMPLES_UPDATE_SUMMARY.md` - Guia detalhado com mais de 400 linhas que aborda todas as melhorias
  - Criado `UPDATE_COMPLETE.md` - Resumo executivo da conclusão da atualização
  - Criado `QUICK_REFERENCE.md` - Cartão de referência rápida do Workshop

### Alterado - Modernização dos exemplos Python do Workshop
- **Todos os 8 exemplos Python atualizados com boas práticas**:
  - Tratamento de erros aprimorado com blocos try-except em todas as operações de E/S/operações
  - Adicionados type hints e docstrings abrangentes
  - Implementado um padrão consistente de [INFO]/[ERROR]/[RESULT] registro em log
  - Importações opcionais protegidas com instruções de instalação
  - Feedback ao usuário aprimorado em todos os exemplos

- **session01/chat_bootstrap.py**:
  - Inicialização do cliente aprimorada com mensagens de erro abrangentes
  - Tratamento de erros de streaming aprimorado com validação de blocos
  - Tratamento de exceções aprimorado para indisponibilidade do serviço

- **session02/rag_pipeline.py**:
  - Adicionadas proteções de importação para sentence-transformers com instruções de instalação
  - Tratamento de erros aprimorado para operações de incorporação e geração
  - Formatação da saída aprimorada com resultados estruturados

- **session02/rag_eval_ragas.py**:
  - Importações opcionais protegidas (ragas, datasets) com mensagens de erro fáceis de entender
  - Adicionado tratamento de erros para métricas de avaliação
  - Formatação da saída aprimorada para resultados de avaliação

- **session03/benchmark_oss_models.py**:
  - Implementada degradação gradual (continua em caso de falhas do modelo)
  - Adicionados relatórios detalhados de progresso e tratamento de erros por modelo
  - Cálculo de estatísticas aprimorado com recuperação abrangente de erros

- **session04/model_compare.py**:
  - Adicionados type hints (Tipos de retorno Tuple)
  - Formatação da saída aprimorada com resultados JSON estruturados
  - Implementado tratamento de erros por modelo com recuperação

- **session05/agents_orchestrator.py**:
  - Agent.act aprimorado() com docstrings abrangentes
  - Adicionado tratamento de erros ao pipeline com registro em log etapa por etapa
  - Gerenciamento de memória e acompanhamento de estado aprimorados

- **session06/models_router.py**:
  - Documentação das funções aprimorada em todos os componentes de roteamento
  - Adicionado registro detalhado em log à função() route
  - Saída dos testes aprimorada com resultados estruturados

- **session06/models_pipeline.py**:
  - Adicionado tratamento de erros à função auxiliar() de chat
  - Pipeline aprimorado() com registro em log das etapas e relatórios de progresso
  - Função principal aprimorada() com recuperação abrangente de erros

### Documentação - Aprimoramento da documentação do Workshop
- README.md principal atualizado com uma seção sobre o Workshop que destaca uma trilha de aprendizagem prática
- Aprimorado STUDY_GUIDE.md com uma seção abrangente sobre o Workshop, incluindo:
  - Objetivos de aprendizagem e áreas de foco do estudo
  - Perguntas de autoavaliação
  - Exercícios práticos com estimativas de tempo
  - Distribuição de tempo para estudo intensivo e em tempo parcial
  - Workshop adicionado ao modelo de acompanhamento do progresso
- Guia de distribuição de tempo atualizado de 20 para 30 horas (incluindo o Workshop)
- Adicionadas ao README descrições dos exemplos do Workshop e dos resultados de aprendizagem

### Corrigido
- Resolvidos padrões inconsistentes de tratamento de erros nos exemplos do Workshop
- Corrigidos erros de importação de dependências opcionais com proteções adequadas
- Corrigida a ausência de type hints em funções essenciais
- Corrigido o feedback insuficiente ao usuário em situações de erro
- Problemas de validação corrigidos com uma infraestrutura abrangente de testes

---

## 2025-09-23

### Alterado – Modernização do Módulo 08
- **Alinhamento abrangente com os padrões do repositório Microsoft Foundry Local**
  - Atualizados todos os exemplos de código para usar o moderno `FoundryLocalManager` e a integração com o SDK da OpenAI
  - Substituídas as chamadas manuais obsoletas `requests` por uso adequado do SDK
  - Padrões de implementação alinhados à documentação e aos exemplos oficiais da Microsoft

- **Modernização de 05.AIPoweredAgents.md**:
  - Orquestração multiagente atualizada para usar padrões modernos do SDK
  - Implementação do coordenador aprimorada com recursos avançados (ciclos de feedback, monitoramento de desempenho)
  - Adicionados tratamento abrangente de erros e verificação da integridade do serviço
  - Referências adequadas a exemplos locais integradas (`samples/05/multi_agent_orchestration.ipynb`)
  - Exemplos de chamada de função atualizados para usar o moderno `tools` parâmetro em vez do obsoleto `functions`
  - Adicionados padrões prontos para produção, com monitoramento e acompanhamento de estatísticas

- **Reescrita completa de 06.ModelsAsTools.md**:
  - Registro básico de ferramentas substituído por uma implementação inteligente de roteador de modelos
  - Adicionada seleção de modelos baseada em palavras-chave para diferentes tipos de tarefas (gerais, raciocínio, código, criatividade)
  - Configuração baseada no ambiente integrada, com atribuição flexível de modelos
  - Aprimorado com monitoramento abrangente da integridade do serviço e tratamento de erros
  - Adicionados padrões de implantação em produção com monitoramento de solicitações e acompanhamento de desempenho
  - Alinhado à implementação local em `samples/06/router.py` e `samples/06/model_router.ipynb`

- **Melhorias na estrutura da documentação**:
  - Adicionadas seções de visão geral destacando a modernização e o alinhamento com o SDK
  - Aprimorado com emojis e formatação melhor para facilitar a leitura
  - Adicionadas referências adequadas a arquivos de exemplos locais ao longo da documentação
  - Incluídas orientações de implementação prontas para produção e práticas recomendadas

### Adicionado
- Seções abrangentes de visão geral nos arquivos do Módulo 08, destacando a integração com SDKs modernos
- Destaques da arquitetura que apresentam recursos avançados (sistemas multiagente, roteamento inteligente)
- Referências diretas a implementações de exemplos locais para aprendizado prático
- Orientações para implantação em produção, com padrões de monitoramento e tratamento de erros
- Exemplos interativos de notebooks Jupyter com recursos avançados e benchmarks

### Corrigidos
- Problemas de alinhamento entre a documentação e as implementações reais dos exemplos
- Padrões desatualizados de uso do SDK em todo o Módulo 08
- Referências ausentes à abrangente biblioteca local de exemplos
- Abordagens de implementação inconsistentes entre diferentes seções

---

## 2025-09-18

### Adicionado
- Módulo 08: Microsoft Foundry Local – Kit de ferramentas completo para desenvolvedores
  - Seis sessões: configuração, integração com Azure AI Foundry, modelos de código aberto, demonstrações de ponta, agentes e modelos como ferramentas
  - Exemplos executáveis em `Module08/samples/01`–`06` com instruções para Windows cmd
    - `01` Chat rápido via REST (`chat_quickstart.py`)
    - `02` Início rápido com SDK e OpenAI/Suporte ao Foundry Local e ao Azure OpenAI (`sdk_quickstart.py`)
    - `03` Listagem e benchmark via CLI (`list_and_bench.cmd`)
    - `04` Demonstração com Chainlit (`app.py`)
    - `05` Orquestração multiagente (`python -m samples.05.agents.coordinator`)
    - `06` Roteador de modelos como ferramentas (`router.py`)
- Suporte ao Azure OpenAI na amostra do SDK da Sessão 2, com configuração por variável de ambiente
- `.vscode/settings.json` para apontar para `Module08/.venv` e melhorar a resolução da análise de Python
- `.env` com `PYTHONPATH` dica para o VS Code/compatibilidade com Pylance

### Alterado
- Modelo padrão atualizado para `phi-4-mini` em toda a documentação e nos exemplos do Módulo 08; removidas as menções restantes a `phi-3.5` no Módulo 08
- Roteador (`Module08/samples/06/router.py`) melhorias:
  - Descoberta de endpoint por meio de `foundry service status` com análise por regex
  - `/v1/models` verificação de integridade na inicialização
  - Registro de modelos configurável por variáveis de ambiente (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Dependências atualizadas: `Module08/requirements.txt` agora inclui `openai` (junto com `requests`, `chainlit`)
- Orientações para o exemplo com Chainlit esclarecidas e solução de problemas adicionada; resolução de importações por meio das configurações do espaço de trabalho

### Corrigido
- Problemas de importação resolvidos:
  - O roteador não depende mais de um módulo `utils` inexistente; as funções foram incorporadas diretamente
  - O coordenador usa importação relativa (`from .specialists import ...`) e é executado pelo caminho do módulo
  - VS Code/Configuração do Pylance para resolver `chainlit` e importações de pacotes
- Pequeno erro de digitação corrigido em `STUDY_GUIDE.md` e cobertura do Módulo 08 adicionada

### Removido
- Excluído o item não utilizado `Module08/infra/obs.py` e removido o diretório `infra/` vazio; padrões de observabilidade mantidos como opcionais na documentação

### Movido
- Demonstrações do Módulo 08 consolidadas em `Module08/samples` com pastas numeradas por sessão
  - Aplicativo Chainlit movido para `samples/04`
  - Agentes movidos para `samples/05` e adicionados arquivos `__init__.py` para resolução de pacotes

### Documentação
- Documentação das sessões do Módulo 08 e todos os READMEs de exemplos enriquecidos com referências do Microsoft Learn e de fornecedores confiáveis
- `Module08/README.md` atualizado com visão geral dos exemplos, configuração do roteador e dicas de validação
- `Module07/README.md` Seção do Foundry Local para Windows validada com base na documentação do Learn
- `STUDY_GUIDE.md` atualizado:
  - Módulo 08 adicionado à visão geral, aos cronogramas e ao acompanhamento do progresso
  - Adicionada seção abrangente de referências (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Histórico (resumo)
- Arquitetura e módulos do curso estabelecidos (Módulos 01–07)
- Modernização iterativa do conteúdo, padronização da formatação e inclusão de estudos de caso
- Cobertura ampliada de frameworks de otimização (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Não lançado / Pendências (propostas)
- Testes de fumaça opcionais por exemplo para validar a disponibilidade do Foundry Local
- Revisar as traduções para alinhar as referências aos modelos (por exemplo, `phi-4-mini`) quando apropriado
- Adicionar uma configuração mínima do pyright caso as equipes prefiram rigor estrito em todo o espaço de trabalho

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->