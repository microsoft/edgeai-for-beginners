# Guia de integração do Open WebUI com o Foundry Local

Este guia mostra como conectar o Open WebUI ao Microsoft Foundry Local para ter uma interface profissional, semelhante ao ChatGPT, com tecnologia dos seus modelos de IA locais.

## Visão geral

O Open WebUI oferece uma interface de chat moderna e fácil de usar, que pode se conectar a qualquer API compatível com OpenAI. Ao conectá-lo ao Foundry Local, você terá:

- **Interface profissional**: Interface semelhante ao ChatGPT com design moderno
- **Privacidade local**: Todo o processamento acontece no seu dispositivo
- **Alternância entre modelos**: Alterne facilmente entre diferentes modelos locais
- **Histórico de conversas**: Histórico persistente de conversas e contexto
- **Envio de arquivos**: Recursos de análise de documentos e processamento de arquivos
- **Personas personalizadas**: Prompts do sistema e personalização de funções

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

### Etapa 1: Execute o Open WebUI com o Docker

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

### Etapa 2: Configuração inicial

1. **Abrir o navegador**: Acesse `http://localhost:3000`
2. **Criar conta**: Configure o usuário administrador (o primeiro usuário se torna administrador)
3. **Verificar a conexão**: Os modelos devem aparecer automaticamente no menu suspenso

### Etapa 3: Testar a conexão

1. Selecione seu modelo no menu suspenso (por exemplo, "qwen3-0.6b")
2. Digite uma mensagem de teste: "Olá! Você pode se apresentar?"
3. Você verá uma resposta em streaming do seu modelo local

## Configuração avançada

### Variáveis de ambiente

| Variável | Finalidade | Padrão | Exemplo |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Endpoint do Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Chave de API (obrigatória, mas não usada localmente) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Chave de criptografia da sessão | gerada automaticamente | `your-secret-key` |
| `ENABLE_SIGNUP` | Permitir o cadastro de novos usuários | `True` | `False` |

### Configuração manual (Alternativa)

Se as variáveis de ambiente não funcionarem, configure manualmente:

1. **Abrir configurações**: Clique em Configurações (ícone de engrenagem)
2. **Acesse Conexões**: Configurações → Conexões → OpenAI
3. **Definir detalhes da API**:
   - URL base da API: `http://host.docker.internal:<port>/v1`
   - Chave de API: `foundry-local-key` (qualquer valor funciona)
4. **Salvar e testar**: Clique em "Salvar" e teste com um modelo

### Armazenamento persistente de dados

Para manter as conversas e configurações:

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

## Solução de problemas

### Problemas de conexão

**Problema**: "Conexão recusada" ou modelos não carregam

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

### Modelo não aparece

**Problema**: O Open WebUI não mostra nenhum modelo no menu suspenso

**Etapas de depuração**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Correção**: Verifique se o modelo foi carregado corretamente:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemas de rede do Docker

**Problema**: `host.docker.internal` não resolve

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

**Alternativa**: Encontre o IP da sua máquina:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemas de desempenho

**Respostas lentas**:
1. Verifique se o modelo está usando a aceleração da GPU: `foundry model ls`
2. Verifique se os recursos do sistema são suficientes (RAM/memória da GPU)
3. Considere usar um modelo menor para testar

**Problemas de memória**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Guia de uso

### Chat básico

1. **Selecionar modelo**: Escolha no menu suspenso (mostra os modelos do Foundry Local)
2. **Digitar mensagem**: Use o campo de texto na parte inferior
3. **Enviar**: Pressione Enter ou clique no botão Enviar
4. **Ver resposta**: Veja a resposta em streaming em tempo real

### Recursos avançados

**Enviar arquivo**:
1. Clique no ícone de clipe de papel
2. Enviar documento (PDF, TXT etc.)
3. Faça perguntas sobre o conteúdo
4. O modelo analisará o documento e responderá com base nele

**Prompts do sistema personalizados**:
1. Configurações → Personalização
2. Defina um prompt do sistema personalizado
3. Cria uma personalidade de IA consistente/comportamento

**Gerenciamento de conversas**:
- **Novo chat**: Clique em "+" para iniciar uma nova conversa
- **Histórico de chats**: Acesse conversas anteriores pela barra lateral
- **Exportar**: Baixe o histórico do chat como texto/JSON

**Comparação de modelos**:
1. Abra várias abas do navegador no mesmo Open WebUI
2. Selecione modelos diferentes em cada aba
3. Compare as respostas aos mesmos prompts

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

## Implantação em produção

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

### Configuração multiusuário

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

### Monitoramento e registro de logs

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

## Próximas etapas

### Ideias de aprimoramento

1. **Modelos personalizados**: Adicione seus próprios modelos ajustados ao Foundry Local
2. **Integração com API**: Conecte-se a APIs externas usando as funções do Open WebUI
3. **Processamento de documentos**: Configure pipelines avançados de RAG
4. **Multimodal**: Configure modelos de visão para análise de imagens

### Considerações sobre escalabilidade

- **Balanceamento de carga**: Várias instâncias do Foundry Local atrás de um proxy reverso
- **Roteamento de modelos**: Modelos diferentes para casos de uso diferentes
- **Gerenciamento de recursos**: Otimização da memória da GPU para usuários simultâneos
- **Estratégia de backup**: Faça backups regulares dos dados das conversas e das configurações

## Referências

- [Documentação do Open WebUI](https://docs.openwebui.com/)
- [Repositório do Open WebUI no GitHub](https://github.com/open-webui/open-webui)
- [Documentação do Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Guia de instalação do Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->