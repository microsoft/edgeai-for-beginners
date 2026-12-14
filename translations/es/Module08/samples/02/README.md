# Ejemplo 02: Integración del SDK de OpenAI

Muestra una integración avanzada con el SDK de OpenAI para Python, compatible tanto con Microsoft Foundry Local como con Azure OpenAI, con respuestas en streaming y gestión adecuada de errores.

## Descripción general

Este ejemplo muestra:
- Cambio fluido entre Foundry Local y Azure OpenAI
- Completados de chat en streaming para mejorar la experiencia del usuario
- Uso adecuado del SDK FoundryLocalManager
- Gestión sólida de errores y mecanismos de respaldo
- Patrones de código listos para producción

La ruta de Azure en la nube usa la API GA Microsoft Foundry Models v1. Establece el
punto de conexión del recurso sin una ruta; el ejemplo añade `/openai/v1/` y no
requiere una `api-version` configuración.

## Requisitos previos

- **Foundry Local**: Instalado (el SDK carga el modelo seleccionado y puede iniciar el servicio HTTP opcional)
- **Python**: 3.11–3.13 con los requisitos compartidos de Module08 y el SDK de OpenAI
- **Azure OpenAI**: Punto de conexión y clave de API válidos (para inferencia en la nube)

## Instalación

1. **Configurar el entorno de Python:**
   ```cmd
   cd Module08
   py -m venv .venv
   .venv\Scripts\activate
   ```

2. **Instalar dependencias:**
   ```cmd
   pip install -r requirements.txt
   ```

3. **Elegir un modelo local (opcional):** establece `MODEL` en un alias del catálogo; el valor predeterminado es `qwen3-0.6b`.

El ejemplo de streaming muestra una advertencia si el modelo no devuelve texto visible o alcanza su
límite de salida. Una respuesta HTTP correcta no siempre significa que la respuesta esté completa.
Con el modelo Qwen3 predeterminado de Foundry Local, la guía de inicio rápido añade el
`/no_think` modificador documentado y usa al menos 512 tokens de salida para que la demostración breve tenga espacio
para mostrar texto visible. Los demás proveedores y alias de modelos conservan su configuración actual.

## Escenarios de uso

### Foundry Local (Predeterminado)

**Opción 1: Usar FoundryLocalManager (Recomendado)**
```cmd
# Automatic service discovery and model management
set MODEL=qwen3-0.6b
python samples\02\sdk_quickstart.py
```

### Azure OpenAI

```cmd
# Azure OpenAI configuration
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\02\sdk_quickstart.py
```

## Arquitectura del código

### Patrón de fábrica de clientes

El ejemplo usa un patrón de fábrica para crear los clientes adecuados:

```python
def create_foundry_client():
    """Load a local model and create its OpenAI-compatible client."""
    alias = os.environ.get("MODEL", "qwen3-0.6b")
    FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-02"))
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    model.download()
    model.load()
    manager.start_web_service()
    client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
    return client, model.id, manager, model

# After local use: client.close(); manager.stop_web_service(); model.unload(); manager.close()

def create_azure_client():
    """Create Azure OpenAI client."""
    client = OpenAI(
        base_url=f"{endpoint.rstrip('/')}/openai/v1/",
        api_key=api_key
    )
    return client, model
```

### Respuestas en streaming

El ejemplo muestra el uso de streaming para generar respuestas en tiempo real:

```python
stream = client.chat.completions.create(
    model=model,
    messages=[{"role": "user", "content": prompt}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

## Variables de entorno

### Configuración de Foundry Local

| Variable | Descripción | Predeterminado | Obligatorio |
|----------|-------------|---------|----------|
| `MODEL` | Alias de Foundry Local o nombre de implementación de Azure | `qwen3-0.6b` | No |

### Configuración de Azure OpenAI

| Variable | Descripción | Predeterminado | Obligatorio |
|----------|-------------|---------|----------|
| `AZURE_OPENAI_ENDPOINT` | Punto de conexión del recurso de Azure OpenAI | - | Sí |
| `AZURE_OPENAI_API_KEY` | Clave de API de Azure OpenAI | - | Sí |
| `MODEL` | Nombre de implementación de Azure | `your-deployment-name` | Sí |

## Funciones avanzadas

### Detección automática de servicios

El ejemplo detecta automáticamente el servicio adecuado según las variables de entorno:

1. **Modo Azure**: Si `AZURE_OPENAI_ENDPOINT` y `AZURE_OPENAI_API_KEY` están configuradas
2. **Foundry Local**: Se usa de forma predeterminada cuando no se configuran credenciales de Azure

### Gestión de errores

- Mensajes de error claros para solucionar problemas
- Mensajes de error claros para solucionar problemas
- Gestión adecuada de excepciones para problemas de red
- Validación de las variables de entorno obligatorias

## Consideraciones de rendimiento

### Ventajas y desventajas de local y nube

**Ventajas de Foundry Local:**
- ✅ Sin costos de API
- ✅ Privacidad de los datos (no salen datos del dispositivo)
- ✅ Baja latencia para los modelos compatibles
- ✅ Funciona sin conexión

**Ventajas de Azure OpenAI:**
- ✅ Acceso a los modelos grandes más recientes
- ✅ Mayor rendimiento
- ✅ No requiere capacidad de cómputo local
- ✅ SLA de nivel empresarial

## Solución de problemas

### Problemas comunes

1. **Error al importar el SDK:**
   ```cmd
   pip install foundry-local-sdk
   ```

2. **Errores de autenticación de Azure:**
   ```cmd
   # Verify your endpoint format
   echo %AZURE_OPENAI_ENDPOINT%
   # Should be: https://your-resource.openai.azure.com
   ```

3. **Modelo no disponible:**
   ```cmd
   # For Azure OpenAI
   # Check your deployment name in Azure Portal
   ```

### Comprobaciones de estado

```cmd
# Foundry Local starts its optional HTTP service through the Python SDK.

# Azure OpenAI
curl -H "api-key: %AZURE_OPENAI_API_KEY%" "%AZURE_OPENAI_ENDPOINT%/openai/v1/models"
```

## Pasos siguientes

- **Ejemplo 03**: Detección y evaluación comparativa de modelos
- **Ejemplo 04**: Creación de una aplicación RAG con Chainlit
- **Ejemplo 05**: Orquestación multiagente
- **Ejemplo 06**: Enrutamiento de modelos como herramientas

## Referencias

- [Documentación de Azure OpenAI](https://learn.microsoft.com/azure/ai-services/openai/)
- [Ciclo de vida de la API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [Referencia del SDK de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Documentación del SDK de OpenAI para Python](https://github.com/openai/openai-python)
- [Guía de completados en streaming](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->