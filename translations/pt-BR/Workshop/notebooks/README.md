# Cadernos do Workshop

> **Cadernos Jupyter interativos para aprender Edge AI na prática**
>
> Tutoriais progressivos e no seu próprio ritmo, que vão de conclusões básicas de chat a sistemas multiagentes avançados usando Microsoft Foundry Local e modelos de linguagem pequenos.

---

## 📖 Introdução

Boas-vindas à coleção de **Cadernos do Workshop EdgeAI para Iniciantes** . Estes cadernos Jupyter interativos oferecem uma experiência prática de aprendizado, na qual você escreverá, executará e experimentará código de Edge AI em tempo real.

### Por que usar cadernos Jupyter?

Ao contrário dos tutoriais tradicionais, estes cadernos oferecem:

- **Aprendizado interativo**: Execute células de código e veja os resultados imediatamente
- **Experimentação**: Modifique parâmetros e observe as mudanças em tempo real
- **Documentação**: Explicações integradas e células Markdown orientam você pelos conceitos
- **Reprodutibilidade**: Exemplos completos e funcionais que você pode consultar e reutilizar
- **Visualização**: Veja métricas de desempenho, embeddings e resultados diretamente no caderno

### O que torna estes cadernos especiais?

Cada caderno foi elaborado seguindo **as práticas recomendadas para produção**:

✅ **Tratamento abrangente de erros** — Degradação gradual e mensagens de erro informativas  
✅ **Dicas de tipo e documentação** — Assinaturas de funções e docstrings claras  
✅ **Monitoramento de desempenho** — Acompanhamento do uso de tokens e medições de latência  
✅ **Design modular** — Padrões reutilizáveis que você pode adaptar aos seus projetos  
✅ **Complexidade progressiva** — Avança sistematicamente com base nas sessões anteriores

---

## 🎯 Objetivos de aprendizado

### Habilidades essenciais que você desenvolverá

Ao trabalhar com estes cadernos, você dominará:

1. **Gerenciamento de serviços locais de IA**
   - Configurar e gerenciar serviços do Microsoft Foundry Local
   - Selecionar e carregar modelos adequados ao seu hardware
   - Monitorar o uso de recursos e otimizar o desempenho
   - Lidar com a descoberta de serviços e verificações de integridade

2. **Desenvolvimento de aplicações de IA**
   - Implementar localmente conclusões de chat compatíveis com OpenAI
   - Criar interfaces de streaming para oferecer uma melhor experiência ao usuário
   - Elaborar prompts eficazes para modelos de linguagem pequenos
   - Integrar modelos locais a aplicações

3. **Geração aumentada por recuperação (RAG)**
   - Criar busca semântica com embeddings vetoriais
   - Fundamentar respostas de LLM em documentos específicos de um domínio
   - Avaliar a qualidade de RAG com métricas RAGAS
   - Evoluir do protótipo à produção

4. **Otimização de desempenho**
   - Comparar sistematicamente vários modelos
   - Medir latência, throughput e tempo até o primeiro token
   - Comparar modelos de linguagem pequenos e grandes
   - Selecionar modelos ideais com base no desempenho/e nos compromissos de qualidade

5. **Orquestração multiagente**
   - Projetar agentes especializados para diferentes tarefas
   - Implementar memória de agente e gerenciamento de contexto
   - Coordenar vários agentes em fluxos de trabalho complexos
   - Criar padrões de coordenação para colaboração entre agentes

6. **Roteamento inteligente de modelos**
   - Implementar detecção de intenção e correspondência de padrões
   - Encaminhar consultas automaticamente aos modelos adequados
   - Criar pipelines de várias etapas (planejar → executar → refinar)
   - Projetar arquiteturas escaláveis de modelos como ferramentas

---

## 🎓 Resultados de aprendizado

### O que você vai criar

| Caderno | Entregável | Habilidades demonstradas | Dificuldade |
|----------|-------------|---------------------|------------|
| **Sessão 01** | Aplicativo de chat com streaming | Configuração do serviço, conclusões básicas, experiência de usuário com streaming | ⭐ Iniciante |
| **Sessão 02 (RAG)** | Pipeline de RAG com avaliação | Embeddings, busca semântica, métricas de qualidade | ⭐⭐ Intermediário |
| **Sessão 02 (Avaliação)** | Avaliador de qualidade de RAG | Métricas RAGAS, avaliação sistemática | ⭐⭐ Intermediário |
| **Sessão 03** | Comparação de vários modelos | Medição de desempenho, comparação de modelos | ⭐⭐ Intermediário |
| **Sessão 04** | Comparador de modelos pequenos e grandes | Análise de compromissos, estratégias de otimização | ⭐⭐⭐ Avançado |
| **Sessão 05** | Orquestrador multiagente | Design de agentes, memória, coordenação | ⭐⭐⭐ Avançado |
| **Sessão 06 (Roteador)** | Sistema de roteamento inteligente | Detecção de intenção, seleção de modelos | ⭐⭐⭐ Avançado |
| **Sessão 06 (Pipeline)** | Pipeline de várias etapas | Planejar/executar/refinar fluxos de trabalho | ⭐⭐⭐ Avançado |

