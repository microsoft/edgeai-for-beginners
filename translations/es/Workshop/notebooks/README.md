# Cuadernos del taller

> **Cuadernos interactivos de Jupyter para aprender Edge AI de forma práctica**
>
> Tutoriales progresivos y a tu propio ritmo que parten de completaciones de chat básicas y llegan a sistemas multiagente avanzados con Microsoft Foundry Local y modelos de lenguaje pequeños.

---

## 📖 Introducción

Te damos la bienvenida a la colección de **Cuadernos del taller EdgeAI for Beginners** . Estos cuadernos interactivos de Jupyter ofrecen una experiencia de aprendizaje práctica en la que escribirás, ejecutarás y experimentarás con código de Edge AI en tiempo real.

### ¿Por qué usar cuadernos de Jupyter?

A diferencia de los tutoriales tradicionales, estos cuadernos ofrecen:

- **Aprendizaje interactivo**: Ejecuta celdas de código y observa los resultados de inmediato
- **Experimentación**: Modifica parámetros y observa los cambios en tiempo real
- **Documentación**: Las explicaciones integradas y las celdas Markdown te guían por los conceptos
- **Reproducibilidad**: Ejemplos funcionales completos que puedes consultar y reutilizar
- **Visualización**: Consulta métricas de rendimiento, incrustaciones y resultados en línea

### ¿Qué hace especiales a estos cuadernos?

Cada cuaderno está diseñado siguiendo las **prácticas recomendadas listas para producción**:

✅ **Gestión integral de errores** : degradación gradual y mensajes de error informativos  
✅ **Sugerencias de tipos y documentación** : firmas de función y cadenas de documentación claras  
✅ **Supervisión del rendimiento** : seguimiento del uso de tokens y mediciones de latencia  
✅ **Diseño modular** : patrones reutilizables que puedes adaptar a tus proyectos  
✅ **Complejidad progresiva** : se basa sistemáticamente en las sesiones anteriores

---

## 🎯 Objetivos de aprendizaje

### Competencias fundamentales que desarrollarás

Al trabajar con estos cuadernos, dominarás:

1. **Administración de servicios de IA local**
   - Configurar y administrar servicios de Microsoft Foundry Local
   - Seleccionar y cargar modelos adecuados para tu hardware
   - Supervisar el uso de recursos y optimizar el rendimiento
   - Gestionar la detección de servicios y las comprobaciones de estado

2. **Desarrollo de aplicaciones de IA**
   - Implementar completaciones de chat compatibles con OpenAI localmente
   - Crear interfaces de transmisión para mejorar la experiencia del usuario
   - Diseñar prompts eficaces para modelos de lenguaje pequeños
   - Integrar modelos locales en aplicaciones

3. **Generación aumentada por recuperación (RAG)**
   - Crear búsquedas semánticas con incrustaciones vectoriales
   - Fundamentar las respuestas de los LLM en documentos específicos del dominio
   - Evaluar la calidad de RAG con métricas de RAGAS
   - Escalar del prototipo a producción

4. **Optimización del rendimiento**
   - Evaluar sistemáticamente varios modelos
   - Medir la latencia, el rendimiento y el tiempo hasta el primer token
   - Comparar modelos de lenguaje pequeños con modelos de lenguaje grandes
   - Seleccionar modelos óptimos según las compensaciones entre/rendimiento y calidad

5. **Orquestación multiagente**
   - Diseñar agentes especializados para distintas tareas
   - Implementar la memoria de los agentes y la gestión del contexto
   - Coordinar varios agentes en flujos de trabajo complejos
   - Crear patrones de coordinación para la colaboración entre agentes

6. **Enrutamiento inteligente de modelos**
   - Implementar la detección de intenciones y la coincidencia de patrones
   - Enrutar automáticamente las consultas a los modelos adecuados
   - Crear canalizaciones de varios pasos (planificar → ejecutar → perfeccionar)
   - Diseñar arquitecturas escalables de modelos como herramientas

---

## 🎓 Resultados de aprendizaje

### Lo que crearás

