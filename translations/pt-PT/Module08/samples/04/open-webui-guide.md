# Guia de integração do Open WebUI com o Foundry Local

Este guia mostra como ligar o Open WebUI ao Microsoft Foundry Local para obter uma interface profissional semelhante ao ChatGPT, alimentada pelos seus modelos de IA locais.

## Visão geral

O Open WebUI disponibiliza uma interface de chat moderna e fácil de utilizar, que pode ligar-se a qualquer API compatível com a OpenAI. Ao ligá-lo ao Foundry Local, obtém:

- **Interface profissional**: Interface semelhante ao ChatGPT com um design moderno
- **Privacidade local**: Todo o processamento ocorre no seu dispositivo
- **Alternância entre modelos**: Alterne facilmente entre diferentes modelos locais
- **Histórico de conversas**: Histórico de conversas e contexto persistentes
- **Carregamento de ficheiros**: Capacidades de análise de documentos e processamento de ficheiros
- **Personas personalizadas**: Personalização de instruções de sistema e funções

## Pré-requisitos

### Software necessário

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Carregar um modelo

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Configuração rápida (Recomendado)

### Passo 1: Executar o Open WebUI com Docker

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Passo 2: Configuração inicial

1. **Abrir o browser**: Aceda a `http://localhost:3000`
2. **Criar uma conta**: Configure o utilizador administrador (o primeiro utilizador torna-se administrador)
3. **Verificar a ligação**: Os modelos deverão aparecer automaticamente no menu pendente

### Passo 3: Testar a ligação

1. Selecione o seu modelo no menu pendente (por exemplo, "qwen3-0.6b")
2. Escreva uma mensagem de teste: "Olá! Pode apresentar-se?"
3. Deverá receber uma resposta em fluxo contínuo do seu modelo local

## Configuração avançada

### Variáveis de ambiente

| Variável | Finalidade | Predefinição | Exemplo |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Ponto final do Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Chave da API (obrigatória, mas não utilizada localmente) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Chave de encriptação da sessão | gerada automaticamente | `your-secret-key` |
| `ENABLE_SIGNUP` | Permitir o registo de novos utilizadores | `True` | `False` |

### Configuração manual (Alternativa)

Se as variáveis de ambiente não funcionarem, configure manualmente:

1. **Abrir as definições**: Clique em Definições (ícone de engrenagem)
2. **Aceda a Ligações**: Definições → Ligações → OpenAI
3. **Definir os detalhes da API**:
   - URL base da API: `http://host.docker.internal:<port>/v1`
   - Chave da API: `foundry-local-key` (qualquer valor funciona)
4. **Guardar e testar**: Clique em "Guardar" e teste com um modelo

### Armazenamento persistente de dados

Para manter as conversas e as definições:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Resolução de problemas

### Problemas de ligação

**Problema**: "Ligação recusada" ou os modelos não carregam

**Soluções**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### O modelo não aparece

**Problema**: O Open WebUI não apresenta modelos no menu pendente

**Passos de depuração**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Correção**: Certifique-se de que o modelo está carregado corretamente:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemas de rede do Docker

**Problema**: `host.docker.internal` não é resolvido

**Solução para Windows**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternativa**: Descubra o endereço IP do seu computador:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemas de desempenho

**Respostas lentas**:
1. Verifique se o modelo está a utilizar a aceleração da GPU: `foundry model ls`
2. Verifique se existem recursos de sistema suficientes (RAM/memória da GPU)
3. Considere utilizar um modelo mais pequeno para testar

**Problemas de memória**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Guia de utilização

### Chat básico

1. **Selecionar modelo**: Escolha no menu pendente (apresenta os modelos do Foundry Local)
2. **Escrever uma mensagem**: Utilize o campo de texto na parte inferior
3. **Enviar**: Prima Enter ou clique no botão Enviar
4. **Ver a resposta**: Veja a resposta em fluxo contínuo em tempo real

### Funcionalidades avançadas

**Carregar ficheiros**:
1. Clique no ícone do clipe
2. Carregue um documento (PDF, TXT, etc.)
3. Faça perguntas sobre o conteúdo
4. O modelo analisará o documento e responderá com base no seu conteúdo

**Instruções de sistema personalizadas**:
1. Definições → Personalização
2. Defina instruções de sistema personalizadas
3. Cria uma personalidade de IA consistente/comportamento

**Gestão de conversas**:
- **Nova conversa**: Clique em "+" para iniciar uma nova conversa
- **Histórico de conversas**: Aceda às conversas anteriores a partir da barra lateral
- **Exportar**: Transfira o histórico de conversas como texto/JSON

**Comparação de modelos**:
1. Abra vários separadores do browser com o mesmo Open WebUI
2. Selecione modelos diferentes em cada separador
3. Compare as respostas aos mesmos pedidos

### Padrões de integração

**Fluxo de trabalho de desenvolvimento**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Implementação em produção

### Configuração segura

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Configuração multiutilizador

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Monitorização e registo

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Limpeza

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Próximos passos

### Ideias de melhorias

1. **Modelos personalizados**: Adicione os seus próprios modelos afinados ao Foundry Local
2. **Integração de API**: Ligue-se a APIs externas através das funções do Open WebUI
3. **Processamento de documentos**: Configure pipelines RAG avançados
4. **Multimodal**: Configure modelos de visão para análise de imagens

### Considerações de escalabilidade

- **Balanceamento de carga**: Várias instâncias do Foundry Local atrás de um proxy inverso
- **Encaminhamento de modelos**: Modelos diferentes para casos de utilização diferentes
- **Gestão de recursos**: Otimização da memória da GPU para utilizadores simultâneos
- **Estratégia de cópias de segurança**: Cópias de segurança regulares dos dados das conversas e das configurações

## Referências

- [Documentação do Open WebUI](https://docs.openwebui.com/)
- [Repositório do Open WebUI no GitHub](https://github.com/open-webui/open-webui)
- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Guia de instalação do Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->