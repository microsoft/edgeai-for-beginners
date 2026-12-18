# AI Toolkit para Visual Studio Code - Guia de desenvolvimento de IA de borda

## Introdução

Boas-vindas ao guia completo sobre como usar o AI Toolkit para Visual Studio Code no desenvolvimento de IA de borda. À medida que a inteligência artificial passa da computação centralizada em nuvem para dispositivos de borda distribuídos, os desenvolvedores precisam de ferramentas poderosas e integradas que possam lidar com os desafios específicos da implantação na borda — desde as limitações de recursos até os requisitos de operação offline.

O AI Toolkit para Visual Studio Code preenche essa lacuna ao oferecer um ambiente de desenvolvimento completo, projetado especificamente para criar, testar e otimizar aplicativos de IA que funcionem com eficiência em dispositivos de borda. Seja para desenvolver soluções para sensores de IoT, dispositivos móveis, sistemas embarcados ou servidores de borda, este kit de ferramentas simplifica todo o fluxo de trabalho de desenvolvimento no ambiente familiar do VS Code.

Este guia apresenta os conceitos essenciais, as ferramentas e as práticas recomendadas para aproveitar o AI Toolkit em seus projetos de IA de borda, desde a seleção inicial do modelo até a implantação em produção.

## Visão geral

O AI Toolkit para Visual Studio Code é uma extensão poderosa que simplifica o desenvolvimento de agentes e a criação de aplicativos de IA. O kit de ferramentas oferece recursos abrangentes para explorar, avaliar e implantar modelos de IA de provedores como Microsoft Foundry Models, Anthropic, OpenAI e Google, além de oferecer suporte à execução local de modelos usando ONNX e Ollama.

O que diferencia o AI Toolkit é sua abordagem abrangente de todo o ciclo de vida de desenvolvimento de IA. Ao contrário das ferramentas tradicionais de desenvolvimento de IA, que se concentram em aspectos isolados, o AI Toolkit oferece um ambiente integrado que abrange descoberta de modelos, experimentação, desenvolvimento de agentes, avaliação e implantação — tudo no ambiente familiar do VS Code.

A plataforma foi projetada especificamente para prototipagem rápida e implantação em produção, com recursos como geração de prompts, inicializadores rápidos, integrações perfeitas de MCP (Model Context Protocol) e amplos recursos de avaliação. Para o desenvolvimento de IA de borda, isso significa que você pode desenvolver, testar e otimizar com eficiência aplicativos de IA para cenários de implantação na borda, mantendo todo o fluxo de trabalho de desenvolvimento no VS Code.

## Objetivos de aprendizagem

Ao final deste guia, você será capaz de:

### Competências essenciais
- **Instalar e configurar** o AI Toolkit para Visual Studio Code para fluxos de trabalho de desenvolvimento de IA de borda
- **Navegar e usar** a interface do AI Toolkit, incluindo o Catálogo de Modelos, o Playground e o Construtor de Agentes
- **Selecionar e avaliar** modelos de IA adequados à implantação na borda, com base no desempenho e nas limitações de recursos
- **Converter e otimizar** modelos usando o formato ONNX e técnicas de quantização para dispositivos de borda

### Habilidades de desenvolvimento de IA de borda
- **Projetar e implementar** aplicativos de IA de borda usando o ambiente de desenvolvimento integrado
- **Realizar testes de modelos** em condições semelhantes às da borda, usando inferência local e monitoramento de recursos
- **Criar e personalizar** agentes de IA otimizados para cenários de implantação na borda
- **Avaliar o desempenho dos modelos** usando métricas relevantes para a computação de borda (latência, uso de memória, precisão)

### Otimização e implantação
- **Aplicar quantização e poda** para reduzir o tamanho dos modelos sem deixar de manter um desempenho aceitável
- **Otimizar modelos** para plataformas específicas de hardware de borda, incluindo aceleração por CPU, GPU e NPU
- **Implementar práticas recomendadas** para o desenvolvimento de IA de borda, incluindo gerenciamento de recursos e estratégias de contingência
- **Preparar modelos e aplicativos** para implantação em produção em dispositivos de borda

