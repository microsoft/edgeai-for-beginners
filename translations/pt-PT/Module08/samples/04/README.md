# Exemplo 04: Aplicações de chat de produção com Chainlit

Um exemplo abrangente que demonstra várias abordagens para criar aplicações de chat prontas para produção com o Microsoft Foundry Local, incluindo interfaces Web modernas, respostas em fluxo contínuo e tecnologias de browser de ponta.

## O que está incluído

- **🚀 Aplicação de chat Chainlit** (`app.py`): aplicação de chat pronta para produção com respostas em fluxo contínuo
- **🌐 Demonstração WebGPU** (`webgpu-demo/`): inferência de IA baseada no browser com aceleração por hardware
- **🎨 Integração com Open WebUI** (`open-webui-guide.md`): interface profissional semelhante ao ChatGPT
- **📚 Bloco de notas educativo** (`chainlit_app.ipynb`): materiais de aprendizagem interativos

## Início rápido

### 1. Aplicação de chat Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Abre em: `http://localhost:8080`

### 2. Demonstração WebGPU no browser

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

### Matriz de decisão entre local e cloud

| Cenário | Recomendação | Motivo |
|----------|----------------|--------|
| **Dados sensíveis em termos de privacidade** | 🏠 Local (Foundry) | Os dados nunca saem do dispositivo |
| **Raciocínio complexo** | ☁️ Cloud (Azure OpenAI) | Acesso a modelos de maior dimensão |
| **Chat em tempo real** | 🏠 Local (Foundry) | Menor latência, respostas mais rápidas |
| **Análise de documentos** | 🔄 Híbrido | Local para extração, cloud para análise |
| **Geração de código** | 🏠 Local (Foundry) | Privacidade + modelos especializados |
| **Tarefas de investigação** | ☁️ Cloud (Azure OpenAI) | É necessária uma ampla base de conhecimentos |

### Comparação de tecnologias

| Tecnologia | Caso de utilização | Vantagens | Desvantagens |
|------------|----------|------|------|
| **Chainlit** | Programadores Python, prototipagem rápida | Configuração fácil, suporte para respostas em fluxo contínuo | Apenas Python |
| **WebGPU** | Privacidade máxima, utilização offline | Nativo do browser, não necessita de servidor | Dimensão limitada dos modelos |
| **Open WebUI** | Implementação em produção, equipas | Interface profissional, gestão de utilizadores | Requer Docker |

## Pré-requisitos