### Progressão de competências

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Programação do workshop

### 🚀 Workshop de meio período (3,5 horas)

**Ideal para: sessões de treinamento em equipe, hackathons e workshops em conferências**

| Horário | Duração | Sessão | Tópicos | Atividades |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configuração e introdução | Configuração do ambiente, instalação do Foundry Local | Instalar dependências e verificar a configuração |
| **0:30** | 30 min | Sessão 01 | Conclusões básicas de chat, streaming | Executar o caderno, modificar prompts |
| **1:00** | 45 min | Sessão 02 | Pipeline de RAG, embeddings, avaliação | Criar um sistema RAG, testar consultas |
| **1:45** | 15 min | Intervalo | ☕ Café e perguntas | — |
| **2:00** | 30 min | Sessão 03 | Comparação de vários modelos | Comparar 3 ou mais modelos |
| **2:30** | 30 min | Sessão 04 | Compromissos entre modelos pequenos e grandes | Analisar o desempenho/e a qualidade |
| **3:00** | 30 min | Sessões 05–06 | Sistemas multiagentes e roteamento | Explorar padrões avançados |

**Resultado**: Os participantes sairão com 6 aplicações funcionais de Edge AI e padrões de código prontos para produção.

---

### 🎓 Workshop de dia inteiro (6 horas)

**Ideal para: treinamento aprofundado, bootcamps e cursos universitários**

| Horário | Duração | Sessão | Tópicos | Atividades |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configuração e teoria | Configuração do ambiente, fundamentos de Edge AI | Instalar, verificar e discutir casos de uso |
| **0:45** | 45 min | Sessão 01 | Aprofundamento em conclusões de chat | Implementar chat básico e com streaming |
| **1:30** | 30 min | Intervalo | ☕ Café e networking | — |
| **2:00** | 60 min | Sessão 02 (Ambos) | Pipeline de RAG + avaliação RAGAS | Criar um sistema RAG completo |
| **3:00** | 30 min | Laboratório prático 1 | RAG personalizado para seu domínio | Aplicar aos seus próprios documentos |
| **3:30** | 30 min | Almoço | 🍽️ | — |
| **4:00** | 45 min | Sessão 03 | Metodologia de comparação | Comparação sistemática de modelos |
| **4:45** | 45 min | Sessão 04 | Estratégias de otimização | Análise de modelos pequenos e grandes |
| **5:30** | 60 min | Sessões 05–06 | Orquestração avançada | Sistemas multiagentes, roteamento |
| **6:30** | 30 min | Laboratório prático 2 | Criar um sistema de agentes personalizado | Projetar seu próprio orquestrador |

**Resultado**: Compreensão aprofundada dos padrões de Edge AI e 2 projetos personalizados.

---

### 📚 Aprendizado no próprio ritmo (2 semanas)

**Ideal para: estudantes independentes, cursos online e estudo autodidata**

#### Semana 1: Fundamentos (6 horas)

| Dia | Foco | Duração | Cadernos | Tarefa de casa |
|-----|-------|----------|-----------|----------|
| **Seg** | Configuração e conceitos básicos | 1,5 h | Sessão 01 | Modificar prompts, testar streaming |
| **Qua** | Fundamentos de RAG | 2 h | Sessão 02 (ambos) | Adicionar seus próprios documentos |
| **Sex** | Comparação | 1,5 h | Sessão 03 | Comparar modelos adicionais |
| **Sáb** | Revisão e prática | 1 h | Toda a semana 1 | Concluir exercícios, depurar |

#### Semana 2: Avançado (5 horas)

| Dia | Foco | Duração | Cadernos | Tarefa de casa |
|-----|-------|----------|-----------|----------|
| **Seg** | Otimização | 1,5 h | Sessão 04 | Documentar os compromissos |
| **Qua** | Sistemas multiagentes | 2 h | Sessão 05 | Projetar agentes personalizados |
| **Sex** | Roteamento inteligente | 1,5 h | Sessão 06 (ambos) | Criar a lógica de roteamento |
| **Sáb** | Projeto final | 2 h | Integração | Combinar vários padrões |