### Conceitos avançados de IA de borda
- **Integrar com estruturas de IA de borda** incluindo ONNX Runtime, Windows ML e TensorFlow Lite
- **Implementar arquiteturas multimodelo** e cenários de aprendizado federado para ambientes de borda
- **Solucionar problemas comuns de IA de borda** incluindo limitações de memória, velocidade de inferência e compatibilidade de hardware
- **Projetar estratégias de monitoramento e registro** para aplicativos de IA de borda em produção

### Aplicação prática
- **Criar soluções completas de IA de borda** da seleção do modelo à implantação
- **Demonstrar proficiência** em fluxos de trabalho de desenvolvimento específicos para borda e técnicas de otimização
- **Aplicar os conceitos aprendidos** a casos de uso reais de IA de borda, incluindo IoT, dispositivos móveis e aplicativos embarcados
- **Avaliar e comparar** diferentes estratégias de implantação de IA de borda e suas vantagens e desvantagens

## Principais recursos para o desenvolvimento de IA de borda

### 1. Catálogo e descoberta de modelos
- **Suporte a vários provedores**: Explore e acesse modelos de IA da Microsoft Foundry Models, Anthropic, OpenAI, Google e outros provedores
- **Integração de modelos locais**: Descubra facilmente modelos ONNX e Ollama para implantação na borda
- **Microsoft Foundry Models**: Conecte-se a modelos implantados usando um endpoint de projeto do Foundry e uma chave de API ou a autenticação do Microsoft Entra
- **Comparação de modelos**: Compare modelos lado a lado para encontrar o equilíbrio ideal diante das limitações dos dispositivos de borda

### 2. Playground interativo
- **Ambiente de testes interativo**: Experimente rapidamente os recursos dos modelos em um ambiente controlado
- **Suporte multimodal**: Teste com imagens, texto e outras entradas comuns em cenários de borda
- **Experimentação em tempo real**: Receba feedback imediato sobre as respostas e o desempenho dos modelos
- **Otimização de parâmetros**: Ajuste os parâmetros dos modelos para atender aos requisitos de implantação na borda

### 3. Construtor de (Agentes) de prompts
- **Geração em linguagem natural**: Gere prompts iniciais usando descrições em linguagem natural
- **Aprimoramento iterativo**: Melhore os prompts com base nas respostas e no desempenho dos modelos
- **Decomposição de tarefas**: Divida tarefas complexas usando encadeamento de prompts e saídas estruturadas
- **Suporte a variáveis**: Use variáveis nos prompts para obter um comportamento dinâmico dos agentes
- **Geração de código para produção**: Gere código pronto para produção para desenvolver aplicativos rapidamente

### 4. Execução em lote e avaliação
- **Testes com vários modelos**: Execute vários prompts simultaneamente nos modelos selecionados
- **Testes eficientes em escala**: Teste diferentes entradas e configurações com eficiência
- **Casos de teste personalizados**: Execute agentes com casos de teste para validar a funcionalidade
- **Comparação de desempenho**: Compare resultados entre diferentes modelos e configurações

### 5. Avaliação de modelos com conjuntos de dados
- **Métricas padrão**: Teste modelos de IA usando avaliadores integrados (pontuação F1, relevância, similaridade, coerência)
- **Avaliadores personalizados**: Crie suas próprias métricas de avaliação para casos de uso específicos
- **Integração de conjuntos de dados**: Teste modelos com conjuntos de dados abrangentes
- **Medição de desempenho**: Quantifique o desempenho dos modelos para tomar decisões de implantação na borda

