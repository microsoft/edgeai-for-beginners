# Capítulo 06: Sistemas de agentes basados en SLM: una descripción general completa

Este capítulo presenta los agentes de IA y los modelos de lenguaje pequeños (SLM) a través de tres lecciones: conceptos de agentes y una integración local documentada, llamadas a funciones y el Protocolo de contexto de modelo (MCP). Los ejemplos distinguen el código Python ejecutable de las comparaciones conceptuales para que puedas contrastar cada API con su documentación actual.

## [Sección 1: Fundamentos de los agentes de IA y los modelos de lenguaje pequeños](./01.IntroduceAgent.md)

La primera sección presenta los conceptos de agentes, los modelos pequeños y las ventajas y desventajas de la implementación en el perímetro. Incluye un ejemplo de Python documentado que usa Microsoft Agent Framework con Foundry Local. Las comparaciones con otros entornos de ejecución son conceptuales; no son instrucciones de instalación ni ejemplos de API verificados.

### Conceptos clave que se tratan:
- **Conceptos de agentes**: Cómo colaboran los modelos, las herramientas y las aplicaciones
- **Fundamentos de los SLM**: Cómo afectan el tamaño y las capacidades de los modelos locales a los requisitos del dispositivo
- **Ventajas y desventajas de la implementación en el perímetro**: Consideraciones sobre formatos de modelos, hardware e inferencia local
- **Integración documentada**: Un ejemplo de Python para conectar un agente a Foundry Local

La lección describe otros enfoques de ejecución en términos conceptuales. No afirma que el procesamiento local por sí solo garantice la privacidad, la seguridad o el funcionamiento sin conexión.

## [Sección 2: Llamadas a funciones en modelos de lenguaje pequeños](./02.FunctionCalling.md)

La segunda sección profundiza en las **capacidades de llamada a funciones**, el mecanismo que transforma modelos de lenguaje estáticos en agentes de IA dinámicos capaces de interactuar con el mundo real. Este análisis técnico exhaustivo abarca todo el flujo de trabajo, desde la detección de intenciones hasta la integración de respuestas.

### Áreas clave de implementación:
- **Flujo de trabajo sistemático**: Análisis detallado de la integración de herramientas, la definición de funciones, la detección de intenciones, la generación de resultados JSON y la ejecución externa
- **Integración con Foundry Local**: Un ejemplo de Python que usa el SDK actual y la estructura de solicitud de llamada a herramientas compatible con OpenAI
- **Patrones conceptuales**: Ejemplos de herramientas personalizadas, flujos de trabajo de varios pasos y validación del lado de la aplicación
- **Consideraciones para producción**: Limitación de frecuencia, registro de auditoría, medidas de seguridad y estrategias de optimización del rendimiento

La lección distingue el ejemplo ejecutable de Foundry Local de las integraciones conceptuales o alojadas externamente, que requieren su propia configuración actual de paquetes y servicios.

## [Sección 3: Protocolo de contexto de modelo (MCP) Integración](./03.IntroduceMCP.md)

La sección final presenta el **Protocolo de contexto de modelo (MCP)**, un estándar abierto para conectar aplicaciones de IA con herramientas y datos. Sus ejemplos usan el SDK oficial de Python `mcp` 2.3.0 y abarcan stdio y el transporte HTTP Streamable actual.

### Aspectos destacados de la integración:
- **Arquitectura del protocolo**: Hosts, clientes, servidores y las herramientas, los recursos y las instrucciones que exponen
- **Flujo actual del protocolo**: Metadatos de descubrimiento, solicitudes HTTP POST sin estado y respuestas asociadas a cada solicitud
- **Transportes**: stdio para subprocesos locales y HTTP Streamable para el acceso a través de la red; el flujo GET antiguo es obsoleto
- **Seguridad**: Validación de origen, vinculación local, autenticación, resultados de herramientas no confiables y aislamiento

MCP es independiente del tamaño del modelo y del proveedor. Conectar un servidor no hace que sus herramientas sean seguras automáticamente; la aplicación host debe validar los resultados y controlar los permisos.

## Implicaciones estratégicas

En conjunto, estas tres secciones avanzan desde los fundamentos de los agentes, pasando por las llamadas a funciones, hasta la interoperabilidad mediante MCP:

- **Elección del modelo** equilibra la calidad de las tareas con las limitaciones del dispositivo
- **Herramientas controladas por la aplicación** pueden ampliar las capacidades de un modelo
- **MCP** proporciona un protocolo compartido para conectar clientes y servidores
- **Los controles de seguridad** siguen siendo responsabilidad de la aplicación y del servidor

Las lecciones usan una integración local documentada cuando está disponible y señalan claramente como conceptuales los patrones de código no verificados. Confirma las versiones de los paquetes, las capacidades del modelo y el comportamiento de seguridad antes de adaptar los ejemplos a una aplicación.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->