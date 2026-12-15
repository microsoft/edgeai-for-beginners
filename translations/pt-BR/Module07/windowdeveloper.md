# Guia de desenvolvimento de IA de borda no Windows

## Introdução

Boas-vindas ao desenvolvimento de IA de borda no Windows — seu guia completo para criar aplicativos inteligentes que aproveitam o poder da IA no dispositivo usando a plataforma Windows AI Foundry da Microsoft. Este guia foi desenvolvido especificamente para desenvolvedores do Windows que desejam integrar recursos avançados de IA de borda aos seus aplicativos, aproveitando todo o espectro de aceleração de hardware do Windows.

### A vantagem da IA no Windows

O Windows AI Foundry representa uma plataforma unificada, confiável e segura que oferece suporte a todo o ciclo de vida do desenvolvedor de IA — da seleção e do ajuste fino de modelos à otimização e implantação em arquiteturas de CPU, GPU, NPU e nuvem híbrida. Essa plataforma democratiza o desenvolvimento de IA ao oferecer:

- **Abstração de hardware**: Implantação integrada em chips da AMD, Intel, NVIDIA e Qualcomm
- **Inteligência no dispositivo**: IA que preserva a privacidade e é executada inteiramente no hardware local
- **Desempenho otimizado**: Modelos pré-otimizados para configurações de hardware do Windows
- **Pronto para empresas**: Recursos de segurança e conformidade de nível empresarial

### Windows ML 
Windows Machine Learning (ML) permite que desenvolvedores de C#, C++ e Python executem modelos de IA ONNX localmente em PCs com Windows por meio do ONNX Runtime, com gerenciamento automático de provedores de execução para diferentes hardwares (CPUs, GPUs e NPUs). [ONNX Runtime](https://onnxruntime.ai/docs/) pode ser usado com modelos do PyTorch, Tensorflow/Keras, TFLite, scikit-learn e outras estruturas.