### 6. Recursos de ajuste fino
- **Personalização de modelos**: Personalize modelos para casos de uso e domínios específicos
- **Adaptação especializada**: Adapte modelos a domínios e requisitos especializados
- **Otimização para borda**: Ajuste fino de modelos especificamente para as limitações de implantação na borda
- **Treinamento específico do domínio**: Crie modelos adaptados a casos de uso específicos de borda

### 7. Integração de ferramentas MCP
- **Conectividade com ferramentas externas**: Conecte agentes a ferramentas externas por meio de servidores do Model Context Protocol
- **Ações no mundo real**: Permita que agentes consultem bancos de dados, acessem APIs ou executem lógica personalizada
- **Servidores MCP existentes**: Use ferramentas por meio dos protocolos (stdio) ou (server-sent event) HTTP
- **Desenvolvimento de MCP personalizado**: Crie e estruture novos servidores MCP com testes no Construtor de Agentes

### 8. Desenvolvimento e teste de agentes
- **Suporte a chamadas de função**: Permita que os agentes invoquem funções externas dinamicamente
- **Testes de integração em tempo real**: Teste integrações com execuções em tempo real e uso de ferramentas
- **Versionamento de agentes**: Controle de versão de agentes com recursos de comparação dos resultados da avaliação
- **Depuração e rastreamento**: Recursos locais de rastreamento e depuração para o desenvolvimento de agentes

## Fluxo de trabalho de desenvolvimento de IA de borda

### Fase 1: descoberta e seleção de modelos
1. **Explore o Catálogo de Modelos**: Use o catálogo de modelos para encontrar modelos adequados à implantação na borda
2. **Compare o desempenho**: Avalie os modelos com base no tamanho, na precisão e na velocidade de inferência
3. **Teste localmente**: Use modelos Ollama ou ONNX para fazer testes locais antes da implantação na borda
4. **Avalie os requisitos de recursos**: Determine os requisitos de memória e capacidade computacional dos dispositivos de borda de destino

### Fase 2: otimização de modelos
1. **Converta para ONNX**: Converta os modelos selecionados para o formato ONNX para garantir a compatibilidade com a borda
2. **Aplique quantização**: Reduza o tamanho dos modelos por meio da quantização INT8 ou INT4
3. **Otimização de hardware**: Otimize para o hardware de borda de destino (ARM, x86, aceleradores especializados)
4. **Validação de desempenho**: Valide se os modelos otimizados mantêm uma precisão aceitável

### Fase 3: desenvolvimento de aplicativos
1. **Projeto de agentes**: Use o Construtor de Agentes para criar agentes de IA otimizados para borda
2. **Engenharia de prompts**: Desenvolva prompts que funcionem com eficiência em modelos menores de borda
3. **Testes de integração**: Teste agentes em condições simuladas de borda
4. **Geração de código**: Gere código de produção otimizado para implantação na borda

### Fase 4: avaliação e testes
1. **Avaliação em lote**: Teste várias configurações para encontrar os parâmetros ideais para a borda
2. **Criação de perfil de desempenho**: Analise a velocidade de inferência, o uso de memória e a precisão
3. **Simulação de borda**: Teste em condições semelhantes às do ambiente de implantação de borda de destino
4. **Testes de estresse**: Avalie o desempenho sob várias condições de carga

### Fase 5: preparação da implantação
1. **Otimização final**: Aplique as otimizações finais com base nos resultados dos testes
2. **Empacotamento para implantação**: Empacote modelos e código para implantação na borda
3. **Documentação**: Documente os requisitos e a configuração da implantação
4. **Configuração do monitoramento**: Prepare o monitoramento e o registro para a implantação na borda

## Público-alvo do desenvolvimento de IA de borda

### Desenvolvedores de IA de borda
- Desenvolvedores de aplicativos que criam dispositivos de borda com IA e soluções de IoT
- Desenvolvedores de sistemas embarcados que integram recursos de IA a dispositivos com recursos limitados
- Desenvolvedores de aplicativos móveis que criam soluções de IA executadas em smartphones e tablets

