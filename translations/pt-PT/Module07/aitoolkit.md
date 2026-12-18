# Kit de ferramentas de IA para Visual Studio Code — Guia de desenvolvimento de IA na periferia

## Introdução

Bem-vindo ao guia completo sobre a utilização do Kit de ferramentas de IA para Visual Studio Code no desenvolvimento de IA na periferia. À medida que a inteligência artificial passa da computação centralizada na nuvem para dispositivos distribuídos na periferia, os programadores precisam de ferramentas integradas e poderosas que consigam lidar com os desafios específicos da implementação na periferia — desde as limitações de recursos aos requisitos de funcionamento offline.

O Kit de ferramentas de IA para Visual Studio Code colmata esta lacuna, disponibilizando um ambiente de desenvolvimento completo, concebido especificamente para criar, testar e otimizar aplicações de IA que funcionem de forma eficiente em dispositivos periféricos. Quer esteja a desenvolver para sensores IoT, dispositivos móveis, sistemas incorporados ou servidores na periferia, este kit de ferramentas simplifica todo o seu fluxo de trabalho de desenvolvimento no ambiente familiar do VS Code.

Este guia apresenta-lhe os conceitos essenciais, as ferramentas e as melhores práticas para tirar partido do Kit de ferramentas de IA nos seus projetos de IA na periferia, desde a seleção inicial do modelo até à implementação em produção.

## Descrição geral

O Kit de ferramentas de IA para Visual Studio Code é uma extensão poderosa que simplifica o desenvolvimento de agentes e a criação de aplicações de IA. O kit de ferramentas oferece capacidades abrangentes para explorar, avaliar e implementar modelos de IA de fornecedores como Microsoft Foundry Models, Anthropic, OpenAI e Google, além de permitir a execução local de modelos com ONNX e Ollama.

O que distingue o Kit de ferramentas de IA é a sua abordagem abrangente a todo o ciclo de vida do desenvolvimento de IA. Ao contrário das ferramentas tradicionais de desenvolvimento de IA, que se centram em aspetos isolados, o Kit de ferramentas de IA oferece um ambiente integrado que abrange a descoberta de modelos, a experimentação, o desenvolvimento de agentes, a avaliação e a implementação — tudo no ambiente familiar do VS Code.

A plataforma foi concebida especificamente para a prototipagem rápida e a implementação em produção, com funcionalidades como a geração de prompts, os guias de iniciação rápida, integrações MCP (Protocolo de Contexto do Modelo) e amplas capacidades de avaliação. No desenvolvimento de IA na periferia, isto significa que pode desenvolver, testar e otimizar aplicações de IA de forma eficiente para cenários de implementação na periferia, mantendo todo o fluxo de trabalho de desenvolvimento no VS Code.

## Objetivos de aprendizagem

No final deste guia, será capaz de:

### Competências essenciais
- **Instalar e configurar** o Kit de ferramentas de IA para Visual Studio Code para fluxos de trabalho de desenvolvimento de IA na periferia
- **Navegar na interface do Kit de ferramentas de IA e utilizá-la,** incluindo o Catálogo de modelos, o Playground e o Construtor de agentes
- **Selecionar e avaliar** modelos de IA adequados à implementação na periferia, com base no desempenho e nas limitações de recursos
- **Converter e otimizar** modelos com o formato ONNX e técnicas de quantização para dispositivos periféricos

### Competências de desenvolvimento de IA na periferia
- **Conceber e implementar** aplicações de IA na periferia utilizando o ambiente de desenvolvimento integrado
- **Testar modelos** em condições semelhantes às da periferia, utilizando inferência local e monitorização de recursos
- **Criar e personalizar** agentes de IA otimizados para cenários de implementação na periferia
- **Avaliar o desempenho dos modelos** utilizando métricas relevantes para a computação na periferia (latência, utilização de memória, precisão)

