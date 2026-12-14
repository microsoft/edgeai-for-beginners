# Kit de herramientas de IA para Visual Studio Code: guía de desarrollo de IA en el edge

## Introducción

Te damos la bienvenida a esta guía completa sobre el uso de AI Toolkit para Visual Studio Code en el desarrollo de IA en el edge. A medida que la inteligencia artificial pasa de la computación en la nube centralizada a los dispositivos edge distribuidos, los desarrolladores necesitan herramientas integradas y potentes que puedan abordar los desafíos particulares de la implementación en el edge, desde las limitaciones de recursos hasta los requisitos de funcionamiento sin conexión.

AI Toolkit para Visual Studio Code cierra esta brecha al proporcionar un entorno de desarrollo completo, diseñado específicamente para crear, probar y optimizar aplicaciones de IA que se ejecutan de manera eficiente en dispositivos edge. Tanto si desarrollas para sensores IoT, dispositivos móviles, sistemas integrados o servidores edge, este conjunto de herramientas agiliza todo el flujo de trabajo de desarrollo dentro del conocido entorno de VS Code.

Esta guía te presentará los conceptos esenciales, las herramientas y las prácticas recomendadas para aprovechar AI Toolkit en tus proyectos de IA en el edge, desde la selección inicial del modelo hasta la implementación en producción.

## Descripción general

AI Toolkit para Visual Studio Code es una potente extensión que agiliza el desarrollo de agentes y la creación de aplicaciones de IA. El conjunto de herramientas ofrece capacidades integrales para explorar, evaluar e implementar modelos de IA de proveedores como Microsoft Foundry Models, Anthropic, OpenAI y Google, además de permitir la ejecución de modelos locales mediante ONNX y Ollama.

Lo que distingue a AI Toolkit es su enfoque integral de todo el ciclo de vida del desarrollo de IA. A diferencia de las herramientas tradicionales de desarrollo de IA, que se centran en aspectos aislados, AI Toolkit proporciona un entorno integrado que abarca el descubrimiento de modelos, la experimentación, el desarrollo de agentes, la evaluación y la implementación, todo dentro del conocido entorno de VS Code.

La plataforma está diseñada específicamente para la creación rápida de prototipos y la implementación en producción, con funciones como la generación de indicaciones, los inicios rápidos, las integraciones fluidas de herramientas MCP (Protocolo de contexto del modelo) y amplias capacidades de evaluación. Para el desarrollo de IA en el edge, esto significa que puedes desarrollar, probar y optimizar aplicaciones de IA de forma eficiente para escenarios de implementación en el edge, manteniendo todo el flujo de trabajo de desarrollo en VS Code.

## Objetivos de aprendizaje

Al finalizar esta guía, podrás:

### Competencias básicas
- **Instalar y configurar** AI Toolkit para Visual Studio Code en flujos de trabajo de desarrollo de IA en el edge
- **Explorar y utilizar** la interfaz de AI Toolkit, incluidos Model Catalog, Playground y Agent Builder
- **Seleccionar y evaluar** modelos de IA adecuados para su implementación en el edge, según el rendimiento y las limitaciones de recursos
- **Convertir y optimizar** modelos con el formato ONNX y técnicas de cuantización para dispositivos edge

### Habilidades de desarrollo de IA en el edge
- **Diseñar e implementar** aplicaciones de IA en el edge mediante el entorno de desarrollo integrado
- **Realizar pruebas de modelos** en condiciones similares a las del edge, mediante inferencia local y supervisión de recursos
- **Crear y personalizar** agentes de IA optimizados para escenarios de implementación en el edge
- **Evaluar el rendimiento de los modelos** con métricas relevantes para la computación en el edge (latencia, uso de memoria, precisión)

### Optimización e implementación
- **Aplicar cuantización y poda** para reducir el tamaño de los modelos y mantener un rendimiento aceptable
- **Optimizar modelos** para plataformas de hardware edge específicas, incluida la aceleración de CPU, GPU y NPU
- **Implementar prácticas recomendadas** para el desarrollo de IA en el edge, incluida la gestión de recursos y las estrategias alternativas
- **Preparar modelos y aplicaciones** para su implementación en producción en dispositivos edge

