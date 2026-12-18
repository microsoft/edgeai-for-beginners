# Muestra 01: Chat rápido mediante OpenAI SDK

Un ejemplo sencillo de chat que muestra cómo usar OpenAI SDK con Microsoft Foundry Local para inferencia local de IA.

## Información general

Este ejemplo muestra cómo:
- Usar OpenAI Python SDK con Foundry Local
- Gestionar configuraciones de Azure OpenAI y Foundry Local
- Implementar un manejo adecuado de errores y estrategias de respaldo
- Usar FoundryLocalManager para administrar el servicio

## Requisitos previos

- **Foundry Local**: Instalado y disponible en PATH
- **Python**: 3.11–3.13 (requisitos compartidos de Module08)
- **Modelo**: Un alias de modelo disponible en Foundry Local (predeterminado: `qwen3-0.6b`)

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

3. **Elegir un modelo (opcional):** establecer `MODEL` en un alias del catálogo de Foundry Local. El SDK lo descarga y carga.

## Uso

### Foundry Local (Predeterminado)

```cmd
# Using FoundryLocalManager (recommended)
python samples\01\chat_quickstart.py "Explain what Foundry Local is"

# Select another catalog alias
set MODEL=qwen2.5-0.5b
python samples\01\chat_quickstart.py "Write a welcome message"
```

### Azure OpenAI

La ruta en la nube usa la API v1 de Microsoft Foundry Models, de disponibilidad general, en
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; no se necesita una configuración de versión de API con fecha.

```cmd
set AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
set AZURE_OPENAI_API_KEY=your-api-key
set MODEL=your-deployment-name
python samples\01\chat_quickstart.py "Hello from Azure OpenAI"
```

## Características del código

### Integración de FoundryLocalManager

El ejemplo usa el SDK oficial de Foundry Local para administrar correctamente el servicio:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialize Foundry Local
FoundryLocalManager.initialize(Configuration(app_name="edgeai-sample-01"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="none")
# After use: client.close(); manager.stop_web_service(); model.unload(); manager.close()
```

### Manejo de errores

El ejemplo informa de errores al cargar modelos y en las solicitudes. Azure OpenAI sigue disponible cuando se configuran su punto de conexión y su clave.

## Variables de entorno

| Variable | Descripción | Predeterminado | Obligatorio |
|----------|-------------|---------|----------|
| `MODEL` | Alias de Foundry Local o nombre de implementación de Azure | `qwen3-0.6b` | No |
| `AZURE_OPENAI_ENDPOINT` | Punto de conexión del recurso de Azure OpenAI, sin `/openai/v1/` | - | Para Azure |
| `AZURE_OPENAI_API_KEY` | Clave de API de Azure OpenAI | - | Para Azure |

## Solución de problemas

### Problemas comunes

1. **Error de importación del SDK:** instala los requisitos fijados de Module08.

2. **Conexión rechazada:**
   - Confirma que el alias del catálogo seleccionado esté disponible y que el entorno de ejecución local esté instalado.

3. **Modelo no encontrado:**
   - Lista los modelos disponibles: `foundry model ls`
   - Comprueba el alias con `manager.catalog.list_models()` y vuelve a intentar la descarga.

### Verificación

```cmd
# The SDK starts the optional HTTP service and discovers its URL.
```

## Referencias

- [Documentación de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [GitHub de Foundry Local](https://github.com/microsoft/Foundry-Local)
- [Referencia de API compatible con OpenAI](https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->