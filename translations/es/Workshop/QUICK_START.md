# Guía de inicio rápido del taller

## Requisitos previos

### 1. Instalar Foundry Local

Sigue la guía de instalación oficial:
https://github.com/microsoft/Foundry-Local

```bash
# Start Foundry Local service
foundry server start

# Load a small CPU-capable model
foundry run qwen3-0.6b

# Verify service is running
foundry server status
```

### 2. Instalar las dependencias de Python

Desde el directorio Workshop:

```bash
# Create virtual environment (recommended)
python -m venv .venv

# Activate virtual environment
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install requirements
pip install -r requirements.txt
```

## Ejecución de ejemplos del taller

### Sesión 01: Chat básico

```bash
cd Workshop/samples
python -m session01.chat_bootstrap "What are the benefits of local AI?"
```

**Variables de entorno:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
```

### Sesión 02: Canalización RAG

```bash
cd Workshop/samples
python -m session02.rag_pipeline
```

**Variables de entorno:**
```bash
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set RAG_QUESTION="Why use RAG with local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

### Sesión 02: Evaluación RAG (Ragas)

```bash
cd Workshop/samples
python -m session02.rag_eval_ragas
```

**Nota**: Requiere dependencias adicionales instaladas mediante `requirements.txt`

### Sesión 03: Evaluación comparativa

```bash
cd Workshop/samples
python -m session03.benchmark_oss_models
```

**Variables de entorno:**
```bash
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=5
set BENCH_PROMPT="Explain RAG briefly"
set BENCH_STREAM=1
```

**Salida**: JSON con métricas de latencia, rendimiento y primer token

### Sesión 04: Comparación de modelos

```bash
cd Workshop/samples
python -m session04.model_compare
```

**Variables de entorno:**
```bash
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b
set COMPARE_PROMPT="List 5 benefits of local AI inference"
```

### Sesión 05: Orquestación multiagente

```bash
cd Workshop/samples
python -m session05.agents_orchestrator
```

**Variables de entorno:**
```bash
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=qwen3-0.6b
set AGENT_QUESTION="Explain why edge AI matters for compliance"
```

### Sesión 06: Enrutador de modelos

```bash
cd Workshop/samples
python -m session06.models_router
```

**Prueba la lógica de enrutamiento** con múltiples intenciones (código, resumen, clasificación)

### Sesión 06: Canalización

```bash
python -m session06.models_pipeline
```

**Canalización compleja de varios pasos** con planificación, ejecución y refinamiento

## Scripts

### Exportar informe de evaluación comparativa

```bash
cd Workshop/scripts
python export_benchmark_markdown.py \
    --models "qwen3-0.6b,qwen2.5-0.5b" \
    --prompt "Explain RAG briefly" \
    --rounds 3 \
    --output benchmark_report.md
```

**Salida**: Tabla Markdown + métricas JSON

### Patrones de CLI de Markdown para lint

```bash
python lint_markdown_cli.py --verbose
```

**Propósito**: Detectar patrones de CLI obsoletos en la documentación

## Pruebas

### Pruebas de humo

```bash
cd Workshop
python -m tests.smoke
```

**Prueba**: La funcionalidad básica de los ejemplos clave

## Solución de problemas

### El servicio no está en ejecución

```bash
# Check status
foundry server status

# Start if not running
foundry server start

# Load a model
foundry run phi-4-mini
```

### Errores de importación de módulos

```bash
# Ensure virtual environment is activated
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # macOS/Linux

# Reinstall dependencies
pip install -r requirements.txt
```

### Errores de conexión

```bash
# Check endpoint
foundry server status

# Set explicit endpoint if needed
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>
```

### Modelo no encontrado

```bash
# List available models
foundry model list

# Download and run a model
foundry run phi-4-mini
```

## Referencia de variables de entorno

### Configuración principal
| Variable | Valor predeterminado | Descripción |
|----------|---------|-------------|
| `FOUNDRY_LOCAL_ALIAS` | Varía | Alias del modelo que se usará |
| `FOUNDRY_LOCAL_ENDPOINT` | (vacío) | Conectarse a un servicio compatible con OpenAI existente |
| `FOUNDRY_LOCAL_BIND_URL` | `http://127.0.0.1:0` | URL opcional de enlace del servicio SDK local |
| `SHOW_USAGE` | `0` | Mostrar estadísticas de uso de tokens |
| `RETRY_ON_FAIL` | `1` | Habilitar la lógica de reintentos |
| `RETRY_BACKOFF` | `1.0` | Demora inicial entre reintentos (segundos) |

### Específicas de la sesión
| Variable | Valor predeterminado | Descripción |
|----------|---------|-------------|
| `EMBED_MODEL` | `sentence-transformers/all-MiniLM-L6-v2` | Modelo de incrustaciones |
| `RAG_QUESTION` | Ver ejemplo | Pregunta de prueba RAG |
| `BENCH_MODELS` | Varía | Modelos separados por comas |
| `BENCH_ROUNDS` | `3` | Iteraciones de evaluación comparativa |
| `BENCH_PROMPT` | Ver ejemplo | Indicador de evaluación comparativa |
| `BENCH_STREAM` | `0` | Medir la latencia del primer token |
| `AGENT_MODEL_PRIMARY` | `qwen3-0.6b` | Modelo del agente principal |
| `AGENT_MODEL_EDITOR` | Principal | Modelo del agente editor |
| `SLM_ALIAS` | `qwen3-0.6b` | Modelo de lenguaje pequeño |
| `LLM_ALIAS` | `qwen2.5-7b` | Modelo de lenguaje grande |
| `COMPARE_PROMPT` | Ver ejemplo | Indicador de comparación |

## Modelos recomendados

### Desarrollo y pruebas
- **qwen3-0.6b** - Punto de partida pequeño compatible con CPU
- **phi-4-mini** - Equilibrio entre calidad y velocidad
- **qwen2.5-0.5b** - Muy rápido para la clasificación
- **qwen3-1.7b** - Opción más grande de Qwen 3

### Escenarios de producción
- **phi-4-mini** - Propósito general
- **qwen2.5-coder-0.5b** - Generación de código
- **qwen2.5-7b** - Respuestas de alta calidad

## Documentación del SDK

- **Foundry Local**: https://github.com/microsoft/Foundry-Local
- **SDK de Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python

## Obtener ayuda

1. Comprobar el estado del servicio: `foundry server status`
2. Ver los registros: comprobar los registros del servicio Foundry Local
3. Consultar la documentación del SDK: https://github.com/microsoft/Foundry-Local
4. Revisar el código de ejemplo: todos los ejemplos incluyen docstrings detallados

## Próximos pasos

1. Completa todas las sesiones del taller en orden
2. Experimenta con distintos modelos
3. Modifica los ejemplos para adaptarlos a tus casos de uso

---

**Última actualización**: 2025-01-08  
**Versión del taller**: Más reciente  
**SDK**: Foundry Local Python SDK 2.5.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->