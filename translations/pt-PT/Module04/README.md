# Capítulo 04: Conversão de Formatos e Quantização de Modelos - Visão Geral do Capítulo

O surgimento da IA de periferia tornou a conversão de formatos e a quantização de modelos tecnologias essenciais para implementar capacidades sofisticadas de aprendizagem automática em dispositivos com recursos limitados. Este capítulo abrangente oferece um guia completo para compreender, implementar e otimizar modelos para cenários de implementação na periferia.

## 📚 Estrutura do Capítulo e Percurso de Aprendizagem

Este capítulo está organizado em sete secções progressivas, cada uma das quais se baseia na anterior para proporcionar uma compreensão abrangente da otimização de modelos para computação na periferia:

---

## [Secção 1: Fundamentos da Conversão de Formatos e da Quantização de Modelos](./01.Introduce.md)

### 🎯 Visão geral
Esta secção fundamental estabelece o enquadramento teórico para a otimização de modelos em ambientes de computação na periferia, abordando os níveis de precisão da quantização, de 1 bit a 8 bits, e as principais estratégias de conversão de formatos.

**Tópicos principais:**
- Sistema de classificação da precisão (precisão ultrabaixa, baixa e média)
- Vantagens e casos de utilização dos formatos GGUF e ONNX
- Vantagens da quantização para a eficiência operacional e a flexibilidade de implementação
- Comparações de desempenho e da ocupação de memória

**Resultados da aprendizagem:**
- Compreender os níveis e as classificações da quantização
- Identificar técnicas de conversão de formatos adequadas
- Conhecer estratégias avançadas de otimização para implementação na periferia

---

## [Secção 2: Guia de Implementação do Llama.cpp](./02.Llamacpp.md)

### 🎯 Visão geral
Tutorial abrangente para implementar o Llama.cpp, uma poderosa estrutura C++ que permite uma inferência eficiente de Grandes Modelos de Linguagem, com configuração mínima em diversas configurações de hardware.

**Tópicos principais:**
- Instalação nas plataformas Windows, macOS e Linux
- Conversão para o formato GGUF e vários níveis de quantização (Q2_K a Q8_0)
- Aceleração por hardware com CUDA, Metal, OpenCL e Vulkan
- Integração com Python e estratégias de implementação em produção

**Resultados da aprendizagem:**
- Dominar a instalação multiplataforma e a compilação a partir do código-fonte
- Implementar técnicas de quantização e otimização de modelos
- Implementar modelos em modo de servidor com integração de API REST

---

## [Secção 3: Conjunto de Ferramentas de Otimização Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Visão geral
Exploração do Microsoft Olive, um conjunto de ferramentas de otimização de modelos com consciência do hardware e mais de 40 componentes de otimização integrados, concebido para a implementação de modelos de nível empresarial em diversas plataformas de hardware.

**Tópicos principais:**
- Funcionalidades de otimização automática com quantização dinâmica e estática
- Inteligência com consciência do hardware para implementação em CPU, GPU e NPU
- Suporte para modelos populares (Llama, Phi, Qwen, Gemma) pronto a utilizar
- Integração empresarial com o Azure ML e fluxos de trabalho de produção

**Resultados da aprendizagem:**
- Tirar partido da otimização automatizada para várias arquiteturas de modelos
- Implementar estratégias de implementação multiplataforma
- Estabelecer fluxos de otimização preparados para utilização empresarial

---

## [Secção 4: Conjunto de Ferramentas de Otimização OpenVINO](./04.openvino.md)

### 🎯 Visão geral
Exploração abrangente do conjunto de ferramentas OpenVINO da Intel, uma plataforma de código aberto para implementar soluções de IA de elevado desempenho em ambientes na cloud, nas instalações e na periferia, com o avançado Neural Network Compression Framework (NNCF) funcionalidades.

**Tópicos principais:**
- Implementação multiplataforma com aceleração por hardware (CPU, GPU, VPU, aceleradores de IA)
- Neural Network Compression Framework (NNCF) para quantização e poda avançadas
- OpenVINO GenAI para otimização e implementação de grandes modelos de linguagem
- Funcionalidades de servidor de modelos de nível empresarial e estratégias de implementação escaláveis

**Resultados da aprendizagem:**
- Dominar os fluxos de trabalho de conversão e otimização de modelos OpenVINO
- Implementar técnicas avançadas de quantização com NNCF
- Implementar modelos otimizados em diversas plataformas de hardware com o Model Server

---

## [Secção 5: Análise Aprofundada da Estrutura Apple MLX](./05.AppleMLX.md)

### 🎯 Visão geral
Abordagem abrangente da Apple MLX, uma estrutura revolucionária concebida especificamente para a aprendizagem automática eficiente em Apple Silicon, com destaque para as capacidades de Grandes Modelos de Linguagem e a implementação local.