### Conceptos avanzados de IA en el edge
- **Integrar marcos de trabajo de IA en el edge** como ONNX Runtime, Windows ML y TensorFlow Lite
- **Implementar arquitecturas multimodelo** y escenarios de aprendizaje federado para entornos edge
- **Solucionar problemas habituales de IA en el edge** como las limitaciones de memoria, la velocidad de inferencia y la compatibilidad del hardware
- **Diseñar estrategias de supervisión y registro** para aplicaciones de IA en el edge en producción

### Aplicación práctica
- **Crear soluciones integrales de IA en el edge** desde la selección del modelo hasta la implementación
- **Demostrar dominio** de los flujos de trabajo de desarrollo específicos del edge y las técnicas de optimización
- **Aplicar los conceptos aprendidos** a casos de uso de IA en el edge del mundo real, incluidos IoT, aplicaciones móviles e integradas
- **Evaluar y comparar** distintas estrategias de implementación de IA en el edge y sus ventajas y desventajas

## Características clave para el desarrollo de IA en el edge

### 1. Catálogo y descubrimiento de modelos
- **Compatibilidad con varios proveedores**: Explora y accede a modelos de IA de Microsoft Foundry Models, Anthropic, OpenAI, Google y otros proveedores
- **Integración de modelos locales**: Descubre fácilmente modelos ONNX y Ollama para su implementación en el edge
- **Microsoft Foundry Models**: Conéctate a modelos implementados mediante un punto de conexión de proyecto de Foundry y una clave de API o la autenticación de Microsoft Entra
- **Comparación de modelos**: Compara modelos en paralelo para encontrar el equilibrio óptimo ante las limitaciones de los dispositivos edge

### 2. Entorno interactivo de pruebas
- **Entorno de pruebas interactivo**: Experimenta rápidamente con las capacidades de los modelos en un entorno controlado
- **Compatibilidad multimodal**: Prueba con imágenes, texto y otros tipos de entrada habituales en escenarios edge
- **Experimentación en tiempo real**: Obtén comentarios inmediatos sobre las respuestas y el rendimiento de los modelos
- **Optimización de parámetros**: Ajusta los parámetros de los modelos a los requisitos de implementación en el edge

### 3. Creador de (agentes) de indicaciones
- **Generación en lenguaje natural**: Genera indicaciones iniciales a partir de descripciones en lenguaje natural
- **Refinamiento iterativo**: Mejora las indicaciones según las respuestas y el rendimiento de los modelos
- **Descomposición de tareas**: Desglosa tareas complejas mediante cadenas de indicaciones y resultados estructurados
- **Compatibilidad con variables**: Usa variables en las indicaciones para que los agentes se comporten dinámicamente
- **Generación de código para producción**: Genera código listo para producción a fin de desarrollar aplicaciones rápidamente

### 4. Ejecución por lotes y evaluación
- **Pruebas con varios modelos**: Ejecuta varias indicaciones simultáneamente en los modelos seleccionados
- **Pruebas eficientes a escala**: Prueba de manera eficiente distintas entradas y configuraciones
- **Casos de prueba personalizados**: Ejecuta agentes con casos de prueba para validar su funcionalidad
- **Comparación del rendimiento**: Compara resultados entre distintos modelos y configuraciones

### 5. Evaluación de modelos con conjuntos de datos
- **Métricas estándar**: Prueba modelos de IA con evaluadores integrados (puntuación F1, relevancia, similitud, coherencia)
- **Evaluadores personalizados**: Crea tus propias métricas de evaluación para casos de uso específicos
- **Integración de conjuntos de datos**: Prueba modelos con conjuntos de datos completos
- **Medición del rendimiento**: Cuantifica el rendimiento de los modelos para tomar decisiones de implementación en el edge