| Cuaderno | Entregable | Competencias demostradas | Dificultad |
|----------|-------------|---------------------|------------|
| **Sesión 01** | Aplicación de chat con transmisión | Configuración del servicio, completaciones básicas, experiencia de usuario de transmisión | ⭐ Principiante |
| **Sesión 02 (RAG)** | Canalización de RAG con evaluación | Incrustaciones, búsqueda semántica, métricas de calidad | ⭐⭐ Intermedio |
| **Sesión 02 (Evaluación)** | Evaluador de calidad de RAG | Métricas de RAGAS, evaluación sistemática | ⭐⭐ Intermedio |
| **Sesión 03** | Evaluación comparativa de varios modelos | Medición del rendimiento, comparación de modelos | ⭐⭐ Intermedio |
| **Sesión 04** | Comparador de SLM y LLM | Análisis de compensaciones, estrategias de optimización | ⭐⭐⭐ Avanzado |
| **Sesión 05** | Orquestador multiagente | Diseño de agentes, memoria, coordinación | ⭐⭐⭐ Avanzado |
| **Sesión 06 (Enrutador)** | Sistema de enrutamiento inteligente | Detección de intenciones, selección de modelos | ⭐⭐⭐ Avanzado |
| **Sesión 06 (Canalización)** | Canalización de varios pasos | Planificar/ejecutar/perfeccionar flujos de trabajo | ⭐⭐⭐ Avanzado |

### Progresión de competencias

```
Session 01 ────► Session 02 ────► Session 03 ────► Session 04 ────► Session 05-06
   Basic            RAG             Benchmarking      Comparison      Multi-Agent
   Chat             Systems         & Performance     & Optimization  Orchestration
   
Foundation    │   Intermediate   │   Advanced       │   Expert
──────────────┴──────────────────┴──────────────────┴──────────────►
```

---

## 📅 Calendario del taller

### 🚀 Taller de medio día (3,5 horas)

**Ideal para: sesiones de capacitación de equipos, hackatones y talleres de conferencias**

| Hora | Duración | Sesión | Temas | Actividades |
|------|----------|---------|--------|------------|
| **0:00** | 30 min | Configuración e introducción | Configuración del entorno, instalación de Foundry Local | Instalar dependencias y verificar la configuración |
| **0:30** | 30 min | Sesión 01 | Completaciones de chat básicas, transmisión | Ejecutar el cuaderno y modificar los prompts |
| **1:00** | 45 min | Sesión 02 | Canalización de RAG, incrustaciones, evaluación | Crear un sistema RAG y probar consultas |
| **1:45** | 15 min | Descanso | ☕ Café y preguntas | — |
| **2:00** | 30 min | Sesión 03 | Evaluación comparativa de varios modelos | Comparar más de 3 modelos |
| **2:30** | 30 min | Sesión 04 | Compensaciones entre SLM y LLM | Analizar el rendimiento/y la calidad |
| **3:00** | 30 min | Sesiones 05-06 | Sistemas multiagente y enrutamiento | Explorar patrones avanzados |

**Resultado**: Los participantes se llevarán 6 aplicaciones funcionales de Edge AI y patrones de código listos para producción.

---

### 🎓 Taller de día completo (6 horas)

**Ideal para: capacitación en profundidad, cursos intensivos y cursos universitarios**

| Hora | Duración | Sesión | Temas | Actividades |
|------|----------|---------|--------|------------|
| **0:00** | 45 min | Configuración y teoría | Configuración del entorno, fundamentos de Edge AI | Instalar, verificar y analizar casos de uso |
| **0:45** | 45 min | Sesión 01 | Análisis detallado de las completaciones de chat | Implementar chat básico y con transmisión |
| **1:30** | 30 min | Descanso | ☕ Café y contactos | — |
| **2:00** | 60 min | Sesión 02 (Ambos) | Canalización de RAG y evaluación con RAGAS | Crear un sistema RAG completo |
| **3:00** | 30 min | Laboratorio práctico 1 | RAG personalizado para tu dominio | Aplicarlo a tus propios documentos |
| **3:30** | 30 min | Almuerzo | 🍽️ | — |
| **4:00** | 45 min | Sesión 03 | Metodología de evaluación comparativa | Comparación sistemática de modelos |
| **4:45** | 45 min | Sesión 04 | Estrategias de optimización | Análisis de SLM frente a LLM |
| **5:30** | 60 min | Sesiones 05-06 | Orquestación avanzada | Sistemas multiagente, enrutamiento |
| **6:30** | 30 min | Laboratorio práctico 2 | Crear un sistema de agentes personalizado | Diseñar tu propio orquestador |