**Tópicos principais:**
- Vantagens da arquitetura de memória unificada e Metal Performance Shaders
- Suporte para os modelos LLaMA, Mistral, Phi-3, Qwen e Code Llama
- Ajuste fino LoRA para personalização eficiente de modelos
- Integração com o Hugging Face e suporte para quantização (4 e 8 bits)

**Resultados da aprendizagem:**
- Dominar a otimização para Apple Silicon na implementação de LLM
- Implementar técnicas de ajuste fino e personalização de modelos
- Criar aplicações de IA empresariais com funcionalidades de privacidade reforçadas

---

## [Secção 6: Síntese do Fluxo de Desenvolvimento de IA na Periferia](./06.workflow-synthesis.md)

### 🎯 Visão geral
Síntese abrangente de todas as estruturas de otimização em fluxos de trabalho unificados, matrizes de decisão e boas práticas para a implementação de IA na periferia pronta para produção, em diversas plataformas e casos de utilização, incluindo ambientes móveis, de secretária e na cloud.

**Tópicos principais:**
- Arquitetura de fluxo de trabalho unificada que integra várias estruturas de otimização
- Árvores de decisão para a seleção de estruturas e análise das contrapartidas de desempenho
- Validação da prontidão para produção e estratégias abrangentes de implementação
- Estratégias para preparar o futuro perante novos modelos e hardware emergente

**Resultados da aprendizagem:**
- Dominar a seleção sistemática de estruturas com base nos requisitos e nas restrições
- Implementar pipelines de IA na periferia de nível de produção com monitorização abrangente
- Conceber fluxos de trabalho adaptáveis que evoluem com as tecnologias e os requisitos emergentes

---

## [Secção 7: Conjunto de Ferramentas de Otimização Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Visão geral
Exploração abrangente do Qualcomm QNN (Qualcomm Neural Network), uma estrutura unificada de inferência de IA concebida para tirar partido da arquitetura de computação heterogénea da Qualcomm, incluindo a NPU Hexagon, a GPU Adreno e a CPU Kryo, para obter o máximo desempenho e eficiência energética em dispositivos móveis e de periferia.

**Tópicos principais:**
- Computação heterogénea com acesso unificado a NPU, GPU e CPU
- Otimização com consciência do hardware para plataformas Snapdragon, com distribuição inteligente da carga de trabalho
- Técnicas avançadas de quantização (INT8, INT16, precisão mista) para implementação móvel
- Inferência energeticamente eficiente, otimizada para dispositivos alimentados por bateria e aplicações em tempo real

**Resultados da aprendizagem:**
- Dominar a aceleração por hardware da Qualcomm para a implementação de IA móvel
- Implementar estratégias de otimização energeticamente eficientes para a computação na periferia
- Implementar modelos prontos para produção em todo o ecossistema Qualcomm, com desempenho otimizado

---

## 🎯 Resultados da Aprendizagem do Capítulo

Após a conclusão deste capítulo abrangente, os leitores serão capazes de:

### **Domínio técnico**
- Compreender profundamente os níveis de quantização e as suas aplicações práticas
- Adquirir experiência prática com várias estruturas de otimização
- Desenvolver competências de implementação em produção para ambientes de computação na periferia

### **Compreensão estratégica**
- Desenvolver capacidade para selecionar otimizações com consciência do hardware
- Tomar decisões informadas sobre as contrapartidas de desempenho
- Adotar estratégias de implementação e monitorização preparadas para utilização empresarial

### **Referências de desempenho**

| Estrutura | Quantização | Utilização de memória | Aumento da velocidade | Caso de utilização |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2-3x | Implementação multiplataforma |
| Olive | INT4 | redução de 60-75% | 2-6x | Fluxos de trabalho empresariais |
| OpenVINO | INT8/INT4 | redução de 50-75% | 2-5x | Otimização para hardware Intel |
| QNN | INT8/INT4 | redução de 50-80% | 5-15x | Dispositivos móveis Qualcomm/na periferia |
| MLX | 4 bits | ~4 GB | 2-4x | Otimização para Apple Silicon |

## 🚀 Próximos Passos e Aplicações Avançadas

- [Laboratório opcional: executar modelos de linguagem quantizados no NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Execute um modelo GGUF quantizado na CPU ARM64 com llama.cpp e experimente um
  teste de desempenho ONNX separado, com as definições de CPU e fornecedor Neutron.

Este capítulo proporciona uma base completa para:
- Desenvolvimento de modelos personalizados para domínios específicos
- Investigação em otimização de IA na periferia
- Desenvolvimento de aplicações comerciais de IA
- Implementações de IA na periferia em grande escala para empresas

Os conhecimentos destas sete secções oferecem um conjunto abrangente de ferramentas para navegar no panorama em rápida evolução da otimização e implementação de modelos de IA na periferia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->