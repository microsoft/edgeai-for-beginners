# Foundry Local como ejemplo de API

Este ejemplo utiliza el SDK de Python de Foundry Local v2 para cargar modelos del catálogo e iniciar su servicio HTTP opcional; a continuación, muestra patrones de integración HTTP directa.

## Descripción general

Basado en los patrones oficiales de Foundry Local de Microsoft, este ejemplo ofrece:
- Integración directa con la API REST de FoundryLocalManager
- Implementación de un cliente HTTP personalizado
- Administración de modelos y supervisión del estado
- Gestión de respuestas en streaming y sin streaming
- Gestión de errores y lógica de reintentos listas para producción

## Requisitos previos

1. **Instalación de Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dependencias de Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Usa Python 3.11–3.13 con los requisitos compartidos de Module08.

## Arquitectura

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Características principales

### 1. **Integración HTTP directa**
- Llamadas REST sin dependencias del SDK
- Autenticación y encabezados personalizados
- Control total de las solicitudes/y de la gestión de respuestas

### 2. **Administración de modelos**
- Carga y descarga dinámicas de modelos
- Supervisión del estado y comprobaciones de estado
- Recopilación de métricas de rendimiento

### 3. **Patrones para producción**
- Mecanismos de reintento con retroceso exponencial
- Disyuntor para tolerancia a errores
- Registro y supervisión exhaustivos

### 4. **Gestión flexible de respuestas**
- Respuestas en streaming para aplicaciones en tiempo real
- Procesamiento por lotes para situaciones de alto rendimiento
- Análisis y validación personalizados de respuestas

## Ejemplos de uso

### Integración básica con la API
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integración de streaming
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Supervisión del estado
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Estructura de archivos

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integración con Microsoft Foundry Local

Este ejemplo sigue el patrón del SDK de Python de Foundry Local v2.5.0:

1. **Integración con el SDK**: Inicializa `Configuration` y usa el `FoundryLocalManager` singleton
2. **Puntos de conexión REST**: Llamadas directas a `/v1/chat/completions` y otros puntos de conexión
3. **Autenticación**: Usa el valor de la clave de API del servicio local `none`
4. **Administración de modelos**: Búsqueda en el catálogo, descarga, carga y descarga mediante identificadores de modelo
5. **Gestión de errores**: Códigos y respuestas de error recomendados por Microsoft

## Primeros pasos

1. **Instalar dependencias**
   ```bash
   pip install -r requirements.txt
   ```

2. **Ejecutar el ejemplo básico**
   ```bash
   python examples/basic_usage.py
   ```

3. **Probar el streaming**
   ```bash
   python examples/streaming.py
   ```

4. **Configuración para producción**
   ```bash
   python examples/production.py
   ```

## Configuración

Variables de entorno para personalizar:
- `FOUNDRY_MODEL`: Modelo predeterminado que se usará (valor predeterminado: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Tiempo de espera de las solicitudes en segundos (valor predeterminado: 30)
- `FOUNDRY_RETRIES`: Número de intentos de reintento (valor predeterminado: 3)
- `FOUNDRY_LOG_LEVEL`: Nivel de registro (valor predeterminado: "INFO")

## Procedimientos recomendados

1. **Administración de conexiones**: Reutiliza las conexiones HTTP para mejorar el rendimiento
2. **Gestión de errores**: Implementa una lógica de reintento adecuada con retroceso exponencial
3. **Supervisión de recursos**: Haz un seguimiento del uso de memoria de los modelos y de su rendimiento
4. **Seguridad**: Usa una autenticación adecuada incluso para los servicios locales
5. **Pruebas**: Incluye pruebas unitarias y de integración

## Solución de problemas

### Problemas comunes

**El servicio no responde**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Problemas al cargar modelos**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Errores de conexión**
- Comprueba que el alias del modelo seleccionado exista en el catálogo del SDK
- Comprueba la configuración del firewall
- Asegúrate de que los encabezados de autenticación sean correctos

## Optimización del rendimiento

1. **Agrupación de conexiones**: Usa objetos de sesión para varias solicitudes
2. **Operaciones asíncronas**: Aprovecha asyncio para realizar solicitudes simultáneas
3. **Almacenamiento en caché**: Almacena en caché las respuestas del modelo cuando corresponda
4. **Supervisión**: Haz un seguimiento de los tiempos de respuesta y ajusta los tiempos de espera

## Resultados de aprendizaje

Al completar este ejemplo, comprenderás:
- La integración directa con la API REST de Foundry Local
- Los patrones de implementación de clientes HTTP personalizados
- La gestión de errores y la supervisión listas para producción
- La arquitectura del servicio Microsoft Foundry Local
- Las técnicas de optimización del rendimiento para servicios locales de IA

## Pasos siguientes

- Explora el ejemplo 08: aplicación de chat para Windows 11
- Prueba el ejemplo 09: orquestación multiagente
- Aprende con el ejemplo 10: integración de Foundry Local como herramientas

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->