# EdgeAI para principiantes - Taller

> **Ruta práctica de aprendizaje para crear aplicaciones Edge AI listas para producción**
>
> Domina la implementación local de IA con Microsoft Foundry Local, desde la primera finalización de chat hasta la orquestación multiagente en 6 sesiones progresivas.

---

## 🎯 Introducción

Te damos la bienvenida al **Taller EdgeAI para principiantes** : una guía práctica y participativa para crear aplicaciones inteligentes que se ejecutan íntegramente en hardware local. Este taller convierte los conceptos teóricos de Edge AI en habilidades del mundo real mediante ejercicios cada vez más desafiantes con Microsoft Foundry Local y modelos de lenguaje pequeños (SLM).

### ¿Por qué este taller?

**La revolución de Edge AI ya está aquí**

Organizaciones de todo el mundo están pasando de la IA dependiente de la nube a la computación perimetral por tres razones fundamentales:

1. **Privacidad y cumplimiento normativo** : procesa datos confidenciales localmente sin transmitirlos a la nube (HIPAA, GDPR, normativas financieras)
2. **Rendimiento** : elimina la latencia de red (50-500 ms en local frente a 500-2000 ms de ida y vuelta a la nube)
3. **Control de costos** : elimina los costos de API por token y escala sin gastos de nube

**Pero Edge AI es diferente**

Ejecutar IA en las instalaciones requiere nuevas habilidades:
- Selección y optimización de modelos para recursos limitados
- Administración de servicios locales y aceleración de hardware
- Ingeniería de prompts para modelos más pequeños
- Patrones de implementación en producción para dispositivos perimetrales

**Este taller te brinda esas habilidades**

A lo largo de seis sesiones enfocadas, avanzarás desde un ejemplo básico de chat local hasta la comparación de modelos, la recuperación y los patrones multiagente. Elige ejercicios opcionales según tu configuración y el tiempo disponible.

---

## 📚 Objetivos de aprendizaje

Al completar este taller, podrás:

### Competencias fundamentales
1. **Implementar y administrar servicios locales de IA**
   - Instalar y configurar Microsoft Foundry Local
   - Seleccionar modelos adecuados para la implementación perimetral
   - Administrar el ciclo de vida del modelo (descarga, carga, almacenamiento en caché)
   - Supervisar el uso de recursos y optimizar el rendimiento

2. **Crear aplicaciones basadas en IA**
   - Implementar finalizaciones de chat compatibles con OpenAI localmente
   - Diseñar prompts eficaces para modelos de lenguaje pequeños
   - Gestionar respuestas en streaming para mejorar la experiencia de usuario
   - Integrar modelos locales en aplicaciones existentes

3. **Crear sistemas RAG (generación aumentada por recuperación) (RAG)**
   - Crear búsqueda semántica con embeddings
   - Fundamentar las respuestas de LLM en conocimientos específicos del dominio
   - Evaluar la calidad de RAG con métricas estándar del sector
   - Escalar del prototipo a producción

4. **Optimizar el rendimiento de los modelos**
   - Comparar varios modelos para tu caso de uso
   - Medir la latencia, el rendimiento y el tiempo hasta el primer token
   - Seleccionar los modelos óptimos según la velocidad/y la calidad
   - Comparar las ventajas y desventajas de SLM frente a LLM en situaciones reales

5. **Orquestar sistemas multiagente**
   - Diseñar agentes especializados para distintas tareas
   - Implementar memoria de agentes y administración del contexto
   - Coordinar agentes en flujos de trabajo complejos
   - Enrutar solicitudes de forma inteligente entre varios modelos

6. **Implementar soluciones listas para producción**
   - Implementar gestión de errores y lógica de reintentos
   - Supervisar el uso de tokens y los recursos del sistema
   - Crear arquitecturas escalables con patrones de modelo como herramienta
   - Planificar rutas de migración del entorno perimetral al híbrido (perimetral + nube)

---

## 🎓 Resultados de aprendizaje

### Lo que crearás

Al terminar este taller, habrás creado:

| Sesión | Entregable | Habilidades demostradas |
|---------|-------------|---------------------|
| **1** | Aplicación de chat con streaming | Configuración del servicio, finalizaciones básicas, experiencia de streaming |
| **2** | Sistema RAG con evaluación | Embeddings, búsqueda semántica, métricas de calidad |
| **3** | Conjunto de pruebas de rendimiento con varios modelos | Medición del rendimiento, comparación de modelos |
| **4** | Comparador de SLM frente a LLM | Análisis de ventajas y desventajas, estrategias de optimización |
| **5** | Orquestador multiagente | Diseño de agentes, administración de memoria, coordinación |
| **6** | Sistema de enrutamiento inteligente | Detección de intención, selección de modelos, escalabilidad |