### Engenheiros de IA de borda
- Engenheiros de IA que otimizam modelos para implantação na borda e gerenciam pipelines de inferência
- Engenheiros de DevOps que implantam e gerenciam modelos de IA em infraestruturas de borda distribuídas
- Engenheiros de desempenho que otimizam cargas de trabalho de IA para as limitações do hardware de borda

### Pesquisadores e educadores
- Pesquisadores de IA que desenvolvem modelos e algoritmos eficientes para computação de borda
- Educadores que ensinam conceitos de IA de borda e demonstram técnicas de otimização
- Estudantes que aprendem sobre os desafios e as soluções da implantação de IA de borda

## Casos de uso de IA de borda

### Dispositivos inteligentes de IoT
- **Reconhecimento de imagens em tempo real**: Implante modelos de visão computacional em câmeras e sensores de IoT
- **Processamento de voz**: Implemente reconhecimento de fala e processamento de linguagem natural em alto-falantes inteligentes
- **Manutenção preditiva**: Execute modelos de detecção de anomalias em dispositivos industriais de borda
- **Monitoramento ambiental**: Implante modelos de análise de dados de sensores para aplicações ambientais

### Aplicativos móveis e embarcados
- **Tradução no dispositivo**: Implemente modelos de tradução de idiomas que funcionem offline
- **Realidade aumentada**: Implante reconhecimento e rastreamento de objetos em tempo real para aplicativos de RA
- **Monitoramento de saúde**: Execute modelos de análise de saúde em dispositivos vestíveis e equipamentos médicos
- **Sistemas autônomos**: Implemente modelos de tomada de decisão para drones, robôs e veículos

### Infraestrutura de computação de borda
- **Centros de dados de borda**: Implante modelos de IA em centros de dados de borda para aplicativos de baixa latência
- **Integração com CDN**: Integre recursos de processamento de IA a redes de distribuição de conteúdo
- **Borda 5G**: Aproveite a computação de borda 5G para aplicativos baseados em IA
- **Computação em névoa**: Implemente o processamento de IA em ambientes de computação em névoa

## Instalação e configuração

### Instalação da extensão
Instale a extensão AI Toolkit diretamente pelo Visual Studio Code Marketplace:

**ID da extensão**: `ms-windows-ai-studio.windows-ai-studio`

