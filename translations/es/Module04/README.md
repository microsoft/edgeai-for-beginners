# Capítulo 04: Conversión de formatos y cuantización de modelos - Descripción general del capítulo

La aparición de la IA de borde ha convertido la conversión de formatos y la cuantización de modelos en tecnologías esenciales para implementar capacidades sofisticadas de aprendizaje automático en dispositivos con recursos limitados. Este capítulo integral ofrece una guía completa para comprender, implementar y optimizar modelos destinados a escenarios de implementación en el borde.

## 📚 Estructura del capítulo y ruta de aprendizaje

Este capítulo está organizado en siete secciones progresivas, cada una basada en la anterior, para ofrecer una comprensión integral de la optimización de modelos para la computación en el borde:

---

## [Sección 1: Fundamentos de la conversión de formatos y la cuantización de modelos](./01.Introduce.md)

### 🎯 Descripción general
Esta sección fundamental establece el marco teórico para la optimización de modelos en entornos de computación en el borde y abarca los niveles de precisión de cuantización, desde 1 bit hasta 8 bits, así como las principales estrategias de conversión de formatos.

**Temas principales:**
- Marco de clasificación de precisión (precisión ultrabaja, baja y media)
- Ventajas y casos de uso de los formatos GGUF y ONNX
- Beneficios de la cuantización para la eficiencia operativa y la flexibilidad de implementación
- Pruebas de rendimiento y comparaciones de huella de memoria

**Resultados de aprendizaje:**
- Comprender los límites y las clasificaciones de la cuantización
- Identificar las técnicas adecuadas de conversión de formatos
- Aprender estrategias avanzadas de optimización para la implementación en el borde

---

## [Sección 2: Guía de implementación de Llama.cpp](./02.Llamacpp.md)

### 🎯 Descripción general
Un tutorial integral para implementar Llama.cpp, un potente marco de C++ que permite inferir modelos de lenguaje grandes de forma eficiente y con una configuración mínima en diversas configuraciones de hardware.

**Temas principales:**
- Instalación en las plataformas Windows, macOS y Linux
- Conversión al formato GGUF y distintos niveles de cuantización (Q2_K a Q8_0)
- Aceleración por hardware con CUDA, Metal, OpenCL y Vulkan
- Integración con Python y estrategias de implementación en producción

**Resultados de aprendizaje:**
- Dominar la instalación multiplataforma y la compilación desde el código fuente
- Implementar técnicas de cuantización y optimización de modelos
- Implementar modelos en modo servidor con integración de API REST

---

## [Sección 3: Suite de optimización Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Descripción general
Exploración de Microsoft Olive, un conjunto de herramientas de optimización de modelos con reconocimiento del hardware que incluye más de 40 componentes de optimización integrados y está diseñado para implementar modelos de nivel empresarial en diversas plataformas de hardware.

**Temas principales:**
- Funciones de autooptimización con cuantización dinámica y estática
- Inteligencia con reconocimiento del hardware para la implementación en CPU, GPU y NPU
- Compatibilidad con modelos populares (Llama, Phi, Qwen, Gemma) listas para usar
- Integración empresarial con Azure ML y flujos de trabajo de producción

**Resultados de aprendizaje:**
- Aprovechar la optimización automatizada para diversas arquitecturas de modelos
- Implementar estrategias de despliegue multiplataforma
- Establecer canalizaciones de optimización listas para la empresa

---

## [Sección 4: Suite de optimización del kit de herramientas OpenVINO](./04.openvino.md)

### 🎯 Descripción general
Exploración integral del kit de herramientas OpenVINO de Intel, una plataforma de código abierto para implementar soluciones de IA de alto rendimiento en entornos de nube, locales y de borde, con capacidades avanzadas del Neural Network Compression Framework (NNCF) capacidad.

**Temas principales:**
- Implementación multiplataforma con aceleración por hardware (CPU, GPU, VPU, aceleradores de IA)
- Neural Network Compression Framework (NNCF) para cuantización y poda avanzadas
- OpenVINO GenAI para la optimización e implementación de modelos de lenguaje grandes
- Capacidades de servidor de modelos de nivel empresarial y estrategias de implementación escalables

**Resultados de aprendizaje:**
- Dominar los flujos de trabajo de conversión y optimización de modelos con OpenVINO
- Implementar técnicas avanzadas de cuantización con NNCF
- Implementar modelos optimizados en diversas plataformas de hardware con Model Server

---

## [Sección 5: Análisis detallado del marco Apple MLX](./05.AppleMLX.md)

### 🎯 Descripción general
Cobertura integral de Apple MLX, un marco revolucionario diseñado específicamente para el aprendizaje automático eficiente en Apple Silicon, con énfasis en las capacidades de los modelos de lenguaje grandes y la implementación local.

