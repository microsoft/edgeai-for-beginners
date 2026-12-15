# Capítulo 05: SLMOps — Um guia abrangente das operações de modelos de linguagem pequenos

## Visão geral

SLMOps (Operações de modelos de linguagem pequenos) representa uma abordagem revolucionária à implementação de IA que dá prioridade à eficiência, à relação custo-benefício e às capacidades de computação na periferia. Este guia abrangente aborda todo o ciclo de vida das operações de SLM, desde a compreensão dos conceitos fundamentais até à implementação de soluções prontas para produção.

---

## [Secção 1: Introdução a SLMOps](./01.IntroduceSLMOps.md)

**A revolução das operações de IA na periferia**

Este capítulo fundamental apresenta a mudança de paradigma das operações tradicionais de IA em grande escala para as operações de modelos de linguagem pequenos (SLMOps). Vai descobrir como SLMOps responde aos desafios críticos da implementação de IA em grande escala, mantendo a eficiência de custos e a conformidade com os requisitos de privacidade.

**O que vai aprender:**
- O aparecimento e a importância de SLMOps nas estratégias modernas de IA
- Como os SLMs colmatam a lacuna entre o desempenho e a eficiência na utilização de recursos
- Princípios operacionais fundamentais, incluindo a gestão inteligente de recursos e uma arquitetura que privilegia a privacidade
- Desafios de implementação no mundo real e respetivas soluções
- Impacto estratégico nos negócios e vantagens competitivas

**Principal conclusão:** SLMOps democratiza a implementação de IA, tornando as capacidades avançadas de processamento de linguagem acessíveis a organizações com infraestruturas técnicas limitadas, permitindo ciclos de desenvolvimento mais rápidos e custos operacionais mais previsíveis.

---

## [Secção 2: Destilação de modelos — da teoria à prática](./02.SLMOps-Distillation.md)

**Criar modelos eficientes através da transferência de conhecimento**

A destilação de modelos é a técnica fundamental para criar modelos mais pequenos e eficientes que mantêm o desempenho dos modelos maiores que lhes servem de base. Este capítulo oferece um guia abrangente para implementar fluxos de trabalho de destilação que transferem conhecimento de modelos professores de grandes dimensões para modelos alunos compactos.

**O que vai aprender:**
- Os conceitos fundamentais e as vantagens da destilação de modelos
- Processo de destilação em duas fases: geração de dados sintéticos e treino do modelo aluno
- Estratégias práticas de implementação com modelos de ponta, como DeepSeek V3 e Phi-4-mini
- Fluxos de trabalho de destilação no Azure ML, com exemplos práticos
- Práticas recomendadas para o ajuste de hiperparâmetros e estratégias de avaliação
- Estudos de caso reais que demonstram melhorias significativas nos custos e no desempenho

**Principal conclusão:** A destilação de modelos permite às organizações reduzir em 85% o tempo de inferência e em 95% os requisitos de memória, mantendo 92% da precisão do modelo original, o que torna viável a implementação de capacidades avançadas de IA.

---

## [Secção 3: Ajuste fino — personalizar modelos para tarefas específicas](./03.SLMOps-Finetuing.md)

**Adaptar modelos pré-treinados às suas necessidades específicas**

O ajuste fino transforma modelos de uso geral em soluções especializadas, adaptadas aos seus casos de utilização e domínios específicos. Este capítulo aborda tudo, desde o ajuste básico de parâmetros até técnicas avançadas como LoRA e QLoRA para a personalização eficiente de modelos.

**O que vai aprender:**
- Visão abrangente das metodologias de ajuste fino e respetivas aplicações
- Diferentes tipos de ajuste fino: ajuste fino completo e ajuste fino eficiente em termos de parâmetros (PEFT), e abordagens específicas para cada tarefa
- Implementação prática com Microsoft Olive, acompanhada de exemplos
- Técnicas avançadas, incluindo o treino com vários adaptadores e a otimização de hiperparâmetros
- Práticas recomendadas para a preparação de dados, a configuração do treino e a gestão de recursos
- Desafios comuns e soluções comprovadas para projetos de ajuste fino bem-sucedidos

**Principal conclusão:** O ajuste fino com ferramentas como Microsoft Olive permite às organizações adaptar eficientemente modelos pré-treinados a necessidades específicas, otimizando o desempenho e a utilização de recursos, e tornando a IA de ponta acessível a diversas aplicações.

---

## [Secção 4: Implementação — pôr modelos prontos para produção em funcionamento](./04.SLMOps.Deployment.md)

**Colocar modelos ajustados em produção com o Foundry Local**

O capítulo final centra-se na fase crítica da implementação e aborda a conversão de modelos, a quantização e a configuração para produção. Vai aprender a implementar modelos quantizados e ajustados com o Foundry Local, para obter um desempenho e uma utilização de recursos ideais.

**O que vai aprender:**
- Procedimentos completos de configuração do ambiente e instalação de ferramentas
- Técnicas de conversão e quantização de modelos para diferentes cenários de implementação
- Configuração da implementação com o Foundry Local, incluindo otimizações específicas para cada modelo
- Metodologias de avaliação comparativa do desempenho e validação da qualidade
- Resolução de problemas comuns de implementação e estratégias de otimização
- Práticas recomendadas de monitorização e manutenção em produção

**Principal conclusão:** Uma configuração adequada da implementação, com técnicas de quantização, pode reduzir o tamanho até 75%, mantendo uma qualidade aceitável do modelo, o que permite implementações eficientes em produção em diferentes configurações de hardware.

---

## Começar

Este guia foi concebido para o acompanhar em todo o percurso de SLMOps, desde a compreensão dos conceitos fundamentais até à implementação de soluções prontas para produção. Cada capítulo assenta no anterior, proporcionando conhecimentos teóricos e competências práticas de implementação.

Quer seja cientista de dados e pretenda otimizar a implementação de modelos, engenheiro de DevOps a implementar operações de IA ou responsável técnico a avaliar SLMOps para a sua organização, este guia abrangente fornece os conhecimentos e as ferramentas necessários para implementar com êxito as operações de modelos de linguagem pequenos.

**Pronto para começar?** Comece pelo Capítulo 1 para compreender os princípios fundamentais de SLMOps e criar as bases para as técnicas avançadas de implementação abordadas nos capítulos seguintes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->