**Resultado**: Domínio dos padrões de Edge AI e um projeto para o portfólio.

---

## 📔 Descrições dos cadernos

### 📘 Sessão 01: Inicialização do chat
**Arquivo**: `session01_chat_bootstrap.ipynb`  
**Duração**: 20 a 30 minutos  
**Pré-requisitos**: Nenhum  
**Dificuldade**: ⭐ Iniciante

**O que você aprenderá**:
- Instalar e configurar o SDK Python do Foundry Local
- Usar `FoundryLocalManager` para descoberta automática de serviços
- Implementar conclusões básicas de chat com uma API compatível com OpenAI
- Criar respostas em streaming para oferecer uma melhor experiência ao usuário
- Lidar com erros e indisponibilidade de serviços de forma elegante

**Conceitos principais**: Gerenciamento de serviços, conclusões de chat, streaming, tratamento de erros

**O que você vai criar**: Aplicativo de chat interativo com suporte a streaming

---

### 📗 Sessão 02: Pipeline de RAG
**Arquivo**: `session02_rag_pipeline.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Sessão 01  
**Dificuldade**: ⭐⭐ Intermediário

**O que você aprenderá**:
- Implementar geração aumentada por recuperação (RAG) padrão
- Criar embeddings vetoriais com sentence-transformers
- Criar busca semântica com similaridade do cosseno
- Fundamentar respostas de LLM em documentos do domínio
- Lidar com dependências opcionais usando proteções de importação

**Conceitos principais**: Arquitetura RAG, embeddings, busca semântica, similaridade vetorial

**O que você vai criar**: Sistema de perguntas e respostas fundamentado em documentos

---

### 📗 Sessão 02: Avaliação de RAG com RAGAS
**Arquivo**: `session02_rag_eval_ragas.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Pipeline de RAG da sessão 02  
**Dificuldade**: ⭐⭐ Intermediário

**O que você aprenderá**:
- Avaliar a qualidade de RAG com métricas padrão do setor
- Medir a relevância do contexto, a relevância da resposta e a fidelidade
- Usar a estrutura RAGAS para avaliação sistemática
- Identificar e corrigir problemas de qualidade de RAG
- Criar conjuntos de dados de avaliação para seu domínio

**Conceitos principais**: Avaliação de RAG, métricas RAGAS, medição de qualidade, testes sistemáticos

**O que você vai criar**: Estrutura de avaliação da qualidade de RAG

---

### 📙 Sessão 03: Comparação de modelos OSS
**Arquivo**: `session03_benchmark_oss_models.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Sessão 01  
**Dificuldade**: ⭐⭐ Intermediário

**O que você aprenderá**:
- Comparar sistematicamente vários modelos
- Medir latência, throughput e tempo até o primeiro token
- Implementar degradação gradual para falhas de modelos
- Comparar o desempenho entre famílias de modelos
- Visualizar e analisar resultados das comparações

**Conceitos principais**: Comparação de desempenho, medição de latência, comparação de modelos, análise estatística

**O que você vai criar**: Conjunto de ferramentas para comparar vários modelos

---

### 📙 Sessão 04: Comparação de modelos (Modelos pequenos e grandes)
**Arquivo**: `session04_model_compare.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Sessões 01 e 03  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que você aprenderá**:
- Comparar modelos de linguagem pequenos e grandes
- Analisar os compromissos entre desempenho e qualidade
- Medir métricas de adequação à execução na borda
- Selecionar modelos ideais para as restrições de implantação
- Documentar critérios de decisão para seleção de modelos

**Conceitos principais**: Seleção de modelos, análise de compromissos, estratégias de otimização, planejamento de implantação

**O que você vai criar**: Estrutura de comparação de modelos pequenos e grandes

---

### 📕 Sessão 05: Orquestrador multiagente
**Arquivo**: `session05_agents_orchestrator.ipynb`  
**Duração**: 45 a 60 minutos  
**Pré-requisitos**: Sessões 01 e 02  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que você aprenderá**:
- Projetar agentes especializados para diferentes tarefas
- Implementar memória de agente e gerenciamento de contexto
- Criar padrões de coordenação para colaboração entre agentes
- Lidar com a comunicação e as transferências entre agentes
- Monitorar o desempenho de sistemas multiagentes

**Conceitos principais**: Arquitetura de agentes, padrões de coordenação, gerenciamento de memória, orquestração de agentes

