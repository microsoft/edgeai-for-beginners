# Capítulo 07: Exemplos de EdgeAI

A Edge AI representa a convergência entre a inteligência artificial e a computação periférica, permitindo o processamento inteligente diretamente nos dispositivos, sem depender da ligação à cloud. Este capítulo explora cinco implementações distintas de EdgeAI em diferentes plataformas e estruturas, demonstrando a versatilidade e o poder da execução de modelos de IA na periferia.

## 1. EdgeAI no NVIDIA Jetson Orin Nano

O NVIDIA Jetson Orin Nano representa um avanço revolucionário na computação de IA periférica acessível, oferecendo até 67 TOPS de desempenho de IA num formato compacto do tamanho de um cartão de crédito. Esta poderosa plataforma de IA periférica democratiza o desenvolvimento de IA generativa para entusiastas, estudantes e programadores profissionais.

### Principais funcionalidades
- Oferece até 67 TOPS de desempenho de IA — uma melhoria de 1,7x em relação ao modelo anterior
- 1024 núcleos CUDA e até 32 núcleos Tensor para processamento de IA
- CPU Arm Cortex-A78AE v8.2 de 64 bits e 6 núcleos, com frequência máxima de 1,5 GHz
- Com um preço de apenas $249, oferece aos programadores, estudantes e criadores a plataforma mais económica e acessível

### Aplicações
O Jetson Orin Nano é excelente na execução de modelos modernos de IA generativa, incluindo transformadores de visão, modelos de linguagem de grande dimensão e modelos de visão-linguagem. Foi concebido especificamente para casos de utilização de IA generativa e agora é possível executar vários LLMs num dispositivo que cabe na palma da mão. Entre os casos de utilização populares incluem-se a robótica com IA, drones inteligentes, câmaras inteligentes e dispositivos periféricos autónomos.