**Resultado**: Comprensión profunda de los patrones de Edge AI, además de 2 proyectos personalizados.

---

### 📚 Aprendizaje a tu propio ritmo (2 semanas)

**Ideal para: estudiantes individuales, cursos en línea y estudio autodidacta**

#### Semana 1: Fundamentos (6 horas)

| Día | Enfoque | Duración | Cuadernos | Tarea |
|-----|-------|----------|-----------|----------|
| **Lun** | Configuración y conceptos básicos | 1,5 h | Sesión 01 | Modificar prompts y probar la transmisión |
| **Mié** | Fundamentos de RAG | 2 h | Sesión 02 (ambos) | Añadir tus propios documentos |
| **Vie** | Evaluación comparativa | 1,5 h | Sesión 03 | Comparar modelos adicionales |
| **Sáb** | Repaso y práctica | 1 h | Toda la semana 1 | Completar ejercicios y depurar |

#### Semana 2: Temas avanzados (5 horas)

| Día | Enfoque | Duración | Cuadernos | Tarea |
|-----|-------|----------|-----------|----------|
| **Lun** | Optimización | 1,5 h | Sesión 04 | Documentar las compensaciones |
| **Mié** | Sistemas multiagente | 2 h | Sesión 05 | Diseñar agentes personalizados |
| **Vie** | Enrutamiento inteligente | 1,5 h | Sesión 06 (ambos) | Crear la lógica de enrutamiento |
| **Sáb** | Proyecto final | 2 h | Integración | Combinar varios patrones |

**Resultado**: Dominio de los patrones de Edge AI y un proyecto para tu portafolio.

---

## 📔 Descripciones de los cuadernos

### 📘 Sesión 01: Inicio rápido del chat
**Archivo**: `session01_chat_bootstrap.ipynb`  
**Duración**: 20-30 minutos  
**Requisitos previos**: Ninguno  
**Dificultad**: ⭐ Principiante

**Lo que aprenderás**:
- Instalar y configurar el SDK de Python de Foundry Local
- Usar `FoundryLocalManager` para la detección automática del servicio
- Implementar completaciones de chat básicas con una API compatible con OpenAI
- Crear respuestas en transmisión para mejorar la experiencia del usuario
- Gestionar errores y la falta de disponibilidad del servicio con elegancia

**Conceptos clave**: Administración de servicios, completaciones de chat, transmisión, gestión de errores

**Lo que crearás**: Aplicación de chat interactiva con compatibilidad con transmisión

---

### 📗 Sesión 02: Canalización de RAG
**Archivo**: `session02_rag_pipeline.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesión 01  
**Dificultad**: ⭐⭐ Intermedio

**Lo que aprenderás**:
- Implementar generación aumentada por recuperación (RAG) patrón
- Crear incrustaciones vectoriales con sentence-transformers
- Crear búsquedas semánticas mediante similitud coseno
- Fundamentar las respuestas de los LLM en documentos del dominio
- Gestionar dependencias opcionales con protecciones de importación

**Conceptos clave**: Arquitectura de RAG, incrustaciones, búsqueda semántica, similitud vectorial

**Lo que crearás**: Sistema de preguntas y respuestas fundamentado en documentos

---

### 📗 Sesión 02: Evaluación de RAG con RAGAS
**Archivo**: `session02_rag_eval_ragas.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesión 02: Canalización de RAG  
**Dificultad**: ⭐⭐ Intermedio

**Lo que aprenderás**:
- Evaluar la calidad de RAG con métricas estándar del sector
- Medir la relevancia del contexto y de las respuestas, y la fidelidad
- Usar el marco de trabajo RAGAS para una evaluación sistemática
- Identificar y corregir problemas de calidad de RAG
- Crear conjuntos de datos de evaluación para tu dominio

**Conceptos clave**: Evaluación de RAG, métricas de RAGAS, medición de calidad, pruebas sistemáticas

**Lo que crearás**: Marco de evaluación de la calidad de RAG

---