**Temas principales:**
- Ventajas de la arquitectura de memoria unificada y Metal Performance Shaders
- Compatibilidad con los modelos LLaMA, Mistral, Phi-3, Qwen y Code Llama
- Ajuste fino con LoRA para personalizar modelos de forma eficiente
- Integración con Hugging Face y compatibilidad con la cuantización (de 4 y 8 bits)

**Resultados de aprendizaje:**
- Dominar la optimización para Apple Silicon en la implementación de LLM
- Implementar técnicas de ajuste fino y personalización de modelos
- Crear aplicaciones de IA empresariales con funciones de privacidad mejoradas

---

## [Sección 6: Síntesis del flujo de trabajo de desarrollo de IA de borde](./06.workflow-synthesis.md)

### 🎯 Descripción general
Síntesis integral de todos los marcos de optimización en flujos de trabajo unificados, matrices de decisión y prácticas recomendadas para implementar IA de borde lista para producción en diversas plataformas y casos de uso, incluidos dispositivos móviles, equipos de escritorio y entornos de nube.

**Temas principales:**
- Arquitectura de flujo de trabajo unificada que integra varios marcos de optimización
- Árboles de decisión para seleccionar marcos y análisis de las compensaciones de rendimiento
- Validación de la preparación para producción y estrategias integrales de implementación
- Estrategias para preparar el futuro ante la aparición de nuevo hardware y arquitecturas de modelos

**Resultados de aprendizaje:**
- Dominar la selección sistemática de marcos según los requisitos y las limitaciones
- Implementar canalizaciones de IA de borde de nivel de producción con supervisión integral
- Diseñar flujos de trabajo adaptables que evolucionen con las tecnologías y los requisitos emergentes

---

## [Sección 7: Suite de optimización Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Descripción general
Exploración integral de Qualcomm QNN (Red neuronal de Qualcomm), un marco unificado de inferencia de IA diseñado para aprovechar la arquitectura de computación heterogénea de Qualcomm, que incluye NPU Hexagon, GPU Adreno y CPU Kryo, y así ofrecer el máximo rendimiento y eficiencia energética en dispositivos móviles y de borde.

**Temas principales:**
- Computación heterogénea con acceso unificado a NPU, GPU y CPU
- Optimización con reconocimiento del hardware para plataformas Snapdragon y distribución inteligente de cargas de trabajo
- Técnicas avanzadas de cuantización (INT8, INT16, precisión mixta) para la implementación móvil
- Inferencia de bajo consumo optimizada para dispositivos con batería y aplicaciones en tiempo real

**Resultados de aprendizaje:**
- Dominar la aceleración por hardware de Qualcomm para la implementación de IA móvil
- Implementar estrategias de optimización de bajo consumo para la computación en el borde
- Implementar modelos listos para producción en el ecosistema de Qualcomm con un rendimiento óptimo

---

## 🎯 Resultados de aprendizaje del capítulo

Al completar este capítulo integral, los lectores lograrán lo siguiente:

### **Dominio técnico**
- Comprensión profunda de los límites de la cuantización y sus aplicaciones prácticas
- Experiencia práctica con varios marcos de optimización
- Habilidades de implementación en producción para entornos de computación en el borde

### **Comprensión estratégica**
- Capacidad para seleccionar optimizaciones con reconocimiento del hardware
- Toma de decisiones fundamentadas sobre las compensaciones de rendimiento
- Estrategias de implementación y supervisión listas para la empresa

### **Pruebas de rendimiento**

| Marco | Cuantización | Uso de memoria | Mejora de velocidad | Caso de uso |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2-3x | Implementación multiplataforma |
| Olive | INT4 | reducción del 60-75 % | 2-6x | Flujos de trabajo empresariales |
| OpenVINO | INT8/INT4 | reducción del 50-75 % | 2-5x | Optimización para hardware Intel |
| QNN | INT8/INT4 | reducción del 50-80 % | 5-15x | Dispositivos móviles Qualcomm/de borde |
| MLX | 4 bits | ~4 GB | 2-4x | Optimización para Apple Silicon |

## 🚀 Próximos pasos y aplicaciones avanzadas

- [Laboratorio opcional: ejecutar modelos de lenguaje cuantizados en NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Ejecuta un modelo GGUF cuantizado en la CPU ARM64 con llama.cpp y prueba un
  benchmark ONNX independiente con la CPU y la configuración del proveedor Neutron.

Este capítulo proporciona una base completa para:
- Desarrollo de modelos personalizados para dominios específicos
- Investigación sobre la optimización de la IA de borde
- Desarrollo de aplicaciones comerciales de IA
- Implementaciones de IA de borde empresariales a gran escala

Los conocimientos de estas siete secciones ofrecen un conjunto integral de herramientas para desenvolverse en el panorama, en rápida evolución, de la optimización e implementación de modelos de IA de borde.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->