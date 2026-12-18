# Sesión 1: Primeros pasos con Foundry Local

## Resumen

Aprende a instalar, configurar y ejecutar tus primeros modelos de IA con Microsoft Foundry Local. Esta sesión práctica ofrece una introducción paso a paso a la inferencia local, desde la instalación hasta la creación de tu primera aplicación de chat con modelos como Phi-4, Qwen y DeepSeek.

**Estado de lanzamiento:** Foundry Local es un producto GA, pero el paquete actual del SDK de Python
está clasificado como Alpha en PyPI y la CLI está en versión preliminar. Este taller
utiliza el paquete actual del SDK para sus ejemplos; consulta el [estado del paquete](https://pypi.org/project/foundry-local-sdk/)
y el [ciclo de vida de la CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
antes de usar estas interfaces en producción.

## Objetivos de aprendizaje

Al final de esta sesión, podrás:

- **Instalar y configurar**: Configurar Foundry Local y verificar correctamente la instalación
- **Dominar las operaciones de la CLI**: Usar la CLI de Foundry Local para administrar e implementar modelos
- **Ejecutar tu primer modelo**: Implementar e interactuar correctamente con un modelo de IA local
- **Crear una aplicación de chat**: Crear una aplicación de chat básica con el SDK de Python de Foundry Local
- **Comprender la IA local**: Entender los fundamentos de la inferencia local y la administración de modelos

## Requisitos previos

### Requisitos del sistema

- **Windows**: Windows 11 (22H2 o posterior) O **macOS**: macOS 11+ (compatibilidad limitada)
- **RAM**: 8 GB como mínimo, se recomiendan 16 GB o más
- **Almacenamiento**: 10 GB o más de espacio libre para los modelos
- **Python**: Versión 3.11 o posterior instalada
- **Acceso de administrador**: Privilegios de administrador para la instalación

### Entorno de desarrollo

- Visual Studio Code con la extensión de Python (recomendado)
- Acceso a la línea de comandos (PowerShell en Windows, Terminal en macOS)
- Git para clonar repositorios (opcional)

## Estructura del taller (30 minutos)

### Paso 1: Instalar Foundry Local (5 minutos)

#### Instalación en Windows

Instala Foundry Local con el administrador de paquetes de Windows:

```powershell
# Install via winget (recommended)
winget install Microsoft.FoundryLocal
```

Alternativa: descárgalo directamente desde [Microsoft Learn](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)

#### Instalación en macOS (Compatibilidad limitada)

> [!NOTE]
> La compatibilidad con macOS está actualmente en versión preliminar. Consulta la documentación oficial para conocer la disponibilidad más reciente.

Si está disponible, instálalo con Homebrew:

```bash
# If Homebrew formula is available
brew update
brew install foundry-local

# Or manual download (check official docs for latest)
curl -L -o foundry-local.tar.gz "https://download.microsoft.com/foundry-local/latest/macos/foundry-local.tar.gz"
tar -xzf foundry-local.tar.gz
sudo ./install.sh
```

**Alternativa para usuarios de macOS:**
- Usa una máquina virtual con Windows 11 (Parallels/UTM) y sigue los pasos para Windows
- Ejecútalo mediante un contenedor si está disponible y configúralo `FOUNDRY_LOCAL_ENDPOINT`

### Paso 2: Verificar la instalación (3 minutos)

Después de la instalación, reinicia la terminal y verifica que Foundry Local funcione:

```powershell
# Check if Foundry Local is installed correctly
foundry --version

# View available commands
foundry --help
```

El resultado esperado debe mostrar información de la versión y los comandos disponibles.

### Paso 3: Configurar el entorno de Python (5 minutos)

Crea un entorno de Python dedicado para este taller:

**Windows:**
```powershell
# Create virtual environment
py -m venv .venv

# Activate environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

**macOS/Linux:**
```bash
# Create virtual environment
python3 -m venv .venv

# Activate environment
source .venv/bin/activate

# Upgrade pip and install dependencies
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Paso 4: Ejecutar tu primer modelo (7 minutos)

Ahora ejecutaremos nuestro primer modelo de IA localmente!

#### Empieza con Phi-4 Mini (Primer modelo recomendado)

```powershell
# Download and start qwen3-0.6b (small CPU model)
foundry run qwen3-0.6b

# Test the model with a simple prompt
foundry complete qwen3-0.6b "Hello, introduce yourself in one sentence"
```

> [!TIP]
> Este comando descarga el modelo (la primera vez) e inicia automáticamente el servicio de Foundry Local.

#### Comprueba qué está en ejecución

```powershell
# List available models (shows downloaded models)
foundry model list

# Check service status
foundry server status

# See what models are cached locally
foundry cache list
```

#### Prueba distintos modelos

Una vez que phi-4-mini funcione, prueba otros modelos:

```powershell
# Larger model with better capabilities
foundry complete gpt-oss-20b "Explain edge AI in simple terms"

# Fast, efficient model
foundry complete qwen2.5-0.5b "What are the benefits of local AI inference?"
```

### Paso 5: Crear tu primera aplicación de chat (10 minutos)

Ahora crearemos una aplicación de Python que use los modelos que acabamos de iniciar.

#### Crear el script de chat

Crea un archivo nuevo llamado `my_first_chat.py` (o usa el ejemplo proporcionado):

```python
#!/usr/bin/env python3
"""
My First Foundry Local Chat Application
Using the Foundry Local SDK 2.5.0 Python API
"""

import os
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

def main():
    # Get model alias from environment or use default
    alias = os.getenv("FOUNDRY_LOCAL_ALIAS", "qwen3-0.6b")

    try:
        # Configure and initialize the SDK singleton with its optional web service.
        config = Configuration(
            app_name="edgeai-for-beginners-workshop",
            web=Configuration.WebService(urls="http://127.0.0.1:0"),
        )
        FoundryLocalManager.initialize(config)
        manager = FoundryLocalManager.instance

        # Resolve, download, and load the requested catalog model.
        model = manager.catalog.get_model(alias)
        if model is None:
            raise ValueError(f"Model {alias!r} was not found in the catalog")
        model.download()
        model.load()
        model_id = model.id

        # Start the optional service before reading its bound endpoint.
        manager.start_web_service()
        endpoint = f"{manager.urls[0].rstrip('/')}/v1"
        client = OpenAI(base_url=endpoint, api_key="none")

        print("🤖 Welcome to your first local AI chat!")
        print(f"🤖 Using model: {alias} -> {model_id}")
        print(f"🌐 Endpoint: {endpoint}")
        print("�💡 Type 'quit' to exit\n")

    except Exception as e:
        print(f"❌ Failed to initialize Foundry Local: {e}")
        print("💡 Make sure Foundry Local is installed: foundry --version")
        return

    while True:
        # Get user input
        user_message = input("You: ").strip()

        if user_message.lower() in ['quit', 'exit', 'bye']:
            print("👋 Goodbye!")
            break

        if not user_message:
            continue

        try:
            # Send message to local AI model
            response = client.chat.completions.create(
                model=model_id,
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant running locally."},
                    {"role": "user", "content": user_message}
                ],
                max_tokens=200,
                temperature=0.7
            )

            # Display the response
            ai_response = response.choices[0].message.content
            print(f"🤖 AI: {ai_response}\n")

        except Exception as e:
            print(f"❌ Error: {e}")
            print("💡 Check service status: foundry server status\n")

if __name__ == "__main__":
    main()
```

> [!TIP]
> **Ejemplos relacionados**: Para un uso más avanzado, consulta:
>
> - **Ejemplo de Python**: `Workshop/samples/session01/chat_bootstrap.py` - Incluye respuestas en streaming y manejo de errores
> - **Cuaderno de Jupyter**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Versión interactiva con explicaciones detalladas

#### Probar tu aplicación de chat

```powershell
# The SDK initializes Foundry Local and loads the catalog model.
# Just run your chat application
python my_first_chat.py
```

Alternativa: usa directamente los ejemplos proporcionados

```powershell
# Try the complete sample with streaming support
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
```

O explora el cuaderno interactivo
Abre el cuaderno del taller/notebooks/session01_chat_bootstrap.ipynb en VS Code

Prueba estas conversaciones de ejemplo:

- «¿Qué es Microsoft Foundry Local?»
- «Enumera 3 beneficios de ejecutar modelos de IA localmente»
- «Ayúdame a entender la IA en el borde»

## Lo que has logrado

¡Enhorabuena! Has logrado:

1. ✅ **Instalar Foundry Local** y verificar que funciona
2. ✅ **Iniciar tu primer modelo de IA** (qwen3-0.6b) localmente
3. ✅ **Probar distintos modelos** mediante la línea de comandos
4. ✅ **Crear una aplicación de chat** que se conecta a tu IA local
5. ✅ **Probar la inferencia de IA local** sin depender de la nube

## Comprender lo que ocurrió

### Inferencia de IA local

- Tus modelos de IA se ejecutan íntegramente en tu equipo
- No se envían datos a la nube
- Las respuestas se generan localmente usando la CPU/GPU
- Se mantienen la privacidad y la seguridad

### Administración de modelos

- `foundry run` descarga e inicia modelos
- **SDK de Foundry Local 2.5.0** inicializa el administrador, el servicio web opcional y el modelo del catálogo
- Los modelos se almacenan localmente en caché para usarlos en el futuro
- Se pueden descargar varios modelos, pero normalmente se ejecuta uno a la vez
- El servicio administra automáticamente el ciclo de vida del modelo

### Enfoques con SDK y CLI

- **Enfoque con CLI**: Administración manual de modelos con `foundry run <model>`
- **Enfoque con SDK**: Inicializa `FoundryLocalManager` con `Configuration`, luego descarga/y carga un modelo del catálogo
- **Recomendación**: Usa el SDK para las aplicaciones y la CLI para probar y explorar

## Referencia de comandos habituales

### Comandos esenciales de la CLI

```powershell
# Installation & Setup
foundry --version              # Check installation
foundry --help                 # View all commands

# Model Management
foundry model list             # List available models
foundry run <model>      # Download and start a model
foundry complete <model> "text"  # One-shot prompt
foundry cache list             # Show downloaded models

# Service Management
foundry server status         # Check if service is running
foundry server start          # Start the service manually
foundry server stop           # Stop the service
```

### Recomendaciones de modelos

- **qwen3-0.6b**: Modelo inicial pequeño, compatible con CPU
- **phi-4-mini**: Modelo más grande de propósito general
- **qwen2.5-0.5b**: Inferencia más rápida y uso mínimo de memoria
- **gpt-oss-20b**: Respuestas de mayor calidad; requiere más recursos
- **qwen2.5-coder-0.5b**: Optimizado para programación y tareas de código

## Solución de problemas

### «No se encuentra el comando Foundry»

**Solución:**

```powershell
# Restart your terminal after installation
# Or manually add to PATH (Windows)
$env:PATH += ";C:\Program Files\Microsoft\FoundryLocal"
```

### «No se pudo cargar el modelo»

**Solución:**

```powershell
# Check available system memory
foundry server status

# Try a smaller model first
foundry run qwen3-0.6b

# Check disk space for model downloads
# Models are stored in: %USERPROFILE%\.foundry\models (Windows)
```

### «Se rechazó la conexión en localhost»

**Solución:**

```powershell
# Check if service is running
foundry server status

# Start service if needed
foundry server start

# Use the URL and port shown by `foundry server status`.
```

## Próximos pasos

### Acciones inmediatas

1. **Experimenta** con distintos modelos y prompts
2. **Modifica** tu aplicación de chat para probar distintos modelos
3. **Crea** tus propios prompts y prueba las respuestas
4. **Explora** la sesión 2: Creación de aplicaciones RAG

### Ruta de aprendizaje avanzado

1. **Sesión 2**: Crea soluciones de IA con RAG (generación aumentada por recuperación)
2. **Sesión 3**: Compara distintos modelos de código abierto
3. **Sesión 4**: Trabaja con modelos de vanguardia
4. **Sesión 5**: Crea sistemas de IA multiagente

## Variables de entorno (Opcional)

Para un uso más avanzado, puedes establecer estas variables de entorno:

| Variable | Propósito | Ejemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Modelo predeterminado que se utilizará | `qwen3-0.6b` |
| `FOUNDRY_LOCAL_ENDPOINT` | Reemplazar la URL del endpoint | `http://localhost:<port>/v1` |

Crea un archivo `.env` en el directorio de tu proyecto:
```
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
```

Reemplaza `<port>` por el puerto que muestra `foundry server status`.

## Recursos adicionales

### Documentación

- [Referencia del SDK de Python de Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-sdk?pivots=programming-language-python)
- [Guía de instalación de Foundry Local](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/install)
- [Catálogo de modelos](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/models)

### Código de ejemplo

- **Ejemplo de Python de Session01**: `Workshop/samples/session01/chat_bootstrap.py` - Aplicación de chat completa con streaming
- **Cuaderno de Session01**: `Workshop/notebooks/session01_chat_bootstrap.ipynb` - Tutorial interactivo
- [Ejemplo 01 de Module08](../Module08/samples/01/README.md) - Inicio rápido de chat con REST
- [Ejemplo 02 de Module08](../Module08/samples/02/README.md) - Integración con el SDK de OpenAI
- [Ejemplo 03 de Module08](../Module08/samples/03/README.md) - Detección y evaluación comparativa de modelos

### Comunidad

- [Debates de Foundry Local en GitHub](https://github.com/microsoft/Foundry-Local/discussions)
- [Comunidad de Azure AI](https://techcommunity.microsoft.com/category/artificialintelligence)

---

**Duración de la sesión**: 30 minutos de práctica + 15 minutos de preguntas y respuestas
**Nivel de dificultad**: Principiante
**Requisitos previos**: Windows 11/macOS 11+, Python 3.11+, acceso de administrador

## Escenario de ejemplo del taller

### Contexto del mundo real

**Escenario**: Un equipo de TI empresarial necesita evaluar la inferencia de IA en el dispositivo para procesar comentarios confidenciales de los empleados sin enviar datos a servicios externos.

**Tu objetivo**: Demostrar que los modelos de IA locales pueden proporcionar respuestas de calidad con una latencia inferior a un segundo, manteniendo la privacidad total de los datos.

### Prompts de prueba

Usa estos prompts para validar tu configuración:

```json
[
    "List two benefits of local inference.",
    "Summarize why keeping data on device improves privacy.",
    "Give one trade-off when choosing a small model over a large model."
]
```

### Criterios de éxito

- ✅ Todos los prompts reciben respuestas en menos de 2 segundos
- ✅ No sale ningún dato de tu equipo local
- ✅ Las respuestas son pertinentes y útiles
- ✅ Tu aplicación de chat funciona sin problemas

Esta validación garantiza que tu configuración de Foundry Local está lista para los talleres avanzados de las sesiones 2 a 6.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->