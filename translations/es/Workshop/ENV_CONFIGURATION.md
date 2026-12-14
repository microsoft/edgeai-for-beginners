# Guía de configuración del entorno

## Descripción general

Los ejemplos de Workshop usan variables de entorno para la configuración, centralizadas en el `.env` archivo de la raíz del repositorio. Esto permite personalizarlas fácilmente sin modificar el código.

## Inicio rápido

### 1. Verificar los requisitos previos

```bash
# Check Foundry Local is installed
foundry --version

# Check service is running
foundry server status

# Load a model
foundry run qwen3-0.6b
```

### 2. Configurar el entorno

El archivo `.env` ya está configurado con valores predeterminados adecuados. La mayoría de los usuarios no necesitará cambiar nada.

**Opcional**: Revisa y personaliza la configuración:
```bash
# Edit .env file
notepad .env  # Windows
nano .env     # macOS/Linux
```

### 3. Aplicar la configuración

**Para scripts de Python:**
```bash
cd Workshop/samples
python -m session01.chat_bootstrap "Your question here"
# Environment variables automatically loaded
```

**Para cuadernos:**
```python
# Restart kernel after .env changes
# Variables are loaded when cells execute
```

## Referencia de variables de entorno

### Configuración básica

| Variable | Valor predeterminado | Descripción |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | `qwen3-0.6b` | Modelo predeterminado para los ejemplos |
| `FOUNDRY_LOCAL_ENDPOINT` | (vacío) | Conectarse a un servicio compatible con OpenAI existente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opcional de enlace del servicio web del SDK local |
| `PYTHONPATH` | Rutas de Workshop | Ruta de búsqueda de módulos de Python |

**Cuándo configurarla FOUNDRY_LOCAL_ENDPOINT:**
- Instancia remota de Foundry Local
- Usa HTTPS para hosts que no sean de bucle invertido; HTTP solo se acepta para localhost o una IP de bucle invertido.

**Ejemplo:**
```bash
# Local custom bind port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Remote instance
FOUNDRY_LOCAL_ENDPOINT=https://192.168.1.50:<port>/v1
```

### Variables específicas de la sesión

#### Sesión 02: canalización RAG
| Variable | Valor predeterminado | Propósito |
|----------|---------|---------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo de incrustación |
| `RAG_QUESTION` | Preconfigurado | Pregunta de prueba |

#### Sesión 03: evaluación comparativa
| Variable | Valor predeterminado | Propósito |
|----------|---------|---------|
| `BENCH_MODELS` | `qwen3-0.6b,qwen2.5-0.5b` | Modelos que se evaluarán |
| `BENCH_ROUNDS` | `3` | Iteraciones por modelo |
| `BENCH_PROMPT` | Preconfigurado | Indicación de prueba |
| `BENCH_STREAM` | `0` | Medir la latencia hasta el primer token |

#### Sesión 04: comparación de modelos
| Variable | Valor predeterminado | Propósito |
|----------|---------|---------|
| `SLM_ALIAS` | `qwen3-0.6b` | Modelo de lenguaje pequeño |
| `LLM_ALIAS` | `qwen2.5-7b` | Modelo de lenguaje grande |
| `COMPARE_PROMPT` | Preconfigurado | Indicación de comparación |
| `COMPARE_RETRIES` | `2` | Intentos de reintento |

#### Sesión 05: orquestación multiagente
| Variable | Valor predeterminado | Propósito |
|----------|---------|---------|
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo del agente investigador |
| `AGENT_MODEL_EDITOR` | `qwen3-0.6b` | Modelo del agente editor |
| `AGENT_QUESTION` | Preconfigurado | Pregunta de prueba |

### Configuración de confiabilidad

| Variable | Valor predeterminado | Propósito |
|----------|---------|---------|
| `SHOW_USAGE` | `1` | Imprimir el uso de tokens |
| `RETRY_ON_FAIL` | `1` | Habilitar la lógica de reintentos |
| `RETRY_BACKOFF` | `1.0` | Retraso entre reintentos (segundos) |