**Saiba mais**: [NVIDIA Jetson Orin Nano SuperComputer: a próxima grande novidade em EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI em aplicações móveis com .NET MAUI e ONNX Runtime GenAI

Esta solução demonstra como integrar a IA generativa e os modelos de linguagem de grande dimensão (LLMs) em aplicações móveis multiplataforma com .NET MAUI (Multi-platform App UI) e ONNX Runtime GenAI. Esta abordagem permite aos programadores .NET criar aplicações móveis sofisticadas com IA, que são executadas nativamente em dispositivos Android e iOS.

### Principais funcionalidades
- Baseada na estrutura .NET MAUI, que fornece uma única base de código para aplicações Android e iOS
- A integração com ONNX Runtime GenAI permite executar modelos de IA generativa diretamente em dispositivos móveis
- Suporta vários aceleradores de hardware concebidos para dispositivos móveis, incluindo CPU, GPU e processadores móveis especializados em IA
- Otimizações específicas para cada plataforma, como CoreML para iOS e NNAPI para Android, através do ONNX Runtime
- Implementa todo o ciclo de IA generativa, incluindo pré-processamento e pós-processamento, inferência, processamento de logits, pesquisa e amostragem, e gestão da cache KV

### Vantagens do desenvolvimento
A abordagem .NET MAUI permite aos programadores tirar partido das competências que já têm em C# e .NET enquanto criam aplicações de IA multiplataforma. A estrutura ONNX Runtime GenAI suporta várias arquiteturas de modelos, incluindo Llama, Mistral, Phi, Gemma e muitas outras. Os kernels ARM64 otimizados aceleram a multiplicação de matrizes quantizadas INT4, garantindo um desempenho eficiente em hardware móvel e mantendo a experiência de desenvolvimento .NET familiar.

### Casos de utilização
Esta solução é ideal para programadores que pretendam criar aplicações móveis com IA utilizando tecnologias .NET, incluindo chatbots inteligentes, aplicações de reconhecimento de imagens, ferramentas de tradução de idiomas e sistemas de recomendação personalizados, executados inteiramente no dispositivo para maior privacidade e funcionamento sem ligação à Internet.

**Saiba mais**: [Exemplo de .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI no Azure com o Small Language Models Engine

A solução EdgeAI da Microsoft baseada no Azure centra-se na implementação eficiente de modelos de linguagem pequenos (SLMs) em ambientes híbridos de cloud e periferia. Esta abordagem faz a ponte entre os serviços de IA à escala da cloud e os requisitos de implementação na periferia.

### Vantagens da arquitetura
- Integração perfeita com os serviços Azure AI
- Executa SLMs/LLMs e modelos multimodais no dispositivo e na cloud com ONNX Runtime
- Otimizada para implementações à escala empresarial
- Suporte para atualizações e gestão contínuas de modelos

### Casos de utilização
A implementação de EdgeAI no Azure é especialmente adequada a cenários que exigem uma implementação de IA de nível empresarial com capacidades de gestão na cloud. Incluem-se aqui o processamento inteligente de documentos, a análise em tempo real e os fluxos de trabalho híbridos de IA que tiram partido dos recursos de computação na cloud e na periferia.

**Saiba mais**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI com Windows ML](./windowdeveloper.md)

O Windows ML é o runtime de ponta da Microsoft, otimizado para inferência de modelos eficiente no dispositivo e uma implementação simplificada, servindo de base ao Windows AI Foundry. Esta plataforma permite aos programadores criar aplicações Windows com IA que tiram partido de todo o potencial do hardware dos PCs.

### Capacidades da plataforma
- Funciona em todos os PCs com Windows 11 que executem a versão 24H2 (compilação 26100) ou posterior
- Funciona em todo o hardware de PC x64 e ARM64, incluindo PCs sem NPU ou GPU
- Permite aos programadores utilizar os seus próprios modelos e implementá-los de forma eficiente em todo o ecossistema de parceiros de silício, incluindo AMD, Intel, NVIDIA e Qualcomm, abrangendo CPU, GPU e NPU
- Com a utilização de APIs de infraestrutura, os programadores já não precisam de criar várias compilações da aplicação para suportar diferentes tipos de silício

### Vantagens para os programadores
O Windows ML abstrai o hardware e os fornecedores de execução, para que se possa concentrar na escrita do código. Além disso, o Windows ML é atualizado automaticamente para suportar as mais recentes NPUs, GPUs e CPUs à medida que são lançadas. A plataforma fornece uma estrutura unificada para o desenvolvimento de IA em todo o diversificado ecossistema de hardware Windows.

**Saiba mais**: 
- [Descrição geral do Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Guia de desenvolvimento de EdgeAI para Windows](./windowdeveloper.md) - Guia abrangente para o desenvolvimento de Edge AI para Windows

## [5. EdgeAI com aplicações Foundry Local](./foundrylocal.md)

O Foundry Local permite aos programadores de Windows e Mac criar aplicações de geração aumentada por recuperação (RAG) com recursos locais em .NET, combinando modelos de linguagem locais com capacidades de pesquisa semântica. Esta abordagem proporciona soluções de IA centradas na privacidade, que funcionam inteiramente em infraestruturas locais.

### Arquitetura técnica
- Combina o modelo de linguagem Phi, embeddings locais e Semantic Kernel para criar um cenário RAG
- Utiliza embeddings como vetores (matrizes) de valores de vírgula flutuante que representam o conteúdo e o seu significado semântico
- O Semantic Kernel funciona como orquestrador principal, integrando o Phi e os Smart Components para criar um pipeline RAG contínuo
- Suporte para bases de dados vetoriais locais, incluindo SQLite e Qdrant

### Vantagens da implementação
RAG, ou geração aumentada por recuperação, é apenas uma forma elaborada de dizer «procurar algumas coisas e colocá-las no prompt». Esta implementação local garante a privacidade dos dados e fornece respostas inteligentes fundamentadas em bases de conhecimento personalizadas. Esta abordagem é particularmente valiosa em cenários empresariais que exigem soberania dos dados e capacidade de funcionamento offline.

**Saiba mais**: 
- [Foundry Local](./foundrylocal.md)
- [Exemplos de RAG com Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Foundry Local no Windows

O Microsoft Foundry Local disponibiliza um servidor REST compatível com OpenAI, com tecnologia ONNX Runtime, para executar modelos localmente no Windows. Segue-se um resumo breve e validado; consulte a documentação oficial para obter todos os detalhes.

- Introdução: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitetura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referência da CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Guia completo do Windows neste repositório: [foundrylocal.md](./foundrylocal.md)

Instalar ou atualizar no Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Explorar categorias da CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Executar um modelo e descobrir o endpoint dinâmico:
```cmd
foundry run qwen3-0.6b
foundry server status
```

No exemplo do Windows Foundry Local v2.5.0, `qwen3-0.6b` é o alias da CLI. A disponibilidade dos modelos e das variantes pode depender do dispositivo de destino; consulte o [guia do Foundry Local](./foundrylocal.md) para obter detalhes sobre o catálogo.

Verificação rápida de REST para listar modelos (substitua PORT pelo valor de status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Sugestões:
- Integração com SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Utilizar o seu próprio modelo (compilar): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Recursos de desenvolvimento de EdgeAI para Windows

Criámos um guia abrangente para os programadores que se centram especificamente na plataforma Windows, que abrange todo o ecossistema EdgeAI do Windows. Este recurso fornece informações detalhadas sobre o Windows AI Foundry, incluindo APIs, ferramentas e práticas recomendadas para o desenvolvimento de EdgeAI no Windows.

### Plataforma Windows AI Foundry
A plataforma Windows AI Foundry disponibiliza um conjunto abrangente de ferramentas e APIs concebido especificamente para o desenvolvimento de Edge AI em dispositivos Windows. Inclui suporte especializado para hardware acelerado por NPU, integração com Windows ML e técnicas de otimização específicas da plataforma.

**Guia abrangente**: [Guia de desenvolvimento de EdgeAI para Windows](./windowdeveloper.md)

Este guia aborda:
- Descrição geral e componentes da plataforma Windows AI Foundry
- API Phi Silica para inferência eficiente em hardware NPU
- APIs de visão por computador para processamento de imagens e OCR
- Integração e otimização do runtime Windows ML
- CLI Foundry Local para desenvolvimento e testes locais
- Estratégias de otimização de hardware para dispositivos Windows
- Exemplos práticos de implementação e práticas recomendadas

### [AI Toolkit para desenvolvimento de Edge AI](./aitoolkit.md)
Para os programadores que utilizam o Visual Studio Code, a extensão AI Toolkit proporciona um ambiente de desenvolvimento abrangente, concebido especificamente para criar, testar e implementar aplicações de Edge AI. Este conjunto de ferramentas simplifica todo o fluxo de trabalho de desenvolvimento de Edge AI no VS Code.

**Guia de desenvolvimento**: [AI Toolkit para desenvolvimento de Edge AI](./aitoolkit.md)

O guia do AI Toolkit aborda:
- Descoberta e seleção de modelos para implementação na periferia
- Fluxos de trabalho de testes e otimização locais
- Integração de ONNX e Ollama para modelos de periferia
- Técnicas de conversão e quantização de modelos
- Desenvolvimento de agentes para cenários de periferia
- Avaliação e monitorização do desempenho
- Preparação da implementação e práticas recomendadas

## Conclusão

Estas cinco implementações de EdgeAI demonstram a maturidade e diversidade das soluções de IA periférica atualmente disponíveis. Desde dispositivos de computação periférica acelerados por hardware, como o Jetson Orin Nano, a estruturas de software como ONNX Runtime GenAI e Windows ML, os programadores dispõem de opções sem precedentes para implementar aplicações inteligentes na periferia. 

O elemento comum a todas estas plataformas é a democratização das capacidades de IA, tornando a aprendizagem automática sofisticada acessível a programadores com diferentes níveis de competências e para diversos casos de utilização. Quer se trate de criar aplicações móveis, software de ambiente de trabalho ou sistemas incorporados, estas soluções de EdgeAI fornecem a base para a próxima geração de aplicações inteligentes que funcionam de forma eficiente e privada na periferia.

Cada plataforma oferece vantagens únicas: Jetson Orin Nano para computação periférica acelerada por hardware, ONNX Runtime GenAI para desenvolvimento móvel multiplataforma, Azure EdgeAI para integração empresarial entre cloud e periferia, Windows ML para aplicações nativas do Windows e Foundry Local para implementações RAG centradas na privacidade. Em conjunto, representam um ecossistema abrangente para o desenvolvimento de EdgeAI.

[Próximo: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->