### 📙 Sesión 03: Evaluación comparativa de modelos OSS
**Archivo**: `session03_benchmark_oss_models.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesión 01  
**Dificultad**: ⭐⭐ Intermedio

**Lo que aprenderás**:
- Evaluar sistemáticamente varios modelos
- Medir la latencia, el rendimiento y el tiempo hasta el primer token
- Implementar una degradación gradual cuando fallen los modelos
- Comparar el rendimiento de distintas familias de modelos
- Visualizar y analizar los resultados de las evaluaciones comparativas

**Conceptos clave**: Evaluación comparativa del rendimiento, medición de latencia, comparación de modelos, análisis estadístico

**Lo que crearás**: Conjunto de herramientas para evaluar varios modelos

---

### 📙 Sesión 04: Comparación de modelos (SLM frente a LLM)
**Archivo**: `session04_model_compare.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesiones 01 y 03  
**Dificultad**: ⭐⭐⭐ Avanzado

**Lo que aprenderás**:
- Comparar modelos de lenguaje pequeños con modelos de lenguaje grandes
- Analizar las compensaciones entre rendimiento y calidad
- Medir métricas de idoneidad para dispositivos perimetrales
- Seleccionar modelos óptimos según las limitaciones de implementación
- Documentar los criterios de decisión para seleccionar modelos

**Conceptos clave**: Selección de modelos, análisis de compensaciones, estrategias de optimización, planificación de la implementación

**Lo que crearás**: Marco de comparación de SLM y LLM

---

### 📕 Sesión 05: Orquestador multiagente
**Archivo**: `session05_agents_orchestrator.ipynb`  
**Duración**: 45-60 minutos  
**Requisitos previos**: Sesiones 01-02  
**Dificultad**: ⭐⭐⭐ Avanzado

**Lo que aprenderás**:
- Diseñar agentes especializados para distintas tareas
- Implementar la memoria de los agentes y la gestión del contexto
- Crear patrones de coordinación para la colaboración entre agentes
- Gestionar la comunicación y el traspaso entre agentes
- Supervisar el rendimiento de los sistemas multiagente

**Conceptos clave**: Arquitectura de agentes, patrones de coordinación, gestión de memoria, orquestación de agentes

**Lo que crearás**: Sistema multiagente con un coordinador y agentes especializados

---

### 📕 Sesión 06: Enrutador de modelos
**Archivo**: `session06_models_router.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesiones 01 y 03  
**Dificultad**: ⭐⭐⭐ Avanzado

**Lo que aprenderás**:
- Implementar la detección de intenciones y la coincidencia de patrones
- Crear enrutamiento de modelos basado en palabras clave
- Enrutar automáticamente las consultas a los modelos adecuados
- Configurar registros de varios modelos
- Supervisar las decisiones de enrutamiento y el rendimiento

**Conceptos clave**: Detección de intenciones, enrutamiento de modelos, coincidencia de patrones, selección inteligente

**Lo que crearás**: Sistema inteligente de enrutamiento de modelos

---

### 📕 Sesión 06: Canalización de varios pasos
**Archivo**: `session06_models_pipeline.ipynb`  
**Duración**: 30-45 minutos  
**Requisitos previos**: Sesiones 01 y 06: Enrutador  
**Dificultad**: ⭐⭐⭐ Avanzado

**Lo que aprenderás**:
- Crear canalizaciones de IA de varios pasos (planificar → ejecutar → perfeccionar)
- Integrar un enrutador para la selección inteligente de modelos
- Implementar la gestión de errores y la recuperación de canalizaciones
- Supervisar el rendimiento y las etapas de la canalización
- Diseñar arquitecturas escalables de modelos como herramientas

**Conceptos clave**: Arquitectura de canalizaciones, procesamiento en varias etapas, recuperación ante errores, patrones de escalabilidad

**Lo que crearás**: Canalización inteligente de varios pasos con enrutamiento

---

## 🚀 Para empezar

### Requisitos previos

**Requisitos del sistema**:
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **RAM**: 8 GB como mínimo; se recomiendan 16 GB o más
- **Almacenamiento**: 10 GB o más de espacio libre para los modelos
- **Hardware**: CPU con AVX2; GPU (CUDA, Qualcomm NPU) opcional

**Requisitos de software**:
- **Python 3.11+** con pip
- **Jupyter Notebook** o **VS Code** con la extensión de Jupyter
- **Microsoft Foundry Local** instalado y configurado
- **Git** (para clonar el repositorio)

### Pasos de instalación

#### 1. Instalar Foundry Local

**Windows**:
```cmd
winget install Microsoft.FoundryLocal
```

**macOS**:
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Verificar la instalación**:
```bash
foundry --version
```

#### 2. Configurar el entorno de Python

```bash
# Navigate to Workshop directory
cd Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. Iniciar Foundry Local

