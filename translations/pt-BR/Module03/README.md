# Capítulo 03: Implantação de modelos de linguagem pequenos (SLMs)

Este capítulo abrangente explora todo o ciclo de vida dos modelos de linguagem pequenos (SLMs) abrangendo a implantação, os fundamentos teóricos, as estratégias práticas de implementação e soluções conteinerizadas prontas para produção. O capítulo está organizado em três seções progressivas que conduzem os leitores dos conceitos fundamentais a cenários avançados de implantação.

## Estrutura do capítulo e jornada de aprendizado

### **[Seção 1: Aprendizado avançado de SLMs — fundamentos e otimização](./01.SLMAdvancedLearning.md)**
A seção inicial estabelece as bases teóricas para compreender os modelos de linguagem pequenos e sua importância estratégica em implantações de IA na borda. Esta seção aborda:

- **Estrutura de classificação de parâmetros**: Exploração detalhada das categorias de SLMs, dos SLMs micro (100M–1,4B de parâmetros) aos SLMs médios (14B–30B de parâmetros), com foco específico em modelos como Phi-4-mini-3.8B, a série Qwen3 e Google Gemma3, incluindo requisitos de hardware e análise do consumo de memória para cada categoria de modelo
- **Técnicas avançadas de otimização**: Abordagem abrangente dos métodos de quantização usando as estruturas Llama.cpp, Microsoft Olive e Apple MLX, incluindo a quantização BitNET de 1 bit de última geração, com exemplos práticos de código que mostram pipelines de quantização e resultados de benchmarking
- **Estratégias de aquisição de modelos**: Análise aprofundada do ecossistema Hugging Face e do Catálogo de Modelos do Azure AI Foundry para implantação de SLMs em nível empresarial, com exemplos de código para baixar modelos programaticamente, validá-los e converter formatos
- **APIs para desenvolvedores**: Exemplos de código em Python, C++ e C# mostrando como carregar modelos, realizar inferências e integrar-se a estruturas populares como PyTorch, TensorFlow e ONNX Runtime

Esta seção fundamental destaca o equilíbrio entre eficiência operacional, flexibilidade de implantação e custo-benefício que torna os SLMs ideais para cenários de computação de borda, com exemplos práticos de código que os desenvolvedores podem implementar diretamente em seus projetos.

### **[Seção 2: Implantação em ambiente local — soluções com foco em privacidade](./02.DeployingSLMinLocalEnv.md)**
A segunda seção passa da teoria à implementação prática, com foco em estratégias de implantação local que priorizam a soberania dos dados e a independência operacional. As principais áreas incluem:

- **Plataforma universal Ollama**: Exploração abrangente da implantação multiplataforma, com ênfase em fluxos de trabalho acessíveis aos desenvolvedores, gerenciamento do ciclo de vida dos modelos e personalização por meio de Modelfiles, incluindo exemplos completos de integração com a API REST e scripts de automação de CLI
- **Microsoft Foundry Local**: Soluções de implantação em nível empresarial com otimização baseada em ONNX, integração com Windows ML e recursos abrangentes de segurança, com exemplos de código em C# e Python para integração com aplicativos nativos
- **Análise comparativa**: Comparação detalhada de estruturas, abrangendo arquitetura técnica, características de desempenho e diretrizes de otimização para casos de uso, com código de benchmark para avaliar a velocidade de inferência e o uso de memória em diferentes hardwares
- **Integração de APIs**: Aplicativos de exemplo que mostram como criar serviços Web, aplicativos de chat e pipelines de processamento de dados usando implantações locais de SLMs, com exemplos de código em Node.js, Python Flask/FastAPI e ASP.NET Core
- **Estruturas de teste**: Abordagens de teste automatizado para garantia da qualidade dos modelos, incluindo exemplos de testes unitários e de integração para implementações de SLMs

Esta seção oferece orientações práticas para organizações que buscam implementar soluções de IA que preservem a privacidade e, ao mesmo tempo, manter controle total sobre o ambiente de implantação, com exemplos de código prontos para uso que os desenvolvedores podem adaptar às suas necessidades específicas.