### Matriz de competencias

| Nivel de habilidad | Sesiones 1-2 | Sesiones 3-4 | Sesiones 5-6 |
|-------------|-------------|-------------|-------------|
| **Principiante** | ✅ Configuración y fundamentos | ⚠️ Desafiante | ❌ Demasiado avanzado |
| **Intermedio** | ✅ Repaso rápido | ✅ Aprendizaje fundamental | ⚠️ Objetivos ambiciosos |
| **Avanzado** | ✅ Muy fácil | ✅ Perfeccionamiento | ✅ Patrones de producción |

### Habilidades para tu carrera

**Después de este taller, estarás preparado para:**

✅ **Crear aplicaciones que priorizan la privacidad**
- Aplicaciones de salud que gestionan PHI/y PII localmente
- Servicios financieros con requisitos de cumplimiento normativo
- Sistemas gubernamentales que requieren soberanía de datos

✅ **Optimizar para entornos perimetrales**
- Dispositivos IoT con recursos limitados
- Aplicaciones móviles que priorizan el funcionamiento sin conexión
- Sistemas en tiempo real de baja latencia

✅ **Diseñar arquitecturas inteligentes**
- Sistemas multiagente para flujos de trabajo complejos
- Implementaciones híbridas en el perímetro y la nube
- Infraestructura de IA optimizada en costos

✅ **Liderar iniciativas de Edge AI**
- Evaluar la viabilidad de Edge AI para proyectos
- Seleccionar modelos y marcos de trabajo adecuados
- Diseñar soluciones escalables de IA local

---

## 🗺️ Estructura del taller

### Resumen de las sesiones (6 sesiones × 30 minutos = 3 horas)

| Sesión | Tema | Enfoque | Duración |
|---------|-------|-------|----------|
| **1** | Primeros pasos con Foundry Local | Instalación, validación, primeras finalizaciones | 30 min |
| **2** | Creación de soluciones de IA con RAG | Ingeniería de prompts, embeddings, evaluación | 30 min |
| **3** | Modelos de código abierto | Descubrimiento, evaluación comparativa y selección de modelos | 30 min |
| **4** | Modelos de vanguardia | SLM frente a LLM, optimización, marcos de trabajo | 30 min |
| **5** | Agentes con IA | Diseño de agentes, orquestación, memoria | 30 min |
| **6** | Modelos como herramientas | Enrutamiento, encadenamiento, estrategias de escalado | 30 min |

---

## 🚀 Inicio rápido

### Requisitos previos

**Requisitos del sistema:**
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **RAM**: 8 GB mínimo; se recomiendan 16 GB o más
- **Almacenamiento**: 10 GB o más de espacio libre para los modelos
- **CPU**: Procesador moderno compatible con AVX2
- **GPU** (opcional): compatible con CUDA o NPU de Qualcomm para aceleración