### 6. Capacidades de ajuste fino
- **Personalización de modelos**: Personaliza modelos para casos de uso y ámbitos específicos
- **Adaptación especializada**: Adapta modelos a ámbitos y requisitos especializados
- **Optimización para el edge**: Ajusta modelos específicamente para las limitaciones de la implementación en el edge
- **Entrenamiento específico del ámbito**: Crea modelos adaptados a casos de uso específicos del edge

### 7. Integración de herramientas MCP
- **Conectividad con herramientas externas**: Conecta agentes a herramientas externas mediante servidores del Protocolo de contexto del modelo
- **Acciones del mundo real**: Permite que los agentes consulten bases de datos, accedan a API o ejecuten lógica personalizada
- **Servidores MCP existentes**: Usa herramientas mediante protocolos (stdio) o HTTP (de eventos enviados por el servidor) existentes
- **Desarrollo de MCP personalizado**: Crea y genera la estructura de nuevos servidores MCP, con pruebas en Agent Builder

### 8. Desarrollo y pruebas de agentes
- **Compatibilidad con llamadas a funciones**: Permite que los agentes invoquen funciones externas dinámicamente
- **Pruebas de integración en tiempo real**: Prueba integraciones mediante ejecuciones en tiempo real y uso de herramientas
- **Control de versiones de agentes**: Control de versiones para agentes, con capacidades para comparar los resultados de evaluación
- **Depuración y seguimiento**: Capacidades locales de seguimiento y depuración para el desarrollo de agentes

## Flujo de trabajo de desarrollo de IA en el edge

### Fase 1: Descubrimiento y selección de modelos
1. **Explorar el catálogo de modelos**: Usa el catálogo de modelos para encontrar modelos adecuados para su implementación en el edge
2. **Comparar el rendimiento**: Evalúa los modelos según su tamaño, precisión y velocidad de inferencia
3. **Probar localmente**: Usa modelos de Ollama u ONNX para hacer pruebas locales antes de implementarlos en el edge
4. **Evaluar los requisitos de recursos**: Determina las necesidades de memoria y capacidad de cómputo de los dispositivos edge de destino

### Fase 2: Optimización de modelos
1. **Convertir a ONNX**: Convierte los modelos seleccionados al formato ONNX para que sean compatibles con el edge
2. **Aplicar cuantización**: Reduce el tamaño del modelo mediante cuantización INT8 o INT4
3. **Optimización del hardware**: Optimiza para el hardware edge de destino (ARM, x86, aceleradores especializados)
4. **Validación del rendimiento**: Valida que los modelos optimizados mantengan una precisión aceptable

### Fase 3: Desarrollo de aplicaciones
1. **Diseño de agentes**: Usa Agent Builder para crear agentes de IA optimizados para el edge
2. **Ingeniería de indicaciones**: Desarrolla indicaciones que funcionen eficazmente con modelos edge más pequeños
3. **Pruebas de integración**: Prueba los agentes en condiciones edge simuladas
4. **Generación de código**: Genera código de producción optimizado para la implementación en el edge

### Fase 4: Evaluación y pruebas
1. **Evaluación por lotes**: Prueba varias configuraciones para encontrar los ajustes óptimos para el edge
2. **Análisis del rendimiento**: Analiza la velocidad de inferencia, el uso de memoria y la precisión
3. **Simulación del edge**: Prueba en condiciones similares al entorno de implementación edge de destino
4. **Pruebas de esfuerzo**: Evalúa el rendimiento bajo distintas condiciones de carga

### Fase 5: Preparación de la implementación
1. **Optimización final**: Aplica las optimizaciones finales según los resultados de las pruebas
2. **Empaquetado para la implementación**: Empaqueta los modelos y el código para su implementación en el edge
3. **Documentación**: Documenta los requisitos y la configuración de implementación
4. **Configuración de la supervisión**: Prepara la supervisión y el registro para la implementación en el edge

## Público objetivo del desarrollo de IA en el edge

### Desarrolladores de IA en el edge
- Desarrolladores de aplicaciones que crean dispositivos edge con IA y soluciones IoT
- Desarrolladores de sistemas integrados que incorporan capacidades de IA en dispositivos con recursos limitados
- Desarrolladores móviles que crean aplicaciones de IA en el dispositivo para teléfonos inteligentes y tabletas