### **[Seção 3: Implantação na nuvem com contêineres — soluções em escala de produção](./03.DeployingSLMinCloud.md)**
A seção final culmina em estratégias avançadas de implantação com contêineres, tendo o Phi-4-mini-instruct da Microsoft como principal estudo de caso. Esta seção aborda:

- **Implantação com vLLM**: Otimização de inferência de alto desempenho com APIs compatíveis com OpenAI, aceleração avançada por GPU e configuração em nível de produção, incluindo Dockerfiles completos, manifestos do Kubernetes e parâmetros de ajuste de desempenho
- **Orquestração de contêineres com Ollama**: Fluxos de trabalho de implantação simplificados com Docker Compose, variantes de otimização de modelos e integração com interface Web, com exemplos de pipelines de CI/e CD para implantação e testes automatizados
- **Implementação do ONNX Runtime**: Implantação otimizada para a borda com conversão abrangente de modelos, estratégias de quantização e compatibilidade multiplataforma, incluindo exemplos detalhados de código para otimização e implantação de modelos
- **Monitoramento e observabilidade**: Implementação de Prometheus/e painéis do Grafana com métricas personalizadas para monitorar o desempenho de SLMs, incluindo configurações de alertas e agregação de logs
- **Balanceamento de carga e escalabilidade**: Exemplos práticos de estratégias de escalabilidade horizontal e vertical, com configurações de escalonamento automático baseadas no uso de CPU/de GPU e nos padrões de solicitações
- **Reforço da segurança**: Práticas recomendadas de segurança de contêineres, incluindo redução de privilégios, políticas de rede e gerenciamento de segredos para chaves de API e credenciais de acesso aos modelos

Cada abordagem de implantação é apresentada com exemplos completos de configuração, procedimentos de teste, listas de verificação de prontidão para produção e modelos de infraestrutura como código que os desenvolvedores podem aplicar diretamente aos seus fluxos de trabalho de implantação.

## Principais resultados de aprendizagem

Ao concluir este capítulo, os leitores dominarão:

1. **Seleção estratégica de modelos**: A compreensão dos limites de parâmetros e a seleção dos SLMs adequados com base nas restrições de recursos e nos requisitos de desempenho
2. **Domínio da otimização**: A implementação de técnicas avançadas de quantização em diferentes estruturas para alcançar o equilíbrio ideal entre desempenho e eficiência
3. **Flexibilidade de implantação**: A escolha entre soluções locais com foco em privacidade e implantações escaláveis com contêineres, de acordo com as necessidades da organização
4. **Prontidão para produção**: A configuração de sistemas de monitoramento, segurança e escalabilidade para implantações de SLMs em nível empresarial

## Foco prático e aplicações no mundo real

O capítulo mantém uma forte orientação prática do início ao fim, com:

- **Exemplos práticos**: Arquivos de configuração completos, procedimentos de teste de APIs e scripts de implantação
- **Benchmarking de desempenho**: Comparações detalhadas da velocidade de inferência, do uso de memória e dos requisitos de recursos
- **Considerações de segurança**: Práticas de segurança em nível empresarial, estruturas de conformidade e estratégias de proteção de dados
- **Práticas recomendadas**: Diretrizes comprovadas em produção para monitoramento, escalabilidade e manutenção

## Perspectiva voltada para o futuro

O capítulo termina com análises prospectivas das tendências emergentes, incluindo:

- Arquiteturas avançadas de modelos com índices de eficiência aprimorados
- Integração mais profunda com hardware, usando aceleradores especializados de IA
- Evolução do ecossistema rumo à padronização e à interoperabilidade
- Padrões de adoção empresarial impulsionados por requisitos de privacidade e conformidade

Esta abordagem abrangente garante que os leitores estejam bem preparados para lidar tanto com os desafios atuais da implantação de SLMs quanto com os futuros avanços tecnológicos, tomando decisões informadas e alinhadas aos requisitos e às restrições específicos de suas organizações.

O capítulo serve tanto como guia prático para implementação imediata quanto como recurso estratégico para o planejamento de longo prazo da implantação de IA, destacando o equilíbrio essencial entre capacidade, eficiência e excelência operacional que define implantações bem-sucedidas de SLMs.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->