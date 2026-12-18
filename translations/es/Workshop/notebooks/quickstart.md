# Cuadernos del taller: guía de inicio rápido

## Índice

- [Requisitos previos](#prerequisites)
- [Configuración inicial](#initial-setup)
- [Sesión 04: comparación de modelos](#session-04-model-comparison)
- [Sesión 05: orquestador multiagente](#session-05-multi-agent-orchestrator)
- [Sesión 06: enrutamiento de modelos basado en la intención](#session-06-intent-based-model-routing)
- [Variables de entorno](#environment-variables)
- [Comandos comunes](#common-commands)

---

## Requisitos previos

### 1. Instalar Foundry Local

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificar la instalación:**
```bash
foundry --version
```

### 2. Instalar las dependencias de Python

```bash
cd Workshop
pip install -r requirements.txt
```

O instálalas individualmente:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Configuración inicial

### Iniciar el servicio de Foundry Local

**Requerido antes de ejecutar cualquier cuaderno:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Salida esperada:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Descargar y cargar modelos

Los cuadernos usan estos modelos de forma predeterminada:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Verificar la configuración

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sesión 04: comparación de modelos

### Objetivo
Comparar el rendimiento entre modelos de lenguaje pequeños (SLM) y modelos de lenguaje grandes (LLM).

### Configuración rápida

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Ejecutar el cuaderno

1. **Abrir** `session04_model_compare.ipynb` en VS Code o Jupyter
2. **Reiniciar el kernel** (Kernel → Reiniciar kernel)
3. **Ejecutar todas las celdas** en orden

### Configuración clave

**Modelos predeterminados:**
- **SLM:** `phi-4-mini` (~4 GB de RAM, más rápido)
- **LLM:** `qwen2.5-1.5b` (~3 GB de RAM, optimizado para memoria)

**Variables de entorno (opcional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Salida esperada

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Personalización

**Usar otros modelos:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Solicitud personalizada:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Lista de verificación

- [ ] La celda 12 muestra los modelos correctos (phi-4-mini, qwen2.5-1.5b)
- [ ] La celda 12 muestra el punto de conexión correcto (puerto <port>)
- [ ] El diagnóstico de la celda 16 se completa correctamente (✅ El servicio está en ejecución)
- [ ] La comprobación previa de la celda 20 se completa correctamente (ambos modelos están bien)
- [ ] La comparación de la celda 22 termina y muestra los valores de latencia
- [ ] La validación de la celda 24 muestra 🎉 TODAS LAS COMPROBACIONES SE SUPERARON!

### Tiempo estimado
- **Primera ejecución:** 5-10 minutos (incluida la descarga de modelos)
- **Ejecuciones posteriores:** 1-2 minutos

---

## Sesión 05: orquestador multiagente

### Objetivo
Demostrar la colaboración entre varios agentes mediante Foundry Local SDK: los agentes trabajan juntos para producir resultados más refinados.

### Configuración rápida

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Ejecutar el cuaderno

1. **Abrir** `session05_agents_orchestrator.ipynb`
2. **Reiniciar el kernel**
3. **Ejecutar todas las celdas** en orden

### Configuración clave

**Configuración predeterminada (El mismo modelo para ambos agentes):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Configuración avanzada (Modelos diferentes):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Arquitectura

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Salida esperada

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Ampliaciones

**Agregar más agentes:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Pruebas por lotes:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tiempo estimado
- **Primera ejecución:** 3-5 minutos
- **Ejecuciones posteriores:** 1-2 minutos por pregunta

---

## Sesión 06: enrutamiento de modelos basado en la intención

### Objetivo
Enrutar de forma inteligente las solicitudes a modelos especializados según la intención detectada.

### Configuración rápida

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Nota:** La sesión 06 usa modelos de CPU de forma predeterminada para lograr la máxima compatibilidad.

### Ejecutar el cuaderno

1. **Abrir** `session06_models_router.ipynb`
2. **Reiniciar el kernel**
3. **Ejecutar todas las celdas** en orden

### Configuración clave

**Catálogo predeterminado (Modelos de CPU):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternativa (Modelos de GPU):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Detección de intención

El enrutador usa patrones de expresiones regulares para detectar la intención:

| Intención | Ejemplos de patrones | Enrutado a |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Todo lo demás | qwen3-0.6b |

### Salida esperada

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Personalización

**Agregar una intención personalizada:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Habilitar el seguimiento de tokens:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Cambiar a modelos de GPU

Si tienes 8 GB o más de VRAM:

1. En **la celda #6**, comenta el catálogo de CPU
2. Descomenta el catálogo de GPU
3. Carga los modelos de GPU:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Reinicia el kernel y vuelve a ejecutar el cuaderno

### Tiempo estimado
- **Primera ejecución:** 5-10 minutos (carga de modelos)
- **Ejecuciones posteriores:** 30-60 segundos por prueba

---

## Variables de entorno

### Configuración global

Configura antes de iniciar Jupyter/VS Code:

**Windows (Símbolo del sistema):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Configuración dentro del cuaderno

Configura al inicio de cualquier cuaderno:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Comandos comunes

### Administración del servicio

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Administración de modelos

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Probar puntos de conexión

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Comandos de diagnóstico

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Prácticas recomendadas

### Antes de iniciar cualquier cuaderno

1. **Comprueba que el servicio esté en ejecución:**
   ```bash
   foundry server status
   ```

2. **Verifica que los modelos estén cargados:**
   ```bash
   foundry model list
   ```

3. **Reinicia el kernel del cuaderno** si lo vuelves a ejecutar

4. **Borra todas las salidas** para empezar desde cero

### Administración de recursos

1. **Usa modelos de CPU de forma predeterminada** para garantizar la compatibilidad
2. **Cambia a modelos de GPU** solo si tienes 8 GB o más de VRAM
3. **Cierra otras aplicaciones que usen la GPU** antes de ejecutar
4. **Mantén el servicio en ejecución** entre sesiones del cuaderno
5. **Supervisa el uso de recursos** con el Administrador de tareas / nvidia-smi

### Solución de problemas

1. **Comprueba siempre primero el servicio** antes de depurar el código
2. **Reinicia el kernel** si ves una configuración obsoleta
3. **Vuelve a ejecutar las celdas de diagnóstico** después de cualquier cambio
4. **Comprueba que los nombres de los modelos** coincidan con los que están cargados
5. **Verifica el puerto del punto de conexión** que coincida con el estado del servicio

---

## Referencia rápida: alias de modelos

### Modelos comunes

| Alias | Tamaño | Ideal para | RAM/VRAM | Variantes |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Chat general, resumir | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Generación y refactorización de código | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Tareas generales, eficiente | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Rápido, bajo consumo de recursos | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Clasificación, consumo mínimo de recursos | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Nombres de variantes

- **Nombre base** (p. ej., `phi-4-mini`): selecciona automáticamente la mejor variante para tu hardware
- **`-cpu`**: Optimizado para CPU, funciona en todas partes
- **`-cuda-gpu`**: Optimizado para GPU NVIDIA; requiere 8 GB o más de VRAM
- **`-npu`**: Optimizado para NPU Qualcomm; requiere controladores de NPU

**Recomendación:** Usa los nombres base (sin sufijo) y deja que Foundry Local seleccione automáticamente la mejor variante.

---

## Indicadores de éxito

Todo estará listo cuando veas lo siguiente:

✅ `foundry server status` muestra «en ejecución»
✅ `foundry model list` muestra los modelos que necesitas
✅ El servicio está accesible en el punto de conexión correcto
✅ La comprobación de estado devuelve 200 OK
✅ Las celdas de diagnóstico del cuaderno se ejecutan correctamente
✅ No hay errores de conexión en la salida

---

## Obtener ayuda

### Documentación
- **Repositorio principal**: https://github.com/microsoft/Foundry-Local
- **SDK de Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referencia de CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Solución de problemas**: Consulta `troubleshooting.md` en este directorio

### Problemas de GitHub
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Última actualización:** 8 de octubre de 2025
**Versión:** Cuadernos del taller 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->