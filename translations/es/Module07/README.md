# Capítulo 07: Ejemplos de EdgeAI

La IA perimetral representa la convergencia de la inteligencia artificial con la computación perimetral, lo que permite procesar datos de forma inteligente directamente en los dispositivos sin depender de la conectividad con la nube. En este capítulo se exploran cinco implementaciones distintas de EdgeAI en diferentes plataformas y marcos de trabajo, que muestran la versatilidad y la potencia de ejecutar modelos de IA en el perímetro.

## 1. EdgeAI en NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano representa un gran avance en la computación accesible de IA perimetral: ofrece hasta 67 TOPS de rendimiento de IA en un formato compacto del tamaño de una tarjeta de crédito. Esta potente plataforma de IA perimetral democratiza el desarrollo de IA generativa para aficionados, estudiantes y desarrolladores profesionales.

### Características principales
- Ofrece hasta 67 TOPS de rendimiento de IA, una mejora de 1,7 veces respecto a su predecesor
- 1024 núcleos CUDA y hasta 32 núcleos Tensor para el procesamiento de IA
- CPU Arm Cortex-A78AE v8.2 de 64 bits y 6 núcleos, con una frecuencia máxima de 1,5 GHz
- Con un precio de tan solo $249, ofrece a desarrolladores, estudiantes y creadores la plataforma más asequible y accesible

### Aplicaciones
Jetson Orin Nano destaca al ejecutar modelos modernos de IA generativa, incluidos transformadores de visión, modelos de lenguaje grandes y modelos de visión y lenguaje. Está diseñado específicamente para casos de uso de IA generativa, y ahora es posible ejecutar varios LLM en un dispositivo que cabe en la palma de la mano. Entre los casos de uso más populares se encuentran la robótica con IA, los drones inteligentes, las cámaras inteligentes y los dispositivos perimetrales autónomos.