## Configuraciones comunes

### Configuración de desarrollo (Iteración rápida)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen3-0.6b
BENCH_MODELS=qwen3-0.6b
SHOW_USAGE=1
```

### Configuración de producción (Enfoque en la calidad)
```bash
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
SLM_ALIAS=qwen3-0.6b
LLM_ALIAS=qwen2.5-7b
AGENT_MODEL_PRIMARY=phi-4-mini
AGENT_MODEL_EDITOR=qwen2.5-7b
SHOW_USAGE=0
```

### Configuración de evaluación comparativa
```bash
BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b,qwen2.5-7b
BENCH_ROUNDS=5
BENCH_STREAM=1
```

### Especialización multiagente
```bash
AGENT_MODEL_PRIMARY=qwen3-0.6b        # Small default model
AGENT_MODEL_EDITOR=qwen2.5-7b         # Quality for editing
```

### Desarrollo remoto
```bash
FOUNDRY_LOCAL_ENDPOINT=https://dev-server.local:<port>/v1
FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
```

## Modelos recomendados

### Por caso de uso

**Propósito general:**
- `phi-4-mini` - Calidad y velocidad equilibradas

**Respuestas rápidas:**
- `qwen2.5-0.5b` - Muy rápido, adecuado para clasificación
- `phi-4-mini` - Rápido y de buena calidad

**Alta calidad:**
- `qwen2.5-7b` - La mejor calidad, con mayor uso de recursos
- `phi-4-mini` - Buena calidad y menor consumo de recursos

**Generación de código:**
- `qwen2.5-coder-0.5b` - Especializado en código
- `phi-4-mini` - Programación de propósito general

### Por disponibilidad de recursos

**Pocos recursos (< 8 GB de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-0.5b
SLM_ALIAS=qwen2.5-0.5b
LLM_ALIAS=phi-4-mini
```

