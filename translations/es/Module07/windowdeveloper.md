# Guía de desarrollo de IA perimetral para Windows

## Introducción

Te damos la bienvenida al desarrollo de IA perimetral para Windows: esta guía completa te ayudará a crear aplicaciones inteligentes que aprovechan la potencia de la IA en el dispositivo mediante la plataforma Windows AI Foundry de Microsoft. Está diseñada específicamente para desarrolladores de Windows que desean integrar capacidades de IA perimetral de última generación en sus aplicaciones y aprovechar toda la aceleración de hardware de Windows.

### Las ventajas de la IA en Windows

Windows AI Foundry es una plataforma unificada, fiable y segura que admite todo el ciclo de vida del desarrollo de IA, desde la selección y el ajuste de modelos hasta la optimización y la implementación en arquitecturas de CPU, GPU, NPU y nube híbrida. Esta plataforma democratiza el desarrollo de IA al ofrecer:

- **Abstracción del hardware**: Implementación fluida en chips de AMD, Intel, NVIDIA y Qualcomm
- **Inteligencia en el dispositivo**: IA que protege la privacidad y se ejecuta por completo en el hardware local
- **Rendimiento optimizado**: Modelos preoptimizados para las configuraciones de hardware de Windows
- **Preparada para empresas**: Funciones de seguridad y cumplimiento de nivel de producción

### Windows ML 
Windows Machine Learning (ML) permite a los desarrolladores de C#, C++ y Python ejecutar modelos de IA ONNX localmente en equipos Windows mediante ONNX Runtime, con administración automática de proveedores de ejecución para distintos tipos de hardware (CPU, GPU y NPU). [ONNX Runtime](https://onnxruntime.ai/docs/) se puede usar con modelos de PyTorch, Tensorflow/Keras, TFLite, scikit-learn y otros frameworks.