### Otimização e implementação
- **Aplicar técnicas de quantização e poda** para reduzir o tamanho dos modelos mantendo um desempenho aceitável
- **Otimizar modelos** para plataformas de hardware periférico específicas, incluindo aceleração por CPU, GPU e NPU
- **Implementar melhores práticas** de desenvolvimento de IA na periferia, incluindo gestão de recursos e estratégias de contingência
- **Preparar modelos e aplicações** para implementação em produção em dispositivos periféricos

### Conceitos avançados de IA na periferia
- **Integrar com estruturas de IA na periferia** incluindo ONNX Runtime, Windows ML e TensorFlow Lite
- **Implementar arquiteturas multimodelo** e cenários de aprendizagem federada para ambientes periféricos
- **Resolver problemas comuns de IA na periferia** incluindo limitações de memória, velocidade de inferência e compatibilidade de hardware
- **Conceber estratégias de monitorização e registo** para aplicações de IA na periferia em produção

### Aplicação prática
- **Criar soluções completas de IA na periferia** desde a seleção do modelo até à implementação
- **Demonstrar proficiência** em fluxos de trabalho de desenvolvimento específicos da periferia e técnicas de otimização
- **Aplicar os conceitos aprendidos** a casos de utilização de IA na periferia do mundo real, incluindo IoT, aplicações móveis e incorporadas
- **Avaliar e comparar** diferentes estratégias de implementação de IA na periferia e as respetivas vantagens e desvantagens

## Principais funcionalidades para o desenvolvimento de IA na periferia

### 1. Catálogo e descoberta de modelos
- **Suporte para vários fornecedores**: Explore e aceda a modelos de IA da Microsoft Foundry Models, Anthropic, OpenAI, Google e outros fornecedores
- **Integração de modelos locais**: Descubra facilmente modelos ONNX e Ollama para implementação na periferia
- **Microsoft Foundry Models**: Ligue-se a modelos implementados utilizando um ponto final de projeto do Foundry e uma chave de API ou a autenticação Microsoft Entra
- **Comparação de modelos**: Compare modelos lado a lado para encontrar o equilíbrio ideal face às limitações dos dispositivos periféricos

### 2. Playground interativo
- **Ambiente de teste interativo**: Experimente rapidamente as capacidades dos modelos num ambiente controlado
- **Suporte multimodal**: Teste com imagens, texto e outros tipos de entrada comuns em cenários de periferia
- **Experimentação em tempo real**: Obtenha feedback imediato sobre as respostas e o desempenho dos modelos
- **Otimização de parâmetros**: Ajuste os parâmetros dos modelos às necessidades de implementação na periferia

### 3. Construtor de (Agente) de prompts
- **Geração em linguagem natural**: Gere prompts iniciais com descrições em linguagem natural
- **Refinamento iterativo**: Melhore os prompts com base nas respostas e no desempenho dos modelos
- **Decomposição de tarefas**: Divida tarefas complexas com encadeamento de prompts e resultados estruturados
- **Suporte para variáveis**: Utilize variáveis nos prompts para obter um comportamento dinâmico dos agentes
- **Geração de código para produção**: Gere código pronto para produção para acelerar o desenvolvimento de aplicações

### 4. Execução em lote e avaliação
- **Testes com vários modelos**: Execute simultaneamente vários prompts nos modelos selecionados
- **Testes eficientes em grande escala**: Teste diferentes entradas e configurações de forma eficiente
- **Casos de teste personalizados**: Execute agentes com casos de teste para validar a respetiva funcionalidade
- **Comparação do desempenho**: Compare resultados entre diferentes modelos e configurações

### 5. Avaliação de modelos com conjuntos de dados
- **Métricas normalizadas**: Teste modelos de IA com avaliadores incorporados (Pontuação F1, relevância, semelhança, coerência)
- **Avaliadores personalizados**: Crie as suas próprias métricas de avaliação para casos de utilização específicos
- **Integração de conjuntos de dados**: Teste modelos com conjuntos de dados abrangentes
- **Medição do desempenho**: Quantifique o desempenho dos modelos para tomar decisões de implementação na periferia