**Métodos de instalação**:
1. **Visual Studio Code Marketplace**: Pesquise "AI Toolkit" na visualização Extensões
2. **Linha de comando**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Instalação direta**: Baixe do [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Pré-requisitos para o desenvolvimento de IA de borda
- **Visual Studio Code**: Recomenda-se a versão mais recente
- **Ambiente Python**: Python 3.8+ com as bibliotecas de IA necessárias
- **ONNX Runtime** (Opcional): para inferência de modelos ONNX
- **Ollama** (Opcional): para disponibilizar modelos localmente
- **Ferramentas de aceleração de hardware**: CUDA, OpenVINO ou aceleradores específicos da plataforma

### Configuração inicial
1. **Ativação da extensão**: Abra o VS Code e verifique se o AI Toolkit aparece na Barra de Atividades
2. **Configuração do provedor de modelos**: Configure o acesso ao Microsoft Foundry Models, OpenAI, Anthropic ou outros provedores de modelos
3. **Ambiente local**: Configure o ambiente Python e instale os pacotes necessários
4. **Aceleração de hardware**: Configure a aceleração por GPU/ou NPU, se disponível
5. **Integração com MCP**: Configure servidores do Model Context Protocol, se necessário

### Lista de verificação da configuração inicial
- [ ] Extensão AI Toolkit instalada e ativada
- [ ] Catálogo de modelos acessível e modelos disponíveis para descoberta
- [ ] Playground funcionando para testar modelos
- [ ] Construtor de Agentes acessível para desenvolver prompts
- [ ] Ambiente de desenvolvimento local configurado
- [ ] Aceleração de hardware (se disponível) configurada corretamente

## Introdução ao AI Toolkit

### Guia de início rápido

O Microsoft Foundry Models é a opção recomendada neste guia para usar modelos na nuvem. O GitHub Models foi desativado em 30 de julho de 2026, portanto, seu playground, catálogo e API de inferência não estão mais disponíveis. Em vez disso, use o endpoint do projeto do Foundry e uma chave de API ou a autenticação do Microsoft Entra.

1. **Instalação**: Siga o [guia de instalação](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) para configurar o AI Toolkit no seu dispositivo
2. **Descoberta de modelos**: Na visualização em árvore da extensão, selecione **CATÁLOGO > Modelos** para explorar os modelos disponíveis
3. **Conectar ao Foundry**: Na visualização Chat, selecione **Gerenciar modelos de linguagem**, escolha **Adicionar modelos** > **Azure**, e informe o endpoint do projeto do Foundry e a chave de API, conforme descrito no guia de migração.
4. **Testes no Playground**: Em qualquer cartão de modelo, selecione **Experimentar no Playground** para começar a experimentar os recursos dos modelos

O endpoint do projeto do Foundry e o endpoint de recurso compatível com OpenAI são URLs diferentes. Um endpoint de projeto tem o formato `https://<resource>.services.ai.azure.com/api/projects/<project>` e é usado com o SDK do projeto Foundry. Já o SDK da OpenAI se conecta a `https://<resource>.openai.azure.com/openai/v1/`.

Por exemplo, o SDK do projeto Foundry pode usar a autenticação do Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Para aplicativos que usam diretamente o SDK da OpenAI, defina `model` como nome da implantação. Defina `AZURE_INFERENCE_CREDENTIAL` como chave da API do Foundry ou use um provedor de tokens do Microsoft Entra.

**Política de revisão da implantação:** Esta revisão exige pelo menos oito meses de autonomia financeira a partir de 12 de dezembro de 2026. Implante somente uma versão GA exata do modelo do Microsoft Foundry/versão/oferta/região quando as evidências oficiais do ciclo de vida mostrarem que ela não será descontinuada antes de 12 de agosto de 2027. Consulte a [programação de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) e a [disponibilidade por região](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Uma data de aposentadoria posterior ao prazo não comprova uma data de descontinuação posterior. Se as fontes não comprovarem o período de autonomia exigido, mantenha a implantação como espaço reservado e não declare conformidade.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Isso mantém o fluxo de trabalho familiar do SDK da OpenAI: o endpoint do recurso identifica o recurso do Foundry, a variável de ambiente fornece a chave e `model` identifica a implantação. Para saber mais sobre a migração, consulte [Migrar do GitHub Models para o Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Começar a usar o SDK do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)e [Migrar para o SDK da OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Desenvolvimento de IA de borda passo a passo

#### Etapa 1: exploração e seleção de modelos
1. Abra a visualização AI Toolkit na barra de atividades do VS Code
2. Navegue pelo catálogo de modelos para encontrar modelos adequados à implantação em dispositivos de borda
3. Filtre por provedor (Microsoft Foundry Models, ONNX, Ollama) com base nos requisitos do seu dispositivo de borda
4. Use **Experimentar no Playground** para testar imediatamente os recursos do modelo

#### Etapa 2: desenvolvimento de agentes
1. Use o **Construtor de (agentes) de prompts** para criar agentes de IA otimizados para dispositivos de borda
2. Gere prompts iniciais usando descrições em linguagem natural
3. Itere e refine os prompts com base nas respostas do modelo
4. Integre ferramentas MCP para ampliar os recursos dos agentes

#### Etapa 3: testes e avaliação
1. Use **Execução em lote** para testar vários prompts nos modelos selecionados
2. Execute agentes com casos de teste para validar a funcionalidade
3. Avalie a precisão e o desempenho usando métricas integradas ou personalizadas
4. Compare diferentes modelos e configurações

#### Etapa 4: ajuste fino e otimização
1. Personalize modelos para casos de uso específicos em dispositivos de borda
2. Aplique ajuste fino específico do domínio
3. Otimize para as restrições da implantação em dispositivos de borda
4. Crie versões e compare diferentes configurações de agentes

#### Etapa 5: preparação da implantação
1. Gere código pronto para produção usando o Agent Builder
2. Configure conexões com servidores MCP para uso em produção
3. Prepare pacotes de implantação para dispositivos de borda
4. Configure métricas de monitoramento e avaliação

## Exemplos do AI Toolkit 

Experimente nossos exemplos
Os [exemplos do AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) foram criados para ajudar desenvolvedores e pesquisadores a explorar e implementar soluções de IA com eficiência. 

Nossos exemplos incluem:

Código de exemplo: exemplos prontos que demonstram funcionalidades de IA, como treinar, implantar ou integrar modelos a aplicativos.
Documentação: guias e tutoriais para ajudar os usuários a entender os recursos do AI Toolkit e como usá-los.
Pré-requisitos

- Visual Studio Code
- AI Toolkit para Visual Studio Code
- Endpoint do projeto do Microsoft Foundry
- Chave de API do Foundry ou autenticação do Microsoft Entra
- Foundry Local

## Práticas recomendadas para o desenvolvimento de IA de borda

### Seleção de modelos
- **Limitações de tamanho**: Escolha modelos que caibam na memória dos dispositivos de destino
- **Velocidade de inferência**: Priorize modelos com tempos de inferência rápidos para aplicativos em tempo real
- **Compromissos de precisão**: Equilibre a precisão do modelo com as limitações de recursos
- **Compatibilidade de formato**: Prefira ONNX ou formatos otimizados para hardware na implantação em dispositivos de borda

### Técnicas de otimização
- **Quantização**: Use quantização INT8 ou INT4 para reduzir o tamanho do modelo e aumentar a velocidade
- **Poda**: Remova parâmetros desnecessários do modelo para reduzir os requisitos computacionais
- **Destilação de conhecimento**: Crie modelos menores que mantenham o desempenho dos modelos maiores
- **Aceleração de hardware**: Aproveite NPUs, GPUs ou aceleradores especializados quando disponíveis

### Fluxo de trabalho de desenvolvimento
- **Testes iterativos**: Teste com frequência em condições semelhantes às de dispositivos de borda durante o desenvolvimento
- **Monitoramento de desempenho**: Monitore continuamente o uso de recursos e a velocidade de inferência
- **Controle de versão**: Acompanhe as versões dos modelos e as configurações de otimização
- **Documentação**: Documente todas as decisões de otimização e os compromissos de desempenho

### Considerações sobre implantação
- **Monitoramento de recursos**: Monitore o uso de memória, CPU e energia em produção
- **Estratégias de contingência**: Implemente mecanismos de contingência para falhas do modelo
- **Mecanismos de atualização**: Planeje as atualizações dos modelos e o gerenciamento de versões
- **Segurança**: Implemente medidas de segurança adequadas para aplicativos de IA de borda

## Integração com estruturas de IA de borda

### ONNX Runtime
- **Implantação multiplataforma**: Implante modelos ONNX em diferentes plataformas de borda
- **Otimização de hardware**: Aproveite as otimizações do ONNX Runtime específicas para cada hardware
- **Suporte para dispositivos móveis**: Use o ONNX Runtime Mobile em aplicativos para smartphones e tablets
- **Integração com IoT**: Implante em dispositivos IoT usando as distribuições leves do ONNX Runtime

### Windows ML
- **Dispositivos Windows**: Otimize para PCs e dispositivos de borda baseados no Windows
- **Aceleração por NPU**: Aproveite as unidades de processamento neural em dispositivos Windows
- **DirectML**: Use o DirectML para aceleração por GPU em plataformas Windows
- **Integração com UWP**: Integre com aplicativos da Plataforma Universal do Windows

### TensorFlow Lite
- **Otimização para dispositivos móveis**: Implante modelos do TensorFlow Lite em dispositivos móveis e embarcados
- **Delegados de hardware**: Use delegados de hardware especializados para aceleração
- **Microcontroladores**: Implante em microcontroladores usando o TensorFlow Lite Micro
- **Suporte multiplataforma**: Implante em sistemas Android, iOS e Linux embarcado

### Azure IoT Edge
- **Híbrido entre nuvem e borda**: Combine o treinamento na nuvem com a inferência na borda
- **Implantação de módulos**: Implante modelos de IA como módulos do IoT Edge
- **Gerenciamento de dispositivos**: Gerencie remotamente dispositivos de borda e atualizações de modelos
- **Telemetria**: Colete dados de desempenho e métricas de modelos das implantações em dispositivos de borda

## Cenários avançados de IA de borda

### Implantação de vários modelos
- **Conjuntos de modelos**: Implante vários modelos para melhorar a precisão ou oferecer redundância
- **Teste/A/B**: Teste diferentes modelos simultaneamente em dispositivos de borda
- **Seleção dinâmica**: Escolha modelos com base nas condições atuais do dispositivo
- **Compartilhamento de recursos**: Otimize o uso de recursos entre vários modelos implantados

### Aprendizado federado
- **Treinamento distribuído**: Treine modelos em vários dispositivos de borda
- **Preservação da privacidade**: Mantenha os dados de treinamento localmente enquanto compartilha melhorias dos modelos
- **Aprendizado colaborativo**: Permita que os dispositivos aprendam com experiências coletivas
- **Coordenação entre borda e nuvem**: Coordene o aprendizado entre dispositivos de borda e a infraestrutura de nuvem

### Processamento em tempo real
- **Processamento de fluxo**: Processe fluxos contínuos de dados em dispositivos de borda
- **Inferência de baixa latência**: Otimize para minimizar a latência de inferência
- **Processamento em lote**: Processe lotes de dados com eficiência em dispositivos de borda
- **Processamento adaptável**: Ajuste o processamento de acordo com os recursos atuais do dispositivo

## Solução de problemas no desenvolvimento de IA de borda

### Problemas comuns
- **Limitações de memória**: O modelo é grande demais para a memória do dispositivo de destino
- **Velocidade de inferência**: A inferência do modelo é lenta demais para os requisitos de tempo real
- **Redução da precisão**: A otimização reduz a precisão do modelo de forma inaceitável
- **Compatibilidade de hardware**: O modelo não é compatível com o hardware de destino

### Estratégias de depuração
- **Criação de perfil de desempenho**: Use os recursos de rastreamento do AI Toolkit para identificar gargalos
- **Monitoramento de recursos**: Monitore o uso de memória e CPU durante o desenvolvimento
- **Testes incrementais**: Teste as otimizações incrementalmente para isolar problemas
- **Simulação de hardware**: Use ferramentas de desenvolvimento para simular o hardware de destino

### Soluções de otimização
- **Quantização adicional**: Aplique técnicas de quantização mais agressivas
- **Arquitetura do modelo**: Considere diferentes arquiteturas de modelo otimizadas para dispositivos de borda
- **Otimização do pré-processamento**: Otimize o pré-processamento de dados para as limitações dos dispositivos de borda
- **Otimização da inferência**: Use otimizações de inferência específicas para cada hardware

## Recursos e próximos passos

### Documentação oficial
- [Documentação para desenvolvedores do AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Guia de instalação e configuração](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentação de aplicativos inteligentes do VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrar do GitHub Models para o Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endpoints do Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Programação de descontinuação de modelos do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrar do SDK do Azure AI Inference para o SDK da OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Começar a usar o SDK do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Protocolo de Contexto de Modelo (MCP) Documentação](https://modelcontextprotocol.io/)

### Comunidade e suporte
- [Repositório do AI Toolkit no GitHub](https://github.com/microsoft/vscode-ai-toolkit)
- [Problemas e solicitações de recursos no GitHub](https://aka.ms/AIToolkit/feedback)
- [Comunidade do Azure AI Foundry no Discord](https://aka.ms/azureaifoundry/discord)
- [Marketplace de extensões do VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Recursos técnicos
- [Documentação do ONNX Runtime](https://onnxruntime.ai/)
- [Documentação do Ollama](https://ollama.ai/)
- [Documentação do Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentação do Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Trilhas de aprendizado
- [Curso de fundamentos de IA de borda](../Module01/README.md)
- [Guia de modelos de linguagem pequenos](../Module02/README.md)
- [Estratégias de implantação em dispositivos de borda](../Module03/README.md)
- [Desenvolvimento de IA de borda para Windows](./windowdeveloper.md)

### Recursos adicionais
- **Estatísticas do repositório**: mais de 1,8 mil estrelas, mais de 150 forks e mais de 18 colaboradores
- **Licença**: Licença MIT
- **Segurança**: Aplicam-se as políticas de segurança da Microsoft
- **Telemetria**: Respeita as configurações de telemetria do VS Code

## Conclusão

O AI Toolkit para Visual Studio Code é uma plataforma abrangente para o desenvolvimento moderno de IA, oferecendo recursos simplificados de desenvolvimento de agentes especialmente valiosos para aplicativos de IA de borda. Com um catálogo de modelos que oferece suporte a provedores como Microsoft Foundry Models, Anthropic, OpenAI e Google, além da execução local por meio do ONNX e do Ollama, o toolkit oferece a flexibilidade necessária para diversos cenários de implantação em dispositivos de borda.

O ponto forte do toolkit está em sua abordagem integrada: da descoberta e experimentação de modelos no Playground ao desenvolvimento avançado de agentes com o Prompt Builder, passando por recursos abrangentes de avaliação e integração simplificada com ferramentas MCP. Para desenvolvedores de IA de borda, isso significa criar protótipos e testar rapidamente agentes de IA antes da implantação em dispositivos de borda, com a possibilidade de iterar com agilidade e otimizar para ambientes com recursos limitados.

Entre as principais vantagens para o desenvolvimento de IA de borda estão:
- **Experimentação rápida**: Teste modelos e agentes rapidamente antes de decidir pela implantação em dispositivos de borda
- **Flexibilidade entre provedores**: Acesse modelos de diversas fontes para encontrar as soluções ideais para dispositivos de borda
- **Desenvolvimento local**: Teste com ONNX e Ollama para desenvolver offline e preservar a privacidade
- **Pronto para produção**: Gere código pronto para produção e integre ferramentas externas por meio do MCP
- **Avaliação abrangente**: Use métricas integradas e personalizadas para validar o desempenho da IA de borda

À medida que a IA avança cada vez mais para cenários de implantação em dispositivos de borda, o AI Toolkit para VS Code oferece o ambiente de desenvolvimento e o fluxo de trabalho necessários para criar, testar e otimizar aplicativos inteligentes em ambientes com recursos limitados. Seja no desenvolvimento de soluções de IoT, aplicativos móveis de IA ou sistemas de inteligência embarcados, o conjunto abrangente de recursos e o fluxo de trabalho integrado do toolkit dão suporte a todo o ciclo de vida do desenvolvimento de IA de borda.

Com o desenvolvimento contínuo e uma comunidade ativa (mais de 1,8 mil estrelas no GitHub), o AI Toolkit continua na vanguarda das ferramentas de desenvolvimento de IA, evoluindo continuamente para atender às necessidades dos desenvolvedores modernos que criam soluções para cenários de implantação em dispositivos de borda.

[Próximo: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->