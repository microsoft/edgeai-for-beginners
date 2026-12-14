# Registro de cambios

Aquí se documentan todos los cambios importantes de EdgeAI for Beginners. Este proyecto usa entradas basadas en fechas y el estilo Keep a Changelog (Añadido, Cambiado, Corregido, Eliminado, Documentación, Movido).

## 2026-12-13

### Cambiado
- Se migraron los ejemplos de la nube de Azure desde el endpoint con fecha `2024-08-01-preview` a la API v1 de Microsoft Foundry Models, disponible de forma general, en `/openai/v1/`.
- Se actualizó el requisito mínimo del SDK de OpenAI para Python a 3.68.0 en los requisitos del curso y los ejemplos de instalación.
- Se documentó que Foundry Local es un producto GA, mientras que su paquete actual del SDK de Python sigue en estado Alpha en PyPI y su CLI en estado Preview; el curso conserva la versión más reciente del paquete de Python porque no se ha verificado ninguna versión GA del SDK de Python.
- Se actualizaron las versiones fijadas de las dependencias de Workshop a las versiones más recientes compatibles con el requisito mínimo de Python 3.11 del curso: datasets 5.2.0, NumPy 2.4.6, pandas 3.1.2, scikit-learn 1.9.1 y Rich 15.0.0. NumPy 2.5 y scikit-learn 1.10 requieren Python 3.12.
- Se actualizó `requests` la versión fijada
- Se migraron el ejemplo y el cuaderno RAGAS de la Sesión 2 del Workshop desde las instancias obsoletas `ragas.metrics` y la llamada `evaluate()` a `ragas.metrics.collections` con `llm_factory`.
- Se actualizaron los ejemplos de LangChain y Semantic Kernel del ejemplo 10 de Module08 a LangChain 1.x `create_agent` y a las `async_client` y argumentos de palabra clave `kernel.invoke` , y se elevaron los requisitos mínimos correspondientes.

### Eliminado
- Se eliminó el backport obsoleto de `asyncio` PyPI de los ejemplos 09 y 10 de Module08; `asyncio` se incluye con Python.
- Se eliminó la dependencia `langchain-community` no utilizada del ejemplo 10 de Module08.

## 2026-12-12

### Cambiado
- Se actualizaron los ejemplos de Foundry Local CLI para usar los comandos actuales de `foundry run`, `foundry server`y de caché de modelos/.
- Se aclaró que Foundry Local asigna un puerto dinámico y que los ejemplos deben usar el endpoint que muestra `foundry server status`.
- Se eliminaron las afirmaciones no compatibles sobre la duración agregada del curso y el rendimiento de Phi Silica.
- Se actualizaron las indicaciones sobre Gemma y Qwen para distinguir entre los pesos de modelos disponibles y los términos de licencia, y para hacer referencia a las tarjetas de modelos actuales.

### Corregido
- Se corrigió la coincidencia de importaciones en el script de validación de Workshop y un error de sintaxis de Python.
- Se actualizó el ejecutor de pruebas rápidas de Workshop para ejecutar los ejemplos como módulos y usar los comandos actuales de estado de Foundry Local.
- Se corrigió el linter de CLI de Markdown para permitir los comandos compatibles `foundry model info`, `download`y los comandos `unload` ; se restauraron sus ejemplos en inglés y se añadieron pruebas de regresión.
- Se actualizó la dependencia de Chainlit del ejemplo de chat de Module08 a una versión parcheada actual.

## 2025-10-30

### Añadido: mejora integral de los agentes de IA de Module06
- **Integración con Microsoft Agent Framework** (`Module06/01.IntroduceAgent.md`):
  - Sección completa sobre Microsoft Agent Framework para el desarrollo de agentes listos para producción
  - Patrones detallados de integración con Foundry Local para la implementación en el edge
  - Ejemplos de orquestación multiagente con modelos SLM especializados
  - Patrones de implementación empresarial con gestión y supervisión de recursos
  - Funciones de seguridad y cumplimiento para sistemas de agentes en el edge
  - Ejemplos de implementación en el mundo real (comercio minorista, atención médica, servicio al cliente)