### Ingenieros de IA en el edge
- Ingenieros de IA que optimizan modelos para su implementación en el edge y gestionan canalizaciones de inferencia
- Ingenieros de DevOps que implementan y administran modelos de IA en infraestructuras edge distribuidas
- Ingenieros de rendimiento que optimizan cargas de trabajo de IA para las limitaciones del hardware edge

### Investigadores y educadores
- Investigadores de IA que desarrollan modelos y algoritmos eficientes para la computación en el edge
- Educadores que enseñan conceptos de IA en el edge y demuestran técnicas de optimización
- Estudiantes que aprenden sobre los desafíos y las soluciones de la implementación de IA en el edge

## Casos de uso de IA en el edge

### Dispositivos IoT inteligentes
- **Reconocimiento de imágenes en tiempo real**: Implementa modelos de visión artificial en cámaras y sensores IoT
- **Procesamiento de voz**: Implementa reconocimiento de voz y procesamiento del lenguaje natural en altavoces inteligentes
- **Mantenimiento predictivo**: Ejecuta modelos de detección de anomalías en dispositivos industriales edge
- **Supervisión ambiental**: Implementa modelos de análisis de datos de sensores para aplicaciones ambientales

### Aplicaciones móviles e integradas
- **Traducción en el dispositivo**: Implementa modelos de traducción de idiomas que funcionen sin conexión
- **Realidad aumentada**: Implementa reconocimiento y seguimiento de objetos en tiempo real para aplicaciones de RA
- **Supervisión de la salud**: Ejecuta modelos de análisis de salud en dispositivos ponibles y equipos médicos
- **Sistemas autónomos**: Implementa modelos de toma de decisiones para drones, robots y vehículos

### Infraestructura de computación en el edge
- **Centros de datos edge**: Implementa modelos de IA en centros de datos edge para aplicaciones de baja latencia
- **Integración con CDN**: Integra capacidades de procesamiento de IA en redes de distribución de contenido
- **Edge 5G**: Aprovecha la computación edge 5G para aplicaciones basadas en IA
- **Computación fog**: Implementa procesamiento de IA en entornos de computación fog

## Instalación y configuración

### Instalación de la extensión
Instala la extensión AI Toolkit directamente desde Visual Studio Code Marketplace:

**ID de extensión**: `ms-windows-ai-studio.windows-ai-studio`