**O que você vai criar**: Sistema multiagente com coordenador e especialistas

---

### 📕 Sessão 06: Roteador de modelos
**Arquivo**: `session06_models_router.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Sessões 01 e 03  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que você aprenderá**:
- Implementar detecção de intenção e correspondência de padrões
- Criar roteamento de modelos baseado em palavras-chave
- Encaminhar consultas automaticamente aos modelos adequados
- Configurar registros de vários modelos
- Monitorar decisões de roteamento e desempenho

**Conceitos principais**: Detecção de intenção, roteamento de modelos, correspondência de padrões, seleção inteligente

**O que você vai criar**: Sistema de roteamento inteligente de modelos

---

### 📕 Sessão 06: Pipeline de várias etapas
**Arquivo**: `session06_models_pipeline.ipynb`  
**Duração**: 30 a 45 minutos  
**Pré-requisitos**: Sessões 01 e 06 — Roteador  
**Dificuldade**: ⭐⭐⭐ Avançado

**O que você aprenderá**:
- Criar pipelines de IA com várias etapas (planejar → executar → refinar)
- Integrar o roteador para selecionar modelos de forma inteligente
- Implementar tratamento e recuperação de erros no pipeline
- Monitorar o desempenho e as etapas do pipeline
- Projetar arquiteturas escaláveis de modelos como ferramentas

**Conceitos principais**: Arquitetura de pipeline, processamento em várias etapas, recuperação de erros, padrões de escalabilidade

**O que você vai criar**: Pipeline inteligente de várias etapas com roteamento

---

## 🚀 Como começar

### Pré-requisitos

**Requisitos do sistema**:
- **SO**: Windows 10/11, macOS 11+ ou Linux (Ubuntu 20.04+)
- **RAM**: 8 GB no mínimo, 16 GB ou mais recomendados
- **Armazenamento**: 10 GB ou mais de espaço livre para os modelos
- **Hardware**: CPU com AVX2; GPU (CUDA, Qualcomm NPU) opcional

**Requisitos de software**:
- **Python 3.11+** com pip
- **Jupyter Notebook** ou **VS Code** com a extensão Jupyter
- **Microsoft Foundry Local** instalado e configurado
- **Git** (para clonar o repositório)

### Etapas de instalação

#### 1. Instalar o Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificar a instalação**:
```bash
foundry --version
```

#### 2. Configurar o ambiente Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Iniciar o Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Iniciar o Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verificação rápida

Execute isto em uma célula Python para verificar a configuração:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Resultado esperado**: Uma resposta de saudação do modelo local.

---

## 📝 Boas práticas para o workshop

### Para instrutores

**Antes do workshop**:
- ✅ Envie as instruções de instalação com uma semana de antecedência
- ✅ Teste todos os notebooks no hardware de destino
- ✅ Prepare um guia de solução de problemas comuns
- ✅ Tenha modelos de backup prontos (phi-3.5-mini caso o phi-4-mini não funcione)
- ✅ Configure um canal de bate-papo compartilhado para dúvidas

**Durante o workshop**:
- ✅ Comece com uma verificação rápida do ambiente (5 minutos)
- ✅ Compartilhe imediatamente os recursos para solução de problemas
- ✅ Incentive a experimentação e as modificações
- ✅ Planeje os intervalos estrategicamente (a cada 2 sessões)
- ✅ Tenha assistentes de ensino disponíveis para ajudar individualmente

**Após o workshop**:
- ✅ Compartilhe os notebooks completos e funcionais, com as soluções
- ✅ Forneça links para recursos adicionais
- ✅ Crie uma pesquisa de feedback para aprimoramento
- ✅ Ofereça horários de atendimento para dúvidas posteriores

### Para participantes

**Aproveite ao máximo seu aprendizado**:
- ✅ Conclua a configuração antes do início do workshop
- ✅ Execute cada célula de código você mesmo (não apenas leia)
- ✅ Experimente diferentes parâmetros e prompts
- ✅ Anote descobertas e possíveis problemas
- ✅ Faça perguntas quando tiver dificuldades (outras pessoas provavelmente têm a mesma dúvida)

**Erros comuns a evitar**:
- ❌ Pular a ordem de execução das células (execute em sequência)
- ❌ Não ler as mensagens de erro com atenção
- ❌ Avançar com pressa sem entender
- ❌ Ignorar as explicações em Markdown
- ❌ Não salvar os notebooks modificados

**Dicas para depuração**:
1. **Serviço não está em execução**: Verifique `foundry server status`
2. **Erros de importação**: Verifique se o ambiente virtual está ativado
3. **Modelo não encontrado**: Execute `foundry model list` para listar os modelos carregados
4. **Desempenho lento**: Verifique o uso da RAM e feche outros aplicativos
5. **Resultados inesperados**: Reinicie o kernel e execute todas as células desde o início

---

## 🔗 Recursos adicionais

### Materiais do workshop

- **[Guia principal do workshop](../Readme.md)** - Visão geral, objetivos de aprendizagem e resultados profissionais
- **[Exemplos em Python](../../../../Workshop/samples)** - Scripts Python correspondentes a cada sessão
- **[Guias das sessões](../../../../Workshop)** - Guias detalhados em Markdown (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Utilitários de validação e teste
- **[Solução de problemas](./TROUBLESHOOTING.md)** - Problemas comuns e soluções
- **[Início rápido](./quickstart.md)** - Guia rápido para começar

### Documentação

- **[Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentação oficial da Microsoft
- **[SDK do OpenAI para Python](https://github.com/openai/openai-python)** - Referência do SDK do OpenAI
- **[Sentence Transformers](https://www.sbert.net/)** - Documentação dos modelos de embeddings
- **[Framework RAGAS](https://docs.ragas.io/)** - Métricas de avaliação de RAG

### Comunidade

- **[Discussões no GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Faça perguntas e compartilhe projetos
- **[Discord do Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Suporte da comunidade em tempo real
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Perguntas e respostas técnicas

---

## 🎯 Recomendações de trilhas de aprendizagem

### Trilha para iniciantes (Comece aqui)

1. **Sessão 01** - Inicialização do chat
2. **Sessão 02** - Pipeline de RAG
3. **Sessão 03** - Avaliação comparativa de modelos

**Duração**: ~2 horas | **Foco**: Padrões fundamentais

---

### Trilha intermediária

1. Conclua a trilha para iniciantes
2. **Sessão 02** - Avaliação de RAG
3. **Sessão 04** - Comparação de modelos

**Duração**: ~4 horas | **Foco**: Qualidade e otimização

---

### Trilha avançada (Workshop completo)

1. Conclua a trilha intermediária
2. **Sessão 05** - Orquestrador multiagente
3. **Sessão 06** - Roteador de modelos
4. **Sessão 06** - Pipeline de várias etapas

**Duração**: ~6 horas | **Foco**: Padrões de produção

---

### Trilha de projeto personalizado

1. Conclua a trilha para iniciantes (Sessões 01-03)
2. Escolha UMA sessão avançada com base no seu objetivo:
   - **Criar um aplicativo de RAG?** → Avaliação na Sessão 02
   - **Otimizar o desempenho?** → Comparação na Sessão 04
   - **Fluxos de trabalho complexos?** → Orquestrador da Sessão 05
   - **Arquitetura escalável?** → Roteador + Pipeline da Sessão 06

**Duração**: ~3 horas | **Foco**: Habilidades específicas do projeto

---

## 📊 Métricas de sucesso

Acompanhe seu progresso com estes marcos:

- [ ] **Configuração concluída** - Foundry Local em execução, todas as dependências instaladas
- [ ] **Primeiro chat** - Sessão 01 concluída, chat em streaming funcionando
- [ ] **RAG criado** - Sessão 02 concluída, sistema de perguntas e respostas sobre documentos funcionando
- [ ] **Modelos avaliados** - Sessão 03 concluída, dados de desempenho coletados
- [ ] **Compensações analisadas** - Sessão 04 concluída, critérios de seleção de modelos documentados
- [ ] **Agentes orquestrados** - Sessão 05 concluída, sistema multiagente funcionando
- [ ] **Roteamento implementado** - Sessão 06 concluída, seleção inteligente de modelos funcionando
- [ ] **Projeto personalizado** - Padrões do workshop aplicados ao seu próprio caso de uso

---

## 🤝 Como contribuir

Encontrou um problema ou tem uma sugestão? Contribuições são bem-vindas!

- **Relatar problemas**: [Problemas do GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Sugerir melhorias**: [Discussões no GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Enviar PRs**: Siga [Diretrizes de contribuição](../../AGENTS.md)

---

## 📄 Licença

Este workshop faz parte do repositório [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners) e está licenciado sob a [Licença MIT](../../../../LICENSE).

---

**Pronto para criar aplicativos de Edge AI prontos para produção?**  
**Comece com [Sessão 01: Inicialização do chat](./session01_chat_bootstrap.ipynb) →**

---

*Última atualização: 8 de outubro de 2025 | Versão do workshop: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->