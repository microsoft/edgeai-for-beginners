# Guia de Desenvolvimento de IA Edge do Windows

## Introdução

Bem-vindo ao Desenvolvimento de IA Edge do Windows — o seu guia completo para criar aplicações inteligentes que tiram partido da IA no próprio dispositivo, utilizando a plataforma Windows AI Foundry da Microsoft. Este guia foi concebido especificamente para programadores Windows que pretendem integrar capacidades de IA Edge de ponta nas suas aplicações, tirando partido de toda a gama de aceleração de hardware do Windows.

### As vantagens da IA no Windows

O Windows AI Foundry é uma plataforma unificada, fiável e segura que suporta todo o ciclo de vida do desenvolvimento de IA — desde a seleção e o ajuste fino de modelos até à otimização e implementação em arquiteturas de CPU, GPU, NPU e cloud híbrida. Esta plataforma democratiza o desenvolvimento de IA ao disponibilizar:

- **Abstração de hardware**: Implementação simples em silício AMD, Intel, NVIDIA e Qualcomm
- **Inteligência no dispositivo**: IA que protege a privacidade e é executada inteiramente em hardware local
- **Desempenho otimizado**: Modelos pré-otimizados para configurações de hardware do Windows
- **Preparado para empresas**: Funcionalidades de segurança e conformidade de nível de produção

### Windows ML 
O Windows Machine Learning (ML) permite que os programadores de C#, C++ e Python executem modelos de IA ONNX localmente em PCs Windows através do ONNX Runtime, com gestão automática dos fornecedores de execução para diferentes tipos de hardware (CPUs, GPUs e NPUs). [ONNX Runtime](https://onnxruntime.ai/docs/) pode ser utilizado com modelos do PyTorch, Tensorflow/Keras, TFLite, scikit-learn e outras frameworks.