- **Estrategias de implementación de SLM en producción**:
  - **Foundry Local**: Documentación completa del runtime de IA edge de nivel empresarial, con instalación, configuración y patrones de producción
  - **Ollama**: Implementación mejorada con enfoque en la comunidad, supervisión integral y gestión de modelos
  - **VLLM**: Motor de inferencia de alto rendimiento con técnicas avanzadas de optimización y funciones empresariales
  - Listas de comprobación de implementación en producción y tablas comparativas para las tres plataformas

- **Mejora de los marcos SLM optimizados para edge**:
  - **ONNX Runtime**: Nueva sección integral para la implementación multiplataforma de agentes SLM
  - Patrones de implementación universales en Windows, Linux, macOS, iOS y Android
  - Opciones de aceleración de hardware (CPU, GPU, NPU) con detección automática
  - Funciones listas para producción y optimizaciones específicas para agentes
  - Ejemplos completos de implementación con integración de Microsoft Agent Framework

- **Referencias y lecturas adicionales**:
  - Biblioteca integral de recursos con más de 100 fuentes autorizadas
  - Artículos de investigación fundamentales sobre agentes de IA y modelos de lenguaje pequeños
  - Documentación oficial de los principales marcos y herramientas
  - Informes del sector, análisis de mercado y evaluaciones comparativas técnicas
  - Recursos educativos, conferencias y foros de la comunidad
  - Estándares, especificaciones y marcos de cumplimiento

### Cambiado: modernización del contenido de Module06
- **Objetivos de aprendizaje mejorados**: Se añadieron competencias en Microsoft Agent Framework y capacidades de implementación en el edge
- **Enfoque en producción**: Se pasó de conceptos teóricos a indicaciones listas para la implementación, con ejemplos de producción
- **Ejemplos de código**: Se actualizaron todos los ejemplos para usar patrones modernos del SDK y prácticas recomendadas
- **Patrones de arquitectura**: Se añadieron arquitecturas jerárquicas de agentes y coordinación entre edge y nube
- **Optimización del rendimiento**: Se mejoró con recomendaciones de gestión de recursos y escalado automático

### Documentación: mejora de la estructura de Module06
- **Cobertura integral de Agent Framework**: Desde conceptos básicos hasta la implementación empresarial
- **Estrategias de implementación en producción**: Guías completas para Foundry Local, Ollama y VLLM
- **Optimización multiplataforma**: Se añadió ONNX Runtime para una implementación universal
- **Biblioteca de recursos**: Referencias exhaustivas para continuar aprendiendo e implementando

### Añadido: protocolo de contexto de modelos de Module06 (MCP) Actualización de la documentación
- **Modernización de la introducción a MCP** (`Module06/03.IntroduceMCP.md`):
  - Actualizada con las especificaciones más recientes de MCP de modelcontextprotocol.io (versión del 2025-06-18)
  - Se añadió la analogía oficial de USB-C para las conexiones estandarizadas de aplicaciones de IA
  - Se actualizó la sección de arquitectura con el diseño oficial de dos capas (Capa de datos + capa de transporte)
  - Se mejoró la documentación de las primitivas principales con las primitivas del servidor (Herramientas, recursos, indicaciones) y las primitivas del cliente (Muestreo, elicitación, registro)