### 6. Capacidades de afinação fina
- **Personalização de modelos**: Personalize modelos para casos de utilização e domínios específicos
- **Adaptação especializada**: Adapte modelos a domínios e requisitos especializados
- **Otimização para a periferia**: Afine modelos especificamente para as limitações da implementação na periferia
- **Treino específico do domínio**: Crie modelos adaptados a casos de utilização específicos na periferia

### 7. Integração de ferramentas MCP
- **Ligação a ferramentas externas**: Ligue agentes a ferramentas externas através de servidores do Protocolo de Contexto do Modelo
- **Ações no mundo real**: Permita que os agentes consultem bases de dados, acedam a APIs ou executem lógica personalizada
- **Servidores MCP existentes**: Utilize ferramentas através dos protocolos (stdio) ou HTTP (de eventos enviados pelo servidor) protocolos
- **Desenvolvimento de MCP personalizado**: Crie e gere a estrutura de novos servidores MCP, com testes no Construtor de agentes

### 8. Desenvolvimento e teste de agentes
- **Suporte para chamadas de funções**: Permita que os agentes invoquem funções externas dinamicamente
- **Testes de integração em tempo real**: Teste integrações com execuções em tempo real e utilização de ferramentas
- **Controlo de versões de agentes**: Controle as versões dos agentes e compare os resultados da avaliação
- **Depuração e rastreio**: Capacidades locais de rastreio e depuração para o desenvolvimento de agentes

## Fluxo de trabalho de desenvolvimento de IA na periferia

### Fase 1: descoberta e seleção de modelos
1. **Explorar o Catálogo de modelos**: Utilize o catálogo de modelos para encontrar modelos adequados à implementação na periferia
2. **Comparar o desempenho**: Avalie os modelos com base no tamanho, na precisão e na velocidade de inferência
3. **Testar localmente**: Utilize modelos Ollama ou ONNX para testar localmente antes da implementação na periferia
4. **Avaliar os requisitos de recursos**: Determine os requisitos de memória e computação dos dispositivos periféricos de destino

### Fase 2: otimização de modelos
1. **Converter para ONNX**: Converta os modelos selecionados para o formato ONNX, para garantir a compatibilidade com a periferia
2. **Aplicar quantização**: Reduza o tamanho dos modelos através da quantização INT8 ou INT4
3. **Otimização de hardware**: Otimize para o hardware periférico de destino (ARM, x86, aceleradores especializados)
4. **Validação do desempenho**: Valide se os modelos otimizados mantêm uma precisão aceitável

### Fase 3: desenvolvimento de aplicações
1. **Conceção de agentes**: Utilize o Construtor de agentes para criar agentes de IA otimizados para a periferia
2. **Engenharia de prompts**: Desenvolva prompts que funcionem eficazmente com modelos periféricos mais pequenos
3. **Testes de integração**: Teste agentes em condições periféricas simuladas
4. **Geração de código**: Gere código de produção otimizado para implementação na periferia

### Fase 4: avaliação e testes
1. **Avaliação em lote**: Teste várias configurações para encontrar as definições ideais para a periferia
2. **Análise de desempenho**: Analise a velocidade de inferência, a utilização de memória e a precisão
3. **Simulação da periferia**: Teste em condições semelhantes às do ambiente de implementação na periferia de destino
4. **Testes de esforço**: Avalie o desempenho em várias condições de carga

### Fase 5: preparação da implementação
1. **Otimização final**: Aplique otimizações finais com base nos resultados dos testes
2. **Preparação do pacote de implementação**: Prepare modelos e código para a implementação na periferia
3. **Documentação**: Documente os requisitos e a configuração da implementação
4. **Configuração da monitorização**: Prepare a monitorização e o registo para a implementação na periferia

## Público-alvo do desenvolvimento de IA na periferia

### Programadores de IA na periferia
- Programadores de aplicações que criam dispositivos periféricos com IA e soluções IoT
- Programadores de sistemas incorporados que integram capacidades de IA em dispositivos com recursos limitados
- Programadores de aplicações móveis que criam aplicações de IA executadas em smartphones e tablets

