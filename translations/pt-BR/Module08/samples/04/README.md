# Exemplo 04: Aplicativos de chat em produção com Chainlit

Um exemplo abrangente que demonstra várias abordagens para criar aplicativos de chat prontos para produção usando o Microsoft Foundry Local, com interfaces web modernas, respostas em streaming e tecnologias de navegador de ponta.

## O que está incluído

- **🚀 Aplicativo de chat com Chainlit** (`app.py`): Aplicativo de chat pronto para produção com streaming
- **🌐 Demonstração de WebGPU** (`webgpu-demo/`): Inferência de IA no navegador com aceleração de hardware
- **🎨 Integração com Open WebUI** (`open-webui-guide.md`): Interface profissional semelhante ao ChatGPT
- **📚 Notebook educacional** (`chainlit_app.ipynb`): Materiais de aprendizagem interativos

## Início rápido

### 1. Aplicativo de chat com Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Abre em: `http://localhost:8080`

### 2. Demonstração de WebGPU no navegador

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Abre em: `http://localhost:5173`

### 3. Configuração do Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Abre em: `http://localhost:3000`

## Padrões de arquitetura

### Matriz de decisão: local ou na nuvem

| Cenário | Recomendação | Motivo |
|----------|----------------|--------|
| **Dados confidenciais** | 🏠 Local (Foundry) | Os dados nunca saem do dispositivo |
| **Raciocínio complexo** | ☁️ Nuvem (Azure OpenAI) | Acesso a modelos maiores |
| **Chat em tempo real** | 🏠 Local (Foundry) | Menor latência, respostas mais rápidas |
| **Análise de documentos** | 🔄 Híbrido | Local para extração, nuvem para análise |
| **Geração de código** | 🏠 Local (Foundry) | Privacidade + modelos especializados |
| **Tarefas de pesquisa** | ☁️ Nuvem (Azure OpenAI) | É necessária uma ampla base de conhecimento |

### Comparação de tecnologias

| Tecnologia | Caso de uso | Vantagens | Desvantagens |
|------------|----------|------|------|
| **Chainlit** | Desenvolvedores Python, prototipagem rápida | Configuração fácil, suporte a streaming | Somente Python |
| **WebGPU** | Privacidade máxima, cenários offline | Nativo do navegador, sem necessidade de servidor | Tamanho de modelo limitado |
| **Open WebUI** | Implantação em produção, equipes | Interface profissional, gerenciamento de usuários | Requer Docker |

## Pré-requisitos

