# Guía de integración de Open WebUI + Foundry Local

Esta guía muestra cómo conectar Open WebUI a Microsoft Foundry Local para obtener una interfaz profesional similar a ChatGPT, con tecnología de tus modelos de IA locales.

## Descripción general

Open WebUI ofrece una interfaz de chat moderna y fácil de usar que puede conectarse a cualquier API compatible con OpenAI. Al conectarla a Foundry Local, obtienes:

- **Interfaz profesional**: Interfaz similar a ChatGPT con un diseño moderno
- **Privacidad local**: Todo el procesamiento se realiza en tu dispositivo
- **Cambio de modelos**: Cambio sencillo entre diferentes modelos locales
- **Historial de conversaciones**: Historial de chat y contexto persistentes
- **Carga de archivos**: Capacidades de análisis de documentos y procesamiento de archivos
- **Personas personalizadas**: Personalización de mensajes del sistema y roles

## Requisitos previos

### Software necesario

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Cargar un modelo

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Configuración rápida (Recomendada)

### Paso 1: Ejecutar Open WebUI con Docker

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

### Paso 2: Configuración inicial

1. **Abrir el navegador**: Ve a `http://localhost:3000`
2. **Crear una cuenta**: Configura un usuario administrador (el primer usuario se convierte en administrador)
3. **Verificar la conexión**: Los modelos deberían aparecer automáticamente en el menú desplegable

### Paso 3: Probar la conexión

1. Selecciona tu modelo en el menú desplegable (p. ej., «qwen3-0.6b»)
2. Escribe un mensaje de prueba: «Hola! ¿Puedes presentarte?»
3. Deberías ver una respuesta en streaming de tu modelo local

## Configuración avanzada

### Variables de entorno

| Variable | Propósito | Valor predeterminado | Ejemplo |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Punto de conexión de Foundry Local | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | Clave de API (obligatoria, pero no se usa localmente) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Clave de cifrado de sesión | generada automáticamente | `your-secret-key` |
| `ENABLE_SIGNUP` | Permitir el registro de nuevos usuarios | `True` | `False` |

### Configuración manual (Alternativa)

Si las variables de entorno no funcionan, configura todo manualmente:

1. **Abrir la configuración**: Haz clic en Configuración (icono de engranaje)
2. **Ve a Conexiones**: Configuración → Conexiones → OpenAI
3. **Establecer los detalles de la API**:
   - URL base de la API: `http://host.docker.internal:<port>/v1`
   - Clave de API: `foundry-local-key` (cualquier valor funciona)
4. **Guardar y probar**: Haz clic en «Guardar» y luego prueba con un modelo

### Almacenamiento persistente de datos

Para conservar las conversaciones y la configuración:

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

## Solución de problemas

### Problemas de conexión

**Problema**: "«Conexión rechazada» o los modelos no se cargan

**Soluciones**:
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

### El modelo no aparece

**Problema**: Open WebUI no muestra ningún modelo en el menú desplegable

**Pasos para depurar**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Solución**: Asegúrate de que el modelo esté cargado correctamente:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Problemas con la red de Docker

**Problema**: `host.docker.internal` no se resuelve

**Solución para Windows**:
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

**Alternativa**: Busca la dirección IP de tu equipo:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Problemas de rendimiento

**Respuestas lentas**:
1. Comprueba que el modelo esté usando la aceleración de GPU: `foundry model ls`
2. Verifica que haya suficientes recursos del sistema (RAM/memoria de GPU)
3. Considera usar un modelo más pequeño para las pruebas

**Problemas de memoria**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Guía de uso

### Chat básico

1. **Seleccionar un modelo**: Elige en el menú desplegable (muestra los modelos de Foundry Local)
2. **Escribir un mensaje**: Usa el campo de texto de la parte inferior
3. **Enviar**: Pulsa Intro o haz clic en el botón Enviar
4. **Ver la respuesta**: Ver la respuesta en streaming en tiempo real

### Funciones avanzadas

**Carga de archivos**:
1. Haz clic en el icono del clip
2. Carga un documento (PDF, TXT, etc.)
3. Haz preguntas sobre el contenido
4. El modelo analizará el documento y responderá basándose en él

**Mensajes del sistema personalizados**:
1. Configuración → Personalización
2. Define un mensaje del sistema personalizado
3. Crea una personalidad de IA y un/comportamiento coherentes

**Gestión de conversaciones**:
- **Nuevo chat**: Haz clic en «+» para iniciar una conversación nueva
- **Historial de chats**: Accede a las conversaciones anteriores desde la barra lateral
- **Exportar**: Descarga el historial del chat como texto/JSON

**Comparación de modelos**:
1. Abre varias pestañas del navegador en la misma instancia de Open WebUI
2. Selecciona distintos modelos en cada pestaña
3. Compara las respuestas a los mismos mensajes

### Patrones de integración

**Flujo de trabajo de desarrollo**:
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

## Implementación en producción

### Configuración segura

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

### Configuración multiusuario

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

### Supervisión y registro

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Limpieza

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

## Pasos siguientes

### Ideas para mejoras

1. **Modelos personalizados**: Añade tus propios modelos ajustados a Foundry Local
2. **Integración de API**: Conéctate a API externas mediante las funciones de Open WebUI
3. **Procesamiento de documentos**: Configura canales RAG avanzados
4. **Multimodal**: Configura modelos de visión para analizar imágenes

### Consideraciones de escalabilidad

- **Balanceo de carga**: Varias instancias de Foundry Local detrás de un proxy inverso
- **Enrutamiento de modelos**: Distintos modelos para distintos casos de uso
- **Gestión de recursos**: Optimización de la memoria de GPU para usuarios simultáneos
- **Estrategia de copias de seguridad**: Copias de seguridad periódicas de los datos de conversación y las configuraciones

## Referencias

- [Documentación de Open WebUI](https://docs.openwebui.com/)
- [Repositorio de Open WebUI en GitHub](https://github.com/open-webui/open-webui)
- [Documentación de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Guía de instalación de Docker](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->