### Engenheiros de IA na periferia
- Engenheiros de IA que otimizam modelos para implementação na periferia e gerem pipelines de inferência
- Engenheiros de DevOps que implementam e gerem modelos de IA em infraestruturas periféricas distribuídas
- Engenheiros de desempenho que otimizam cargas de trabalho de IA para as limitações do hardware periférico

### Investigadores e educadores
- Investigadores de IA que desenvolvem modelos e algoritmos eficientes para a computação na periferia
- Educadores que ensinam conceitos de IA na periferia e demonstram técnicas de otimização
- Estudantes que aprendem sobre os desafios e as soluções da implementação de IA na periferia

## Casos de utilização de IA na periferia

### Dispositivos IoT inteligentes
- **Reconhecimento de imagens em tempo real**: Implemente modelos de visão computacional em câmaras e sensores IoT
- **Processamento de voz**: Implemente reconhecimento de voz e processamento de linguagem natural em colunas inteligentes
- **Manutenção preditiva**: Execute modelos de deteção de anomalias em dispositivos industriais na periferia
- **Monitorização ambiental**: Implemente modelos de análise de dados de sensores para aplicações ambientais

### Aplicações móveis e incorporadas
- **Tradução no dispositivo**: Implemente modelos de tradução de idiomas que funcionem offline
- **Realidade aumentada**: Implemente reconhecimento e seguimento de objetos em tempo real para aplicações de realidade aumentada
- **Monitorização da saúde**: Execute modelos de análise de saúde em dispositivos vestíveis e equipamento médico
- **Sistemas autónomos**: Implemente modelos de tomada de decisões para drones, robôs e veículos

### Infraestrutura de computação na periferia
- **Centros de dados na periferia**: Implemente modelos de IA em centros de dados na periferia para aplicações de baixa latência
- **Integração com CDN**: Integre capacidades de processamento de IA em redes de distribuição de conteúdos
- **Periferia 5G**: Tire partido da computação na periferia 5G para aplicações baseadas em IA
- **Computação em névoa**: Implemente processamento de IA em ambientes de computação em névoa

## Instalação e configuração

### Instalação da extensão
Instale a extensão do Kit de ferramentas de IA diretamente a partir do Visual Studio Code Marketplace:

**ID da extensão**: `ms-windows-ai-studio.windows-ai-studio`