![WindowsML Diagrama que ilustra um modelo ONNX a passar pelo Windows ML e a chegar depois a NPUs, GPUs e CPUs.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

O Windows ML disponibiliza uma cópia partilhada do ONNX Runtime em todo o Windows, bem como a possibilidade de transferir dinamicamente fornecedores de execução (EPs).

### Porquê escolher o Windows para IA Edge?

**Suporte universal de hardware**
O Windows ML fornece otimização automática de hardware em todo o ecossistema Windows, garantindo que as suas aplicações de IA têm um desempenho ideal, independentemente da arquitetura de silício subjacente.

**Runtime de IA integrado**
O motor de inferência Windows ML incorporado elimina requisitos de configuração complexos, permitindo que os programadores se concentrem na lógica das aplicações em vez de se preocuparem com a infraestrutura.

**Otimização para PCs Copilot+**
APIs concebidas especificamente para dispositivos Windows de próxima geração com Unidades de Processamento Neural dedicadas (NPUs) que proporcionam um desempenho excecional por watt.

**Ecossistema de programadores**
Ferramentas abrangentes, incluindo integração com o Visual Studio, documentação completa e aplicações de exemplo que aceleram os ciclos de desenvolvimento.

## Objetivos de aprendizagem

Ao concluir este guia de desenvolvimento de IA Edge do Windows, dominará as competências essenciais para criar aplicações de IA prontas para produção na plataforma Windows.

### Competências técnicas essenciais

**Domínio do Windows AI Foundry**
- Compreender a arquitetura e os componentes da plataforma Windows AI Foundry
- Percorrer todo o ciclo de vida do desenvolvimento de IA no ecossistema Windows
- Implementar as melhores práticas de segurança para aplicações de IA no dispositivo
- Otimizar aplicações para diferentes configurações de hardware do Windows

**Especialização na integração de APIs**
- Dominar as APIs de IA do Windows para aplicações de texto, visão e multimodais
- Implementar a integração do modelo de linguagem Phi Silica para geração de texto e raciocínio
- Implementar capacidades de visão por computador utilizando APIs de processamento de imagem incorporadas
- Personalizar modelos pré-treinados utilizando LoRA (Adaptação de baixo nível) técnicas

**Implementação do Foundry Local**
- Procurar, avaliar e implementar modelos de linguagem de código aberto utilizando a CLI do Foundry Local
- Compreender a otimização e a quantização de modelos para implementação local
- Implementar capacidades de IA offline que funcionam sem ligação à Internet
- Gerir ciclos de vida e atualizações de modelos em ambientes de produção

**Implementação do Windows ML**
- Integrar modelos ONNX personalizados em aplicações Windows utilizando o Windows ML
- Tirar partido da aceleração automática de hardware em arquiteturas de CPU, GPU e NPU
- Implementar inferência em tempo real com utilização otimizada de recursos
- Conceber aplicações de IA escaláveis para diversas categorias de dispositivos Windows

### Competências de desenvolvimento de aplicações

**Desenvolvimento multiplataforma para Windows**
- Criar aplicações com IA utilizando o .NET MAUI para uma implementação universal no Windows
- Integrar capacidades de IA em aplicações Win32, UWP e aplicações Web progressivas
- Implementar designs de interface responsivos que se adaptam aos estados de processamento da IA
- Gerir operações de IA assíncronas com padrões de experiência do utilizador adequados

**Otimização do desempenho**
- Analisar e otimizar o desempenho da inferência de IA em diferentes configurações de hardware
- Implementar uma gestão eficiente da memória para modelos de linguagem de grande dimensão
- Conceber aplicações que se adaptem de forma elegante às capacidades de hardware disponíveis
- Aplicar estratégias de colocação em cache para operações de IA utilizadas frequentemente

**Preparação para produção**
- Implementar um tratamento abrangente de erros e mecanismos de contingência
- Conceber telemetria e monitorização do desempenho de aplicações de IA
- Aplicar as melhores práticas de segurança ao armazenamento e à execução local de modelos de IA
- Planear estratégias de implementação para aplicações empresariais e de consumo

### Compreensão comercial e estratégica

**Arquitetura de aplicações de IA**
- Conceber arquiteturas híbridas que otimizem o equilíbrio entre o processamento local e na cloud
- Avaliar as compensações entre o tamanho do modelo, a precisão e a velocidade de inferência
- Planear arquiteturas de fluxo de dados que preservem a privacidade e permitam obter inteligência
- Implementar soluções de IA económicas que se adaptem às necessidades dos utilizadores

**Posicionamento no mercado**
- Compreender as vantagens competitivas das aplicações de IA nativas do Windows
- Identificar casos de utilização em que a IA no dispositivo proporciona experiências superiores
- Desenvolver estratégias de entrada no mercado para aplicações Windows melhoradas com IA
- Posicionar aplicações de modo a tirar partido das vantagens do ecossistema Windows

## Exemplos de IA do Windows App SDK

O Windows App SDK disponibiliza exemplos abrangentes que demonstram a integração de IA em várias frameworks e cenários de implementação. Estes exemplos são referências essenciais para compreender os padrões de desenvolvimento de IA no Windows.

### Exemplos do Windows AI Foundry

| Exemplo | Framework | Área de enfoque | Principais funcionalidades |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integração das APIs de IA do Windows | Aplicação WinUI completa que demonstra as APIs de IA do Windows, otimização para ARM64 e implementação empacotada |

**Tecnologias principais:**
- APIs de IA do Windows
- Framework WinUI 3
- Otimização da plataforma ARM64
- Compatibilidade com PCs Copilot+
- Implementação de aplicações empacotadas

**Pré-requisitos:**
- Recomenda-se o Windows 11 com um PC Copilot+
- Visual Studio 2022
- Configuração de compilação ARM64
- Windows App SDK 1.8.1 ou posterior

### Exemplos do Windows ML

#### Exemplos de C++

| Exemplo | Tipo | Área de enfoque | Principais funcionalidades |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicação de consola | Windows ML básico | Deteção de EP, opções da linha de comandos e compilação de modelos |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicação de consola | Implementação dependente da framework | Runtime partilhado, menor espaço ocupado pela implementação |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicação de consola | Implementação autónoma | Implementação autónoma, sem dependências de runtime |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Utilização de bibliotecas | WindowsML numa biblioteca partilhada, gestão de memória |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demonstração | Tutorial do ResNet | Conversão de modelos, compilação de EP, tutorial Build 2025 |

#### Exemplos de C# Aplicações de consola

**Aplicações de consola**

| Exemplo | Tipo | Área de enfoque | Principais funcionalidades |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplicação de consola | Integração básica de C# # | Utilização de auxiliares partilhados, interface da linha de comandos |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demonstração | Tutorial do ResNet | Conversão de modelos, compilação de EP, tutorial Build 2025 |

**Aplicações com interface gráfica**

| Exemplo | Framework | Área de enfoque | Principais funcionalidades |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Interface gráfica de ambiente de trabalho | Classificação de imagens com interface WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Interface gráfica tradicional | Classificação de imagens com Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Interface gráfica moderna | Classificação de imagens com interface WinUI 3 |

#### Exemplos de Python

| Exemplo | Linguagem | Área de enfoque | Principais funcionalidades |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Classificação de imagens | Bindings de WinML para Python, processamento de imagens em lote |

### Pré-requisitos dos exemplos

**Requisitos do sistema:**
- PC com Windows 11 a executar a versão 24H2 (compilação 26100) ou posterior
- Visual Studio 2022 com cargas de trabalho de C++ e .NET
- Windows App SDK 1.8.1 ou posterior
- Python 3.10-3.13 para exemplos de Python em dispositivos x64 e ARM64

**Requisitos específicos do Windows AI Foundry:**
- Recomenda-se um PC Copilot+ para um desempenho ideal
- Configuração de compilação ARM64 para exemplos de IA do Windows
- É necessária uma identidade de pacote (as aplicações não empacotadas já não são suportadas)

### Fluxo de trabalho comum dos exemplos

A maioria dos exemplos do Windows ML segue este padrão:

1. **Inicializar o ambiente** - Criar o ambiente do ONNX Runtime
2. **Registar fornecedores de execução** - Detetar e registar os aceleradores de hardware disponíveis (CPU, GPU, NPU)
3. **Carregar o modelo** - Carregar o modelo ONNX, compilando-o opcionalmente para o hardware de destino
4. **Pré-processar a entrada** - Converter imagens/dados para o formato de entrada do modelo
5. **Executar a inferência** - Executar o modelo e obter previsões
6. **Processar os resultados** - Aplicar softmax e apresentar as principais previsões

### Ficheiros de modelo utilizados

| Modelo | Finalidade | Incluído | Notas |
|-------|---------|----------|-------|
| SqueezeNet | Classificação de imagens leve | ✅ Incluído | Pré-treinado, pronto a utilizar |
| ResNet-50 | Classificação de imagens de elevada precisão | ❌ Requer conversão | Utilize [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) para a conversão |

### Suporte de hardware

Todos os exemplos detetam e utilizam automaticamente o hardware disponível:
- **CPU** - Suporte universal em todos os dispositivos Windows
- **GPU** - Deteção automática e otimização do hardware gráfico disponível
- **NPU** - Tira partido das Unidades de Processamento Neural em dispositivos suportados (PCs Copilot+)

## Componentes da plataforma Windows AI Foundry

### 1. APIs de IA do Windows

As APIs de IA do Windows fornecem capacidades de IA prontas a utilizar, com tecnologia de modelos executados no dispositivo e otimizados para eficiência e desempenho em PCs Copilot+, exigindo uma configuração mínima.

#### Categorias principais de APIs

**Modelo de linguagem Phi Silica**
- Modelo de linguagem pequeno, mas poderoso, para geração de texto e raciocínio
- Otimizado para inferência em tempo real com consumo mínimo de energia
- Suporte para ajuste fino personalizado com técnicas LoRA
- Integração com a pesquisa semântica e a recuperação de conhecimento do Windows

**APIs de visão por computador**
- **Reconhecimento de texto (OCR)**: Extrair texto de imagens com elevada precisão
- **Super-resolução de imagens**: Aumentar a resolução das imagens utilizando modelos de IA locais
- **Segmentação de imagens**: Identificar e isolar objetos específicos em imagens
- **Descrição de imagens**: Gerar descrições textuais detalhadas de conteúdo visual
- **Remoção de objetos**: Remover objetos indesejados de imagens com preenchimento baseado em IA

**Capacidades multimodais**
- **Integração de visão e linguagem**: Combinar a compreensão de texto e imagem
- **Pesquisa semântica**: Permitir consultas em linguagem natural em conteúdo multimédia
- **Recuperação de conhecimento**: Criar experiências de pesquisa inteligentes com dados locais

### 2. Foundry Local

O Foundry Local dá aos programadores acesso rápido a modelos de linguagem de código aberto prontos a utilizar em silício Windows, permitindo procurar, testar, interagir com modelos e implementá-los em aplicações locais.

#### Aplicações de exemplo do Foundry Local

O repositório [Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) disponibiliza exemplos abrangentes em várias linguagens de programação e frameworks, demonstrando diferentes padrões de integração e casos de utilização.

| Exemplo | Linguagem/Framework | Área de enfoque | Principais funcionalidades |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementação de RAG | Integração com Semantic Kernel, armazenamento vetorial Qdrant, embeddings JINA, ingestão de documentos e conversação em fluxo contínuo |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplicação de conversação para ambiente de trabalho | Conversação multiplataforma, alternância entre modelos locais e/na cloud, integração com o OpenAI SDK, transmissão em fluxo contínuo em tempo real |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integração básica | Utilização simples do SDK, inicialização de modelos, funcionalidade básica de conversação |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integração básica | Utilização do SDK de Python, respostas em fluxo contínuo, API compatível com OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integração de sistemas | Utilização de baixo nível do SDK, operações assíncronas, cliente HTTP reqwest |

#### Categorias de exemplos por caso de utilização

**RAG (Geração aumentada por recuperação)**
- **dotNET/rag**: Implementação completa de RAG com Semantic Kernel, base de dados vetorial Qdrant e embeddings JINA
- **Arquitetura**: Ingestão de documentos → Divisão de texto em blocos → Embeddings vetoriais → Pesquisa por semelhança → Respostas sensíveis ao contexto
- **Tecnologias**: Microsoft.SemanticKernel, Qdrant.Client, embeddings BERT ONNX, conclusão de conversação em fluxo contínuo

**Aplicações de ambiente de trabalho**
- **electron/foundry-chat**: Aplicação de conversação pronta para produção com alternância entre modelos locais e/na cloud
- **Funcionalidades**: Seletor de modelos, respostas em fluxo contínuo, tratamento de erros, implementação multiplataforma
- **Arquitetura**: Processo principal do Electron, comunicação IPC, scripts preload seguros

**Exemplos de integração com SDK**
- **JavaScript (Node.js)**: Interação básica com modelos e respostas em fluxo contínuo
- **Python**: Utilização de API compatível com OpenAI com transmissão assíncrona em fluxo contínuo
- **Rust**: Integração de baixo nível com reqwest e tokio para operações assíncronas

#### Pré-requisitos dos exemplos do Foundry Local

**Requisitos do sistema:**
- Windows 11 com o Foundry Local instalado
- Node.js 16+ para amostras de JavaScript/Electron
- .NET 8.0+ para amostras de C# amostras
- Python 3.10+ para amostras de Python
- Rust 1.70+ para amostras de Rust

**Instalação:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configuração específica das amostras

**Amostra dotNET RAG:**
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

**Amostra de chat Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**JavaScript/Python/Amostras de Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Funcionalidades principais

**Catálogo de modelos**
- Coleção abrangente de modelos de código aberto pré-otimizados
- Modelos otimizados para CPUs, GPUs e NPUs, prontos para implementação imediata
- Suporte para famílias de modelos populares, incluindo Llama, Mistral, Phi e modelos especializados em domínios específicos

**Integração com a CLI**
- Interface de linha de comandos para gestão e implementação de modelos
- Fluxos de trabalho automatizados de otimização e quantização
- Integração com ambientes de desenvolvimento populares e pipelines/de CI/CD

**Implementação local**
- Funcionamento totalmente offline, sem dependências da cloud
- Suporte para formatos e configurações de modelos personalizados
- Serviço eficiente de modelos com otimização automática de hardware

### 3. Windows ML

O Windows ML funciona como plataforma de IA central e runtime de inferência integrado no Windows, permitindo aos programadores implementar modelos personalizados de forma eficiente em todo o vasto ecossistema de hardware do Windows.

#### Vantagens da arquitetura

**Suporte universal de hardware**
- Otimização automática para silício AMD, Intel, NVIDIA e Qualcomm
- Suporte para execução em CPU, GPU e NPU, com comutação transparente
- Abstração de hardware que elimina a necessidade de trabalho de otimização específico para cada plataforma

**Flexibilidade dos modelos**
- Suporte para o formato de modelo ONNX, com conversão automática a partir de frameworks populares
- Implementação de modelos personalizados com desempenho de nível de produção
- Integração com arquiteturas de aplicações Windows existentes

**Integração empresarial**
- Compatibilidade com frameworks de segurança e conformidade do Windows
- Suporte para ferramentas empresariais de implementação e gestão
- Integração com sistemas de gestão e monitorização de dispositivos Windows

## Fluxo de trabalho de desenvolvimento

### Fase 1: Configuração do ambiente e das ferramentas

**Preparação do ambiente de desenvolvimento**
1. Instale o Visual Studio 2022 com as cargas de trabalho de C++ e .NET
2. Instale o Windows App SDK 1.8.1 ou posterior
3. Configure as ferramentas da CLI do Windows AI Foundry
4. Configure a extensão AI Toolkit para Visual Studio Code
5. Configure ferramentas de criação de perfis e monitorização do desempenho
6. Garanta uma configuração de compilação ARM64 para otimização em Copilot+ PC

**Configuração do repositório de amostras**
1. Clone o repositório [Windows App SDK Samples](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Navegue até `Samples/WindowsAIFoundry/cs-winui` para obter exemplos das APIs de IA do Windows
3. Navegue até `Samples/WindowsML` para obter exemplos abrangentes do Windows ML
4. Consulte os [requisitos de compilação](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) das plataformas de destino

**Explorar a AI Dev Gallery**
- Explore aplicações de exemplo e implementações de referência
- Teste as APIs de IA do Windows com demonstrações interativas
- Consulte o código-fonte para conhecer as melhores práticas e os padrões
- Identifique as amostras relevantes para o seu caso de utilização específico

### Fase 2: Seleção e integração de modelos

**Análise de requisitos**
- Defina os requisitos funcionais das capacidades de IA
- Estabeleça restrições de desempenho e objetivos de otimização
- Avalie os requisitos de privacidade e segurança
- Planeie a arquitetura de implementação e as estratégias de escalabilidade

**Avaliação de modelos**
- Utilize o Foundry Local para testar modelos de código aberto no seu caso de utilização
- Compare as APIs de IA do Windows com os requisitos de modelos personalizados
- Avalie os compromissos entre o tamanho do modelo, a precisão e a velocidade de inferência
- Crie protótipos de abordagens de integração com os modelos selecionados

### Fase 3: Desenvolvimento da aplicação

**Integração principal**
- Implemente a integração das APIs de IA do Windows com o tratamento de erros adequado
- Conceba interfaces de utilizador que acomodem fluxos de trabalho de processamento de IA
- Implemente estratégias de colocação em cache e otimização para a inferência de modelos
- Adicione telemetria e monitorização do desempenho das operações de IA

**Testes e validação**
- Teste as aplicações em diferentes configurações de hardware Windows
- Valide as métricas de desempenho em diversas condições de carga
- Implemente testes automatizados para garantir a fiabilidade das funcionalidades de IA
- Realize testes da experiência do utilizador com funcionalidades melhoradas por IA

### Fase 4: Otimização e implementação

**Otimização do desempenho**
- Analise o desempenho da aplicação nas configurações de hardware de destino
- Otimize a utilização da memória e as estratégias de carregamento de modelos
- Implemente comportamentos adaptáveis com base nas capacidades de hardware disponíveis
- Ajuste a experiência do utilizador aos diferentes cenários de desempenho

**Implementação em produção**
- Empacote as aplicações com as dependências adequadas dos modelos de IA
- Implemente mecanismos de atualização dos modelos e da lógica da aplicação
- Configure a monitorização e a análise para ambientes de produção
- Planeie estratégias de implementação gradual para implementações empresariais e destinadas aos consumidores

## Exemplos práticos de implementação

### Exemplo 1: Aplicação inteligente de processamento de documentos

Crie uma aplicação Windows que processe documentos com várias capacidades de IA:

**Tecnologias utilizadas:**
- Phi Silica para resumir documentos e responder a perguntas
- APIs de OCR para extrair texto de documentos digitalizados
- APIs de descrição de imagens para analisar gráficos e diagramas
- Modelos ONNX personalizados para classificação de documentos

**Abordagem de implementação:**
- Conceba uma arquitetura modular com componentes de IA intercambiáveis
- Implemente o processamento assíncrono de grandes lotes de documentos
- Adicione indicadores de progresso e suporte para cancelamento em operações de longa duração
- Inclua a capacidade de funcionamento offline para o processamento de documentos confidenciais

### Exemplo 2: Sistema de gestão de inventário para retalho

Crie um sistema de inventário com IA para aplicações de retalho:

**Tecnologias utilizadas:**
- Segmentação de imagens para identificação de produtos
- Modelos de visão personalizados para classificação de marcas e categorias
- Implementação de modelos linguísticos especializados para retalho com o Foundry Local
- Integração com sistemas de POS e de inventário existentes

**Abordagem de implementação:**
- Crie uma integração de câmara para a leitura de produtos em tempo real
- Implemente o reconhecimento de códigos de barras e de produtos por imagem
- Adicione consultas de inventário em linguagem natural com modelos linguísticos locais
- Conceba uma arquitetura escalável para implementação em várias lojas

### Exemplo 3: Assistente de documentação clínica

Desenvolva uma ferramenta de documentação clínica que proteja a privacidade:

**Tecnologias utilizadas:**
- Phi Silica para gerar notas clínicas e apoiar a tomada de decisões clínicas
- OCR para digitalizar registos clínicos manuscritos
- Modelos linguísticos médicos personalizados implementados através do Windows ML
- Armazenamento vetorial local para recuperação de conhecimento médico

**Abordagem de implementação:**
- Garanta o funcionamento totalmente offline para proteger a privacidade dos pacientes
- Implemente a validação e a sugestão de terminologia médica
- Adicione registos de auditoria para conformidade regulamentar
- Conceba a integração com sistemas de registos de saúde eletrónicos existentes

## Estratégias de otimização do desempenho

### Desenvolvimento com base no hardware

**Otimização da NPU**
- Conceba aplicações que tirem partido das capacidades da NPU nos Copilot+ PCs
- Implemente uma alternativa gradual para a GPU/e para a CPU nos dispositivos sem NPU
- Otimize os formatos dos modelos para a aceleração específica da NPU
- Monitorize a utilização da NPU e as características térmicas

**Gestão da memória**
- Implemente estratégias eficientes de carregamento e colocação de modelos em cache
- Utilize mapeamento de memória para reduzir o tempo de arranque de modelos de grandes dimensões
- Conceba aplicações que usem a memória de forma eficiente em dispositivos com recursos limitados
- Implemente a quantização de modelos para otimizar a memória

**Eficiência energética**
- Otimize as operações de IA para minimizar o consumo de energia
- Implemente processamento adaptável em função do estado da bateria
- Conceba um processamento em segundo plano eficiente para operações contínuas de IA
- Utilize ferramentas de criação de perfis de consumo para otimizar a utilização de energia

### Considerações sobre escalabilidade

**Multithreading**
- Conceba operações de IA seguras para threads, para processamento simultâneo
- Implemente uma distribuição eficiente do trabalho pelos núcleos disponíveis
- Utilize padrões/async/await para operações de IA sem bloqueio
- Planeie a otimização do conjunto de threads para diferentes configurações de hardware

**Estratégias de colocação em cache**
- Implemente um sistema inteligente de colocação em cache para operações de IA utilizadas frequentemente
- Conceba estratégias de invalidação da cache para atualizações de modelos
- Utilize uma cache persistente para operações de pré-processamento dispendiosas
- Implemente uma cache distribuída para cenários multiutilizador

## Melhores práticas de segurança e privacidade

### Proteção de dados

**Processamento local**
- Garanta que os dados confidenciais nunca saem do dispositivo local
- Implemente armazenamento seguro para modelos de IA e dados temporários
- Utilize as funcionalidades de segurança do Windows para criar uma sandbox para a aplicação
- Aplique encriptação aos modelos armazenados e aos resultados intermédios do processamento

**Segurança dos modelos**
- Valide a integridade dos modelos antes de os carregar e executar
- Implemente mecanismos seguros de atualização dos modelos
- Utilize modelos assinados para evitar adulterações
- Aplique controlos de acesso aos ficheiros de modelos e à configuração

### Considerações de conformidade

**Alinhamento regulamentar**
- Conceba aplicações que cumpram o RGPD, a HIPAA e outros requisitos regulamentares
- Implemente registos de auditoria dos processos de tomada de decisão da IA
- Disponibilize funcionalidades de transparência para os resultados gerados por IA
- Permita que os utilizadores controlem o processamento de dados por IA

**Segurança empresarial**
- Integre com as políticas de segurança empresarial do Windows
- Suporte a implementação gerida através de ferramentas de gestão empresarial
- Implemente controlos de acesso baseados em funções para as funcionalidades de IA
- Disponibilize controlos administrativos para as funcionalidades de IA

## Resolução de problemas e depuração

### Desafios comuns de desenvolvimento

**Problemas de configuração da compilação**
- Garanta a configuração da plataforma ARM64 para as amostras das APIs de IA do Windows
- Verifique a compatibilidade da versão do Windows App SDK (É necessária a versão 1.8.1 ou posterior)
- Verifique se a identidade do pacote está configurada corretamente (necessária para as APIs de IA do Windows)
- Valide se as ferramentas de compilação suportam a versão da framework de destino

**Problemas ao carregar modelos**
- Valide a compatibilidade dos modelos ONNX com o Windows ML
- Verifique a integridade dos ficheiros de modelos e os requisitos de formato
- Verifique os requisitos de capacidade de hardware dos modelos específicos
- Depure problemas de atribuição de memória durante o carregamento de modelos
- Garanta o registo do fornecedor de execução para aceleração de hardware

**Considerações sobre o modo de implementação**
- **Modo autónomo**: Totalmente suportado, mas com um pacote de implementação maior
- **Modo dependente da framework**: Menor ocupação, mas requer um runtime partilhado
- **Aplicações não empacotadas**: Deixaram de ser suportadas pelas APIs de IA do Windows
- Utilize `dotnet run -p:Platform=ARM64 -p:SelfContained=true` para implementação autónoma ARM64

**Problemas de desempenho**
- Analise o desempenho da aplicação em diferentes configurações de hardware
- Identifique os estrangulamentos nos pipelines de processamento de IA
- Otimize as operações de pré-processamento e pós-processamento de dados
- Implemente monitorização e alertas de desempenho

**Dificuldades de integração**
- Depure problemas de integração da API com o tratamento de erros adequado
- Valide os formatos dos dados de entrada e os requisitos de pré-processamento
- Teste cuidadosamente os casos limite e as condições de erro
- Implemente registos abrangentes para depurar problemas em produção

### Ferramentas e técnicas de depuração

**Integração com o Visual Studio**
- Utilize o depurador do AI Toolkit para analisar a execução dos modelos
- Implemente a criação de perfis de desempenho para operações de IA
- Depure operações de IA assíncronas com o tratamento adequado de exceções
- Utilize ferramentas de criação de perfis de memória para otimização

**Ferramentas do Windows AI Foundry**
- Tire partido da CLI do Foundry Local para testar e validar modelos
- Utilize ferramentas de teste das APIs de IA do Windows para verificar a integração
- Implemente registos personalizados para monitorizar operações de IA
- Crie testes automatizados para garantir a fiabilidade das funcionalidades de IA

## Prepare as suas aplicações para o futuro

### Tecnologias emergentes

**Hardware de próxima geração**
- Conceba aplicações que tirem partido das futuras capacidades das NPU
- Prepare-se para modelos maiores e mais complexos
- Implemente arquiteturas adaptáveis a hardware em evolução
- Considere algoritmos preparados para a computação quântica, para garantir a compatibilidade futura

**Capacidades avançadas de IA**
- Prepare-se para a integração de IA multimodal em mais tipos de dados
- Planeie a colaboração de IA em tempo real entre vários dispositivos
- Conceba aplicações com capacidades de aprendizagem federada
- Considere arquiteturas híbridas de inteligência na periferia e na cloud

### Aprendizagem e adaptação contínuas

**Atualizações de modelos**
- Implemente mecanismos de atualização de modelos sem interrupções
- Conceba aplicações capazes de se adaptar a melhorias nas capacidades dos modelos
- Planeie a compatibilidade com versões anteriores dos modelos existentes
- Implemente testes/A/B para avaliar o desempenho dos modelos

**Evolução das funcionalidades**
- Conceba arquiteturas modulares que acomodem novas capacidades de IA
- Planeie a integração de novas APIs de IA do Windows
- Implemente sinalizadores de funcionalidades para uma disponibilização gradual de capacidades
- Conceba interfaces de utilizador que se adaptem às funcionalidades de IA melhoradas

## Conclusão

O desenvolvimento de IA na periferia com Windows representa a convergência de capacidades de IA poderosas com a plataforma Windows, robusta, segura e escalável. Ao dominar o ecossistema Windows AI Foundry, os programadores podem criar aplicações inteligentes que proporcionam experiências de utilizador excecionais, mantendo os mais elevados padrões de privacidade, segurança e desempenho.

A combinação das APIs de IA do Windows, do Foundry Local e do Windows ML oferece uma base sem paralelo para criar a próxima geração de aplicações Windows inteligentes. À medida que a IA continua a evoluir, a plataforma Windows garante que as suas aplicações acompanham as tecnologias emergentes, mantendo a compatibilidade e o desempenho em todo o diversificado ecossistema de hardware Windows.

Quer esteja a criar aplicações para consumidores, soluções empresariais ou ferramentas especializadas para um setor, o desenvolvimento de IA na periferia com Windows permite-lhe criar experiências inteligentes, responsivas e profundamente integradas, que tiram partido de todo o potencial dos dispositivos Windows modernos.

## Recursos adicionais

### Documentação e aprendizagem
- [Documentação do Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referência das APIs de IA do Windows](https://learn.microsoft.com/windows/ai/apis/)
- [Começar a criar uma aplicação com as APIs de IA do Windows](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Introdução ao Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Descrição geral do Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Requisitos de sistema do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configuração do ambiente de desenvolvimento do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repositórios de amostras e código
- [Amostras do Windows App SDK - Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Amostras do Windows App SDK - Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Exemplos de inferência do ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repositório de amostras do Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Ferramentas de desenvolvimento
- [AI Toolkit para Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Amostras de IA do Windows](https://learn.microsoft.com/windows/ai/samples/)
- [Ferramentas de conversão de modelos](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Suporte técnico
- [Documentação do Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentação do ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentação do Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Comunicar problemas - Amostras do Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Comunidade e suporte
- [Comunidade de programadores do Windows](https://developer.microsoft.com/en-us/windows/)
- [Blogue do Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Formação em IA do Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Este guia foi concebido para evoluir com o ecossistema de IA do Windows, que avança rapidamente. As atualizações regulares garantem o alinhamento com as mais recentes capacidades da plataforma e as melhores práticas de desenvolvimento.*

[08. Trabalhar com o Microsoft Foundry Local - Kit de ferramentas completo para programadores](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->