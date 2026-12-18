# Capítulo 07: Exemplos de EdgeAI

A IA de borda representa a convergência da inteligência artificial com a computação de borda, permitindo o processamento inteligente diretamente nos dispositivos, sem depender de conectividade com a nuvem. Este capítulo explora cinco implementações distintas de EdgeAI em diferentes plataformas e frameworks, mostrando a versatilidade e o poder de executar modelos de IA na borda.

## 1. EdgeAI no NVIDIA Jetson Orin Nano

O NVIDIA Jetson Orin Nano representa um avanço na computação de IA de borda acessível, oferecendo até 67 TOPS de desempenho em IA em um formato compacto do tamanho de um cartão de crédito. Essa poderosa plataforma de IA de borda democratiza o desenvolvimento de IA generativa para entusiastas, estudantes e desenvolvedores profissionais.

### Principais recursos
- Oferece até 67 TOPS de desempenho em IA — uma melhoria de 1,7 vez em relação ao antecessor
- 1024 núcleos CUDA e até 32 Tensor Cores para processamento de IA
- CPU Arm Cortex-A78AE v8.2 de 64 bits e 6 núcleos, com frequência máxima de 1,5 GHz
- Com preço de apenas $249, oferecendo a desenvolvedores, estudantes e criadores a plataforma mais acessível e econômica

### Aplicações
O Jetson Orin Nano é excelente para executar modelos modernos de IA generativa, incluindo transformers de visão, grandes modelos de linguagem e modelos de visão e linguagem. Ele foi projetado especificamente para casos de uso de IA generativa e agora é possível executar vários LLMs em um dispositivo que cabe na palma da mão. Entre os casos de uso populares estão robótica com IA, drones inteligentes, câmeras inteligentes e dispositivos autônomos de borda.