**Métodos de instalación**:
1. **Visual Studio Code Marketplace**: Busca "AI Toolkit" en la vista Extensiones
2. **Línea de comandos**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Instalación directa**: Descarga desde [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Requisitos previos para el desarrollo de IA en el edge
- **Visual Studio Code**: Se recomienda la versión más reciente
- **Entorno de Python**: Python 3.8 o posterior con las bibliotecas de IA necesarias
- **ONNX Runtime** (Opcional): para inferencia de modelos ONNX
- **Ollama** (Opcional): para servir modelos localmente
- **Herramientas de aceleración de hardware**: CUDA, OpenVINO o aceleradores específicos de la plataforma

### Configuración inicial
1. **Activación de la extensión**: Abre VS Code y comprueba que AI Toolkit aparezca en la barra de actividades
2. **Configuración del proveedor de modelos**: Configura el acceso a Microsoft Foundry Models, OpenAI, Anthropic u otros proveedores de modelos
3. **Entorno local**: Configura el entorno de Python e instala los paquetes necesarios
4. **Aceleración de hardware**: Configura la aceleración de GPU/y NPU, si está disponible
5. **Integración de MCP**: Configura servidores del Protocolo de contexto del modelo si es necesario

### Lista de comprobación de la configuración inicial
- [ ] Extensión AI Toolkit instalada y activada
- [ ] Catálogo de modelos accesible y modelos localizables
- [ ] Playground listo para probar modelos
- [ ] Agent Builder accesible para desarrollar indicaciones
- [ ] Entorno de desarrollo local configurado
- [ ] Aceleración de hardware (si está disponible,) configurada correctamente

## Primeros pasos con AI Toolkit

### Guía de inicio rápido

Microsoft Foundry Models es la opción recomendada de modelos en la nube para esta guía. GitHub Models se retiró el 30 de julio de 2026, por lo que su Playground, catálogo y API de inferencia ya no están disponibles. En su lugar, usa el punto de conexión del proyecto de Foundry y una clave de API o la autenticación de Microsoft Entra.

1. **Instalación**: Sigue la [guía de instalación](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) para configurar AI Toolkit en tu dispositivo
2. **Descubrimiento de modelos**: En la vista de árbol de la extensión, selecciona **CATÁLOGO > Modelos** para explorar los modelos disponibles
3. **Conectarse a Foundry**: En la vista Chat, selecciona **Administrar modelos de lenguaje**, elige **Agregar modelos** > **Azure**, y proporciona el punto de conexión del proyecto de Foundry y la clave de API, tal como se describe en la guía de migración.
4. **Pruebas en Playground**: En cualquier tarjeta de modelo, selecciona **Probar en Playground** para empezar a experimentar con las capacidades del modelo

El punto de conexión del proyecto de Foundry y el punto de conexión del recurso compatible con OpenAI son URL distintas. Un punto de conexión de proyecto tiene el formato `https://<resource>.services.ai.azure.com/api/projects/<project>` y se usa con el SDK del proyecto de Foundry. En cambio, el SDK de OpenAI se conecta a `https://<resource>.openai.azure.com/openai/v1/`.

Por ejemplo, el SDK del proyecto de Foundry puede usar la autenticación de Microsoft Entra:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Para las aplicaciones que usan directamente el SDK de OpenAI, establece `model` en el nombre de implementación. Establece `AZURE_INFERENCE_CREDENTIAL` en la clave de API de Foundry, o usa en su lugar un proveedor de tokens de Microsoft Entra.

**Política de revisión de implementaciones:** Esta revisión requiere un margen de tiempo de al menos ocho meses a partir del 12 de diciembre de 2026. Implementa únicamente un modelo de Microsoft Foundry con disponibilidad general (GA) exacta/versión/oferta/región cuando la evidencia oficial del ciclo de vida indique que no se retirará antes del 12 de agosto de 2027. Consulta el [calendario de retirada de modelos de Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) y la [disponibilidad por región](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Una fecha de retirada posterior a la fecha límite no demuestra que la fecha de obsolescencia sea posterior. Si las fuentes no prueban el margen de tiempo requerido, deja la implementación como marcador de posición y no afirmes que cumple los requisitos.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

Esto conserva el flujo de trabajo habitual del SDK de OpenAI: el punto de conexión del recurso identifica el recurso de Foundry, la variable de entorno proporciona la clave y `model` identifica la implementación. Para obtener información sobre la migración, consulta [Migrar de GitHub Models a Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Comenzar a usar el SDK de Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)y [Migrar al SDK de OpenAI](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Desarrollo de IA perimetral paso a paso

#### Paso 1: exploración y selección de modelos
1. Abre la vista AI Toolkit en la barra de actividades de VS Code
2. Explora el catálogo de modelos para encontrar modelos adecuados para la implementación perimetral
3. Filtra por proveedor (Microsoft Foundry Models, ONNX, Ollama) según tus requisitos perimetrales
4. Usa **Probar en Playground** para probar de inmediato las capacidades del modelo

#### Paso 2: desarrollo de agentes
1. Usa **Prompt (Agent) Builder** para crear agentes de IA optimizados para el perímetro
2. Genera prompts iniciales mediante descripciones en lenguaje natural
3. Itera y perfecciona los prompts en función de las respuestas del modelo
4. Integra herramientas MCP para ampliar las capacidades de los agentes

#### Paso 3: pruebas y evaluación
1. Usa **Ejecución masiva** para probar varios prompts en los modelos seleccionados
2. Ejecuta los agentes con casos de prueba para validar su funcionalidad
3. Evalúa la precisión y el rendimiento con métricas integradas o personalizadas
4. Compara distintos modelos y configuraciones

#### Paso 4: ajuste y optimización
1. Personaliza los modelos para casos de uso perimetrales específicos
2. Aplica ajustes específicos del dominio
3. Optimiza para las limitaciones de la implementación perimetral
4. Crea versiones y compara distintas configuraciones de agentes

#### Paso 5: preparación de la implementación
1. Genera código listo para producción con Agent Builder
2. Configura conexiones con servidores MCP para el uso en producción
3. Prepara paquetes de implementación para dispositivos perimetrales
4. Configura métricas de supervisión y evaluación

## Ejemplos de AI Toolkit 

Prueba nuestros ejemplos
Los [ejemplos de AI Toolkit](https://github.com/Azure-Samples/AI_Toolkit_Samples) están diseñados para ayudar a desarrolladores e investigadores a explorar e implementar soluciones de IA de forma eficaz. 

Nuestros ejemplos incluyen:

Código de ejemplo: ejemplos prediseñados que muestran funcionalidades de IA, como entrenar, implementar o integrar modelos en aplicaciones.
Documentación: guías y tutoriales que ayudan a los usuarios a entender las características de AI Toolkit y a utilizarlas.
Requisitos previos

- Visual Studio Code
- AI Toolkit para Visual Studio Code
- Punto de conexión del proyecto de Microsoft Foundry
- Clave de API de Foundry o autenticación de Microsoft Entra
- Foundry Local

## Procedimientos recomendados para el desarrollo de IA perimetral

### Selección de modelos
- **Limitaciones de tamaño**: Elige modelos que se ajusten a las limitaciones de memoria de los dispositivos de destino
- **Velocidad de inferencia**: Prioriza los modelos con tiempos de inferencia rápidos para aplicaciones en tiempo real
- **Compromisos de precisión**: Equilibra la precisión del modelo con las limitaciones de recursos
- **Compatibilidad de formatos**: Prefiere ONNX o formatos optimizados para hardware en implementaciones perimetrales

### Técnicas de optimización
- **Cuantización**: Usa cuantización INT8 o INT4 para reducir el tamaño del modelo y mejorar la velocidad
- **Poda**: Elimina parámetros innecesarios del modelo para reducir los requisitos computacionales
- **Destilación de conocimiento**: Crea modelos más pequeños que mantengan el rendimiento de los modelos más grandes
- **Aceleración por hardware**: Aprovecha las NPU, las GPU o los aceleradores especializados cuando estén disponibles

### Flujo de trabajo de desarrollo
- **Pruebas iterativas**: Durante el desarrollo, realiza pruebas frecuentes en condiciones similares a las del entorno perimetral
- **Supervisión del rendimiento**: Supervisa continuamente el uso de recursos y la velocidad de inferencia
- **Control de versiones**: Haz un seguimiento de las versiones del modelo y de la configuración de optimización
- **Documentación**: Documenta todas las decisiones de optimización y los compromisos de rendimiento

### Consideraciones de implementación
- **Supervisión de recursos**: Supervisa el uso de memoria, CPU y energía en producción
- **Estrategias de respaldo**: Implementa mecanismos de respaldo para cuando fallen los modelos
- **Mecanismos de actualización**: Planifica las actualizaciones de modelos y la administración de versiones
- **Seguridad**: Implementa medidas de seguridad adecuadas para las aplicaciones de IA perimetral

## Integración con marcos de IA perimetral

### ONNX Runtime
- **Implementación multiplataforma**: Implementa modelos ONNX en distintas plataformas perimetrales
- **Optimización de hardware**: Aprovecha las optimizaciones de ONNX Runtime específicas para el hardware
- **Compatibilidad con dispositivos móviles**: Usa ONNX Runtime Mobile para aplicaciones de teléfonos inteligentes y tabletas
- **Integración con IoT**: Implementa en dispositivos IoT mediante las distribuciones ligeras de ONNX Runtime

### Windows ML
- **Dispositivos Windows**: Optimiza para dispositivos perimetrales y PC basados en Windows
- **Aceleración mediante NPU**: Aprovecha las unidades de procesamiento neuronal en dispositivos Windows
- **DirectML**: Usa DirectML para acelerar la GPU en plataformas Windows
- **Integración con UWP**: Integra con aplicaciones de la Plataforma universal de Windows

### TensorFlow Lite
- **Optimización para dispositivos móviles**: Implementa modelos de TensorFlow Lite en dispositivos móviles e integrados
- **Delegados de hardware**: Usa delegados de hardware especializados para acelerar el procesamiento
- **Microcontroladores**: Implementa en microcontroladores con TensorFlow Lite Micro
- **Compatibilidad multiplataforma**: Implementa en Android, iOS y sistemas Linux integrados

### Azure IoT Edge
- **Híbrido de nube y perímetro**: Combina el entrenamiento en la nube con la inferencia en el perímetro
- **Implementación de módulos**: Implementa modelos de IA como módulos de IoT Edge
- **Administración de dispositivos**: Administra de forma remota los dispositivos perimetrales y las actualizaciones de modelos
- **Telemetría**: Recopila datos de rendimiento y métricas de modelos de las implementaciones perimetrales

## Escenarios avanzados de IA perimetral

### Implementación de varios modelos
- **Conjuntos de modelos**: Implementa varios modelos para mejorar la precisión o la redundancia
- **Pruebas/A/B**: Prueba distintos modelos simultáneamente en dispositivos perimetrales
- **Selección dinámica**: Elige modelos según las condiciones actuales del dispositivo
- **Uso compartido de recursos**: Optimiza el uso de recursos entre varios modelos implementados

### Aprendizaje federado
- **Entrenamiento distribuido**: Entrena modelos en varios dispositivos perimetrales
- **Protección de la privacidad**: Mantén los datos de entrenamiento localmente mientras compartes las mejoras del modelo
- **Aprendizaje colaborativo**: Permite que los dispositivos aprendan de las experiencias colectivas
- **Coordinación entre el perímetro y la nube**: Coordina el aprendizaje entre los dispositivos perimetrales y la infraestructura en la nube

### Procesamiento en tiempo real
- **Procesamiento de flujos**: Procesa flujos continuos de datos en dispositivos perimetrales
- **Inferencia de baja latencia**: Optimiza para reducir al mínimo la latencia de inferencia
- **Procesamiento por lotes**: Procesa lotes de datos de forma eficiente en dispositivos perimetrales
- **Procesamiento adaptable**: Ajusta el procesamiento según las capacidades actuales del dispositivo

## Solución de problemas del desarrollo de IA perimetral

### Problemas comunes
- **Limitaciones de memoria**: El modelo es demasiado grande para la memoria del dispositivo de destino
- **Velocidad de inferencia**: La inferencia del modelo es demasiado lenta para los requisitos en tiempo real
- **Pérdida de precisión**: La optimización reduce la precisión del modelo de forma inaceptable
- **Compatibilidad de hardware**: El modelo no es compatible con el hardware de destino

### Estrategias de depuración
- **Perfilado del rendimiento**: Usa las funciones de seguimiento de AI Toolkit para identificar cuellos de botella
- **Supervisión de recursos**: Supervisa el uso de memoria y CPU durante el desarrollo
- **Pruebas incrementales**: Prueba las optimizaciones de forma incremental para aislar los problemas
- **Simulación de hardware**: Usa herramientas de desarrollo para simular el hardware de destino

### Soluciones de optimización
- **Cuantización adicional**: Aplica técnicas de cuantización más agresivas
- **Arquitectura del modelo**: Considera distintas arquitecturas de modelos optimizadas para el perímetro
- **Optimización del preprocesamiento**: Optimiza el preprocesamiento de datos para las limitaciones del perímetro
- **Optimización de la inferencia**: Usa optimizaciones de inferencia específicas para el hardware

## Recursos y próximos pasos

### Documentación oficial
- [Documentación para desarrolladores de AI Toolkit](https://aka.ms/AIToolkit/doc)
- [Guía de instalación y configuración](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Documentación de aplicaciones inteligentes de VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Migrar de GitHub Models a Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Puntos de conexión de Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Calendario de retirada de modelos de Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Migrar de Azure AI Inference SDK a OpenAI SDK](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Comenzar a usar el SDK de Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Protocolo de contexto de modelos (MCP) Documentación](https://modelcontextprotocol.io/)

### Comunidad y soporte
- [Repositorio de AI Toolkit en GitHub](https://github.com/microsoft/vscode-ai-toolkit)
- [Problemas y solicitudes de características en GitHub](https://aka.ms/AIToolkit/feedback)
- [Comunidad de Discord de Azure AI Foundry](https://aka.ms/azureaifoundry/discord)
- [Marketplace de extensiones de VS Code](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Recursos técnicos
- [Documentación de ONNX Runtime](https://onnxruntime.ai/)
- [Documentación de Ollama](https://ollama.ai/)
- [Documentación de Windows ML](https://docs.microsoft.com/en-us/windows/ai/)
- [Documentación de Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Rutas de aprendizaje
- [Curso sobre fundamentos de IA perimetral](../Module01/README.md)
- [Guía de modelos de lenguaje pequeños](../Module02/README.md)
- [Estrategias de implementación perimetral](../Module03/README.md)
- [Desarrollo de IA perimetral para Windows](./windowdeveloper.md)

### Recursos adicionales
- **Estadísticas del repositorio**: Más de 1,8 mil estrellas, más de 150 bifurcaciones y más de 18 colaboradores
- **Licencia**: Licencia MIT
- **Seguridad**: Se aplican las políticas de seguridad de Microsoft
- **Telemetría**: Respeta la configuración de telemetría de VS Code

## Conclusión

AI Toolkit para Visual Studio Code es una plataforma integral para el desarrollo moderno de IA, con capacidades optimizadas de desarrollo de agentes que resultan especialmente valiosas para las aplicaciones de IA perimetral. Gracias a su catálogo de modelos, que admite proveedores como Microsoft Foundry Models, Anthropic, OpenAI y Google, junto con la ejecución local mediante ONNX y Ollama, el kit de herramientas ofrece la flexibilidad necesaria para diversos escenarios de implementación perimetral.

La fortaleza del kit de herramientas reside en su enfoque integrado: desde la detección y experimentación con modelos en Playground hasta el desarrollo avanzado de agentes con Prompt Builder, las completas capacidades de evaluación y la integración fluida de herramientas MCP. Para los desarrolladores de IA perimetral, esto permite crear prototipos y probar agentes de IA rápidamente antes de implementarlos en el perímetro, con la capacidad de iterar con rapidez y optimizar para entornos con recursos limitados.

Entre las principales ventajas para el desarrollo de IA perimetral se incluyen:
- **Experimentación rápida**: Prueba modelos y agentes rápidamente antes de decidirte por la implementación perimetral
- **Flexibilidad entre proveedores**: Accede a modelos de diversas fuentes para encontrar soluciones perimetrales óptimas
- **Desarrollo local**: Prueba con ONNX y Ollama para desarrollar sin conexión y proteger la privacidad
- **Preparación para producción**: Genera código listo para producción e intégralo con herramientas externas mediante MCP
- **Evaluación integral**: Usa métricas integradas y personalizadas para validar el rendimiento de la IA perimetral

A medida que la IA avanza hacia escenarios de implementación perimetral, AI Toolkit para VS Code proporciona el entorno de desarrollo y el flujo de trabajo necesarios para crear, probar y optimizar aplicaciones inteligentes para entornos con recursos limitados. Tanto si desarrollas soluciones de IoT, aplicaciones de IA para dispositivos móviles o sistemas de inteligencia integrada, el completo conjunto de características y el flujo de trabajo integrado del kit de herramientas respaldan todo el ciclo de vida del desarrollo de IA perimetral.

Con el desarrollo continuo y una comunidad activa (más de 1,8 mil estrellas en GitHub), AI Toolkit sigue a la vanguardia de las herramientas de desarrollo de IA y evoluciona continuamente para satisfacer las necesidades de los desarrolladores modernos de IA que crean soluciones para escenarios de implementación perimetral.

[Siguiente: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->