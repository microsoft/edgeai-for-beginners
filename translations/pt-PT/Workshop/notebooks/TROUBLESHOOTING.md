# Cadernos do Workshop - Guia de resolução de problemas

## Índice

- [Problemas comuns e soluções](#common-issues-and-solutions)
- [Problemas específicos da Sessão 04](#session-04-specific-issues)
- [Problemas específicos da Sessão 05](#session-05-specific-issues)
- [Problemas específicos da Sessão 06](#session-06-specific-issues)
- [Problemas específicos do hardware](#hardware-specific-issues)
- [Comandos de diagnóstico](#diagnostic-commands)
- [Obter ajuda](#getting-help)

---

## Problemas comuns e soluções

### 🔴 Falta de memória CUDA

**Mensagem de erro:**
```
CUDA failure 2: out of memory
```

**Causa principal:** A GPU não tem VRAM suficiente para carregar o modelo.

**Soluções:**

#### Opção 1: utilizar variantes para CPU (Recomendado)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opção 2: utilizar modelos mais pequenos na GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opção 3: libertar memória da GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opção 4: aumentar a memória da GPU (se possível)
- Feche separadores do browser, editores de vídeo ou outras aplicações que utilizem a GPU
- Reduza os efeitos visuais do Windows
- Utilize a GPU dedicada, se tiver uma GPU integrada e outra dedicada

---

### 🔴 APIConnectionError: erro de ligação

**Mensagem de erro:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Causa principal:** O serviço Foundry Local não está em execução ou não está acessível.

**Soluções:**

#### Passo 1: verificar o estado do serviço
```bash
foundry server status
```

#### Passo 2: iniciar o serviço se estiver parado
```bash
foundry server start
```

#### Passo 3: verificar o ponto final
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Passo 4: carregar os modelos necessários
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Passo 5: reiniciar o kernel do notebook
Depois de iniciar o serviço e carregar os modelos, reinicie o kernel do notebook e volte a executar todas as células.

---

### 🔴 Modelo não encontrado no catálogo

**Mensagem de erro:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Causa principal:** O modelo não foi transferido nem carregado no Foundry Local.

**Soluções:**

#### Opção 1: transferir e carregar modelos
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Opção 2: utilizar o modo de seleção automática
Atualize o CATALOG para utilizar os nomes dos modelos base (sem `-cpu` sufixo):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

O SDK do Foundry Local selecionará automaticamente a melhor variante (CPU, GPU ou NPU) para o seu hardware.

---

### 🔴 HttpResponseError: 500 - Falha ao carregar o modelo

**Mensagem de erro:**
```
HttpResponseError: 500 - Failed loading model
```

**Causa principal:** O ficheiro do modelo está danificado ou é incompatível com o hardware.

**Soluções:**

#### Transfira novamente o modelo
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Utilize outra variante
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: nenhum módulo encontrado

**Mensagem de erro:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Causa principal:** O pacote foundry-local-sdk não está instalado.

**Soluções:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🔴 Primeiro pedido lento

**Sintoma:** A primeira conclusão demora mais de 30 segundos; os pedidos seguintes são rápidos.

**Causa principal:** Este comportamento é normal: o serviço está a carregar o modelo para a memória no primeiro pedido.

**Soluções:**

#### Pré-carregar modelos
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Manter o serviço em execução
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemas específicos da Sessão 04

### Configuração incorreta da porta

**Problema:** O notebook está a utilizar um ponto final desatualizado ou incorreto.

**Solução:**

1. Verifique que ponto final o Foundry Local está a utilizar:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Atualize a célula 10 do notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Reinicie o kernel e volte a executar as células 6, 8, 10, 12, 16, 20 e 22

---

### Seleção incorreta do modelo

**Problema:** O notebook apresenta gpt-oss-20b ou qwen2.5-7b em vez de qwen2.5-1.5b

**Solução:**

1. Reinicie o kernel do notebook (limpa o estado antigo das variáveis)
2. Volte a executar a célula 10 (Defina os aliases dos modelos)
3. Volte a executar a célula 12 (Apresentar a configuração)
4. **Verifique:** A célula 12 deve apresentar `LLM Model: qwen2.5-1.5b`

---

### Falha na célula de diagnóstico

**Problema:** A célula 16 apresenta «❌ Serviço Foundry Local não encontrado!"

**Solução:**

1. Verifique se o serviço está em execução:
```bash
foundry server status
```

2. Teste manualmente o ponto final:
```bash
curl http://localhost:<port>/v1/models
```

3. Se o curl funcionar, mas o notebook não:
   - Reinicie o kernel do notebook
   - Volte a executar as células pela ordem: 6, 8, 10, 12, 14 e 16

4. Se o curl falhar:
   - Inicie o serviço: `foundry server start`
   - Carregue os modelos: `foundry run phi-4-mini` e `foundry run qwen2.5-1.5b`

---

### Falha na verificação prévia

**Problema:** A célula 20 apresenta erros de ligação, apesar de o diagnóstico ter sido bem-sucedido

**Solução:**

1. Verifique se os modelos estão carregados:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Se faltarem modelos:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Volte a executar a célula 20 depois de os modelos serem carregados

---

### A comparação falha e devolve valores None

**Problema:** A célula 22 é executada, mas apresenta a latência como None

**Solução:**

1. Confirme primeiro se a verificação prévia foi bem-sucedida (célula 20)
2. Volte a executar a célula 22: os modelos poderão precisar de aquecer no primeiro pedido
3. Verifique se ambos os modelos estão carregados: `foundry model list`

---

## Problemas específicos da Sessão 05

### O agente utiliza o modelo errado

**Problema:** O agente não está a utilizar o modelo esperado

**Solução:**

Verifique a configuração:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Reinicie o kernel se os modelos estiverem incorretos.

---

### Excesso de contexto de memória

**Problema:** As respostas do agente pioram com o tempo

**Solução:** Isto já é tratado automaticamente: os agentes mantêm apenas as últimas 6 mensagens na memória.

---

## Problemas específicos da Sessão 06

### Confusão entre modelos de CPU e GPU

**Problema:** Ocorrem erros CUDA ao utilizar a configuração predefinida

**Solução:** A configuração predefinida utiliza agora modelos de CPU. Se surgirem erros CUDA:

1. Verifique se está a utilizar o catálogo predefinido de CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Reinicie o kernel e volte a executar todas as células

---

### A deteção de intenção não funciona

**Problema:** Os pedidos estão a ser encaminhados para os modelos errados

**Solução:**

Teste a deteção de intenção:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Atualize RULES se for necessário ajustar os padrões.

---

## Problemas específicos do hardware

### GPU NVIDIA

**Verificar o estado da GPU:**
```bash
nvidia-smi
```

**Problemas comuns:**
- **Controlador desatualizado**: Atualize os controladores NVIDIA
- **Incompatibilidade da versão do CUDA**: Reinstale o Foundry Local
- **Memória da GPU fragmentada**: Reinicie o sistema

### NPU Qualcomm

**Verificar o estado da NPU:**
```bash
foundry device info
```

**Problemas comuns:**
- **Controladores da NPU não instalados**: Instale os controladores da NPU Qualcomm
- **Variante NPU indisponível**: Utilize uma variante de CPU
- **A versão do Windows é demasiado antiga**: Atualize para a versão mais recente do Windows 11

### Sistemas apenas com CPU

**Modelos recomendados:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Sugestões de desempenho:**
- Utilize os modelos mais pequenos
- Reduza max_tokens
- Tenha mais paciência com o primeiro pedido

---

## Comandos de diagnóstico

### Verificar tudo
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### Em Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Obter ajuda

### 1. Verificar os registos
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problemas no GitHub
- Pesquise problemas existentes: https://github.com/microsoft/Foundry-Local/issues
- Crie um novo problema com:
  - Mensagem de erro (texto completo)
  - Resultado de `foundry server status`
  - Resultado de `foundry --version`
  - informações da GPU/informações da NPU (nvidia-smi, etc.)
  - Passos para reproduzir

### 3. Documentação
- **Repositório principal**: https://github.com/microsoft/Foundry-Local
- **SDK de Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referência da CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Resolução de problemas**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Lista de verificação de soluções rápidas

Quando algo correr mal, experimente estas soluções pela ordem indicada:

- [ ] Verifique se o serviço está em execução: `foundry server status`
- [ ] Reinicie o serviço: `foundry server stop && foundry server start`
- [ ] Verifique se o modelo existe: `foundry model list | grep phi-4-mini`
- [ ] Carregue os modelos necessários: `foundry run phi-4-mini`
- [ ] Verifique a memória da GPU: `nvidia-smi` (se utilizar NVIDIA)
- [ ] Utilize um alias base compatível com CPU, como `qwen3-0.6b`; deixe o catálogo selecionar a variante
- [ ] Reinicie o kernel do notebook
- [ ] Limpe os resultados do notebook e volte a executar todas as células
- [ ] Reinstale o SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Reinicie o sistema (último recurso)

---

## Sugestões de prevenção

### Boas práticas

1. **Verifique sempre primeiro o serviço:**
   ```bash
   foundry server status
   ```

2. **Utilize variantes de CPU por predefinição:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Pré-carregue os modelos antes de executar os notebooks:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Mantenha o serviço em execução:**
   - Não pare nem/inicie o serviço sem necessidade
   - Deixe-o a funcionar em segundo plano entre sessões

5. **Monitorize os recursos:**
   - Verifique a memória da GPU antes de executar
   - Feche as aplicações que utilizam a GPU sem necessidade
   - Utilize o Gestor de Tarefas / nvidia-smi

6. **Atualize regularmente:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Última atualização:** 8 de outubro de 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->