**Más información**: [Jetson Orin Nano SuperComputer de NVIDIA: lo próximo más importante en EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI en aplicaciones móviles con .NET MAUI y ONNX Runtime GenAI

Esta solución demuestra cómo integrar la IA generativa y los modelos de lenguaje grandes (LLM) en aplicaciones móviles multiplataforma con .NET MAUI (Multi-platform App UI) y ONNX Runtime GenAI. Este enfoque permite a los desarrolladores de .NET crear aplicaciones móviles sofisticadas con IA que se ejecutan de forma nativa en dispositivos Android e iOS.

### Características principales
- Desarrollado con el marco de trabajo .NET MAUI, que proporciona una única base de código para aplicaciones Android e iOS
- La integración de ONNX Runtime GenAI permite ejecutar modelos de IA generativa directamente en dispositivos móviles
- Admite diversos aceleradores de hardware diseñados para dispositivos móviles, incluidos CPU, GPU y procesadores de IA móviles especializados
- Optimizaciones específicas de cada plataforma, como CoreML para iOS y NNAPI para Android mediante ONNX Runtime
- Implementa el ciclo completo de IA generativa, incluido el preprocesamiento y el posprocesamiento, la inferencia, el procesamiento de logits, la búsqueda y el muestreo, y la administración de la caché KV

### Ventajas de desarrollo
El enfoque de .NET MAUI permite a los desarrolladores aprovechar sus conocimientos actuales de C# y .NET al crear aplicaciones de IA multiplataforma. El marco de trabajo ONNX Runtime GenAI admite múltiples arquitecturas de modelos, entre ellas Llama, Mistral, Phi, Gemma y muchas otras. Los kernels ARM64 optimizados aceleran la multiplicación de matrices cuantizadas INT4, lo que garantiza un rendimiento eficiente en el hardware móvil sin renunciar a la experiencia de desarrollo habitual de .NET.

### Casos de uso
Esta solución es ideal para los desarrolladores que quieren crear aplicaciones móviles con IA mediante tecnologías .NET, como chatbots inteligentes, aplicaciones de reconocimiento de imágenes, herramientas de traducción de idiomas y sistemas de recomendaciones personalizadas que se ejecutan íntegramente en el dispositivo para mejorar la privacidad y permitir el uso sin conexión.

**Más información**: [Ejemplo de .NET MAUI ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI en Azure con Small Language Models Engine

La solución de EdgeAI basada en Azure de Microsoft se centra en implementar modelos de lenguaje pequeños (SLM) de manera eficiente en entornos híbridos de nube y perímetro. Este enfoque conecta los servicios de IA a escala de nube con los requisitos de implementación en el perímetro.

### Ventajas de la arquitectura
- Integración fluida con los servicios de Azure AI
- Ejecuta SLM/LLM y modelos multimodales en el dispositivo y en la nube con ONNX Runtime
- Optimizado para implementaciones empresariales a gran escala
- Admite actualizaciones y administración continuas de modelos

### Casos de uso
La implementación de Azure EdgeAI destaca en situaciones que requieren una implementación de IA de nivel empresarial con capacidades de administración en la nube. Esto incluye el procesamiento inteligente de documentos, el análisis en tiempo real y los flujos de trabajo híbridos de IA que aprovechan los recursos de computación tanto en la nube como en el perímetro.

**Más información**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI con Windows ML](./windowdeveloper.md)

Windows ML es el entorno de ejecución de vanguardia de Microsoft, optimizado para una inferencia de modelos eficaz en el dispositivo y una implementación simplificada, y sirve como base de Windows AI Foundry. Esta plataforma permite a los desarrolladores crear aplicaciones de Windows con IA que aprovechan todo el potencial del hardware de PC.

### Capacidades de la plataforma
- Funciona en todos los PC con Windows 11 que ejecuten la versión 24H2 (compilación 26100) o posterior
- Funciona en todo el hardware de PC x64 y ARM64, incluso en los PC que no tienen NPU ni GPU
- Permite a los desarrolladores usar sus propios modelos e implementarlos de forma eficiente en todo el ecosistema de socios de silicio, incluidos AMD, Intel, NVIDIA y Qualcomm, para CPU, GPU y NPU
- Gracias a las API de infraestructura, los desarrolladores ya no tienen que crear varias compilaciones de su aplicación para dirigirse a distintos tipos de silicio

### Ventajas para desarrolladores
Windows ML abstrae el hardware y los proveedores de ejecución para que puedas centrarte en escribir tu código. Además, Windows ML se actualiza automáticamente para admitir las últimas NPU, GPU y CPU a medida que salen al mercado. La plataforma proporciona un marco de trabajo unificado para desarrollar IA en el diverso ecosistema de hardware de Windows.

**Más información**: 
- [Introducción a Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Guía de desarrollo de EdgeAI para Windows](./windowdeveloper.md) - Guía completa para el desarrollo de IA perimetral en Windows

## [5. EdgeAI con aplicaciones de Foundry Local](./foundrylocal.md)

Foundry Local permite a los desarrolladores de Windows y Mac crear aplicaciones de generación aumentada por recuperación (RAG) con recursos locales en .NET, combinando modelos de lenguaje locales con capacidades de búsqueda semántica. Este enfoque proporciona soluciones de IA centradas en la privacidad que funcionan íntegramente en la infraestructura local.

### Arquitectura técnica
- Combina el modelo de lenguaje Phi, Local Embeddings y Semantic Kernel para crear un escenario RAG
- Usa incrustaciones como vectores (matrices) de valores de punto flotante que representan el contenido y su significado semántico
- Semantic Kernel actúa como orquestador principal e integra Phi y Smart Components para crear un flujo de trabajo RAG fluido
- Admite bases de datos vectoriales locales, como SQLite y Qdrant

### Ventajas de la implementación
RAG, o generación aumentada por recuperación, es simplemente una forma elegante de decir «buscar información e incluirla en la solicitud». Esta implementación local garantiza la privacidad de los datos y proporciona respuestas inteligentes basadas en bases de conocimiento personalizadas. Este enfoque es especialmente útil en entornos empresariales que requieren soberanía de los datos y capacidad de funcionamiento sin conexión.

**Más información**: 
- [Foundry Local](./foundrylocal.md)
- [Ejemplos de RAG de Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Foundry Local de Windows

Microsoft Foundry Local proporciona un servidor REST compatible con OpenAI, con tecnología de ONNX Runtime, para ejecutar modelos localmente en Windows. A continuación se ofrece un resumen breve y validado; consulta la documentación oficial para obtener todos los detalles.

- Primeros pasos: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitectura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referencia de la CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Guía completa de Windows en este repositorio: [foundrylocal.md](./foundrylocal.md)

Instalar o actualizar en Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Explorar las categorías de la CLI:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Ejecutar un modelo y descubrir el punto de conexión dinámico:
```cmd
foundry run qwen3-0.6b
foundry server status
```

En el ejemplo de Windows Foundry Local v2.5.0, `qwen3-0.6b` es el alias de la CLI. La disponibilidad de modelos y variantes puede depender del dispositivo de destino; consulta la [guía de Foundry Local](./foundrylocal.md) para obtener información sobre el catálogo.

Comprobación rápida de REST para enumerar modelos (sustituye PORT por el valor de status):
```cmd
curl -s http://localhost:PORT/v1/models
```

Consejos:
- Integración del SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Usar tu propio modelo (compilar): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Recursos de desarrollo de EdgeAI para Windows

Hemos creado una guía completa para los desarrolladores que se centran específicamente en la plataforma Windows. Este recurso ofrece información detallada sobre Windows AI Foundry, incluidas las API, las herramientas y las prácticas recomendadas para desarrollar EdgeAI en Windows.

### Plataforma Windows AI Foundry
La plataforma Windows AI Foundry ofrece un conjunto completo de herramientas y API diseñadas específicamente para desarrollar IA perimetral en dispositivos Windows. Incluye compatibilidad especializada con hardware acelerado por NPU, integración con Windows ML y técnicas de optimización específicas de la plataforma.

**Guía completa**: [Guía de desarrollo de EdgeAI para Windows](./windowdeveloper.md)

Esta guía abarca:
- Descripción general y componentes de la plataforma Windows AI Foundry
- API Phi Silica para una inferencia eficiente en hardware NPU
- API de visión artificial para el procesamiento de imágenes y OCR
- Integración y optimización del entorno de ejecución Windows ML
- CLI de Foundry Local para desarrollo y pruebas locales
- Estrategias de optimización de hardware para dispositivos Windows
- Ejemplos prácticos de implementación y prácticas recomendadas

### [AI Toolkit para el desarrollo de IA perimetral](./aitoolkit.md)
Para los desarrolladores que usan Visual Studio Code, la extensión AI Toolkit ofrece un entorno de desarrollo completo diseñado específicamente para crear, probar e implementar aplicaciones de IA perimetral. Este conjunto de herramientas agiliza todo el flujo de trabajo de desarrollo de IA perimetral en VS Code.

**Guía de desarrollo**: [AI Toolkit para el desarrollo de IA perimetral](./aitoolkit.md)

La guía de AI Toolkit abarca:
- Descubrimiento y selección de modelos para su implementación en el perímetro
- Flujos de trabajo de pruebas y optimización locales
- Integración de ONNX y Ollama para modelos perimetrales
- Técnicas de conversión y cuantización de modelos
- Desarrollo de agentes para escenarios perimetrales
- Evaluación y supervisión del rendimiento
- Preparación para la implementación y prácticas recomendadas

## Conclusión

Estas cinco implementaciones de EdgeAI demuestran la madurez y diversidad de las soluciones de IA perimetral disponibles hoy en día. Desde dispositivos perimetrales acelerados por hardware, como Jetson Orin Nano, hasta marcos de trabajo de software, como ONNX Runtime GenAI y Windows ML, los desarrolladores disponen de opciones sin precedentes para implementar aplicaciones inteligentes en el perímetro. 

El elemento común de todas estas plataformas es la democratización de las capacidades de IA, que pone el aprendizaje automático sofisticado al alcance de desarrolladores con distintos niveles de experiencia y para diversos casos de uso. Ya sea para crear aplicaciones móviles, software de escritorio o sistemas integrados, estas soluciones de EdgeAI proporcionan la base para la próxima generación de aplicaciones inteligentes que funcionan de manera eficiente y privada en el perímetro.

Cada plataforma ofrece ventajas únicas: Jetson Orin Nano para la computación perimetral acelerada por hardware, ONNX Runtime GenAI para el desarrollo móvil multiplataforma, Azure EdgeAI para la integración empresarial entre la nube y el perímetro, Windows ML para aplicaciones nativas de Windows y Foundry Local para implementaciones RAG centradas en la privacidad. En conjunto, representan un ecosistema completo para el desarrollo de EdgeAI.

[Siguiente: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->