**Métodos de instalação**:
1. **Visual Studio Code Marketplace**: Procure por AI Toolkit na vista Extensões
2. **Linha de comandos**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Instalação direta**: Transferir a partir do [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Pré-requisitos para o desenvolvimento de IA na periferia
- **Visual Studio Code**: Recomenda-se a versão mais recente
- **Ambiente Python**: Python 3.8+ com as bibliotecas de IA necessárias
- **ONNX Runtime** (Opcional): Para inferência de modelos ONNX
- **Ollama** (Opcional): Para servir modelos localmente
- **Ferramentas de aceleração de hardware**: CUDA, OpenVINO ou aceleradores específicos da plataforma

### Configuração inicial
1. **Ativação da extensão**: Abra o VS Code e confirme que o Kit de ferramentas de IA aparece na barra de atividades
2. **Configuração dos fornecedores de modelos**: Configure o acesso a Microsoft Foundry Models, OpenAI, Anthropic ou outros fornecedores de modelos
3. **Ambiente local**: Configure o ambiente Python e instale os pacotes necessários
4. **Aceleração de hardware**: Configure a aceleração por GPU/Aceleração por NPU, se disponível
5. **Integração MCP**: Configure servidores do Protocolo de Contexto do Modelo, se necessário

### Lista de verificação da configuração inicial
- [ ] A extensão do Kit de ferramentas de IA está instalada e ativada
- [ ] O catálogo de modelos está acessível e permite descobrir modelos
- [ ] O Playground está operacional para testar modelos
- [ ] O Construtor de agentes está acessível para desenvolver prompts
- [ ] O ambiente de desenvolvimento local está configurado
- [ ] A aceleração de hardware (se disponível,) está corretamente configurada

## Começar a utilizar o Kit de ferramentas de IA

### Guia de início rápido

Para este guia, recomenda-se utilizar Microsoft Foundry Models para aceder a modelos na nuvem. O GitHub Models foi descontinuado a 30 de julho de 2026, pelo que o respetivo Playground, catálogo e API de inferência já não estão disponíveis. Utilize antes o ponto final do projeto do Foundry e uma chave de API ou a autenticação Microsoft Entra.

1. **Instalação**: Siga o [guia de instalação](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) para configurar o Kit de ferramentas de IA no seu dispositivo
2. **Descoberta de modelos**: Na vista de árvore da extensão, selecione **CATÁLOGO > Modelos** para explorar os modelos disponíveis
3. **Ligar ao Foundry**: Na vista Chat, selecione **Gerir modelos de linguagem**, e escolha **Adicionar modelos** > **Azure**, e introduza o ponto final do projeto do Foundry e a chave de API, conforme descrito no guia de migração.
4. **Testes no Playground**: Em qualquer cartão de modelo, selecione **Experimentar no Playground** para começar a experimentar as capacidades dos modelos

O ponto final do projeto do Foundry e o ponto final do recurso compatível com OpenAI são URLs diferentes. Um ponto final de projeto tem o formato `https://<resource>.services.ai.azure.com/api/projects/<project>` e é utilizado com o SDK do projeto do Foundry. Em vez disso, o SDK do OpenAI liga-se a `https://<resource>.openai.azure.com/openai/v1/`.

Por exemplo, o SDK do projeto do Foundry pode utilizar a autenticação Microsoft Entra:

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

Para aplicações que utilizem diretamente o SDK do OpenAI, defina `model` com o nome da implementação. Defina `AZURE_INFERENCE_CREDENTIAL` com a chave da API do Foundry ou utilize, em alternativa, um fornecedor de tokens do Microsoft Entra.

**Política de revisão da implementação:** Esta revisão exige pelo menos oito meses de autonomia a partir de 12 de dezembro de 2026. Implemente apenas um modelo do Microsoft Foundry GA exato/versão/oferta/região quando as provas oficiais do ciclo de vida mostrarem que não será preterido antes de 12 de agosto de 2027. Consulte a [agenda de descontinuação dos modelos do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) e a [disponibilidade por região](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Uma data de descontinuação posterior à data-limite não comprova uma data de preterição posterior. Se as fontes não comprovarem a autonomia exigida, deixe a implementação como marcador de posição e não declare conformidade.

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

Isto mantém o fluxo de trabalho familiar do SDK do OpenAI: o ponto final do recurso identifica o recurso do Foundry, a variável de ambiente fornece a chave e `model` identifica a implementação. Para obter detalhes sobre a migração, consulte [Migrar do GitHub Models para o Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Começar a utilizar o SDK do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)e [Migrar para o SDK do OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Desenvolvimento de IA de ponta, passo a passo

#### Passo 1: Exploração e seleção de modelos
1. Abra a vista AI Toolkit na barra de atividades do VS Code
2. Explore o catálogo de modelos para encontrar modelos adequados à implementação de ponta
3. Filtre por fornecedor (Microsoft Foundry Models, ONNX, Ollama) com base nos seus requisitos de ponta
4. Utilize **Experimentar no Playground** para testar imediatamente as capacidades dos modelos

#### Passo 2: Desenvolvimento de agentes
1. Utilize o **Construtor de (Agentes de) Pedidos** para criar agentes de IA otimizados para dispositivos de ponta
2. Gere pedidos iniciais utilizando descrições em linguagem natural
3. Itere e aperfeiçoe os pedidos com base nas respostas dos modelos
4. Integre ferramentas MCP para melhorar as capacidades dos agentes

#### Passo 3: Testes e avaliação
1. Utilize **Execução em lote** para testar vários pedidos em modelos selecionados
2. Execute agentes com casos de teste para validar a funcionalidade
3. Avalie a precisão e o desempenho utilizando métricas incorporadas ou personalizadas
4. Compare diferentes modelos e configurações

#### Passo 4: Ajuste fino e otimização
1. Personalize modelos para casos de utilização específicos em dispositivos de ponta
2. Aplique o ajuste fino específico do domínio
3. Otimize para as limitações da implementação de ponta
4. Crie versões e compare diferentes configurações de agentes

#### Passo 5: Preparação da implementação
1. Gere código pronto para produção utilizando o Construtor de Agentes
2. Configure ligações a servidores MCP para utilização em produção
3. Prepare pacotes de implementação para dispositivos de ponta
4. Configure métricas de monitorização e avaliação

## Exemplos do AI Toolkit 

Experimente os nossos exemplos
Os [exemplos do AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) foram concebidos para ajudar programadores e investigadores a explorar e implementar soluções de IA de forma eficaz. 

Os nossos exemplos incluem:

Código de exemplo: exemplos pré-criados que demonstram funcionalidades de IA, como a preparação, implementação ou integração de modelos em aplicações.
Documentação: guias e tutoriais para ajudar os utilizadores a compreender as funcionalidades do AI Toolkit e a utilizá-las.
Pré-requisitos

- Visual Studio Code
- AI Toolkit para Visual Studio Code
- Ponto final do projeto do Microsoft Foundry
- Chave da API do Foundry ou autenticação do Microsoft Entra
- Foundry Local

## Práticas recomendadas para o desenvolvimento de IA de ponta

### Seleção de modelos
- **Limitações de tamanho**: Escolha modelos que caibam nas limitações de memória dos dispositivos de destino
- **Velocidade de inferência**: Dê prioridade a modelos com tempos de inferência rápidos para aplicações em tempo real
- **Compromissos de precisão**: Equilibre a precisão dos modelos com as limitações de recursos
- **Compatibilidade de formatos**: Prefira formatos ONNX ou otimizados para hardware na implementação de ponta

### Técnicas de otimização
- **Quantização**: Utilize a quantização INT8 ou INT4 para reduzir o tamanho dos modelos e melhorar a velocidade
- **Poda**: Remova parâmetros desnecessários dos modelos para reduzir os requisitos computacionais
- **Destilação de conhecimento**: Crie modelos mais pequenos que mantenham o desempenho dos modelos maiores
- **Aceleração por hardware**: Tire partido de NPUs, GPUs ou aceleradores especializados, quando disponíveis

### Fluxo de trabalho de desenvolvimento
- **Testes iterativos**: Teste frequentemente em condições semelhantes às de dispositivos de ponta durante o desenvolvimento
- **Monitorização do desempenho**: Monitorize continuamente a utilização de recursos e a velocidade de inferência
- **Controlo de versões**: Acompanhe as versões dos modelos e as definições de otimização
- **Documentação**: Documente todas as decisões de otimização e os compromissos de desempenho

### Considerações sobre a implementação
- **Monitorização de recursos**: Monitorize a utilização de memória, CPU e energia em produção
- **Estratégias de contingência**: Implemente mecanismos de contingência para falhas dos modelos
- **Mecanismos de atualização**: Planeie as atualizações dos modelos e a gestão de versões
- **Segurança**: Implemente medidas de segurança adequadas para aplicações de IA de ponta

## Integração com estruturas de IA de ponta

### ONNX Runtime
- **Implementação multiplataforma**: Implemente modelos ONNX em diferentes plataformas de ponta
- **Otimização de hardware**: Tire partido das otimizações do ONNX Runtime específicas para cada hardware
- **Suporte para dispositivos móveis**: Utilize o ONNX Runtime Mobile em aplicações para smartphones e tablets
- **Integração com IoT**: Implemente em dispositivos IoT utilizando distribuições leves do ONNX Runtime

### Windows ML
- **Dispositivos Windows**: Otimize para dispositivos de ponta e PCs baseados em Windows
- **Aceleração por NPU**: Tire partido das unidades de processamento neural em dispositivos Windows
- **DirectML**: Utilize o DirectML para aceleração por GPU em plataformas Windows
- **Integração com UWP**: Integre com aplicações da Plataforma Universal do Windows

### TensorFlow Lite
- **Otimização para dispositivos móveis**: Implemente modelos TensorFlow Lite em dispositivos móveis e incorporados
- **Delegados de hardware**: Utilize delegados de hardware especializados para aceleração
- **Microcontroladores**: Implemente em microcontroladores utilizando o TensorFlow Lite Micro
- **Suporte multiplataforma**: Implemente em sistemas Android, iOS e Linux incorporado

### Azure IoT Edge
- **Híbrido entre a cloud e a periferia**: Combine a preparação na cloud com a inferência na periferia
- **Implementação de módulos**: Implemente modelos de IA como módulos do IoT Edge
- **Gestão de dispositivos**: Faça a gestão remota de dispositivos de ponta e das atualizações dos modelos
- **Telemetria**: Recolha dados de desempenho e métricas dos modelos a partir de implementações de ponta

## Cenários avançados de IA de ponta

### Implementação de vários modelos
- **Conjuntos de modelos**: Implemente vários modelos para melhorar a precisão ou a redundância
- **Teste/A/B**: Teste diferentes modelos simultaneamente em dispositivos de ponta
- **Seleção dinâmica**: Escolha modelos com base nas condições atuais do dispositivo
- **Partilha de recursos**: Otimize a utilização de recursos entre vários modelos implementados

### Aprendizagem federada
- **Treino distribuído**: Treine modelos em vários dispositivos de ponta
- **Preservação da privacidade**: Mantenha os dados de treino localmente enquanto partilha melhorias dos modelos
- **Aprendizagem colaborativa**: Permita que os dispositivos aprendam com as experiências coletivas
- **Coordenação entre a periferia e a cloud**: Coordene a aprendizagem entre dispositivos de ponta e a infraestrutura da cloud

### Processamento em tempo real
- **Processamento de fluxos**: Processe fluxos contínuos de dados em dispositivos de ponta
- **Inferência de baixa latência**: Otimize para obter uma latência de inferência mínima
- **Processamento em lote**: Processe lotes de dados de forma eficiente em dispositivos de ponta
- **Processamento adaptativo**: Ajuste o processamento às capacidades atuais do dispositivo

## Resolução de problemas no desenvolvimento de IA de ponta

### Problemas comuns
- **Limitações de memória**: O modelo é demasiado grande para a memória do dispositivo de destino
- **Velocidade de inferência**: A inferência do modelo é demasiado lenta para os requisitos em tempo real
- **Diminuição da precisão**: A otimização reduz a precisão do modelo de forma inaceitável
- **Compatibilidade de hardware**: O modelo não é compatível com o hardware de destino

### Estratégias de depuração
- **Análise de desempenho**: Utilize as funcionalidades de rastreio do AI Toolkit para identificar estrangulamentos
- **Monitorização de recursos**: Monitorize a utilização de memória e CPU durante o desenvolvimento
- **Testes incrementais**: Teste as otimizações incrementalmente para isolar os problemas
- **Simulação de hardware**: Utilize ferramentas de desenvolvimento para simular o hardware de destino

### Soluções de otimização
- **Quantização adicional**: Aplique técnicas de quantização mais agressivas
- **Arquitetura do modelo**: Considere diferentes arquiteturas de modelos otimizadas para dispositivos de ponta
- **Otimização do pré-processamento**: Otimize o pré-processamento de dados tendo em conta as limitações dos dispositivos de ponta
- **Otimização da inferência**: Utilize otimizações de inferência específicas para o hardware

## Recursos e próximos passos

### Documentação oficial
- [Documentação para programadores do AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Guia de instalação e configuração](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentação das aplicações inteligentes do VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrar do GitHub Models para o Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Pontos finais do Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Agenda de descontinuação dos modelos do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrar do SDK do Azure AI Inference para o SDK do OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Começar a utilizar o SDK do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Documentação](https://modelcontextprotocol.io/)

### Comunidade e suporte
- [Repositório do AI Toolkit no GitHub](https://github.com/microsoft/vscode-ai-toolkit)
- [Problemas e pedidos de funcionalidades no GitHub](https://aka.ms/AIToolkit/feedback)
- [Comunidade do Azure AI Foundry no Discord](https://aka.ms/azureaifoundry/discord)
- [Marketplace de extensões do VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Recursos técnicos
- [Documentação do ONNX Runtime](https://onnxruntime.ai/)
- [Documentação do Ollama](https://ollama.ai/)
- [Documentação do Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentação do Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Percursos de aprendizagem
- [Curso de fundamentos da IA de ponta](../Module01/README.md)
- [Guia de modelos de linguagem pequenos](../Module02/README.md)
- [Estratégias de implementação de ponta](../Module03/README.md)
- [Desenvolvimento de IA de ponta para Windows](./windowdeveloper.md)

### Recursos adicionais
- **Estatísticas do repositório**: Mais de 1,8 mil estrelas, mais de 150 forks, mais de 18 colaboradores
- **Licença**: Licença MIT
- **Segurança**: Aplicam-se as políticas de segurança da Microsoft
- **Telemetria**: Respeita as definições de telemetria do VS Code

## Conclusão

O AI Toolkit para Visual Studio Code é uma plataforma abrangente para o desenvolvimento moderno de IA, que proporciona capacidades simplificadas de desenvolvimento de agentes particularmente valiosas para aplicações de IA de ponta. Com um catálogo de modelos que suporta fornecedores como Microsoft Foundry Models, Anthropic, OpenAI e Google, combinado com a execução local através de ONNX e Ollama, o conjunto de ferramentas oferece a flexibilidade necessária para diversos cenários de implementação de ponta.

O ponto forte do conjunto de ferramentas reside na sua abordagem integrada — desde a descoberta e experimentação de modelos no Playground ao desenvolvimento sofisticado de agentes com o Construtor de Pedidos, às capacidades abrangentes de avaliação e à integração perfeita de ferramentas MCP. Para os programadores de IA de ponta, isto permite criar protótipos e testar rapidamente agentes de IA antes da implementação em dispositivos de ponta, com a possibilidade de iterar rapidamente e otimizar para ambientes com recursos limitados.

As principais vantagens para o desenvolvimento de IA de ponta incluem:
- **Experimentação rápida**: Teste modelos e agentes rapidamente antes de avançar para a implementação de ponta
- **Flexibilidade de vários fornecedores**: Aceda a modelos de várias origens para encontrar soluções de ponta ideais
- **Desenvolvimento local**: Teste com ONNX e Ollama para um desenvolvimento offline que preserva a privacidade
- **Preparação para produção**: Gere código pronto para produção e integre ferramentas externas através de MCP
- **Avaliação abrangente**: Utilize métricas incorporadas e personalizadas para validar o desempenho da IA de ponta

À medida que a IA avança para cenários de implementação de ponta, o AI Toolkit para VS Code proporciona o ambiente de desenvolvimento e o fluxo de trabalho necessários para criar, testar e otimizar aplicações inteligentes destinadas a ambientes com recursos limitados. Quer esteja a desenvolver soluções IoT, aplicações de IA para dispositivos móveis ou sistemas de inteligência incorporados, o conjunto abrangente de funcionalidades e o fluxo de trabalho integrado do AI Toolkit dão suporte a todo o ciclo de vida do desenvolvimento de IA de ponta.

Com o desenvolvimento contínuo e uma comunidade ativa (mais de 1,8 mil estrelas no GitHub), o AI Toolkit continua na vanguarda das ferramentas de desenvolvimento de IA, evoluindo continuamente para responder às necessidades dos programadores modernos de IA que desenvolvem soluções para cenários de implementação de ponta.

[Próximo: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->