![WindowsML Um diagrama que ilustra um modelo ONNX passando pelo Windows ML para, em seguida, chegar a NPUs, GPUs e CPUs.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

O Windows ML fornece uma cópia compartilhada do ONNX Runtime em todo o Windows, além da possibilidade de baixar provedores de execução dinamicamente (EPs).

### Por que escolher o Windows para IA de borda?

**Suporte universal a hardware**
O Windows ML oferece otimização automática de hardware em todo o ecossistema Windows, garantindo o desempenho ideal dos seus aplicativos de IA, independentemente da arquitetura de silício subjacente.

**Runtime de IA integrado**
O mecanismo de inferência integrado do Windows ML elimina requisitos complexos de configuração, permitindo que os desenvolvedores se concentrem na lógica do aplicativo, em vez de se preocuparem com a infraestrutura.

**Otimização para PCs Copilot+**
APIs desenvolvidas especificamente para dispositivos Windows de última geração com Unidades de Processamento Neural dedicadas (NPUs) que oferecem desempenho excepcional por watt.

**Ecossistema de desenvolvedores**
Ferramentas abrangentes, incluindo integração com o Visual Studio, documentação completa e aplicativos de exemplo que aceleram os ciclos de desenvolvimento.

## Objetivos de aprendizagem

Ao concluir este guia de desenvolvimento de IA de borda no Windows, você dominará as habilidades essenciais para criar aplicativos de IA prontos para produção na plataforma Windows.

### Competências técnicas essenciais

**Domínio do Windows AI Foundry**
- Compreender a arquitetura e os componentes da plataforma Windows AI Foundry
- Percorrer todo o ciclo de desenvolvimento de IA no ecossistema Windows
- Implementar as práticas recomendadas de segurança para aplicativos de IA no dispositivo
- Otimizar aplicativos para diferentes configurações de hardware do Windows

**Especialização em integração de APIs**
- Dominar as APIs de IA do Windows para aplicativos de texto, visão e multimodais
- Implementar a integração do modelo de linguagem Phi Silica para geração de texto e raciocínio
- Implantar recursos de visão computacional usando APIs integradas de processamento de imagens
- Personalizar modelos pré-treinados usando LoRA (Adaptação de Baixa Ordem) técnicas

**Implementação do Foundry Local**
- Pesquisar, avaliar e implantar modelos de linguagem de código aberto usando a CLI do Foundry Local
- Compreender a otimização e a quantização de modelos para implantação local
- Implementar recursos de IA offline que funcionem sem conexão com a internet
- Gerenciar ciclos de vida e atualizações de modelos em ambientes de produção

**Implantação do Windows ML**
- Integrar modelos ONNX personalizados a aplicativos do Windows usando o Windows ML
- Aproveitar a aceleração automática de hardware em arquiteturas de CPU, GPU e NPU
- Implementar inferência em tempo real com utilização ideal de recursos
- Projetar aplicativos de IA escaláveis para diversas categorias de dispositivos Windows

### Habilidades de desenvolvimento de aplicativos

**Desenvolvimento multiplataforma para Windows**
- Criar aplicativos com tecnologia de IA usando o .NET MAUI para implantação universal no Windows
- Integrar recursos de IA a aplicativos Win32, UWP e Progressive Web Applications
- Implementar designs de interface responsivos que se adaptem aos estados de processamento de IA
- Lidar com operações assíncronas de IA seguindo padrões adequados de experiência do usuário

**Otimização de desempenho**
- Analisar e otimizar o desempenho da inferência de IA em diferentes configurações de hardware
- Implementar gerenciamento eficiente de memória para modelos de linguagem grandes
- Projetar aplicativos que se adaptem adequadamente às capacidades de hardware disponíveis
- Aplicar estratégias de cache para operações de IA usadas com frequência

**Prontidão para produção**
- Implementar tratamento abrangente de erros e mecanismos de contingência
- Projetar telemetria e monitoramento do desempenho de aplicativos de IA
- Aplicar práticas recomendadas de segurança para armazenamento e execução local de modelos de IA
- Planejar estratégias de implantação para aplicativos empresariais e de consumo

### Entendimento de negócios e estratégia

**Arquitetura de aplicativos de IA**
- Projetar arquiteturas híbridas que otimizem o processamento de IA local e na nuvem
- Avaliar as compensações entre tamanho do modelo, precisão e velocidade de inferência
- Planejar arquiteturas de fluxo de dados que preservem a privacidade e possibilitem inteligência
- Implementar soluções de IA econômicas e escaláveis conforme a demanda dos usuários

**Posicionamento de mercado**
- Compreender as vantagens competitivas dos aplicativos de IA nativos do Windows
- Identificar casos de uso em que a IA no dispositivo proporciona experiências superiores
- Desenvolver estratégias de entrada no mercado para aplicativos do Windows aprimorados por IA
- Posicionar aplicativos para aproveitar os benefícios do ecossistema Windows

## Exemplos de IA do Windows App SDK

O Windows App SDK oferece exemplos abrangentes que demonstram a integração de IA em várias estruturas e cenários de implantação. Esses exemplos são referências essenciais para compreender os padrões de desenvolvimento de IA no Windows.

### Exemplos do Windows AI Foundry

| Exemplo | Estrutura | Área de foco | Principais recursos |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integração com APIs de IA do Windows | Aplicativo WinUI completo que demonstra APIs de IA do Windows, otimização para ARM64 e implantação empacotada |

**Tecnologias principais:**
- APIs de IA do Windows
- Estrutura WinUI 3
- Otimização da plataforma ARM64
- Compatibilidade com PCs Copilot+
- Implantação de aplicativos empacotados

**Pré-requisitos:**
- Windows 11; recomenda-se um PC Copilot+
- Visual Studio 2022
- Configuração de compilação ARM64
- Windows App SDK 1.8.1 ou posterior

### Exemplos do Windows ML

#### Exemplos em C++

| Exemplo | Tipo | Área de foco | Principais recursos |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicativo de console | Windows ML básico | Detecção de EP, opções de linha de comando, compilação de modelos |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicativo de console | Implantação dependente da estrutura | Runtime compartilhado, menor espaço ocupado pela implantação |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicativo de console | Implantação autocontida | Implantação independente, sem dependências de runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Uso da biblioteca | WindowsML em biblioteca compartilhada, gerenciamento de memória |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstração | Tutorial do ResNet | Conversão de modelos, compilação de EP, tutorial do Build 2025 |

#### Exemplos em C# Aplicativos de console

**Aplicativos de console**

| Exemplo | Tipo | Área de foco | Principais recursos |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplicativo de console | Integração básica com C# Integração | Uso de auxiliares compartilhados, interface de linha de comando |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstração | Tutorial do ResNet | Conversão de modelos, compilação de EP, tutorial do Build 2025 |

**Aplicativos com interface gráfica**

| Exemplo | Estrutura | Área de foco | Principais recursos |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Interface gráfica para desktop | Classificação de imagens com interface WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Interface gráfica tradicional | Classificação de imagens com Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Interface gráfica moderna | Classificação de imagens com interface WinUI 3 |

#### Exemplos em Python

| Exemplo | Linguagem | Área de foco | Principais recursos |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Classificação de imagens | Vinculações do WinML para Python, processamento de imagens em lote |

### Pré-requisitos dos exemplos

**Requisitos do sistema:**
- PC com Windows 11 versão 24H2 (build 26100) ou posterior
- Visual Studio 2022 com cargas de trabalho de C++ e .NET
- Windows App SDK 1.8.1 ou posterior
- Python 3.10 a 3.13 para exemplos em Python em dispositivos x64 e ARM64

**Requisitos específicos do Windows AI Foundry:**
- Recomenda-se um PC Copilot+ para obter o melhor desempenho
- Configuração de compilação ARM64 para exemplos de IA do Windows
- É necessária uma identidade de pacote (aplicativos não empacotados não são mais compatíveis)

### Fluxo de trabalho comum dos exemplos

A maioria dos exemplos do Windows ML segue este padrão:

1. **Inicializar o ambiente** - Criar o ambiente do ONNX Runtime
2. **Registrar provedores de execução** - Detectar e registrar os aceleradores de hardware disponíveis (CPU, GPU, NPU)
3. **Carregar o modelo** - Carregar o modelo ONNX e, opcionalmente, compilá-lo para o hardware de destino
4. **Pré-processar a entrada** - Converter imagens/em dados no formato de entrada do modelo
5. **Executar a inferência** - Executar o modelo e obter previsões
6. **Processar os resultados** - Aplicar softmax e exibir as principais previsões

### Arquivos de modelo usados

| Modelo | Finalidade | Incluído | Observações |
|-------|---------|----------|-------|
| SqueezeNet | Classificação de imagens leve | ✅ Incluído | Pré-treinado, pronto para uso |
| ResNet-50 | Classificação de imagens de alta precisão | ❌ Requer conversão | Use o [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) para conversão |

### Suporte a hardware

Todos os exemplos detectam e utilizam automaticamente o hardware disponível:
- **CPU** - Suporte universal em todos os dispositivos Windows
- **GPU** - Detecção automática e otimização para o hardware gráfico disponível
- **NPU** - Aproveita as Unidades de Processamento Neural nos dispositivos compatíveis (PCs Copilot+)

## Componentes da plataforma Windows AI Foundry

### 1. APIs de IA do Windows

As APIs de IA do Windows oferecem recursos de IA prontos para uso, com tecnologia de modelos no dispositivo, otimizados para eficiência e desempenho em PCs Copilot+, com configuração mínima.

#### Categorias principais de APIs

**Modelo de linguagem Phi Silica**
- Modelo de linguagem pequeno, mas poderoso, para geração de texto e raciocínio
- Otimizado para inferência em tempo real com consumo mínimo de energia
- Suporte a ajuste fino personalizado usando técnicas LoRA
- Integração com a pesquisa semântica e a recuperação de conhecimento do Windows

**APIs de visão computacional**
- **Reconhecimento de texto (OCR)**: Extrai texto de imagens com alta precisão
- **Super-resolução de imagem**: Aumenta a resolução de imagens usando modelos locais de IA
- **Segmentação de imagens**: Identifica e isola objetos específicos em imagens
- **Descrição de imagens**: Gera descrições textuais detalhadas de conteúdo visual
- **Remoção de objetos**: Remove objetos indesejados de imagens usando preenchimento inteligente com IA

**Recursos multimodais**
- **Integração de visão e linguagem**: Combina a compreensão de texto e imagens
- **Pesquisa semântica**: Permite consultas em linguagem natural em conteúdo multimídia
- **Recuperação de conhecimento**: Cria experiências de pesquisa inteligentes com dados locais

### 2. Foundry Local

O Foundry Local oferece aos desenvolvedores acesso rápido a modelos de linguagem de código aberto prontos para uso no silício do Windows, permitindo pesquisar, testar, interagir e implantar modelos em aplicativos locais.

#### Aplicativos de exemplo do Foundry Local

O [repositório do Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) oferece exemplos abrangentes em várias linguagens de programação e estruturas, demonstrando diferentes padrões de integração e casos de uso.

| Exemplo | Linguagem/Estrutura | Área de foco | Principais recursos |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementação de RAG | Integração com Semantic Kernel, armazenamento vetorial Qdrant, embeddings JINA, ingestão de documentos, chat em fluxo contínuo |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplicativo de chat para desktop | Chat multiplataforma, alternância entre modelos locais e/na nuvem, integração com o SDK da OpenAI, fluxo em tempo real |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integração básica | Uso simples do SDK, inicialização de modelos, funcionalidade básica de chat |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integração básica | Uso do SDK do Python, respostas em fluxo contínuo, API compatível com OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integração de sistemas | Uso de SDK de baixo nível, operações assíncronas, cliente HTTP reqwest |

#### Categorias de exemplos por caso de uso

**RAG (Geração Aumentada por Recuperação)**
- **dotNET/rag**: Implementação completa de RAG usando Semantic Kernel, banco de dados vetorial Qdrant e embeddings JINA
- **Arquitetura**: Ingestão de documentos → Divisão do texto em segmentos → Embeddings vetoriais → Pesquisa por similaridade → Respostas sensíveis ao contexto
- **Tecnologias**: Microsoft.SemanticKernel, Qdrant.Client, embeddings BERT ONNX, conclusão de chat em fluxo contínuo

**Aplicativos para desktop**
- **electron/foundry-chat**: Aplicativo de chat pronto para produção, com alternância entre modelos locais e/na nuvem
- **Recursos**: Seletor de modelos, respostas em fluxo contínuo, tratamento de erros, implantação multiplataforma
- **Arquitetura**: Processo principal do Electron, comunicação IPC, scripts preload seguros

**Exemplos de integração do SDK**
- **JavaScript (Node.js)**: Interação básica com modelos e respostas em fluxo contínuo
- **Python**: Uso da API compatível com OpenAI com fluxo assíncrono
- **Rust**: Integração de baixo nível com reqwest e tokio para operações assíncronas

#### Pré-requisitos dos exemplos do Foundry Local

**Requisitos do sistema:**
- Windows 11 com o Foundry Local instalado
- Node.js v16+ para JavaScript/exemplos de Electron
- .NET 8.0+ para exemplos em C# exemplos
- Python 3.10+ para exemplos em Python
- Rust 1.70+ para exemplos em Rust

**Instalação:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configuração específica dos exemplos

**Exemplo dotNET RAG:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Exemplo de chat com Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Exemplos em Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Principais recursos

**Catálogo de modelos**
- Coleção abrangente de modelos de código aberto pré-otimizados
- Modelos otimizados para CPUs, GPUs e NPUs, prontos para implantação imediata
- Suporte a famílias de modelos populares, incluindo Llama, Mistral, Phi e modelos especializados por domínio

**Integração com CLI**
- Interface de linha de comando para gerenciamento e implantação de modelos
- Fluxos de trabalho automatizados de otimização e quantização
- Integração com ambientes de desenvolvimento populares e pipelines de CI/CD

**Implantação local**
- Operação totalmente offline, sem dependências de nuvem
- Suporte a formatos e configurações de modelo personalizados
- Serviço eficiente de modelos com otimização automática para o hardware

### 3. Windows ML

O Windows ML funciona como a plataforma central de IA e o runtime integrado de inferência no Windows, permitindo que os desenvolvedores implantem modelos personalizados com eficiência em todo o amplo ecossistema de hardware do Windows.

#### Benefícios da arquitetura

**Suporte universal a hardware**
- Otimização automática para silício da AMD, Intel, NVIDIA e Qualcomm
- Suporte à execução em CPU, GPU e NPU, com alternância transparente
- Abstração de hardware que elimina o trabalho de otimização específico para cada plataforma

**Flexibilidade de modelos**
- Suporte ao formato de modelo ONNX com conversão automática a partir de frameworks populares
- Implantação de modelos personalizados com desempenho de nível de produção
- Integração com arquiteturas de aplicativos Windows existentes

**Integração empresarial**
- Compatibilidade com frameworks de segurança e conformidade do Windows
- Suporte a ferramentas empresariais de implantação e gerenciamento
- Integração com sistemas de gerenciamento e monitoramento de dispositivos Windows

## Fluxo de trabalho de desenvolvimento

### Fase 1: configuração do ambiente e das ferramentas

**Preparação do ambiente de desenvolvimento**
1. Instale o Visual Studio 2022 com as cargas de trabalho de C++ e .NET
2. Instale o Windows App SDK 1.8.1 ou posterior
3. Configure as ferramentas de CLI do Windows AI Foundry
4. Configure a extensão AI Toolkit para Visual Studio Code
5. Implemente ferramentas de criação de perfil e monitoramento de desempenho
6. Garanta a configuração de compilação ARM64 para otimização em Copilot+ PCs

**Configuração do repositório de exemplos**
1. Clone o [repositório Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Acesse `Samples/WindowsAIFoundry/cs-winui` para ver exemplos da API do Windows AI
3. Acesse `Samples/WindowsML` para ver exemplos abrangentes do Windows ML
4. Consulte os [requisitos de compilação](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) para as plataformas de destino

**Exploração da AI Dev Gallery**
- Explore aplicativos de exemplo e implementações de referência
- Teste as APIs do Windows AI com demonstrações interativas
- Consulte o código-fonte para conhecer as práticas recomendadas e os padrões
- Identifique exemplos relevantes para seu caso de uso específico

### Fase 2: seleção e integração de modelos

**Análise de requisitos**
- Defina os requisitos funcionais para os recursos de IA
- Estabeleça restrições de desempenho e metas de otimização
- Avalie os requisitos de privacidade e segurança
- Planeje a arquitetura de implantação e as estratégias de escalabilidade

**Avaliação de modelos**
- Use o Foundry Local para testar modelos de código aberto para seu caso de uso
- Compare as APIs do Windows AI com os requisitos de modelos personalizados
- Avalie as compensações entre tamanho do modelo, precisão e velocidade de inferência
- Crie protótipos de abordagens de integração com os modelos selecionados

### Fase 3: desenvolvimento de aplicativos

**Integração principal**
- Implemente a integração com as APIs do Windows AI com o tratamento de erros adequado
- Projete interfaces de usuário que acomodem fluxos de trabalho de processamento de IA
- Implemente estratégias de cache e otimização para a inferência de modelos
- Adicione telemetria e monitoramento do desempenho das operações de IA

**Testes e validação**
- Teste os aplicativos em diferentes configurações de hardware do Windows
- Valide as métricas de desempenho sob diversas condições de carga
- Implemente testes automatizados para garantir a confiabilidade das funcionalidades de IA
- Realize testes de experiência do usuário com recursos aprimorados por IA

### Fase 4: otimização e implantação

**Otimização de desempenho**
- Analise o desempenho do aplicativo em todas as configurações de hardware de destino
- Otimize o uso de memória e as estratégias de carregamento de modelos
- Implemente comportamentos adaptáveis com base nos recursos de hardware disponíveis
- Ajuste a experiência do usuário para diferentes cenários de desempenho

**Implantação em produção**
- Empacote os aplicativos com as dependências corretas dos modelos de IA
- Implemente mecanismos de atualização para modelos e lógica do aplicativo
- Configure monitoramento e análise para ambientes de produção
- Planeje estratégias de lançamento para implantações empresariais e de consumo

## Exemplos práticos de implementação

### Exemplo 1: aplicativo inteligente de processamento de documentos

Crie um aplicativo Windows que processe documentos usando vários recursos de IA:

**Tecnologias utilizadas:**
- Phi Silica para resumir documentos e responder a perguntas
- APIs de OCR para extrair texto de documentos digitalizados
- APIs de descrição de imagens para analisar gráficos e diagramas
- Modelos ONNX personalizados para classificação de documentos

**Abordagem de implementação:**
- Projete uma arquitetura modular com componentes de IA conectáveis
- Implemente processamento assíncrono para grandes lotes de documentos
- Adicione indicadores de progresso e suporte a cancelamento para operações de longa duração
- Inclua recursos offline para o processamento de documentos confidenciais

### Exemplo 2: sistema de gerenciamento de estoque no varejo

Crie um sistema de estoque com IA para aplicativos de varejo:

**Tecnologias utilizadas:**
- Segmentação de imagens para identificação de produtos
- Modelos de visão personalizados para classificação de marcas e categorias
- Implantação no Foundry Local de modelos de linguagem especializados em varejo
- Integração com sistemas de ponto de venda e de estoque existentes

**Abordagem de implementação:**
- Desenvolva integração com câmeras para a leitura de produtos em tempo real
- Implemente reconhecimento de produtos por código de barras e por imagem
- Adicione consultas de estoque em linguagem natural usando modelos de linguagem locais
- Projete uma arquitetura escalável para implantação em várias lojas

### Exemplo 3: assistente de documentação para a área da saúde

Desenvolva uma ferramenta de documentação para a área da saúde que proteja a privacidade:

**Tecnologias utilizadas:**
- Phi Silica para geração de anotações médicas e apoio à decisão clínica
- OCR para digitalizar prontuários médicos manuscritos
- Modelos de linguagem médica personalizados implantados por meio do Windows ML
- Armazenamento vetorial local para recuperação de conhecimento médico

**Abordagem de implementação:**
- Garanta operação totalmente offline para proteger a privacidade dos pacientes
- Implemente validação e sugestões de terminologia médica
- Adicione registro de auditoria para conformidade regulatória
- Projete a integração com sistemas de prontuário eletrônico existentes

## Estratégias de otimização de desempenho

### Desenvolvimento com foco no hardware

**Otimização para NPU**
- Projete aplicativos que aproveitem os recursos de NPU em Copilot+ PCs
- Implemente fallback gradual para GPU/CPU em dispositivos sem NPU
- Otimize os formatos de modelo para aceleração específica de NPU
- Monitore a utilização da NPU e as características térmicas

**Gerenciamento de memória**
- Implemente estratégias eficientes de carregamento e cache de modelos
- Use mapeamento de memória para modelos grandes para reduzir o tempo de inicialização
- Projete aplicativos que economizem memória para dispositivos com recursos limitados
- Implemente quantização de modelos para otimizar o uso de memória

**Eficiência da bateria**
- Otimize as operações de IA para consumir o mínimo de energia
- Implemente processamento adaptável com base no status da bateria
- Projete processamento em segundo plano eficiente para operações contínuas de IA
- Use ferramentas de análise de consumo de energia para otimizar o uso energético

### Considerações sobre escalabilidade

**Multithreading**
- Projete operações de IA seguras para threads e compatíveis com processamento simultâneo
- Implemente distribuição eficiente de trabalho entre os núcleos disponíveis
- Use padrões async/await para operações de IA não bloqueantes
- Planeje a otimização do pool de threads para diferentes configurações de hardware

**Estratégias de cache**
- Implemente cache inteligente para operações de IA usadas com frequência
- Projete estratégias de invalidação de cache para atualizações de modelos
- Use cache persistente para operações de pré-processamento dispendiosas
- Implemente cache distribuído para cenários com vários usuários

## Práticas recomendadas de segurança e privacidade

### Proteção de dados

**Processamento local**
- Garanta que dados confidenciais nunca saiam do dispositivo local
- Implemente armazenamento seguro para modelos de IA e dados temporários
- Use os recursos de segurança do Windows para isolar aplicativos em sandbox
- Aplique criptografia aos modelos armazenados e aos resultados intermediários do processamento

**Segurança de modelos**
- Valide a integridade dos modelos antes de carregá-los e executá-los
- Implemente mecanismos seguros de atualização de modelos
- Use modelos assinados para evitar adulterações
- Aplique controles de acesso aos arquivos de modelo e às configurações

### Considerações sobre conformidade

**Alinhamento regulatório**
- Projete aplicativos para atender aos requisitos do GDPR, HIPAA e outras normas regulatórias
- Implemente registros de auditoria para processos de tomada de decisão por IA
- Ofereça recursos de transparência para resultados gerados por IA
- Permita que os usuários controlem o processamento de dados por IA

**Segurança empresarial**
- Integre com as políticas de segurança empresarial do Windows
- Ofereça suporte à implantação gerenciada por meio de ferramentas de gerenciamento empresarial
- Implemente controles de acesso baseados em função para recursos de IA
- Ofereça controles administrativos para funcionalidades de IA

## Solução de problemas e depuração

### Desafios comuns de desenvolvimento

**Problemas de configuração de compilação**
- Garanta a configuração da plataforma ARM64 para exemplos das APIs do Windows AI
- Verifique a compatibilidade da versão do Windows App SDK (Requer a versão 1.8.1 ou posterior)
- Verifique se a identidade do pacote está configurada corretamente (necessária para as APIs do Windows AI)
- Valide se as ferramentas de compilação oferecem suporte à versão da estrutura de destino

**Problemas ao carregar modelos**
- Valide a compatibilidade do modelo ONNX com o Windows ML
- Verifique a integridade do arquivo de modelo e os requisitos de formato
- Verifique os requisitos de recursos de hardware para modelos específicos
- Depure problemas de alocação de memória durante o carregamento de modelos
- Garanta o registro do provedor de execução para aceleração de hardware

**Considerações sobre o modo de implantação**
- **Modo autocontido**: Totalmente compatível, mas com um tamanho de implantação maior
- **Modo dependente de framework**: Menor espaço ocupado, mas requer um runtime compartilhado
- **Aplicativos não empacotados**: Não são mais compatíveis com as APIs do Windows AI
- Use `dotnet run -p:Platform=ARM64 -p:SelfContained=true` para implantação autocontida em ARM64

**Problemas de desempenho**
- Analise o desempenho do aplicativo em diferentes configurações de hardware
- Identifique gargalos nos pipelines de processamento de IA
- Otimize as operações de pré-processamento e pós-processamento de dados
- Implemente monitoramento de desempenho e alertas

**Dificuldades de integração**
- Depure problemas de integração de API com o tratamento de erros adequado
- Valide os formatos dos dados de entrada e os requisitos de pré-processamento
- Teste minuciosamente casos extremos e condições de erro
- Implemente registros abrangentes para depurar problemas em produção

### Ferramentas e técnicas de depuração

**Integração com o Visual Studio**
- Use o depurador do AI Toolkit para analisar a execução de modelos
- Implemente análise de desempenho para operações de IA
- Depure operações assíncronas de IA com o tratamento adequado de exceções
- Use ferramentas de análise de memória para otimização

**Ferramentas do Windows AI Foundry**
- Aproveite a CLI do Foundry Local para testar e validar modelos
- Use ferramentas de teste das APIs do Windows AI para verificar a integração
- Implemente registros personalizados para monitorar operações de IA
- Crie testes automatizados para garantir a confiabilidade das funcionalidades de IA

## Preparando seus aplicativos para o futuro

### Tecnologias emergentes

**Hardware de próxima geração**
- Projete aplicativos para aproveitar os recursos futuros de NPU
- Planeje o aumento do tamanho e da complexidade dos modelos
- Implemente arquiteturas adaptáveis à evolução do hardware
- Considere algoritmos preparados para computação quântica para garantir compatibilidade futura

**Recursos avançados de IA**
- Prepare-se para integrar IA multimodal a mais tipos de dados
- Planeje a colaboração de IA em tempo real entre vários dispositivos
- Projete soluções com recursos de aprendizado federado
- Considere arquiteturas híbridas de inteligência de borda e nuvem

### Aprendizado e adaptação contínuos

**Atualizações de modelos**
- Implemente mecanismos contínuos de atualização de modelos
- Projete aplicativos que se adaptem a recursos aprimorados dos modelos
- Planeje a compatibilidade retroativa com modelos existentes
- Implemente testes/A/B para avaliar o desempenho dos modelos

**Evolução de recursos**
- Projete arquiteturas modulares que acomodem novos recursos de IA
- Planeje a integração de APIs emergentes do Windows AI
- Implemente sinalizadores de recursos para disponibilizar funcionalidades gradualmente
- Projete interfaces de usuário que se adaptem a recursos de IA aprimorados

## Conclusão

O desenvolvimento de IA de borda no Windows representa a convergência de poderosos recursos de IA com a plataforma Windows robusta, segura e escalável. Ao dominar o ecossistema Windows AI Foundry, os desenvolvedores podem criar aplicativos inteligentes que oferecem experiências excepcionais aos usuários, mantendo os mais altos padrões de privacidade, segurança e desempenho.

A combinação das APIs do Windows AI, do Foundry Local e do Windows ML oferece uma base incomparável para criar a próxima geração de aplicativos inteligentes para Windows. À medida que a IA continua evoluindo, a plataforma Windows garante que seus aplicativos acompanhem as tecnologias emergentes, mantendo a compatibilidade e o desempenho em todo o diversificado ecossistema de hardware do Windows.

Seja para criar aplicativos de consumo, soluções empresariais ou ferramentas especializadas para setores específicos, o desenvolvimento de IA de borda no Windows permite criar experiências inteligentes, responsivas e profundamente integradas, que aproveitam todo o potencial dos dispositivos Windows modernos.

## Recursos adicionais

### Documentação e aprendizado
- [Documentação do Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referência das APIs do Windows AI](https://learn.microsoft.com/windows/ai/apis/)
- [Introdução à criação de um aplicativo com as APIs do Windows AI](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Introdução ao Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Visão geral do Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Requisitos de sistema do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configuração do ambiente de desenvolvimento do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repositórios de exemplos e código
- [Windows App SDK Samples - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Windows App SDK Samples - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Exemplos de inferência do ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repositório Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)

### Ferramentas de desenvolvimento
- [AI Toolkit para Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Exemplos do Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Ferramentas de conversão de modelos](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Suporte técnico
- [Documentação do Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentação do ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentação do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Relatar problemas - Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Comunidade e suporte
- [Comunidade de desenvolvedores do Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog do Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Treinamento de IA do Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Este guia foi projetado para evoluir junto com o ecossistema Windows AI, que avança rapidamente. Atualizações regulares garantem o alinhamento com os recursos mais recentes da plataforma e as práticas recomendadas de desenvolvimento.*

[08. Guia prático do Microsoft Foundry Local - kit de ferramentas completo para desenvolvedores](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->