- **Referencias y recursos exhaustivos sobre MCP**:
  - Se añadió **MCP para principiantes** enlace (https://aka.ms/mcp-for-beginners) 
  - Documentación y especificaciones oficiales de MCP (modelcontextprotocol.io)
  - Recursos de desarrollo, incluidos MCP Inspector e implementaciones de referencia
  - Estándares técnicos (JSON-RPC 2.0, JSON Schema, OpenAPI, Server-Sent Events)


### Añadido: integración de Qualcomm QNN en Module04
- **Nueva sección 7: conjunto de optimización Qualcomm QNN** (`Module04/05.QualcommQNN.md`):
  - Guía integral de más de 400 líneas sobre el marco unificado de inferencia de IA de Qualcomm
  - Cobertura detallada de la computación heterogénea (NPU Hexagon, GPU Adreno, CPU Kryo)
  - Optimización con reconocimiento del hardware para plataformas Snapdragon, con distribución inteligente de cargas de trabajo
  - Técnicas avanzadas de cuantización (INT8, INT16, precisión mixta) para implementación móvil
  - Optimización de inferencia eficiente en consumo para dispositivos con batería y aplicaciones en tiempo real
  - Guía completa de instalación con configuración del QNN SDK y del entorno
  - Ejemplos prácticos: conversión de PyTorch a QNN, optimización con varios backends y generación de binarios de contexto
  - Patrones de uso avanzados: configuración de backend personalizado, cuantización dinámica y análisis del rendimiento
  - Sección integral de solución de problemas y recursos de la comunidad

- **Estructura mejorada de Module04**:
  - Se actualizó README.md para incluir 7 secciones progresivas (antes eran 6)
  - Se añadió Qualcomm QNN a la tabla de pruebas de rendimiento (Mejora de velocidad de 5 a 15 veces, reducción de memoria del 50 al 80 %)
  - Resultados de aprendizaje integrales para la implementación de IA móvil y la optimización del consumo

### Cambiado: actualizaciones de la documentación de Module04
- **Mejora de la documentación de Microsoft Olive** (`Module04/03.MicrosoftOlive.md`):
  - Se añadió la sección integral «Repositorio de recetas de Olive», con más de 100 recetas de optimización predefinidas
  - Cobertura detallada de las familias de modelos compatibles (Phi, Llama, Qwen, Gemma, Mistral, DeepSeek)
  - Ejemplos prácticos para personalizar recetas y contribuir a la comunidad
  - Mejorada con evaluaciones comparativas de rendimiento y guía de integración

- **Reordenación de las secciones de Module04**:
  - Apple MLX se trasladó a la sección 5 (antes era la sección 6)
  - La síntesis del flujo de trabajo se trasladó a la sección 6 (antes era la sección 7)  
  - Qualcomm QNN se ubicó en la sección 7 (enfoque móvil/especializado en edge)
  - Se actualizaron todas las referencias a archivos y los enlaces de navegación correspondientes

### Corregido: validación de los ejemplos del Workshop
- **chat_bootstrapvalidación y reparación de .py**:
  - Se corrigió una instrucción de importación dañada (`util.util.workshop_utils` → `util.workshop_utils`)
  - Se creó el archivo faltante `__init__.py` en el paquete util para resolver correctamente los módulos de Python
  - Se instalaron las dependencias necesarias (openai, foundry-local-sdk) en el entorno conda
  - Se validó correctamente la ejecución del ejemplo con indicaciones predeterminadas y personalizadas
  - Se confirmó la integración con el servicio Foundry Local y la carga de modelos (phi-4-mini con optimización CUDA)

### Documentación: actualizaciones integrales de la guía
- **Reestructuración completa de README.md de Module04**:
  - Se añadió Qualcomm QNN como marco de optimización principal junto con OpenVINO, Olive y MLX
  - Se actualizaron los resultados de aprendizaje del capítulo para incluir la implementación de IA móvil y la optimización del consumo
  - Se mejoró la tabla comparativa del rendimiento con métricas de QNN y casos de uso móvil/y de edge
  - Se mantuvo una progresión lógica desde las soluciones empresariales hasta las optimizaciones específicas de plataforma

- **Referencias cruzadas y navegación**:
  - Se actualizaron todos los enlaces internos y las referencias a archivos para reflejar la nueva numeración de secciones
  - Se mejoró la descripción de la síntesis del flujo de trabajo para incluir entornos móviles, de escritorio y en la nube
  - Se añadieron enlaces integrales a recursos del ecosistema de desarrolladores de Qualcomm

## 2025-10-08

### Añadido: actualización integral del Workshop
- **Reescritura completa de README.md del Workshop**:
  - Se añadió una introducción integral que explica el valor de Edge AI (privacidad, rendimiento, costo)
  - Se crearon 6 objetivos de aprendizaje principales con competencias detalladas
  - Se añadió una tabla de resultados de aprendizaje con entregables y matriz de competencias
  - Se incluyó una sección de habilidades para impulsar la carrera profesional y la relevancia en el sector
  - Se añadió una guía de inicio rápido con requisitos previos y configuración en 3 pasos
  - Se crearon tablas de recursos para los ejemplos de Python (8 archivos con tiempos de ejecución)
  - Se añadió una tabla de cuadernos de Jupyter (8 cuadernos con niveles de dificultad)
  - Se creó una tabla de documentación (7 documentos clave con indicaciones sobre cuándo usarlos)
  - Se añadieron recomendaciones de itinerarios de aprendizaje para distintos niveles de experiencia

- **Infraestructura de validación y pruebas del Workshop**:
  - Se creó `scripts/validate_samples.py` : herramienta integral de validación de sintaxis, importaciones y prácticas recomendadas
  - Se creó `scripts/test_samples.py` : ejecutor de pruebas rápidas para todos los ejemplos de Python
  - Se añadió documentación de validación a `scripts/README.md`

- **Documentación integral**:
  - Se creó `SAMPLES_UPDATE_SUMMARY.md` : guía detallada de más de 400 líneas que cubre todas las mejoras
  - Se creó `UPDATE_COMPLETE.md` : resumen ejecutivo de la finalización de la actualización
  - Se creó `QUICK_REFERENCE.md` : tarjeta de referencia rápida para Workshop

### Cambiado: modernización de los ejemplos de Python del Workshop
- **Se actualizaron los 8 ejemplos de Python con prácticas recomendadas**:
  - Se mejoró el manejo de errores con bloques try-except en todas las operaciones de E/S/de E/S
  - Se añadieron anotaciones de tipos y docstrings completos
  - Se implementó un patrón coherente de [INFO]/[ERROR]/[RESULT] registro
  - Se protegieron las importaciones opcionales con indicaciones de instalación
  - Se mejoró la información proporcionada al usuario en todos los ejemplos

- **session01/chat_bootstrap.py**:
  - Se mejoró la inicialización del cliente con mensajes de error completos
  - Se mejoró el manejo de errores de transmisión con validación de fragmentos
  - Se añadió un mejor manejo de excepciones cuando el servicio no está disponible

- **session02/rag_pipeline.py**:
  - Se añadieron protecciones de importación para sentence-transformers con indicaciones de instalación
  - Se mejoró el manejo de errores en las operaciones de incrustación y generación
  - Se mejoró el formato de salida con resultados estructurados

- **session02/rag_eval_ragas.py**:
  - Se protegieron las importaciones opcionales (ragas, datasets) con mensajes de error fáciles de entender
  - Se añadió manejo de errores para las métricas de evaluación
  - Se mejoró el formato de salida de los resultados de evaluación

- **session03/benchmark_oss_models.py**:
  - Se implementó una degradación gradual (continúa cuando hay fallos en los modelos)
  - Se añadieron informes detallados de progreso y manejo de errores para cada modelo
  - Se mejoró el cálculo de estadísticas con recuperación integral ante errores

- **session04/model_compare.py**:
  - Se añadieron anotaciones de tipos (Tipos de retorno Tuple)
  - Se mejoró el formato de salida con resultados JSON estructurados
  - Se implementó manejo de errores y recuperación para cada modelo

- **session05/agents_orchestrator.py**:
  - Se mejoró Agent.act() con docstrings completos
  - Se añadió manejo de errores al pipeline con registro etapa por etapa
  - Se mejoraron la gestión de memoria y el seguimiento del estado

- **session06/models_router.py**:
  - Se mejoró la documentación de funciones de todos los componentes de enrutamiento
  - Se añadió registro detallado en la función() route
  - Se mejoraron los resultados de las pruebas con resultados estructurados

- **session06/models_pipeline.py**:
  - Se añadió manejo de errores a la función auxiliar de chat() helper
  - Se mejoró el pipeline() con registro de etapas e informes de progreso
  - Se mejoró main() con recuperación integral ante errores

### Documentación: mejora de la documentación del Workshop
- Se actualizó el README.md principal con una sección sobre Workshop que destaca el itinerario de aprendizaje práctico
- Se mejoró STUDY_GUIDE.md con una sección integral sobre Workshop que incluye:
  - Objetivos de aprendizaje y áreas de estudio
  - Preguntas de autoevaluación
  - Ejercicios prácticos con estimaciones de tiempo
  - Distribución del tiempo para el estudio intensivo y a tiempo parcial
  - Se añadió Workshop a la plantilla de seguimiento del progreso
- Se actualizó la guía de distribución del tiempo: de 20 a 30 horas (incluido Workshop)
- Se añadieron descripciones de los ejemplos de Workshop y resultados de aprendizaje al README

### Corregido
- Se resolvieron los patrones incoherentes de manejo de errores en los ejemplos de Workshop
- Se corrigieron los errores de importación de dependencias opcionales con las protecciones adecuadas
- Se corrigieron las anotaciones de tipos faltantes en funciones críticas
- Se resolvió la falta de información al usuario en situaciones de error
- Se corrigieron los problemas de validación con una infraestructura de pruebas integral

---

## 2025-09-23

### Cambios: modernización importante del módulo 08
- **Alineación integral con los patrones del repositorio Microsoft Foundry-Local**
  - Se actualizaron todos los ejemplos de código para usar `FoundryLocalManager` integración moderna con el SDK de OpenAI
  - Se reemplazaron las llamadas manuales obsoletas `requests` por el uso adecuado del SDK
  - Se alinearon los patrones de implementación con la documentación y los ejemplos oficiales de Microsoft

- **Modernización de 05.AIPoweredAgents.md**:
  - Se actualizó la orquestación multiagente para usar patrones modernos del SDK
  - Se mejoró la implementación del coordinador con funciones avanzadas (bucles de retroalimentación, supervisión del rendimiento)
  - Se añadió un manejo integral de errores y comprobaciones del estado del servicio
  - Se integraron referencias adecuadas a los ejemplos locales (`samples/05/multi_agent_orchestration.ipynb`)
  - Se actualizaron los ejemplos de llamadas a funciones para usar el parámetro moderno `tools` en lugar del parámetro obsoleto `functions`
  - Se añadieron patrones listos para producción con supervisión y seguimiento de estadísticas

- **Reescritura completa de 06.ModelsAsTools.md**:
  - Se reemplazó el registro básico de herramientas por una implementación inteligente de enrutador de modelos
  - Se añadió la selección de modelos basada en palabras clave para distintos tipos de tareas (general, razonamiento, código, creatividad)
  - Se integró una configuración basada en el entorno con asignación flexible de modelos
  - Se mejoró con supervisión integral del estado del servicio y manejo de errores
  - Se añadieron patrones de implementación en producción con supervisión de solicitudes y seguimiento del rendimiento
  - Se alineó con la implementación local en `samples/06/router.py` y `samples/06/model_router.ipynb`

- **Mejoras en la estructura de la documentación**:
  - Se añadieron secciones de resumen que destacan la modernización y la alineación con el SDK
  - Se mejoró con emojis y un formato más claro para facilitar la lectura
  - Se añadieron referencias adecuadas a los archivos de ejemplos locales en toda la documentación
  - Se incluyeron directrices de implementación listas para producción y prácticas recomendadas

### Se añadió
- Secciones de resumen integrales en los archivos del módulo 08 que destacan la integración con el SDK moderno
- Aspectos destacados de la arquitectura que muestran funciones avanzadas (sistemas multiagente, enrutamiento inteligente)
- Referencias directas a implementaciones de ejemplo locales para facilitar la práctica
- Directrices de implementación en producción con patrones de supervisión y manejo de errores
- Ejemplos interactivos de cuadernos de Jupyter con funciones avanzadas y pruebas de rendimiento

### Se corrigieron
- las discrepancias entre la documentación y las implementaciones reales de los ejemplos
- los patrones obsoletos de uso del SDK en todo el módulo 08
- las referencias faltantes a la amplia biblioteca local de ejemplos
- los enfoques de implementación incoherentes entre distintas secciones

---

## 2025-09-18

### Se añadió
- Módulo 08: Microsoft Foundry Local: kit de herramientas completo para desarrolladores
  - Seis sesiones: configuración, integración con Azure AI Foundry, modelos de código abierto, demostraciones de vanguardia, agentes y modelos como herramientas
  - Ejemplos ejecutables en `Module08/samples/01`–`06` con instrucciones para Windows cmd
    - `01` Chat rápido mediante REST (`chat_quickstart.py`)
    - `02` Inicio rápido del SDK con OpenAI/Compatibilidad con Foundry Local y Azure OpenAI (`sdk_quickstart.py`)
    - `03` Enumeración y pruebas de rendimiento mediante CLI (`list_and_bench.cmd`)
    - `04` Demostración de Chainlit (`app.py`)
    - `05` Orquestación multiagente (`python -m samples.05.agents.coordinator`)
    - `06` Enrutador de modelos como herramientas (`router.py`)
- Compatibilidad con Azure OpenAI en el ejemplo del SDK de la sesión 2, con configuración de variables de entorno
- `.vscode/settings.json` para apuntar a `Module08/.venv` y mejorar la resolución del análisis de Python
- `.env` con `PYTHONPATH` sugerencia para VS Code/compatibilidad con Pylance

### Se cambió
- El modelo predeterminado se actualizó a `phi-4-mini` en toda la documentación y los ejemplos del módulo 08; se eliminaron las menciones restantes de `phi-3.5` en el módulo 08
- Mejoras del enrutador: (`Module08/samples/06/router.py`) mejoras:
  - Detección de puntos de conexión mediante `foundry service status` con análisis mediante expresiones regulares
  - `/v1/models` comprobación del estado al iniciar
  - Registro de modelos configurable mediante variables de entorno (`GENERAL_MODEL`, `REASONING_MODEL`, `CODE_MODEL`, `TOOL_REGISTRY` JSON)
- Requisitos actualizados: `Module08/requirements.txt` ahora incluye `openai` (junto con `requests`, `chainlit`)
- Se aclararon las instrucciones del ejemplo de Chainlit y se añadió información para solucionar problemas; resolución de importaciones mediante la configuración del espacio de trabajo

### Se corrigió
- Se resolvieron problemas de importación:
  - El enrutador ya no depende de un módulo `utils` inexistente; las funciones están integradas
  - El coordinador usa una importación relativa (`from .specialists import ...`) y se invoca mediante la ruta del módulo
  - VS Code/Configuración de Pylance para resolver `chainlit` e importaciones de paquetes
- Se corrigió un error tipográfico menor en `STUDY_GUIDE.md` y se añadió cobertura del módulo 08

### Se eliminó
- Se eliminó el elemento sin uso `Module08/infra/obs.py` y se quitó el directorio vacío `infra/` ; los patrones de observabilidad se conservaron como opcionales en la documentación

### Se movió
- Se consolidaron las demostraciones del módulo 08 en `Module08/samples` con carpetas numeradas por sesión
  - Se movió la aplicación de Chainlit a `samples/04`
  - Se movieron los agentes a `samples/05` y se añadieron archivos `__init__.py` para resolver los paquetes

### Documentación
- Se ampliaron los documentos de las sesiones del módulo 08 y todos los archivos README de los ejemplos con referencias a Microsoft Learn y a proveedores confiables
- `Module08/README.md` se actualizó con el resumen de ejemplos, la configuración del enrutador y sugerencias de validación
- `Module07/README.md` Se validó la sección de Windows Foundry Local con la documentación de Learn
- `STUDY_GUIDE.md` actualizado:
  - Se añadió el módulo 08 a la descripción general, los cronogramas y el seguimiento del progreso
  - Se añadió una sección integral de referencias (Foundry Local, Azure AI, Olive, ONNX Runtime, OpenVINO, MLX, Llama.cpp, vLLM, Ollama, AI Toolkit, Windows ML)

---

## Histórico (resumen)
- Se establecieron la arquitectura y los módulos del curso (Módulos 01–07)
- Modernización iterativa del contenido, estandarización del formato y adición de estudios de caso
- Se amplió la cobertura de los marcos de optimización (Llama.cpp, Olive, OpenVINO, Apple MLX)

## Sin publicar / Pendientes (propuestas)
- Pruebas de humo opcionales por ejemplo para validar la disponibilidad de Foundry Local
- Revisar las traducciones para armonizar las referencias a modelos (por ejemplo, `phi-4-mini`) cuando corresponda
- Añadir una configuración mínima de pyright si los equipos prefieren aplicar el modo estricto en todo el espacio de trabajo

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->