![WindowsML Diagrama que ilustra cómo un modelo ONNX pasa por Windows ML para llegar a las NPU, GPU y CPU.](https://learn.microsoft.com/en-us/windows/ai/images/winml-diagram.png)

Windows ML proporciona una copia compartida de ONNX Runtime para todo Windows, además de la capacidad de descargar dinámicamente proveedores de ejecución (EP).

### ¿Por qué elegir Windows para la IA perimetral?

**Compatibilidad universal con hardware**
Windows ML optimiza automáticamente el hardware en todo el ecosistema Windows, para garantizar que las aplicaciones de IA rindan de forma óptima independientemente de la arquitectura de chip subyacente.

**Entorno de ejecución de IA integrado**
El motor de inferencia integrado de Windows ML elimina la necesidad de configuraciones complejas y permite a los desarrolladores centrarse en la lógica de la aplicación, en lugar de en la infraestructura.

**Optimización para Copilot+ PC**
API diseñadas específicamente para dispositivos Windows de próxima generación con unidades de procesamiento neuronal dedicadas (NPU) que ofrecen un rendimiento excepcional por vatio.

**Ecosistema para desarrolladores**
Herramientas completas, como integración con Visual Studio, documentación detallada y aplicaciones de ejemplo que aceleran los ciclos de desarrollo.

## Objetivos de aprendizaje

Al completar esta guía de desarrollo de IA perimetral para Windows, dominarás las habilidades esenciales para crear aplicaciones de IA listas para producción en la plataforma Windows.

### Competencias técnicas fundamentales

**Dominio de Windows AI Foundry**
- Comprender la arquitectura y los componentes de la plataforma Windows AI Foundry
- Recorrer todo el ciclo de vida del desarrollo de IA dentro del ecosistema Windows
- Implementar prácticas recomendadas de seguridad para aplicaciones de IA en el dispositivo
- Optimizar aplicaciones para distintas configuraciones de hardware de Windows

**Experiencia en integración de API**
- Dominar las API de IA de Windows para aplicaciones de texto, visión y multimodales
- Implementar la integración del modelo de lenguaje Phi Silica para la generación de texto y el razonamiento
- Implementar capacidades de visión artificial mediante las API integradas de procesamiento de imágenes
- Personalizar modelos preentrenados mediante LoRA (adaptación de bajo rango) técnicas

**Implementación de Foundry Local**
- Explorar, evaluar e implementar modelos de lenguaje de código abierto mediante la CLI de Foundry Local
- Comprender la optimización y cuantización de modelos para la implementación local
- Implementar capacidades de IA sin conexión que funcionen sin conectividad a Internet
- Administrar los ciclos de vida y las actualizaciones de modelos en entornos de producción

**Implementación de Windows ML**
- Incorporar modelos ONNX personalizados en aplicaciones de Windows mediante Windows ML
- Aprovechar la aceleración automática del hardware en arquitecturas de CPU, GPU y NPU
- Implementar inferencia en tiempo real con un uso óptimo de los recursos
- Diseñar aplicaciones de IA escalables para diversas categorías de dispositivos Windows

### Habilidades de desarrollo de aplicaciones

**Desarrollo multiplataforma para Windows**
- Crear aplicaciones con tecnología de IA usando .NET MAUI para implementarlas en cualquier plataforma Windows
- Integrar capacidades de IA en aplicaciones Win32, UWP y aplicaciones web progresivas
- Implementar diseños de interfaz de usuario adaptables a los estados de procesamiento de IA
- Gestionar operaciones de IA asíncronas con patrones adecuados para la experiencia del usuario

**Optimización del rendimiento**
- Perfilar y optimizar el rendimiento de la inferencia de IA en distintas configuraciones de hardware
- Implementar una administración eficiente de memoria para modelos de lenguaje grandes
- Diseñar aplicaciones que se adapten con elegancia según las capacidades de hardware disponibles
- Aplicar estrategias de almacenamiento en caché para operaciones de IA frecuentes

**Preparación para producción**
- Implementar una gestión integral de errores y mecanismos alternativos
- Diseñar telemetría y supervisión del rendimiento de aplicaciones de IA
- Aplicar prácticas recomendadas de seguridad para el almacenamiento y la ejecución local de modelos de IA
- Planificar estrategias de implementación para aplicaciones empresariales y de consumo

### Comprensión empresarial y estratégica

**Arquitectura de aplicaciones de IA**
- Diseñar arquitecturas híbridas que optimicen el procesamiento de IA local y en la nube
- Evaluar las ventajas y desventajas entre el tamaño del modelo, la precisión y la velocidad de inferencia
- Planificar arquitecturas de flujo de datos que mantengan la privacidad y permitan la inteligencia
- Implementar soluciones de IA rentables que escalen según las necesidades de los usuarios

**Posicionamiento en el mercado**
- Comprender las ventajas competitivas de las aplicaciones de IA nativas de Windows
- Identificar casos de uso en los que la IA en el dispositivo ofrece experiencias de usuario superiores
- Desarrollar estrategias de comercialización para aplicaciones de Windows mejoradas con IA
- Posicionar las aplicaciones para aprovechar las ventajas del ecosistema Windows

## Ejemplos de IA del SDK de aplicaciones de Windows

El SDK de aplicaciones de Windows ofrece ejemplos completos que muestran la integración de IA en múltiples frameworks y escenarios de implementación. Estos ejemplos son referencias esenciales para comprender los patrones de desarrollo de IA para Windows.

### Ejemplos de Windows AI Foundry

| Ejemplo | Framework | Área de enfoque | Características principales |
|--------|-----------|------------|-------------|
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry/cs-winui) | C# WinUI 3 | Integración de las API de IA de Windows | Aplicación completa de WinUI que muestra las API de IA de Windows, optimización ARM64 e implementación empaquetada |

**Tecnologías clave:**
- API de IA de Windows
- Framework WinUI 3
- Optimización de la plataforma ARM64
- Compatibilidad con Copilot+ PC
- Implementación de aplicaciones empaquetadas

**Requisitos previos:**
- Se recomienda Windows 11 con Copilot+ PC
- Visual Studio 2022
- Configuración de compilación ARM64
- Windows App SDK 1.8.1 o posterior

### Ejemplos de Windows ML

#### Ejemplos de C++