**Saiba mais**: [O supercomputador Jetson Orin Nano da NVIDIA: a próxima grande novidade em EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI em aplicativos móveis com .NET MAUI e ONNX Runtime GenAI

Esta solução demonstra como integrar IA generativa e grandes modelos de linguagem (LLMs) em aplicativos móveis multiplataforma usando .NET MAUI (Multi-platform App UI) e ONNX Runtime GenAI. Essa abordagem permite que desenvolvedores .NET criem aplicativos móveis sofisticados com IA, executados nativamente em dispositivos Android e iOS.

### Principais recursos
- Baseado no framework .NET MAUI, oferecendo uma única base de código para aplicativos Android e iOS
- A integração com ONNX Runtime GenAI permite executar modelos de IA generativa diretamente em dispositivos móveis
- Oferece suporte a vários aceleradores de hardware desenvolvidos para dispositivos móveis, incluindo CPU, GPU e processadores especializados em IA móvel
- Otimizações específicas para cada plataforma, como CoreML no iOS e NNAPI no Android, por meio do ONNX Runtime
- Implementa o ciclo completo de IA generativa, incluindo pré e pós-processamento, inferência, processamento de logits, busca e amostragem, e gerenciamento de cache KV

### Benefícios para o desenvolvimento
A abordagem .NET MAUI permite que os desenvolvedores aproveitem suas habilidades existentes em C# e .NET ao criar aplicativos de IA multiplataforma. O framework ONNX Runtime GenAI oferece suporte a várias arquiteturas de modelos, incluindo Llama, Mistral, Phi, Gemma e muitas outras. Os kernels ARM64 otimizados aceleram a multiplicação de matrizes quantizadas INT4, garantindo desempenho eficiente em hardware móvel e mantendo a familiar experiência de desenvolvimento .NET.

### Casos de uso
Esta solução é ideal para desenvolvedores que desejam criar aplicativos móveis com IA usando tecnologias .NET, incluindo chatbots inteligentes, aplicativos de reconhecimento de imagens, ferramentas de tradução de idiomas e sistemas de recomendação personalizados que funcionam inteiramente no dispositivo, proporcionando mais privacidade e capacidade de uso offline.

**Saiba mais**: [Exemplo de ONNX Runtime GenAI com .NET MAUI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI no Azure com o mecanismo de Small Language Models

A solução EdgeAI da Microsoft baseada no Azure se concentra na implantação de pequenos modelos de linguagem (SLMs) com eficiência em ambientes híbridos de nuvem e borda. Essa abordagem preenche a lacuna entre os serviços de IA em escala de nuvem e os requisitos de implantação na borda.

### Vantagens da arquitetura
- Integração perfeita com os serviços de IA do Azure
- Execute SLMs/LLMs e modelos multimodais no dispositivo e na nuvem com o ONNX Runtime
- Otimizado para implantação em escala empresarial
- Suporte a atualizações e gerenciamento contínuos dos modelos

### Casos de uso
A implementação de EdgeAI no Azure é excelente em cenários que exigem implantação de IA de nível empresarial com recursos de gerenciamento na nuvem. Isso inclui processamento inteligente de documentos, análise em tempo real e fluxos de trabalho híbridos de IA que aproveitam recursos de computação na nuvem e na borda.

**Saiba mais**: [Mecanismo de SLM do Azure EdgeAI](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI com Windows ML](./windowdeveloper.md)

O Windows ML é o runtime de ponta da Microsoft, otimizado para inferência de modelos no dispositivo com alto desempenho e implantação simplificada, e serve como base do Windows AI Foundry. Essa plataforma permite que desenvolvedores criem aplicativos do Windows com IA que aproveitam todo o potencial do hardware de PCs.

### Recursos da plataforma
- Funciona em todos os PCs com Windows 11 que executam a versão 24H2 (build 26100) ou superior
- Funciona em todos os hardwares de PC x64 e ARM64, inclusive em PCs sem NPU ou GPU
- Permite que desenvolvedores usem seus próprios modelos e os implantem com eficiência em todo o ecossistema de parceiros de silício, incluindo AMD, Intel, NVIDIA e Qualcomm, abrangendo CPU, GPU e NPU
- Com as APIs de infraestrutura, os desenvolvedores não precisam mais criar várias compilações do aplicativo para atender a diferentes tipos de silício

### Benefícios para desenvolvedores
O Windows ML abstrai o hardware e os provedores de execução, permitindo que você se concentre em escrever seu código. Além disso, o Windows ML é atualizado automaticamente para oferecer suporte às mais recentes NPUs, GPUs e CPUs assim que são lançadas. A plataforma fornece um framework unificado para o desenvolvimento de IA em todo o diversificado ecossistema de hardware do Windows.

**Saiba mais**: 
- [Visão geral do Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Guia de desenvolvimento de EdgeAI para Windows](./windowdeveloper.md) - Guia abrangente de desenvolvimento de IA de borda para Windows

## [5. EdgeAI com aplicativos Foundry Local](./foundrylocal.md)

O Foundry Local permite que desenvolvedores para Windows e Mac criem aplicativos de geração aumentada por recuperação (RAG) usando recursos locais em .NET, combinando modelos de linguagem locais com recursos de busca semântica. Essa abordagem oferece soluções de IA voltadas à privacidade, que funcionam inteiramente na infraestrutura local.

### Arquitetura técnica
- Combina o modelo de linguagem Phi, incorporações locais e Semantic Kernel para criar um cenário de RAG
- Usa incorporações como vetores (matrizes) de valores de ponto flutuante que representam o conteúdo e seu significado semântico
- O Semantic Kernel atua como orquestrador principal, integrando o Phi e os Smart Components para criar um pipeline de RAG contínuo
- Oferece suporte a bancos de dados vetoriais locais, incluindo SQLite e Qdrant

### Benefícios da implementação
RAG, ou geração aumentada por recuperação, é apenas uma maneira sofisticada de dizer “pesquise algumas informações e coloque-as no prompt”. Essa implementação local garante a privacidade dos dados e fornece respostas inteligentes fundamentadas em bases de conhecimento personalizadas. Essa abordagem é especialmente valiosa em cenários empresariais que exigem soberania de dados e capacidade de operação offline.

**Saiba mais**: 
- [Foundry Local](./foundrylocal.md)
- [Exemplos de RAG com Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

O Microsoft Foundry Local fornece um servidor REST compatível com OpenAI, baseado no ONNX Runtime, para executar modelos localmente no Windows. Abaixo está um resumo rápido e validado; consulte a documentação oficial para obter todos os detalhes.

- Comece aqui: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitetura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referência da CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Guia completo do Windows neste repositório: [foundrylocal.md](./foundrylocal.md)

Instalar ou atualizar no Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Explore as categorias da CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Execute um modelo e descubra o endpoint dinâmico:
```cmd
foundry run qwen3-0.6b
foundry server status
```

No exemplo do Windows Foundry Local v2.5.0, `qwen3-0.6b` é o alias da CLI. A disponibilidade de modelos e variantes pode depender do dispositivo de destino; consulte o [guia do Foundry Local](./foundrylocal.md) para ver os detalhes do catálogo.

Verificação rápida da REST para listar modelos (substitua PORT pelo valor de status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Dicas:
- Integração com SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Use seu próprio modelo (compilar): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Recursos de desenvolvimento de EdgeAI para Windows

Para desenvolvedores que trabalham especificamente com a plataforma Windows, criamos um guia abrangente que aborda todo o ecossistema de EdgeAI do Windows. Este recurso apresenta informações detalhadas sobre o Windows AI Foundry, incluindo APIs, ferramentas e práticas recomendadas para o desenvolvimento de EdgeAI no Windows.

### Plataforma Windows AI Foundry
A plataforma Windows AI Foundry oferece um conjunto abrangente de ferramentas e APIs projetadas especificamente para o desenvolvimento de IA de borda em dispositivos Windows. Isso inclui suporte especializado a hardware acelerado por NPU, integração com Windows ML e técnicas de otimização específicas da plataforma.

**Guia abrangente**: [Guia de desenvolvimento de EdgeAI para Windows](./windowdeveloper.md)

Este guia aborda:
- Visão geral da plataforma Windows AI Foundry e seus componentes
- API Phi Silica para inferência eficiente em hardware NPU
- APIs de visão computacional para processamento de imagens e OCR
- Integração e otimização do runtime Windows ML
- CLI do Foundry Local para desenvolvimento e testes locais
- Estratégias de otimização de hardware para dispositivos Windows
- Exemplos práticos de implementação e práticas recomendadas

### [AI Toolkit para desenvolvimento de IA de borda](./aitoolkit.md)
Para desenvolvedores que usam o Visual Studio Code, a extensão AI Toolkit oferece um ambiente de desenvolvimento abrangente, projetado especificamente para criar, testar e implantar aplicativos de IA de borda. Esse kit de ferramentas simplifica todo o fluxo de trabalho de desenvolvimento de IA de borda no VS Code.

**Guia de desenvolvimento**: [AI Toolkit para desenvolvimento de IA de borda](./aitoolkit.md)

O guia do AI Toolkit aborda:
- Descoberta e seleção de modelos para implantação na borda
- Fluxos de trabalho de testes e otimização locais
- Integração de ONNX e Ollama para modelos de borda
- Técnicas de conversão e quantização de modelos
- Desenvolvimento de agentes para cenários de borda
- Avaliação e monitoramento de desempenho
- Preparação para implantação e práticas recomendadas

## Conclusão

Essas cinco implementações de EdgeAI demonstram a maturidade e a diversidade das soluções de IA de borda disponíveis atualmente. De dispositivos de borda acelerados por hardware, como o Jetson Orin Nano, a frameworks de software, como ONNX Runtime GenAI e Windows ML, os desenvolvedores têm opções sem precedentes para implantar aplicativos inteligentes na borda. 

O ponto em comum entre todas essas plataformas é a democratização dos recursos de IA, tornando o aprendizado de máquina sofisticado acessível a desenvolvedores com diferentes níveis de experiência e para diversos casos de uso. Seja para criar aplicativos móveis, softwares para desktop ou sistemas incorporados, essas soluções de EdgeAI oferecem a base para a próxima geração de aplicativos inteligentes que operam com eficiência e privacidade na borda.

Cada plataforma oferece vantagens únicas: Jetson Orin Nano para computação de borda acelerada por hardware, ONNX Runtime GenAI para desenvolvimento móvel multiplataforma, Azure EdgeAI para integração empresarial entre nuvem e borda, Windows ML para aplicativos nativos do Windows e Foundry Local para implementações de RAG voltadas à privacidade. Juntas, elas representam um ecossistema abrangente para o desenvolvimento de EdgeAI.

[Próximo: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->