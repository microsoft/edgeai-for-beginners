# Cadernos do Workshop - Guia de Solução de Problemas

## Índice

- [Problemas comuns e soluções](#common-issues-and-solutions)
- [Problemas específicos da Sessão 04](#session-04-specific-issues)
- [Problemas específicos da Sessão 05](#session-05-specific-issues)
- [Problemas específicos da Sessão 06](#session-06-specific-issues)
- [Problemas específicos de hardware](#hardware-specific-issues)
- [Comandos de diagnóstico](#diagnostic-commands)
- [Como obter ajuda](#getting-help)

---

## Problemas comuns e soluções

### 🔴 Falta de memória CUDA

**Mensagem de erro:**
```
CUDA failure 2: out of memory
```

**Causa raiz:** A GPU não tem VRAM suficiente para carregar o modelo.

**Soluções:**

#### Opção 1: Use variantes para CPU (Recomendado)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opção 2: Use modelos menores na GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opção 3: Libere memória da GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opção 4: Aumente a memória da GPU (se possível)
- Feche abas do navegador, editores de vídeo ou outros aplicativos que usam a GPU
- Reduza os efeitos visuais do Windows
- Use a GPU dedicada, se você tiver uma integrada e uma dedicada

---

### 🔴 APIConnectionError: erro de conexão

**Mensagem de erro:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Causa raiz:** O serviço Foundry Local não está em execução ou não está acessível.

**Soluções:**

#### Etapa 1: Verifique o status do serviço
```bash
foundry server status
```

#### Etapa 2: Inicie o serviço se estiver parado
```bash
foundry server start
```

#### Etapa 3: Verifique o endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Etapa 4: Carregue os modelos necessários
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Etapa 5: Reinicie o kernel do notebook
Depois de iniciar o serviço e carregar os modelos, reinicie o kernel do notebook e execute novamente todas as células.

---

### 🔴 Modelo não encontrado no catálogo

**Mensagem de erro:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Causa raiz:** O modelo não foi baixado ou carregado no Foundry Local.

**Soluções:**

#### Opção 1: Baixe e carregue os modelos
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

#### Opção 2: Use o modo de seleção automática
Atualize o CATALOG para usar os nomes dos modelos base (sem `-cpu` sufixo):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

O Foundry Local SDK selecionará automaticamente a melhor variante (CPU, GPU ou NPU) para o seu hardware.

---

### 🔴 HttpResponseError: 500 - Falha ao carregar o modelo

**Mensagem de erro:**
```
HttpResponseError: 500 - Failed loading model
```

**Causa raiz:** O arquivo do modelo está corrompido ou é incompatível com o hardware.

**Soluções:**

#### Baixe o modelo novamente
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Use outra variante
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

**Causa raiz:** O pacote foundry-local-sdk não está instalado.

**Soluções:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### 🐌 Primeira solicitação lenta

**Sintoma:** A primeira conclusão leva mais de 30 segundos; as solicitações seguintes são rápidas.

**Causa raiz:** Esse comportamento é normal: o serviço carrega o modelo na memória na primeira solicitação.

**Soluções:**

#### Pré-carregue os modelos
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Mantenha o serviço em execução
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemas específicos da Sessão 04

### Configuração de porta incorreta

**Problema:** O notebook está usando um endpoint desatualizado ou incorreto.

**Solução:**

1. Verifique qual endpoint o Foundry Local está usando:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Atualize a Célula 10 no notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Reinicie o kernel e execute novamente as células 6, 8, 10, 12, 16, 20, 22

---

### Seleção incorreta de modelo

**Problema:** O notebook mostra gpt-oss-20b ou qwen2.5-7b em vez de qwen2.5-1.5b

**Solução:**

1. Reinicie o kernel do notebook (isso limpa o estado de variáveis antigas)
2. Execute novamente a Célula 10 (Defina os aliases do modelo)
3. Execute novamente a Célula 12 (Exiba a configuração)
4. **Verifique:** A Célula 12 deve mostrar `LLM Model: qwen2.5-1.5b`

---

### Falha na célula de diagnóstico

**Problema:** A Célula 16 mostra "❌ Serviço Foundry Local não encontrado!"

**Solução:**

1. Verifique se o serviço está em execução:
```bash
foundry server status
```

2. Teste o endpoint manualmente:
```bash
curl http://localhost:<port>/v1/models
```

3. Se o curl funcionar, mas o notebook não:
   - Reinicie o kernel do notebook
   - Execute novamente as células nesta ordem: 6, 8, 10, 12, 14, 16

4. Se o curl falhar:
   - Inicie o serviço: `foundry server start`
   - Carregue os modelos: `foundry run phi-4-mini` e `foundry run qwen2.5-1.5b`

---

### Falha na verificação prévia

**Problema:** A Célula 20 mostra erros de conexão, embora o diagnóstico tenha sido aprovado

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

3. Execute novamente a Célula 20 depois que os modelos forem carregados

---

### A comparação falha com valores None

**Problema:** A Célula 22 é concluída, mas mostra a latência como None

**Solução:**

1. Verifique primeiro se a verificação prévia foi aprovada (Célula 20)
2. Execute novamente a Célula 22 — os modelos talvez precisem aquecer na primeira solicitação
3. Verifique se ambos os modelos estão carregados: `foundry model list`

---

## Problemas específicos da Sessão 05

### O agente está usando o modelo errado

**Problema:** O agente não está usando o modelo esperado

**Solução:**

Verifique a configuração:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Reinicie o kernel se os modelos estiverem incorretos.

---

### Estouro do contexto de memória

**Problema:** As respostas do agente pioram com o tempo

**Solução:** Isso já é tratado automaticamente: os agentes mantêm na memória apenas as últimas 6 mensagens.

---

## Problemas específicos da Sessão 06

### Confusão entre modelos de CPU e GPU

**Problema:** Ocorrência de erros CUDA ao usar a configuração padrão

**Solução:** A configuração padrão agora usa modelos de CPU. Se você vir erros CUDA:

1. Verifique se está usando o catálogo padrão de CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Reinicie o kernel e execute novamente todas as células

---

### A detecção de intenção não está funcionando

**Problema:** Os prompts estão sendo direcionados aos modelos errados

**Solução:**

Teste a detecção de intenção:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Atualize RULES se os padrões precisarem de ajustes.

---

## Problemas específicos de hardware

### GPU NVIDIA

**Verifique o status da GPU:**
```bash
nvidia-smi
```

**Problemas comuns:**
- **Driver desatualizado**: Atualize os drivers da NVIDIA
- **Incompatibilidade de versão do CUDA**: Reinstale o Foundry Local
- **Memória da GPU fragmentada**: Reinicie o sistema

### NPU Qualcomm

**Verifique o status da NPU:**
```bash
foundry device info
```

**Problemas comuns:**
- **Drivers da NPU não instalados**: Instale os drivers da NPU Qualcomm
- **Variante da NPU indisponível**: Use a variante para CPU
- **Versão do Windows muito antiga**: Atualize para a versão mais recente do Windows 11

### Sistemas apenas com CPU

**Modelos recomendados:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Dicas de desempenho:**
- Use os menores modelos
- Reduza max_tokens
- Tenha mais paciência na primeira solicitação

---

## Comandos de diagnóstico

### Verifique tudo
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

## Como obter ajuda

### 1. Verifique os logs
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
  - Saída de `foundry server status`
  - Saída de `foundry --version`
  - GPU/informações da NPU (nvidia-smi etc.)
  - Etapas para reproduzir

### 3. Documentação
- **Repositório principal**: https://github.com/microsoft/Foundry-Local
- **SDK do Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referência da CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Solução de problemas**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Lista de verificação para soluções rápidas

Quando algo der errado, tente estas opções nesta ordem:

- [ ] Verifique se o serviço está em execução: `foundry server status`
- [ ] Reinicie o serviço: `foundry server stop && foundry server start`
- [ ] Verifique se o modelo existe: `foundry model list | grep phi-4-mini`
- [ ] Carregue os modelos necessários: `foundry run phi-4-mini`
- [ ] Verifique a memória da GPU: `nvidia-smi` (se for NVIDIA)
- [ ] Use um alias base compatível com CPU, como `qwen3-0.6b`; deixe o catálogo selecionar a variante
- [ ] Reinicie o kernel do notebook
- [ ] Limpe as saídas do notebook e execute novamente todas as células
- [ ] Reinstale o SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Reinicie o sistema (como último recurso)

---

## Dicas de prevenção

### Práticas recomendadas

1. **Sempre verifique primeiro o serviço:**
   ```bash
   foundry server status
   ```

2. **Use variantes para CPU por padrão:**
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
   - Deixe-o em execução em segundo plano entre as sessões

5. **Monitore os recursos:**
   - Verifique a memória da GPU antes de executar
   - Feche aplicativos desnecessários que usam a GPU
   - Use o Gerenciador de Tarefas / nvidia-smi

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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->