```bash
# Load a model (auto-downloads if needed)
foundry run phi-4-mini

# Verify service is running
foundry server status
```

#### 4. Iniciar Jupyter

```bash
# Start Jupyter Notebook
jupyter notebook notebooks/

# Or use VS Code with Jupyter extension
code notebooks/
```

### Verificación rápida

Ejecuta esto en una celda de Python para verificar la configuración:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
import openai

# Initialize SDK and the optional OpenAI-compatible web service.
config = Configuration(
    app_name="edgeai-for-beginners-workshop",
    web=Configuration.WebService(urls="http://127.0.0.1:0"),
)
FoundryLocalManager.initialize(config)
manager = FoundryLocalManager.instance

# Resolve and load the catalog model.
model = manager.catalog.get_model("phi-4-mini")
if model is None:
    raise ValueError("Model 'phi-4-mini' was not found in the catalog")
model.download()
model.load()
manager.start_web_service()

# Configure OpenAI client
client = openai.OpenAI(
    base_url=f"{manager.urls[0].rstrip('/')}/v1",
    api_key="none"
)

# Test chat completion
response = client.chat.completions.create(
    model=model.id,
    messages=[{"role": "user", "content": "Hello!"}]
)

print(response.choices[0].message.content)
```

**Resultado esperado**: Una respuesta de saludo del modelo local.

---

## 📝 Buenas prácticas para el taller

### Para instructores

**Antes del taller**:
- ✅ Envía las instrucciones de instalación con una semana de antelación
- ✅ Prueba todos los cuadernos en el hardware de destino
- ✅ Prepara una guía de solución de problemas para los inconvenientes más comunes
- ✅ Ten modelos de respaldo listos (phi-3.5-mini si phi-4-mini falla)
- ✅ Configura un canal de chat compartido para preguntas

**Durante el taller**:
- ✅ Comienza con una comprobación rápida del entorno (5 minutos)
- ✅ Comparte recursos para solucionar problemas de inmediato
- ✅ Fomenta la experimentación y las modificaciones
- ✅ Aprovecha estratégicamente los descansos (después de cada 2 sesiones)
- ✅ Ten asistentes de enseñanza disponibles para ayudar individualmente

**Después del taller**:
- ✅ Comparte cuadernos completos y funcionales, junto con las soluciones
- ✅ Proporciona enlaces a recursos adicionales
- ✅ Crea una encuesta de opinión para mejorar
- ✅ Ofrece horas de consulta para preguntas de seguimiento

### Para participantes

**Aprovecha al máximo tu aprendizaje**:
- ✅ Completa la configuración antes de que comience el taller
- ✅ Ejecuta tú mismo cada celda de código (no te limites a leer)
- ✅ Experimenta con parámetros y prompts
- ✅ Toma nota de los aprendizajes y los detalles importantes
- ✅ Haz preguntas cuando tengas dificultades (es probable que otras personas tengan la misma pregunta)

**Errores comunes que debes evitar**:
- ❌ Omitir el orden de ejecución de las celdas (ejecútalas secuencialmente)
- ❌ No leer atentamente los mensajes de error
- ❌ Apresurarse sin comprender
- ❌ Ignorar las explicaciones en Markdown
- ❌ No guardar los cuadernos modificados

**Consejos para depurar**:
1. **El servicio no se está ejecutando**: Comprueba `foundry server status`
2. **Errores de importación**: Verifica que el entorno virtual esté activado
3. **No se encuentra el modelo**: Ejecuta `foundry model list` para mostrar los modelos cargados
4. **Rendimiento lento**: Comprueba el uso de RAM y cierra otras aplicaciones
5. **Resultados inesperados**: Reinicia el kernel y ejecuta todas las celdas desde el principio

---

## 🔗 Recursos adicionales

### Materiales del taller

- **[Guía principal del taller](../Readme.md)** - Descripción general, objetivos de aprendizaje y resultados profesionales
- **[Ejemplos de Python](../../../../Workshop/samples)** - Scripts de Python correspondientes a cada sesión
- **[Guías de las sesiones](../../../../Workshop)** - Guías detalladas en Markdown (Session01-06)
- **[Scripts](../../../../Workshop/scripts)** - Utilidades de validación y pruebas
- **[Solución de problemas](./TROUBLESHOOTING.md)** - Problemas comunes y soluciones
- **[Inicio rápido](./quickstart.md)** - Guía rápida para empezar

### Documentación

- **[Documentación de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)** - Documentación oficial de Microsoft
- **[SDK de OpenAI para Python](https://github.com/openai/openai-python)** - Referencia del SDK de OpenAI
- **[Sentence Transformers](https://www.sbert.net/)** - Documentación de modelos de embeddings
- **[Framework RAGAS](https://docs.ragas.io/)** - Métricas de evaluación de RAG

### Comunidad

- **[Debates de GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)** - Haz preguntas y comparte proyectos
- **[Discord de Azure AI Foundry](https://discord.com/invite/ByRwuEEgH4)** - Asistencia de la comunidad en tiempo real
- **[Stack Overflow](https://stackoverflow.com/questions/tagged/foundry-local)** - Preguntas y respuestas técnicas

---

## 🎯 Recomendaciones para la ruta de aprendizaje

### Ruta para principiantes (Empieza aquí)

1. **Sesión 01** - Inicio del chat
2. **Sesión 02** - Canalización RAG
3. **Sesión 03** - Evaluación comparativa de modelos

**Duración**: ~2 horas | **Enfoque**: Patrones fundamentales

---

### Ruta intermedia

1. Completa la ruta para principiantes
2. **Sesión 02** - Evaluación de RAG
3. **Sesión 04** - Comparación de modelos

**Duración**: ~4 horas | **Enfoque**: Calidad y optimización

---

### Ruta avanzada (Taller completo)

1. Completa la ruta intermedia
2. **Sesión 05** - Orquestador multiagente
3. **Sesión 06** - Enrutador de modelos
4. **Sesión 06** - Canalización de varios pasos

**Duración**: ~6 horas | **Enfoque**: Patrones de producción

---

### Ruta de proyecto personalizado

1. Completa la ruta para principiantes (Sesiones 01-03)
2. Elige UNA sesión avanzada según tu objetivo:
   - **Crear una aplicación RAG?** → Evaluación de la sesión 02
   - **Optimizar el rendimiento?** → Comparación de la sesión 04
   - **Flujos de trabajo complejos?** → Orquestador de la sesión 05
   - **Arquitectura escalable?** → Enrutador + canalización de la sesión 06

**Duración**: ~3 horas | **Enfoque**: Habilidades específicas del proyecto

---

## 📊 Indicadores de éxito

Haz un seguimiento de tu progreso con estos hitos:

- [ ] **Configuración completada** - Foundry Local en ejecución y todas las dependencias instaladas
- [ ] **Primer chat** - Sesión 01 completada; el chat en streaming funciona
- [ ] **RAG creado** - Sesión 02 completada; el sistema de preguntas y respuestas sobre documentos funciona
- [ ] **Modelos evaluados** - Sesión 03 completada; se recopilaron datos de rendimiento
- [ ] **Compensaciones analizadas** - Sesión 04 completada; se documentaron los criterios de selección de modelos
- [ ] **Agentes orquestados** - Sesión 05 completada; el sistema multiagente funciona
- [ ] **Enrutamiento implementado** - Sesión 06 completada; la selección inteligente de modelos funciona
- [ ] **Proyecto personalizado** - Aplicaste los patrones del taller a tu propio caso de uso

---

## 🤝 Contribuciones

¿Encontraste un problema o tienes una sugerencia? Agradecemos las contribuciones!

- **Informar de problemas**: [Incidencias de GitHub](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Sugerir mejoras**: [Debates de GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Enviar solicitudes de incorporación de cambios**: Sigue [Pautas para contribuir](../../AGENTS.md)

---

## 📄 Licencia

Este taller forma parte del repositorio [EdgeAI para principiantes](https://github.com/microsoft/edgeai-for-beginners) y está sujeto a la licencia [MIT](../../../../LICENSE).

---

**¿Listo para crear aplicaciones de Edge AI listas para producción?**  
**Empieza con [Sesión 01: Inicio del chat](./session01_chat_bootstrap.ipynb) →**

---

*Última actualización: 8 de octubre de 2025 | Versión del taller: 2.0*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->