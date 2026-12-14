# Capítulo 05: SLMOps: guía completa de las operaciones con modelos de lenguaje pequeños

## Descripción general

SLMOps (Operaciones con modelos de lenguaje pequeños) representa un enfoque revolucionario para la implementación de IA que prioriza la eficiencia, la rentabilidad y las capacidades de computación en el borde. Esta guía completa abarca todo el ciclo de vida de las operaciones de SLM, desde la comprensión de los conceptos fundamentales hasta la implementación de despliegues listos para producción.

---

## [Sección 1: Introducción a SLMOps](./01.IntroduceSLMOps.md)

**Revolucionando las operaciones de IA en el borde**

Este capítulo introductorio presenta el cambio de paradigma de las operaciones tradicionales de IA a gran escala a las operaciones con modelos de lenguaje pequeños (SLMOps). Descubrirás cómo SLMOps aborda los desafíos críticos de implementar IA a escala, manteniendo la eficiencia de costos y el cumplimiento de los requisitos de privacidad.

**Lo que aprenderás:**
- El surgimiento y la importancia de SLMOps en la estrategia moderna de IA
- Cómo los SLM conectan el rendimiento con la eficiencia de recursos
- Principios operativos básicos, como la gestión inteligente de recursos y una arquitectura que prioriza la privacidad
- Desafíos de implementación en el mundo real y sus soluciones
- Impacto estratégico en el negocio y ventajas competitivas

**Conclusión clave:** SLMOps democratiza la implementación de IA al hacer que las capacidades avanzadas de procesamiento del lenguaje sean accesibles para organizaciones con infraestructura técnica limitada, lo que permite ciclos de desarrollo más rápidos y costos operativos más predecibles.

---

## [Sección 2: Destilación de modelos: de la teoría a la práctica](./02.SLMOps-Distillation.md)

**Creación de modelos eficientes mediante la transferencia de conocimiento**

La destilación de modelos es la técnica fundamental para crear modelos más pequeños y eficientes que conservan el rendimiento de sus equivalentes de mayor tamaño. Este capítulo ofrece una guía completa para implementar flujos de trabajo de destilación que transfieren conocimiento de modelos docentes grandes a modelos estudiantes compactos.

**Lo que aprenderás:**
- Conceptos fundamentales y ventajas de la destilación de modelos
- Proceso de destilación en dos etapas: generación de datos sintéticos y entrenamiento del modelo estudiante
- Estrategias prácticas de implementación con modelos de última generación como DeepSeek V3 y Phi-4-mini
- Flujos de trabajo de destilación de Azure ML con ejemplos prácticos
- Procedimientos recomendados para el ajuste de hiperparámetros y las estrategias de evaluación
- Estudios de casos reales que demuestran mejoras significativas en costos y rendimiento

**Conclusión clave:** La destilación de modelos permite a las organizaciones reducir el tiempo de inferencia en un 85 % y los requisitos de memoria en un 95 %, conservando el 92 % de la precisión del modelo original, lo que hace que las capacidades avanzadas de IA puedan implementarse de forma práctica.

---

## [Sección 3: Ajuste fino: personalización de modelos para tareas específicas](./03.SLMOps-Finetuing.md)

**Adaptación de modelos preentrenados a tus requisitos específicos**

El ajuste fino transforma los modelos de propósito general en soluciones especializadas, adaptadas a tus casos de uso y dominios específicos. Este capítulo abarca desde el ajuste básico de parámetros hasta técnicas avanzadas como LoRA y QLoRA para personalizar modelos de forma eficiente.

**Lo que aprenderás:**
- Descripción completa de las metodologías de ajuste fino y sus aplicaciones
- Diferentes tipos de ajuste fino: ajuste fino completo y ajuste fino eficiente en parámetros (PEFT), y enfoques específicos para cada tarea
- Implementación práctica con Microsoft Olive y ejemplos concretos
- Técnicas avanzadas, como el entrenamiento con múltiples adaptadores y la optimización de hiperparámetros
- Procedimientos recomendados para la preparación de datos, la configuración del entrenamiento y la gestión de recursos
- Desafíos comunes y soluciones probadas para proyectos de ajuste fino exitosos

**Conclusión clave:** El ajuste fino con herramientas como Microsoft Olive permite a las organizaciones adaptar eficientemente los modelos preentrenados a necesidades específicas y optimizarlos para cumplir con las limitaciones de rendimiento y recursos, lo que hace que la IA de última generación sea accesible para diversas aplicaciones.

---

## [Sección 4: Implementación: puesta en marcha de modelos listos para producción](./04.SLMOps.Deployment.md)

**Llevar los modelos ajustados a producción con Foundry Local**

El capítulo final se centra en la fase crítica de implementación y abarca la conversión y cuantización de modelos, así como la configuración para producción. Aprenderás a implementar modelos cuantizados y ajustados con Foundry Local para lograr un rendimiento y un aprovechamiento de recursos óptimos.

**Lo que aprenderás:**
- Procedimientos completos de configuración del entorno e instalación de herramientas
- Técnicas de conversión y cuantización de modelos para distintos escenarios de implementación
- Configuración de implementaciones con Foundry Local y optimizaciones específicas para cada modelo
- Metodologías de evaluación comparativa del rendimiento y validación de calidad
- Solución de problemas comunes de implementación y estrategias de optimización
- Procedimientos recomendados de supervisión y mantenimiento en producción

**Conclusión clave:** Una configuración de implementación adecuada con técnicas de cuantización puede reducir el tamaño hasta en un 75 % y mantener una calidad aceptable del modelo, lo que permite realizar implementaciones eficientes en producción con diversas configuraciones de hardware.

---

## Primeros pasos

Esta guía está diseñada para acompañarte a lo largo de todo el recorrido de SLMOps, desde la comprensión de los conceptos fundamentales hasta la implementación de despliegues listos para producción. Cada capítulo se basa en el anterior y ofrece tanto conocimientos teóricos como habilidades prácticas de implementación.

Tanto si eres científico de datos y buscas optimizar la implementación de modelos, ingeniero de DevOps que implementa operaciones de IA o líder técnico que evalúa SLMOps para tu organización, esta guía completa te ofrece los conocimientos y las herramientas necesarios para implementar con éxito las operaciones con modelos de lenguaje pequeños.

**¿Todo listo para empezar?** Empieza por el capítulo 1 para comprender los principios fundamentales de SLMOps y sentar las bases de las técnicas avanzadas de implementación que se presentan en los capítulos siguientes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->