- **Foundry Local**: Instalado e em execução ([Baixar](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 a 3.13 com ambiente virtual
- **Chainlit**: 2.12.0, instalado usando `Module08/requirements.txt`
- **Modelo**: Um modelo local compatível, como `qwen3-0.6b`
- **Navegador**: Chrome/Edge com suporte a WebGPU para demonstrações
- **Docker**: Para o Open WebUI (opcional)

## Instalação e configuração

### 1. Configuração do ambiente Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuração do Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Aplicativos de exemplo

### Aplicativo de chat com Chainlit

**Recursos:**
- 🚀 **Streaming em tempo real**: Os tokens aparecem à medida que são gerados
- 🛡️ **Tratamento robusto de erros**: Degradação gradual e recuperação
- 🎨 **Interface moderna**: Interface profissional de chat pronta para uso
- 🔧 **Configuração flexível**: Variáveis de ambiente e detecção automática
- 📱 **Design responsivo**: Funciona em computadores e dispositivos móveis

**Início rápido:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Demonstração de WebGPU no navegador

**Recursos:**
- 🌐 **IA nativa do navegador**: Não requer servidor, funciona inteiramente no navegador
- ⚡ **Aceleração WebGPU**: Aceleração de hardware quando disponível
- 🔒 **Privacidade máxima**: Seus dados nunca saem do dispositivo
- 🎯 **Instalação zero**: Funciona em qualquer navegador compatível
- 🔄 **Alternativa gradual**: Usa a CPU como alternativa se a WebGPU não estiver disponível

**Em execução:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integração com Open WebUI

**Recursos:**
- 🎨 **Interface semelhante ao ChatGPT**: Interface profissional e familiar
- 👥 **Suporte a vários usuários**: Contas de usuário e histórico de conversas
- 📁 **Processamento de arquivos**: Carregue e analise documentos
- 🔄 **Alternância entre modelos**: Alterne facilmente entre diferentes modelos
- 🐳 **Implantação com Docker**: Configuração conteinerizada pronta para produção

**Configuração rápida:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referência de configuração

### Variáveis de ambiente

| Variável | Descrição | Padrão | Exemplo |
|----------|-------------|---------|----------|
| `MODEL` | Alias do modelo a ser usado | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Endpoint do Foundry Local | Detectado automaticamente | `http://localhost:<port>` |
| `API_KEY` | Chave de API (opcional para uso local) | `""` | `your-api-key` |

## Solução de problemas

### Problemas comuns

**Aplicativo Chainlit:**

1. **Serviço indisponível:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflitos de porta:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemas no ambiente Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demonstração de WebGPU:**

1. **WebGPU não compatível:**
   - Atualize para o Chrome/Edge 113+
   - Ative a WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Verifique o status da GPU: `chrome://gpu`
   - A demonstração usará a CPU como alternativa automaticamente

2. **Erros ao carregar o modelo:**
   - Verifique se há conexão com a internet para baixar o modelo
   - Verifique se há erros de CORS no console do navegador
   - Verifique se você está servindo por HTTP (não file://)

**Open WebUI:**

1. **Conexão recusada:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modelos não aparecem:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Lista de verificação de validação

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Uso avançado

### Otimização de desempenho

**Chainlit:**
- Use streaming para melhorar o desempenho percebido
- Implemente o agrupamento de conexões para alta simultaneidade
- Armazene em cache as respostas do modelo para consultas repetidas
- Monitore o uso de memória com históricos de conversa extensos

**WebGPU:**
- Use WebGPU para obter o máximo de privacidade e velocidade
- Implemente a quantização de modelos para reduzir seu tamanho
- Use Web Workers para processamento em segundo plano
- Armazene modelos compilados em cache no armazenamento do navegador

**Open WebUI:**
- Use volumes persistentes para o histórico de conversas
- Configure limites de recursos para o contêiner Docker
- Implemente estratégias de backup para os dados dos usuários
- Configure um proxy reverso para encerrar o SSL

### Padrões de integração

**Local híbrido/Nuvem:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Pipeline multimodal:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Implantação em produção

### Considerações de segurança

- **Chaves de API**: Use variáveis de ambiente; nunca as codifique diretamente
- **Rede**: Use HTTPS em produção e considere uma VPN para o acesso da equipe
- **Controle de acesso**: Implemente autenticação para o Open WebUI
- **Privacidade dos dados**: Audite quais dados permanecem locais e quais vão para a nuvem
- **Atualizações**: Mantenha o Foundry Local e os contêineres atualizados

### Monitoramento e manutenção

- **Verificações de integridade**: Implemente o monitoramento de endpoints
- **Registro em log**: Centralize os logs de todos os componentes
- **Métricas**: Acompanhe tempos de resposta, taxas de erro e uso de recursos
- **Backup**: Faça backups regulares dos dados de conversa e das configurações

## Referências e recursos

### Documentação
- [Documentação do Chainlit](https://docs.chainlit.io/) - Guia completo do framework
- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentação oficial da Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integração com WebGPU
- [Documentação do Open WebUI](https://docs.openwebui.com/) - Configuração avançada

### Arquivos de exemplo
- [`app.py`](../../../../../Module08/samples/04/app.py) - Aplicativo Chainlit pronto para produção
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Notebook educacional
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferência de IA no navegador
- [`open-webui-guide.md`](./open-webui-guide.md) - Configuração completa do Open WebUI

### Exemplos relacionados
- [Documentação da sessão 4](../../04.CuttingEdgeModels.md) - Guia completo da sessão
- [Exemplos do Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Exemplos oficiais

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->