**Recursos medios (8-16 GB de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=phi-4-mini
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-7b
```

**Muchos recursos (16 GB o más de RAM):**
```bash
FOUNDRY_LOCAL_ALIAS=qwen2.5-7b
SLM_ALIAS=phi-4-mini
LLM_ALIAS=qwen2.5-14b
```

## Configuración avanzada

### Puntos de conexión personalizados

```bash
# Connect to an existing service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>

# Remote staging service
FOUNDRY_LOCAL_ENDPOINT=https://staging.internal:<port>/v1

# Remote production service
FOUNDRY_LOCAL_ENDPOINT=https://prod.internal:<port>/v1

# To change the local SDK service's listening address instead:
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>
```

### Temperatura y muestreo (Anulación en el código)

```python
# In your scripts/notebooks
os.environ['TEMPERATURE'] = '0.7'
os.environ['TOP_P'] = '0.9'
```

### Configuración híbrida de Azure OpenAI

```bash
# Use local for development
FOUNDRY_LOCAL_ALIAS=phi-4-mini

# Configure Azure for production fallback
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com
AZURE_OPENAI_API_KEY=your-key-here
```

Los ejemplos de Azure cloud usan la API Foundry Models v1, disponible con carácter general, en
`<AZURE_OPENAI_ENDPOINT>/openai/v1/`; no se requiere una configuración de `api-version` con fecha.
Consulta el [ciclo de vida de la API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle).

## Solución de problemas

### No se cargan las variables de entorno

**Síntomas:**
- Los scripts usan modelos incorrectos
- Errores de conexión
- No se reconocen las variables

**Soluciones:**
```bash
# 1. Verify .env exists in repository root
ls -la .env  # macOS/Linux
dir .env     # Windows

# 2. Check file is not .env.txt (Windows)
# Ensure no hidden extension

# 3. For notebooks: Restart kernel
# Kernel > Restart

# 4. For scripts: Check working directory
pwd  # Should be in Workshop or repository root
```

### Problemas de conexión con el servicio

**Síntomas:**
- Errores de «Conexión rechazada»
- «Servicio no disponible»
- Errores de tiempo de espera

**Soluciones:**
```bash
# 1. Check service status
foundry server status

# 2. Start if not running
foundry server start

# 3. Verify endpoint
# Check port in status output
foundry server status | grep "Port"

# 4. Update .env if needed
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### No se encuentra el modelo

**Síntomas:**
- Errores de «No se encuentra el modelo»
- «Alias no reconocido»

**Soluciones:**
```bash
# 1. List available models
foundry model list

# 2. Load required model
foundry run phi-4-mini

# 3. Update .env with available model
FOUNDRY_LOCAL_ALIAS=<available-model>
```

### Errores de importación

**Síntomas:**
- Errores de «No se encuentra el módulo»

**Soluciones:**

```bash
# 1. Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt
```

## Probar la configuración

### Verificar la carga del entorno

```python
# test_env.py
import os
from dotenv import load_dotenv

load_dotenv()

print("Core Configuration:")
print(f"  FOUNDRY_LOCAL_ALIAS: {os.getenv('FOUNDRY_LOCAL_ALIAS')}")
print(f"  FOUNDRY_LOCAL_ENDPOINT: {os.getenv('FOUNDRY_LOCAL_ENDPOINT') or 'auto'}")

print("\nSession 04:")
print(f"  SLM_ALIAS: {os.getenv('SLM_ALIAS')}")
print(f"  LLM_ALIAS: {os.getenv('LLM_ALIAS')}")

print("\nSession 05:")
print(f"  AGENT_MODEL_PRIMARY: {os.getenv('AGENT_MODEL_PRIMARY')}")
print(f"  AGENT_MODEL_EDITOR: {os.getenv('AGENT_MODEL_EDITOR')}")
```

### Probar la conexión con Foundry Local

```python
# test_connection.py
import os
from foundry_local_sdk import Configuration, FoundryLocalManager

alias = os.getenv('FOUNDRY_LOCAL_ALIAS', 'qwen3-0.6b')
endpoint = os.getenv('FOUNDRY_LOCAL_BIND_URL', 'http://127.0.0.1:0').rstrip('/')
if endpoint.endswith('/v1'):
    endpoint = endpoint[:-3]

try:
    config = Configuration(
        app_name="edgeai-for-beginners-workshop",
        web=Configuration.WebService(urls=endpoint),
    )
    FoundryLocalManager.initialize(config)
    manager = FoundryLocalManager.instance
    model = manager.catalog.get_model(alias)
    if model is None:
        raise ValueError(f"Model {alias!r} was not found in the catalog")
    model.download()
    model.load()
    manager.start_web_service()
    print(f"✓ Connected to {manager.urls[0]}/v1")
    print(f"✓ Model: {model.id}")
except Exception as e:
    print(f"✗ Connection failed: {e}")
```

## Prácticas recomendadas de seguridad

### 1. Nunca confirmes secretos en el repositorio

```bash
# .gitignore should include:
.env
.env.local
*.key
```

### 2. Usa archivos .env independientes

```bash
.env              # Default configuration
.env.local        # Local overrides (gitignored)
.env.production   # Production config (secure storage)
```

### 3. Rota las claves de API

```bash
# For Azure OpenAI or other cloud services
# Regularly rotate keys and update .env
```

### 4. Usa una configuración específica para cada entorno

```bash
# Connect to an existing development service
FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK web service to a custom port
FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Production (use secrets management)
FOUNDRY_LOCAL_ENDPOINT=${PROD_FOUNDRY_ENDPOINT}
```

## Documentación del SDK

- **Repositorio principal**: https://github.com/microsoft/Foundry-Local
- **SDK de Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Documentación de la API**: Consulta el repositorio del SDK para obtener la información más reciente

## Recursos adicionales

- `QUICK_START.md` - Guía de inicio
- `Workshop/samples/*/README.md` - Guías específicas de los ejemplos

---

**Última actualización**: 2025-01-08  
**Versión**: 2.0  
**SDK**: SDK de Python de Foundry Local 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->