- **Foundry Local**: Instalado e em execução ([Transferir](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 a 3.13 com ambiente virtual
- **Chainlit**: 2.12.0, instalado a partir de `Module08/requirements.txt`
- **Modelo**: Um modelo local compatível, como `qwen3-0.6b`
- **Browser**: Chrome/Edge com suporte WebGPU para demonstrações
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

## Aplicações de exemplo

### Aplicação de chat Chainlit

**Funcionalidades:**
- 🚀 **Transmissão em fluxo contínuo em tempo real**: Os tokens aparecem à medida que são gerados
- 🛡️ **Gestão robusta de erros**: Degradação gradual e recuperação
- 🎨 **Interface moderna**: Interface profissional de chat pronta a utilizar
- 🔧 **Configuração flexível**: Variáveis de ambiente e deteção automática
- 📱 **Design adaptável**: Funciona em computadores e dispositivos móveis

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

### Demonstração WebGPU no browser

**Funcionalidades:**
- 🌐 **IA nativa do browser**: Não requer servidor, é executada inteiramente no browser
- ⚡ **Aceleração WebGPU**: Aceleração por hardware quando disponível
- 🔒 **Privacidade máxima**: Os dados nunca saem do seu dispositivo
- 🎯 **Sem instalação**: Funciona em qualquer browser compatível
- 🔄 **Alternativa gradual**: Recorre à CPU se o WebGPU não estiver disponível

**Execução:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integração com Open WebUI

**Funcionalidades:**
- 🎨 **Interface semelhante ao ChatGPT**: Interface profissional e familiar
- 👥 **Suporte para vários utilizadores**: Contas de utilizador e histórico de conversas
- 📁 **Processamento de ficheiros**: Carregue e analise documentos
- 🔄 **Alternância entre modelos**: Alterne facilmente entre modelos diferentes
- 🐳 **Implementação com Docker**: Configuração em contentores pronta para produção

**Configuração rápida:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referência de configuração

### Variáveis de ambiente

| Variável | Descrição | Predefinição | Exemplo |
|----------|-------------|---------|----------|
| `MODEL` | Alias do modelo a utilizar | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Ponto final do Foundry Local | Detetado automaticamente | `http://localhost:<port>` |
| `API_KEY` | Chave da API (opcional para utilização local) | `""` | `your-api-key` |

## Resolução de problemas

### Problemas comuns

**Aplicação Chainlit:**

1. **Serviço indisponível:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflitos de portas:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemas com o ambiente Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demonstração WebGPU:**

1. **WebGPU não suportado:**
   - Atualize para o Chrome/Edge 113+
   - Ative o WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Verifique o estado da GPU: `chrome://gpu`
   - A demonstração recorrerá automaticamente à CPU

2. **Erros ao carregar o modelo:**
   - Certifique-se de que existe uma ligação à Internet para transferir o modelo
   - Verifique se existem erros de CORS na consola do browser
   - Confirme que está a disponibilizar através de HTTP (e não de file://)

**Open WebUI:**

1. **Ligação recusada:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Os modelos não aparecem:**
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

## Utilização avançada

### Otimização do desempenho

**Chainlit:**
- Utilize a transmissão em fluxo contínuo para melhorar o desempenho percecionado
- Implemente a criação de conjuntos de ligações para uma elevada concorrência
- Coloque em cache as respostas do modelo para consultas repetidas
- Monitorize a utilização da memória com históricos de conversas extensos

**WebGPU:**
- Utilize WebGPU para obter o máximo de privacidade e velocidade
- Implemente a quantização de modelos para obter modelos mais pequenos
- Utilize Web Workers para processamento em segundo plano
- Coloque os modelos compilados em cache no armazenamento do browser

**Open WebUI:**
- Utilize volumes persistentes para o histórico de conversas
- Configure limites de recursos para o contentor Docker
- Implemente estratégias de cópia de segurança para os dados dos utilizadores
- Configure um proxy inverso para terminar SSL

### Padrões de integração

**Local híbrido/Cloud:**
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

## Implementação em produção

### Considerações de segurança

- **Chaves da API**: Utilize variáveis de ambiente; nunca as inclua diretamente no código
- **Rede**: Utilize HTTPS em produção e considere uma VPN para o acesso da equipa
- **Controlo de acesso**: Implemente a autenticação no Open WebUI
- **Privacidade dos dados**: Audite que dados permanecem locais e quais são enviados para a cloud
- **Atualizações**: Mantenha o Foundry Local e os contentores atualizados

### Monitorização e manutenção

- **Verificações de estado**: Implemente a monitorização dos pontos finais
- **Registo**: Centralize os registos de todos os componentes
- **Métricas**: Acompanhe os tempos de resposta, as taxas de erro e a utilização de recursos
- **Cópias de segurança**: Cópias de segurança regulares dos dados das conversas e das configurações

## Referências e recursos

### Documentação
- [Documentação do Chainlit](https://docs.chainlit.io/) - Guia completo da framework
- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentação oficial da Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integração com WebGPU
- [Documentação do Open WebUI](https://docs.openwebui.com/) - Configuração avançada

### Ficheiros de exemplo
- [`app.py`](../../../../../Module08/samples/04/app.py) - Aplicação Chainlit para produção
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Bloco de notas educativo
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferência de IA baseada no browser
- [`open-webui-guide.md`](./open-webui-guide.md) - Configuração completa do Open WebUI

### Exemplos relacionados
- [Documentação da sessão 4](../../04.CuttingEdgeModels.md) - Guia completo da sessão
- [Exemplos do Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Exemplos oficiais

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->