| Ejemplo | Tipo | Área de enfoque | Características principales |
|--------|------|------------|-------------|
| [CppConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicación de consola | Aspectos básicos de Windows ML | Detección de EP, opciones de línea de comandos, compilación de modelos |
| [CppConsoleDesktop.FrameworkDependent](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicación de consola | Implementación dependiente del framework | Entorno de ejecución compartido, menor tamaño de implementación |
| [CppConsoleDesktop.SelfContained](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Aplicación de consola | Implementación autocontenida | Implementación independiente, sin dependencias del entorno de ejecución |
| [CppConsoleDll](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | DLL | Uso de biblioteca | WindowsML en biblioteca compartida, administración de memoria |
| [CppResnetBuildDemo](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cpp) | Demostración | Tutorial de ResNet | Conversión de modelos, compilación de EP, tutorial de Build 2025 |

#### Ejemplos de C# Aplicaciones de consola

**Aplicaciones de consola**

| Ejemplo | Tipo | Área de enfoque | Características principales |
|--------|------|------------|-------------|
| [CSharpConsoleDesktop](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Aplicación de consola | Integración básica de C# Integración | Uso de auxiliares compartidos, interfaz de línea de comandos |
| [ResnetBuildDemoCS](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs) | Demostración | Tutorial de ResNet | Conversión de modelos, compilación de EP, tutorial de Build 2025 |

**Aplicaciones con interfaz gráfica**

| Ejemplo | Framework | Área de enfoque | Características principales |
|--------|-----------|------------|-------------|
| [cs-wpf](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-wpf) | WPF | Interfaz gráfica de escritorio | Clasificación de imágenes con interfaz WPF |
| [cs-winforms](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winforms) | Windows Forms | Interfaz gráfica tradicional | Clasificación de imágenes con Windows Forms |
| [cs-winui](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/cs-winui) | WinUI 3 | Interfaz gráfica moderna | Clasificación de imágenes con interfaz WinUI 3 |

#### Ejemplos de Python

| Ejemplo | Lenguaje | Área de enfoque | Características principales |
|--------|----------|------------|-------------|
| [SqueezeNetPython](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML/python) | Python | Clasificación de imágenes | Enlaces de Python de WinML, procesamiento por lotes de imágenes |

### Requisitos previos de los ejemplos

**Requisitos del sistema:**
- Equipo con Windows 11, versión 24H2 (compilación 26100) o posterior
- Visual Studio 2022 con las cargas de trabajo de C++ y .NET
- Windows App SDK 1.8.1 o posterior
- Python 3.10-3.13 para ejemplos de Python en dispositivos x64 y ARM64

**Requisitos específicos de Windows AI Foundry:**
- Se recomienda Copilot+ PC para obtener un rendimiento óptimo
- Configuración de compilación ARM64 para ejemplos de Windows AI
- Se requiere identidad de paquete (las aplicaciones sin empaquetar ya no son compatibles)

### Flujo de trabajo habitual de los ejemplos

La mayoría de los ejemplos de Windows ML siguen este patrón estándar:

1. **Inicializar el entorno** - Crear el entorno de ONNX Runtime
2. **Registrar proveedores de ejecución** - Detectar y registrar los aceleradores de hardware disponibles (CPU, GPU y NPU)
3. **Cargar el modelo** - Cargar el modelo ONNX y, de forma opcional, compilarlo para el hardware de destino
4. **Procesar previamente la entrada** - Convertir imágenes/los datos al formato de entrada del modelo
5. **Ejecutar la inferencia** - Ejecutar el modelo y obtener predicciones
6. **Procesar los resultados** - Aplicar softmax y mostrar las predicciones principales

### Archivos de modelo utilizados

| Modelo | Propósito | Incluido | Notas |
|-------|---------|----------|-------|
| SqueezeNet | Clasificación ligera de imágenes | ✅ Incluido | Preentrenado y listo para usar |
| ResNet-50 | Clasificación de imágenes de alta precisión | ❌ Requiere conversión | Usa [AI Toolkit](https://code.visualstudio.com/docs/intelligentapps/modelconversion) para la conversión |

### Compatibilidad con hardware

Todos los ejemplos detectan y utilizan automáticamente el hardware disponible:
- **CPU** - Compatibilidad universal con todos los dispositivos Windows
- **GPU** - Detección y optimización automáticas para el hardware gráfico disponible
- **NPU** - Aprovecha las unidades de procesamiento neuronal en los dispositivos compatibles (equipos Copilot+ PC)

## Componentes de la plataforma Windows AI Foundry

### 1. API de IA de Windows

Las API de IA de Windows ofrecen capacidades de IA listas para usar, impulsadas por modelos en el dispositivo y optimizadas para la eficiencia y el rendimiento en dispositivos Copilot+ PC, con una configuración mínima.

#### Categorías principales de API

**Modelo de lenguaje Phi Silica**
- Modelo de lenguaje pequeño pero potente para la generación de texto y el razonamiento
- Optimizado para la inferencia en tiempo real con un consumo mínimo de energía
- Compatibilidad con el ajuste fino personalizado mediante técnicas LoRA
- Integración con la búsqueda semántica y la recuperación de conocimientos de Windows

**API de visión artificial**
- **Reconocimiento de texto (OCR)**: Extraer texto de imágenes con gran precisión
- **Superresolución de imágenes**: Aumentar la resolución de imágenes mediante modelos de IA locales
- **Segmentación de imágenes**: Identificar y aislar objetos específicos en imágenes
- **Descripción de imágenes**: Generar descripciones de texto detalladas del contenido visual
- **Eliminación de objetos**: Eliminar objetos no deseados de las imágenes mediante repintado con IA

**Capacidades multimodales**
- **Integración de visión y lenguaje**: Combinar la comprensión de texto e imágenes
- **Búsqueda semántica**: Habilitar consultas en lenguaje natural en contenido multimedia
- **Recuperación de conocimientos**: Crear experiencias de búsqueda inteligente con datos locales

### 2. Foundry Local

Foundry Local ofrece a los desarrolladores acceso rápido a modelos de lenguaje de código abierto listos para usar en el silicio de Windows, con la posibilidad de explorar, probar, interactuar e implementar modelos en aplicaciones locales.

#### Aplicaciones de ejemplo de Foundry Local

El [repositorio de Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples) ofrece ejemplos completos en varios lenguajes de programación y frameworks, que muestran diversos patrones de integración y casos de uso.

| Ejemplo | Lenguaje/Framework | Área de enfoque | Características principales |
|--------|-------------------|------------|-------------|
| [dotNET/rag](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag) | C# / .NET | Implementación de RAG | Integración con Semantic Kernel, almacén vectorial Qdrant, embeddings de JINA, ingesta de documentos, chat en streaming |
| [electron/foundry-chat](https://github.com/microsoft/Foundry-Local/tree/main/samples/electron/foundry-chat) | JavaScript / Electron | Aplicación de chat de escritorio | Chat multiplataforma, cambio entre modelos locales/y en la nube, integración del SDK de OpenAI, streaming en tiempo real |
| [js/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/js/hello-foundry-local) | JavaScript / Node.js | Integración básica | Uso sencillo del SDK, inicialización de modelos, funcionalidad básica de chat |
| [python/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/python/hello-foundry-local) | Python | Integración básica | Uso del SDK de Python, respuestas en streaming, API compatible con OpenAI |
| [rust/hello-foundry-local](https://github.com/microsoft/Foundry-Local/tree/main/samples/rust/hello-foundry-local) | Rust | Integración de sistemas | Uso de bajo nivel del SDK, operaciones asíncronas, cliente HTTP reqwest |

#### Categorías de ejemplos por caso de uso

**RAG (Generación aumentada por recuperación)**
- **dotNET/rag**: Implementación completa de RAG con Semantic Kernel, la base de datos vectorial Qdrant y embeddings de JINA
- **Arquitectura**: Ingesta de documentos → División del texto en fragmentos → Embeddings vectoriales → Búsqueda por similitud → Respuestas contextualizadas
- **Tecnologías**: Microsoft.SemanticKernel, Qdrant.Client, embeddings BERT ONNX, generación de chat en streaming

**Aplicaciones de escritorio**
- **electron/foundry-chat**: Aplicación de chat lista para producción con cambio entre modelos locales/y en la nube
- **Características**: Selector de modelos, respuestas en streaming, gestión de errores, implementación multiplataforma
- **Arquitectura**: Proceso principal de Electron, comunicación IPC, scripts de precarga seguros

**Ejemplos de integración del SDK**
- **JavaScript (Node.js)**: Interacción básica con modelos y respuestas en streaming
- **Python**: Uso de la API compatible con OpenAI con streaming asíncrono
- **Rust**: Integración de bajo nivel con reqwest y tokio para operaciones asíncronas

#### Requisitos previos para los ejemplos de Foundry Local

**Requisitos del sistema:**
- Windows 11 con Foundry Local instalado
- Node.js 16+ para muestras de JavaScript/de Electron
- .NET 8.0+ para muestras de C# #
- Python 3.10+ para muestras de Python
- Rust 1.70+ para muestras de Rust

**Instalación:**
```powershell
# Install Foundry Local
winget install Microsoft.FoundryLocal

# Verify installation
foundry --version
foundry model list
```

#### Configuración específica de las muestras

**Muestra de RAG de dotNET:**
```powershell
# Install required packages via NuGet
# Microsoft.SemanticKernel.Connectors.Onnx
# Microsoft.SemanticKernel.Connectors.Qdrant
# Qdrant.Client

# Start Qdrant vector database
docker run -p 6333:6333 qdrant/qdrant

# Run Jupyter notebook
jupyter notebook rag_foundrylocal_demo.ipynb
```

**Muestra de chat de Electron:**
```powershell
# Set environment variables for cloud fallback
$env:YOUR_API_KEY="your-cloud-api-key"
$env:YOUR_ENDPOINT="your-cloud-endpoint"
$env:YOUR_MODEL_NAME="your-cloud-model"

# Install dependencies and run
npm install
npm start
```

**Muestras de JavaScript/de Python/de Rust:**
```powershell
# Download model (confirmed Windows v2.5.0 small-chat alias)
foundry run qwen3-0.6b

# Run respective sample
node src/app.js          # JavaScript
python src/app.py        # Python
cargo run               # Rust
```

#### Características principales

**Catálogo de modelos**
- Amplia colección de modelos de código abierto preoptimizados
- Modelos optimizados para CPU, GPU y NPU, listos para implementarse
- Compatibilidad con familias de modelos populares, como Llama, Mistral y Phi, y con modelos especializados por dominio

**Integración con la CLI**
- Interfaz de línea de comandos para la administración y la implementación de modelos
- Flujos de trabajo automatizados de optimización y cuantización
- Integración con entornos de desarrollo populares y canalizaciones de/CI/CD

**Implementación local**
- Funcionamiento completamente sin conexión y sin dependencias de la nube
- Compatibilidad con formatos y configuraciones de modelos personalizados
- Servicio eficiente de modelos con optimización automática del hardware

### 3. Windows ML

Windows ML actúa como plataforma de IA principal y entorno de ejecución de inferencias integrado en Windows, lo que permite a los desarrolladores implementar modelos personalizados de forma eficiente en el amplio ecosistema de hardware de Windows.

#### Ventajas de la arquitectura

**Compatibilidad universal con hardware**
- Optimización automática para los procesadores de AMD, Intel, NVIDIA y Qualcomm
- Compatibilidad con la ejecución en CPU, GPU y NPU, con conmutación transparente
- Abstracción del hardware que elimina la necesidad de realizar trabajo de optimización específico para cada plataforma

**Flexibilidad de los modelos**
- Compatibilidad con el formato de modelo ONNX y conversión automática desde marcos de trabajo populares
- Implementación de modelos personalizados con rendimiento de nivel de producción
- Integración con arquitecturas de aplicaciones de Windows existentes

**Integración empresarial**
- Compatible con los marcos de seguridad y cumplimiento de Windows
- Compatibilidad con herramientas empresariales de implementación y administración
- Integración con sistemas de administración y supervisión de dispositivos Windows

## Flujo de trabajo de desarrollo

### Fase 1: Configuración del entorno y de las herramientas

**Preparación del entorno de desarrollo**
1. Instala Visual Studio 2022 con las cargas de trabajo de C++ y .NET
2. Instala Windows App SDK 1.8.1 o posterior
3. Configura las herramientas de la CLI de Windows AI Foundry
4. Configura la extensión AI Toolkit para Visual Studio Code
5. Implementa herramientas de supervisión y creación de perfiles de rendimiento
6. Asegúrate de que la configuración de compilación ARM64 esté establecida para optimizar Copilot+ PC

**Configuración del repositorio de muestras**
1. Clona el repositorio [de muestras de Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)
2. Ve a `Samples/WindowsAIFoundry/cs-winui` para ver ejemplos de Windows AI API
3. Ve a `Samples/WindowsML` para ver ejemplos completos de Windows ML
4. Revisa los [requisitos de compilación](https://learn.microsoft.com/windows/apps/windows-app-sdk/system-requirements) de las plataformas de destino

**Exploración de AI Dev Gallery**
- Explora aplicaciones de muestra e implementaciones de referencia
- Prueba las API de Windows AI con demostraciones interactivas
- Revisa el código fuente para conocer los patrones y las prácticas recomendadas
- Identifica las muestras relevantes para tu caso de uso específico

### Fase 2: Selección e integración de modelos

**Análisis de requisitos**
- Define los requisitos funcionales de las capacidades de IA
- Establece las restricciones de rendimiento y los objetivos de optimización
- Evalúa los requisitos de privacidad y seguridad
- Planifica la arquitectura de implementación y las estrategias de escalado

**Evaluación de modelos**
- Usa Foundry Local para probar modelos de código abierto en tu caso de uso
- Compara las API de Windows AI con los requisitos de los modelos personalizados
- Evalúa las ventajas y desventajas entre el tamaño del modelo, la precisión y la velocidad de inferencia
- Crea prototipos de enfoques de integración con los modelos seleccionados

### Fase 3: Desarrollo de aplicaciones

**Integración básica**
- Implementa la integración con Windows AI API con un manejo adecuado de errores
- Diseña interfaces de usuario que se adapten a los flujos de trabajo de procesamiento de IA
- Implementa estrategias de almacenamiento en caché y optimización para la inferencia de modelos
- Añade telemetría y supervisión del rendimiento de las operaciones de IA

**Pruebas y validación**
- Prueba las aplicaciones en distintas configuraciones de hardware de Windows
- Valida las métricas de rendimiento con diversas condiciones de carga
- Implementa pruebas automatizadas para garantizar la fiabilidad de la funcionalidad de IA
- Realiza pruebas de experiencia de usuario con funciones mejoradas mediante IA

### Fase 4: Optimización e implementación

**Optimización del rendimiento**
- Analiza el rendimiento de la aplicación en las configuraciones de hardware de destino
- Optimiza el uso de memoria y las estrategias de carga de modelos
- Implementa un comportamiento adaptable según las capacidades de hardware disponibles
- Ajusta la experiencia de usuario para distintos escenarios de rendimiento

**Implementación en producción**
- Empaqueta las aplicaciones con las dependencias adecuadas de los modelos de IA
- Implementa mecanismos de actualización para los modelos y la lógica de la aplicación
- Configura la supervisión y el análisis en entornos de producción
- Planifica estrategias de lanzamiento para implementaciones empresariales y de consumo

## Ejemplos prácticos de implementación

### Ejemplo 1: Aplicación inteligente de procesamiento de documentos

Crea una aplicación de Windows que procese documentos mediante varias capacidades de IA:

**Tecnologías utilizadas:**
- Phi Silica para resumir documentos y responder preguntas
- API de OCR para extraer texto de documentos escaneados
- API de descripción de imágenes para analizar gráficos y diagramas
- Modelos ONNX personalizados para clasificar documentos

**Enfoque de implementación:**
- Diseña una arquitectura modular con componentes de IA intercambiables
- Implementa el procesamiento asíncrono de grandes lotes de documentos
- Añade indicadores de progreso y compatibilidad con la cancelación para operaciones prolongadas
- Incluye la capacidad de trabajar sin conexión para procesar documentos confidenciales

### Ejemplo 2: Sistema de administración de inventario minorista

Crea un sistema de inventario basado en IA para aplicaciones minoristas:

**Tecnologías utilizadas:**
- Segmentación de imágenes para identificar productos
- Modelos de visión personalizados para clasificar marcas y categorías
- Implementación de modelos de lenguaje especializados para comercios minoristas mediante Foundry Local
- Integración con sistemas de punto de venta e inventario existentes

**Enfoque de implementación:**
- Integra cámaras para escanear productos en tiempo real
- Implementa el reconocimiento visual y mediante códigos de barras de productos
- Añade consultas en lenguaje natural sobre el inventario mediante modelos de lenguaje locales
- Diseña una arquitectura escalable para implementarla en varias tiendas

### Ejemplo 3: Asistente de documentación sanitaria

Desarrolla una herramienta de documentación sanitaria que proteja la privacidad:

**Tecnologías utilizadas:**
- Phi Silica para generar notas médicas y ofrecer apoyo a las decisiones clínicas
- OCR para digitalizar historias clínicas manuscritas
- Modelos de lenguaje médico personalizados implementados mediante Windows ML
- Almacenamiento local de vectores para recuperar conocimientos médicos

**Enfoque de implementación:**
- Garantiza el funcionamiento completamente sin conexión para proteger la privacidad de los pacientes
- Implementa la validación y sugerencia de terminología médica
- Añade registros de auditoría para cumplir la normativa
- Diseña la integración con los sistemas de historia clínica electrónica existentes

## Estrategias de optimización del rendimiento

### Desarrollo adaptado al hardware

**Optimización para NPU**
- Diseña aplicaciones que aprovechen las capacidades de la NPU en Copilot+ PC
- Implementa una alternativa gradual a la GPU/y a la CPU en dispositivos sin NPU
- Optimiza los formatos de modelo para la aceleración específica de NPU
- Supervisa el uso de la NPU y las características térmicas

**Administración de memoria**
- Implementa estrategias eficientes de carga y almacenamiento en caché de modelos
- Usa la asignación de memoria para archivos para reducir el tiempo de inicio de modelos grandes
- Diseña aplicaciones que ahorren memoria para dispositivos con recursos limitados
- Implementa la cuantización de modelos para optimizar el uso de memoria

**Eficiencia de la batería**
- Optimiza las operaciones de IA para reducir al mínimo el consumo de energía
- Implementa el procesamiento adaptable según el estado de la batería
- Diseña un procesamiento en segundo plano eficiente para operaciones de IA continuas
- Usa herramientas de análisis de consumo para optimizar el uso de energía

### Consideraciones de escalabilidad

**Subprocesos múltiples**
- Diseña operaciones de IA seguras para subprocesos y aptas para el procesamiento simultáneo
- Implementa una distribución eficiente del trabajo entre los núcleos disponibles
- Usa patrones/async/await para operaciones de IA no bloqueantes
- Planifica la optimización del grupo de subprocesos para distintas configuraciones de hardware

**Estrategias de almacenamiento en caché**
- Implementa un almacenamiento en caché inteligente para las operaciones de IA de uso frecuente
- Diseña estrategias de invalidación de caché para las actualizaciones de modelos
- Usa almacenamiento en caché persistente para operaciones de preprocesamiento costosas
- Implementa almacenamiento en caché distribuido para escenarios multiusuario

## Prácticas recomendadas de seguridad y privacidad

### Protección de datos

**Procesamiento local**
- Asegúrate de que los datos confidenciales nunca salgan del dispositivo local
- Implementa almacenamiento seguro para los modelos de IA y los datos temporales
- Usa las características de seguridad de Windows para crear entornos aislados para las aplicaciones
- Aplica cifrado a los modelos almacenados y a los resultados intermedios del procesamiento

**Seguridad de los modelos**
- Valida la integridad de los modelos antes de cargarlos y ejecutarlos
- Implementa mecanismos seguros de actualización de modelos
- Usa modelos firmados para evitar manipulaciones
- Aplica controles de acceso a los archivos de modelo y a la configuración

### Consideraciones de cumplimiento

**Cumplimiento normativo**
- Diseña aplicaciones que cumplan los requisitos del RGPD, HIPAA y otras normativas
- Implementa registros de auditoría para los procesos de toma de decisiones de IA
- Ofrece funciones de transparencia para los resultados generados por IA
- Permite que los usuarios controlen el procesamiento de datos mediante IA

**Seguridad empresarial**
- Intégrate con las directivas de seguridad empresarial de Windows
- Admite la implementación administrada mediante herramientas de administración empresarial
- Implementa controles de acceso basados en roles para las funciones de IA
- Proporciona controles administrativos para la funcionalidad de IA

## Solución de problemas y depuración

### Problemas de desarrollo comunes

**Problemas de configuración de compilación**
- Asegúrate de que las muestras de Windows AI API tengan configurada la plataforma ARM64
- Comprueba la compatibilidad con la versión de Windows App SDK (Se requiere la versión 1.8.1 o posterior)
- Comprueba que la identidad del paquete esté configurada correctamente (requerida para Windows AI API)
- Valida que las herramientas de compilación sean compatibles con la versión del marco de destino

**Problemas al cargar modelos**
- Valida la compatibilidad de los modelos ONNX con Windows ML
- Comprueba la integridad de los archivos de modelo y los requisitos de formato
- Verifica los requisitos de capacidad de hardware de modelos específicos
- Depura los problemas de asignación de memoria durante la carga de modelos
- Asegúrate de que el proveedor de ejecución esté registrado para la aceleración de hardware

**Consideraciones sobre el modo de implementación**
- **Modo autocontenido**: Totalmente compatible, aunque el tamaño de la implementación es mayor
- **Modo dependiente del marco**: Menor tamaño, pero requiere un entorno de ejecución compartido
- **Aplicaciones sin empaquetar**: Ya no son compatibles con Windows AI API
- Usa `dotnet run -p:Platform=ARM64 -p:SelfContained=true` para una implementación ARM64 autocontenida

**Problemas de rendimiento**
- Analiza el rendimiento de la aplicación en distintas configuraciones de hardware
- Identifica los cuellos de botella en las canalizaciones de procesamiento de IA
- Optimiza las operaciones de preprocesamiento y posprocesamiento de datos
- Implementa supervisión y alertas de rendimiento

**Dificultades de integración**
- Depura los problemas de integración de API con un manejo adecuado de errores
- Valida los formatos de los datos de entrada y los requisitos de preprocesamiento
- Prueba exhaustivamente los casos extremos y las condiciones de error
- Implementa registros completos para depurar problemas en producción

### Herramientas y técnicas de depuración

**Integración con Visual Studio**
- Usa el depurador de AI Toolkit para analizar la ejecución de modelos
- Implementa la creación de perfiles de rendimiento para las operaciones de IA
- Depura las operaciones de IA asíncronas con un manejo adecuado de excepciones
- Usa herramientas de análisis de memoria para optimizar

**Herramientas de Windows AI Foundry**
- Aprovecha la CLI de Foundry Local para probar y validar modelos
- Usa herramientas de prueba de Windows AI API para verificar la integración
- Implementa registros personalizados para supervisar las operaciones de IA
- Crea pruebas automatizadas para garantizar la fiabilidad de la funcionalidad de IA

## Preparar tus aplicaciones para el futuro

### Tecnologías emergentes

**Hardware de próxima generación**
- Diseña aplicaciones que aprovechen las futuras capacidades de las NPU
- Prepárate para el aumento del tamaño y la complejidad de los modelos
- Implementa arquitecturas adaptables a la evolución del hardware
- Considera algoritmos preparados para la computación cuántica, de cara a la compatibilidad futura

**Capacidades avanzadas de IA**
- Prepárate para integrar IA multimodal con más tipos de datos
- Planifica la colaboración de IA en tiempo real entre varios dispositivos
- Diseña aplicaciones compatibles con el aprendizaje federado
- Considera arquitecturas de inteligencia híbridas entre el perímetro y la nube

### Aprendizaje y adaptación continuos

**Actualizaciones de modelos**
- Implementa mecanismos fluidos de actualización de modelos
- Diseña aplicaciones que se adapten a las capacidades mejoradas de los modelos
- Planifica la compatibilidad con versiones anteriores de los modelos existentes
- Implementa pruebas/A/B para evaluar el rendimiento de los modelos

**Evolución de las funciones**
- Diseña arquitecturas modulares que admitan nuevas capacidades de IA
- Planifica la integración de las API emergentes de Windows AI
- Implementa indicadores de características para desplegar gradualmente las capacidades
- Diseña interfaces de usuario que se adapten a las funciones mejoradas de IA

## Conclusión

El desarrollo de IA en el perímetro con Windows representa la convergencia de potentes capacidades de IA con la plataforma Windows, robusta, segura y escalable. Al dominar el ecosistema de Windows AI Foundry, los desarrolladores pueden crear aplicaciones inteligentes que ofrecen experiencias de usuario excepcionales y, al mismo tiempo, mantienen los más altos estándares de privacidad, seguridad y rendimiento.

La combinación de las API de Windows AI, Foundry Local y Windows ML proporciona una base incomparable para crear la próxima generación de aplicaciones inteligentes para Windows. A medida que la IA sigue evolucionando, la plataforma Windows garantiza que tus aplicaciones puedan adaptarse a las tecnologías emergentes y mantener la compatibilidad y el rendimiento en el diverso ecosistema de hardware de Windows.

Tanto si desarrollas aplicaciones para consumidores, soluciones empresariales o herramientas especializadas para distintos sectores, el desarrollo de IA en el perímetro con Windows te permite crear experiencias inteligentes, receptivas y profundamente integradas que aprovechan todo el potencial de los dispositivos Windows modernos.

## Recursos adicionales

### Documentación y aprendizaje
- [Documentación de Windows AI Foundry](https://learn.microsoft.com/windows/ai/)
- [Referencia de Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/)
- [Introducción al desarrollo de aplicaciones con Windows AI APIs](https://learn.microsoft.com/windows/ai/apis/model-setup)
- [Introducción a Foundry Local](https://learn.microsoft.com/windows/ai/foundry-local/get-started/)
- [Descripción general de Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview/)
- [Requisitos del sistema de Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/system-requirements)
- [Configuración del entorno de desarrollo de Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/set-up-your-development-environment)
- 

### Repositorios de muestras y código
- [Muestras de Windows App SDK: Windows AI Foundry](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsAIFoundry)
- [Muestras de Windows App SDK: Windows ML](https://github.com/microsoft/WindowsAppSDK-Samples/tree/main/Samples/WindowsML)
- [Ejemplos de inferencia de ONNX Runtime](https://github.com/microsoft/onnxruntime-inference-examples)
- [Repositorio de muestras de Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples)

### Herramientas de desarrollo
- [AI Toolkit para Visual Studio Code](https://learn.microsoft.com/windows/ai/toolkit/)
- [AI Dev Gallery](https://learn.microsoft.com/windows/ai/ai-dev-gallery/)
- [Muestras de Windows AI](https://learn.microsoft.com/windows/ai/samples/)
- [Herramientas de conversión de modelos](https://code.visualstudio.com/docs/intelligentapps/modelconversion)

### Soporte técnico
- [Documentación de Windows ML](https://learn.microsoft.com/windows/ai/new-windows-ml/overview)
- [Documentación de ONNX Runtime](https://onnxruntime.ai/docs/)
- [Documentación de Windows App SDK](https://docs.microsoft.com/windows/apps/windows-app-sdk/)
- [Informar de problemas: muestras de Windows App SDK](https://github.com/microsoft/WindowsAppSDK-Samples/issues)

### Comunidad y soporte
- [Comunidad de desarrolladores de Windows](https://developer.microsoft.com/en-us/windows/)
- [Blog de Windows AI Foundry](https://blogs.windows.com/windowsdeveloper/)
- [Formación en IA de Microsoft Learn](https://learn.microsoft.com/training/browse/?products=windows&subjects=artificial-intelligence)

---

*Esta guía está diseñada para evolucionar al ritmo del rápido avance del ecosistema de IA de Windows. Las actualizaciones periódicas garantizan que esté alineada con las capacidades más recientes de la plataforma y las prácticas recomendadas de desarrollo.*

[08. Práctica con Microsoft Foundry Local: kit de herramientas completo para desarrolladores](../Module08/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->