**Requisitos de software:**
- **Python 3.11+** ([Descargar](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([Guía de instalación](#1-install-foundry-local))
- **Git** ([Descargar](https://git-scm.com/downloads))
- **Visual Studio Code** (recomendado) ([Descargar](https://code.visualstudio.com/))

### Configuración en 3 pasos

#### 1. Instala Foundry Local

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verifica la instalación:**
```bash
foundry --version
foundry server status
```

**Inicia Foundry Local para este ejemplo con un puerto explícito**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**Verifica que funcione:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**Cómo encontrar los modelos disponibles**
Para ver qué modelos están disponibles en tu instancia de Foundry Local, puedes consultar el punto de conexión de modelos:

```bash
# cmd/bash/powershell
foundry model list
```

Uso del punto de conexión web 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. Clona el repositorio e instala las dependencias

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Ejecuta tu primer ejemplo

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ ¡Listo!** Deberías ver una respuesta en streaming sobre Edge AI.

---

## 📦 Recursos del taller

### Ejemplos de Python

Ejemplos prácticos progresivos que demuestran cada concepto:

| Sesión | Ejemplo | Descripción | Tiempo de ejecución |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | Chat básico y en streaming | ~30 s |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | RAG con embeddings | ~45 s |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | Evaluación de la calidad de RAG | ~60 s |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | Evaluación comparativa de varios modelos | ~2-3 min |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | Comparación de SLM frente a LLM | ~45 s |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | Sistema multiagente | ~60 s |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | Enrutamiento basado en la intención | ~45 s |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | Flujo de trabajo de varios pasos | ~60 s |

### Cuadernos de Jupyter

Exploración interactiva con explicaciones y visualizaciones:

| Sesión | Cuaderno | Descripción | Dificultad |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | Fundamentos del chat y streaming | ⭐ Principiante |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | Crear un sistema RAG | ⭐⭐ Intermedio |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | Evaluar la calidad de RAG | ⭐⭐ Intermedio |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | Evaluación comparativa de modelos | ⭐⭐ Intermedio |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | Comparación de modelos | ⭐⭐ Intermedio |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | Orquestación de agentes | ⭐⭐⭐ Avanzado |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | Enrutamiento por intención | ⭐⭐⭐ Avanzado |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | Orquestación de flujos de trabajo | ⭐⭐⭐ Avanzado |

### Documentación

Guías y referencias completas:

| Documento | Descripción | Cuándo usarlo |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | Guía de configuración acelerada | Para empezar desde cero |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | Referencia rápida de comandos y API | Si necesitas respuestas rápidas |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | Patrones y ejemplos del SDK | Al escribir código |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | Guía de variables de entorno | Al configurar los ejemplos |
| [notebooks/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | Problemas frecuentes y soluciones | Al depurar problemas |

---

## 🎓 Recomendaciones para la ruta de aprendizaje

### Para principiantes (3-4 horas)
1. ✅ Sesión 1: Primeros pasos (centrarse en la configuración y el chat básico)
2. ✅ Sesión 2: Fundamentos de RAG (omitir la evaluación al principio)
3. ✅ Sesión 3: Evaluación comparativa sencilla (solo 2 modelos)
4. ⏭️ Por ahora, omite las sesiones 4-6
5. 🔄 Vuelve a las sesiones 4-6 después de crear tu primera aplicación

### Para desarrolladores de nivel intermedio (3 horas)
1. ⚡ Sesión 1: Validación rápida de la configuración
2. ✅ Sesión 2: Canalización completa de RAG con evaluación
3. ✅ Sesión 3: Conjunto completo de pruebas de rendimiento
4. ✅ Sesión 4: Optimización de modelos
5. ✅ Sesiones 5-6: Enfocarse en patrones de arquitectura

### Para profesionales avanzados (2-3 horas)
1. ⚡ Sesiones 1-3: Repaso y validación rápidos
2. ✅ Sesión 4: Análisis profundo de la optimización
3. ✅ Sesión 5: Arquitectura multiagente
4. ✅ Sesión 6: Patrones de producción y escalado
5. 🚀 Amplía tus conocimientos: crea lógica de enrutamiento personalizada e implementaciones híbridas

---

## Paquete de sesiones del taller (Laboratorios prácticos de 30 minutos)

Si sigues el formato condensado del taller de 6 sesiones, utiliza estas guías específicas (cada una se corresponde con los documentos de módulos más amplios anteriores y los complementa):

| Sesión del taller | Guía | Enfoque principal |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | Instalar, validar, ejecutar phi y GPT-OSS-20B, aceleración |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | Ingeniería de prompts, patrones de RAG, fundamentación con CSV y documentos, migración |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Integración con Hugging Face, evaluación comparativa, selección de modelos |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM frente a LLM, WebGPU, RAG con Chainlit, aceleración ONNX |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | Roles de los agentes, memoria, herramientas, orquestación |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | Enrutamiento, encadenamiento, ruta de escalado a Azure |

Cada archivo de sesión incluye: resumen, objetivos de aprendizaje, flujo de demostración de 30 minutos, proyecto inicial, lista de verificación de validación, solución de problemas y referencias al SDK oficial de Python de Foundry Local.

### Scripts de ejemplo

Instalar las dependencias del taller (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Si ejecutas el servicio Foundry Local en un equipo distinto (Windows) o una máquina virtual desde macOS, exporta el endpoint:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| Sesión | Script(s) | Descripción |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | Inicialización del servicio y chat en streaming |
| 2 | `samples/session02/rag_pipeline.py` | RAG mínimo (incrustaciones en memoria) |
|   | `samples/session02/rag_eval_ragas.py` | Evaluación de RAG con métricas de ragas |
| 3 | `samples/session03/benchmark_oss_models.py` | Comparativa de latencia y rendimiento de varios modelos |
| 4 | `samples/session04/model_compare.py` | Comparación entre SLM y LLM (latencia y salida de ejemplo) |
| 5 | `samples/session05/agents_orchestrator.py` | Flujo de investigación → edición con dos agentes |
| 6 | `samples/session06/models_router.py` | Demostración de enrutamiento basado en la intención |
|   | `samples/session06/models_pipeline.py` | Plan de varios pasos/ejecutar/cadena de refinamiento |

### Variables de entorno (Comunes a todos los ejemplos)

| Variable | Propósito | Ejemplo |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | Alias del modelo único predeterminado para ejemplos básicos | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | SLM explícito frente a un modelo más grande para comparar | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | Lista de alias separados por comas para evaluar | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | Repeticiones de la evaluación por modelo | `3` |
| `BENCH_PROMPT` | Prompt usado en la evaluación | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Modelo de incrustación de sentence-transformers | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | Reemplazar la consulta de prueba para el flujo RAG | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | Reemplazar la consulta del flujo de agentes | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | Alias del modelo para el agente de investigación | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | Alias del modelo para el agente editor (puede diferir) | `gpt-oss-20b` |
| `SHOW_USAGE` | Cuando `1`, muestra el uso de tokens de cada finalización | `1` |
| `RETRY_ON_FAIL` | Cuando `1`, vuelve a intentarlo una vez si se producen errores transitorios de chat | `1` |
| `RETRY_BACKOFF` | Segundos de espera antes de volver a intentarlo | `1.0` |

Si no se establece una variable, los scripts usan valores predeterminados razonables. Para las demostraciones con un solo modelo, normalmente solo necesitas `FOUNDRY_LOCAL_ALIAS`.

### Módulo de utilidades

Ahora todos los ejemplos comparten un asistente `samples/workshop_utils.py` que proporciona:

* En caché `FoundryLocalManager` + creación de cliente de OpenAI
* `chat_once()` asistente con reintentos opcionales y visualización del uso
* Informe sencillo del uso de tokens (activarlo mediante `SHOW_USAGE=1`)

Esto reduce la duplicación y destaca las prácticas recomendadas para una orquestación eficiente de modelos locales.

## Mejoras opcionales (Entre sesiones)

| Tema | Mejora | Sesiones | Variable de entorno / Activación |
|-------|-------------|----------|--------------|
| Determinismo | Temperatura fija y conjuntos de prompts estables | 1–6 | Establecer `temperature=0`, `top_p=1` |
| Visibilidad del uso de tokens | Enseñanza coherente de/la eficiencia | 1–6 | `SHOW_USAGE=1` |
| Streaming hasta el primer token | Métrica de latencia percibida | 1,3,4,6 | `BENCH_STREAM=1` (evaluación) |
| Resiliencia ante reintentos | Gestiona los arranques en frío transitorios | Todas | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| Agentes con varios modelos | Especialización heterogénea de roles | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| Enrutamiento adaptativo | Heurísticas de intención y costo | 6 | Ampliar el enrutador con lógica de escalamiento |
| Memoria vectorial | Recuperación semántica a largo plazo | 2,5,6 | Integrar FAISS/índice de incrustaciones de Chroma |
| Exportación de trazas | Auditoría y evaluación | 2,5,6 | Añadir líneas JSON por paso |
| Rúbricas de calidad | Seguimiento cualitativo | 3–6 | Prompts de puntuación secundarios |
| Pruebas de humo | Validación rápida previa al taller | Todas | `python Workshop/tests/smoke.py` |

### Inicio rápido determinista

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

Espera recuentos de tokens estables con entradas idénticas repetidas.

### Evaluación de RAG (Sesión 2)

Usa `rag_eval_ragas.py` para calcular la relevancia de las respuestas, la fidelidad y la precisión del contexto en un pequeño conjunto de datos sintético:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

Amplía el ejemplo proporcionando un archivo JSONL más grande con preguntas, contextos y respuestas de referencia, y luego convirtiéndolo en un conjunto de datos de Hugging Face `Dataset`.

## Apéndice sobre la precisión de los comandos de CLI

El taller usa deliberadamente solo comandos de CLI de Foundry Local / estables y documentados actualmente.

### Comandos estables mencionados

| Categoría | Comando | Propósito |
|----------|---------|---------|
| Núcleo | `foundry --version` | Mostrar la versión instalada |
| Servicio | `foundry server start` | Iniciar el servicio local (si no se inicia automáticamente) |
| Servicio | `foundry server status` | Mostrar el estado del servicio |
| Modelos | `foundry model list` | Listar el catálogo / modelos disponibles |
| Modelos | `foundry model download <alias>` | Descargar los pesos del modelo en la caché |
| Modelos | `foundry run <alias>` | Ejecutar un modelo; la CLI lo descarga si es necesario |
| Modelos | `foundry model unload <alias>` | Descargar un modelo de la memoria |
| Modelos | `foundry complete <model> "<prompt>"` | Enviar un prompt de una sola ejecución |
| Servicio | `foundry server stop` | Detener el servidor de Foundry Local |
| Caché | `foundry cache remove <alias>` | Eliminar un modelo almacenado en caché |
| Caché | `foundry cache list` | Listar los modelos (descargados) en caché |

### Patrón de prompt de una sola ejecución

En lugar de un subcomando obsoleto `model chat` , usa:

```powershell
foundry complete <alias> "Your question here"
```

Esto ejecuta un ciclo único de prompt/y respuesta y luego termina.

### Patrones eliminados / Patrones que se deben evitar

| Obsoleto / No documentado | Reemplazo / Recomendación |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | Usa texto sin formato `foundry model list` |
| `foundry model list --cached` | Usa `foundry cache list` |
| `foundry model stats <model>` | Usa el script de evaluación en Python y herramientas del sistema operativo (Administrador de tareas / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### Evaluación comparativa y telemetría

- Latencia, p95, tokens/seg.: `samples/session03/benchmark_oss_models.py`
- Latencia hasta el primer token (en streaming): establece `BENCH_STREAM=1`
- Uso de recursos: monitores del sistema operativo (Administrador de tareas, Monitor de Actividad, `nvidia-smi`).

A medida que se estabilicen las nuevas funciones de telemetría de CLI en el proyecto upstream, podrán incorporarse con cambios mínimos en los archivos Markdown de las sesiones.

### Control automatizado de lint

Un linter automatizado impide volver a introducir patrones obsoletos de CLI dentro de bloques de código delimitados en archivos Markdown:

Script: `Workshop/scripts/lint_markdown_cli.py`

Los patrones obsoletos se bloquean dentro de los bloques de código.

Reemplazos recomendados:
| Obsoleto | Reemplazo |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | Script de evaluación y herramientas del sistema |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

Ejecutar localmente:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

Acción de GitHub: `.github/workflows/markdown-cli-lint.yml` se ejecuta en cada push y solicitud de incorporación de cambios.

Hook opcional de pre-commit:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## Tabla de migración rápida de CLI a SDK

| Tarea | Comando de CLI de una línea | Equivalente en el (SDK de Python) Equivalente | Notas |
|------|---------------|-------------------------|-------|
| Ejecutar un modelo una vez (prompt) | `foundry complete qwen3-0.6b "Hello"` | Inicializar `FoundryLocalManager` con `Configuration`, usar `manager.catalog.get_model("qwen3-0.6b")`, descargar/el modelo, llamarlo `manager.start_web_service()`y luego usar `manager.urls[0] + "/v1"` | Patrón de instancia única del SDK 2.5.0 y servicio web opcional |
| Descargar (la caché) del modelo | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | Resolver el modelo del catálogo del SDK |
| Listar el catálogo | `foundry model list` | `# use manager for each alias or maintain known list` | La CLI agrega los resultados; el SDK actualmente crea una instancia por alias |
| Listar los modelos en caché | `foundry cache list` | Usa la CLI de Foundry Local para inspeccionar los modelos descargados | El SDK 2.5.0 administra los modelos mediante el catálogo |
| Obtener la URL del endpoint | (implícito) | `manager.urls[0] + "/v1"` | Requiere configurar el servicio web opcional |
| Preparar un modelo | `foundry run <alias>` y luego el primer prompt | `chat_once(alias, messages=[...])` (utilidad) | Las utilidades gestionan el calentamiento inicial de la latencia en frío |
| Medir la latencia | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (o un nuevo script exportador) | Es preferible usar un script para obtener métricas coherentes |
| Detener / descargar el modelo | `foundry model unload <alias>` | (No está disponible: reinicia el proceso del / servicio) | Por lo general, no es necesario para el flujo del taller |
| Recuperar el uso de tokens | (ver la salida) | `resp.usage.total_tokens` | Disponible si el backend devuelve un objeto de uso |

## Exportación Markdown de la evaluación comparativa

Usa el script `Workshop/scripts/export_benchmark_markdown.py` para ejecutar una evaluación comparativa nueva (la misma lógica que `samples/session03/benchmark_oss_models.py`) y generar una tabla Markdown compatible con GitHub, además del JSON sin procesar.

### Ejemplo

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

Archivos generados:
| Archivo | Contenido |
|------|----------|
| `benchmark_report.md` | Tabla Markdown y sugerencias de interpretación |
| `benchmark_report.json` | Matriz de métricas sin procesar (para comparar diferencias / y seguir tendencias) |

Establece `BENCH_STREAM=1` en el entorno para incluir la latencia hasta el primer token, si es compatible.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->