# Introducción a la IA en el edge para principiantes

![Introducción a la IA en el edge](../../translated_images/es/cover.eb18d1b9605d754b.webp)

Te damos la bienvenida a tu recorrido por la **inteligencia artificial en el edge** : un enfoque revolucionario que lleva la potencia de la IA directamente al lugar donde se crean los datos y deben tomarse las decisiones. Esta introducción sentará las bases para comprender por qué la IA en el edge representa el futuro de la computación inteligente y cómo puedes dominar su implementación.

## ¿Qué es la IA en el edge?

La IA en el edge representa un cambio fundamental respecto al procesamiento de IA tradicional basado en la nube hacia la **inteligencia local en el dispositivo**. En lugar de enviar datos a servidores remotos, la IA en el edge procesa la información directamente en dispositivos edge: teléfonos inteligentes, sensores IoT, equipos industriales, vehículos autónomos y sistemas integrados.

### El paradigma de la IA en el edge

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Cuando una aplicación realiza inferencias localmente en lugar de llamar a un servicio en la nube, puede evitar ese viaje de ida y vuelta por la red:
- **Menor latencia** cuando el modelo y los datos necesarios están disponibles localmente; el tiempo de respuesta real depende del dispositivo y la carga de trabajo
- **Mayor control sobre los datos** porque una aplicación puede procesarlos localmente en lugar de enviarlos a un servicio en la nube
- **Funcionamiento sin conexión** cuando la aplicación, el modelo y sus dependencias no requieren conexión de red
- **Menor transferencia de datos** y potencialmente menos uso de computación en la nube, compensado por los costes de hardware local, energía y mantenimiento

## Por qué la IA en el edge importa ahora

### La convergencia perfecta de la innovación

Tres tendencias tecnológicas han convergido para hacer que la IA en el edge no solo sea posible, sino esencial:

1. **Revolución del hardware**: Los chipsets modernos (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) ahora integran aceleración de IA en formatos compactos y eficientes en consumo energético
2. **Optimización de modelos**: Los modelos de lenguaje pequeños (SLM) pueden reducir los requisitos de implementación, pero la calidad y el uso de recursos dependen del modelo, la tarea, el hardware y el método de optimización
3. **Demanda del mundo real**: Las industrias necesitan una IA instantánea, privada y fiable que las soluciones en la nube no pueden ofrecer

### Factores empresariales clave

**Privacidad y cumplimiento normativo**
- Sanidad: proteger la información de los pacientes y cumplir los requisitos aplicables a la organización y la implementación
- Finanzas: aplicar requisitos de gobernanza y residencia de datos al procesamiento de transacciones
- Fabricación: proteger los datos operativos y de propiedad exclusiva frente al acceso no autorizado

**Requisitos de rendimiento**
- Vehículos autónomos: decisiones críticas para la vida en milisegundos
- Automatización industrial: control de calidad y supervisión de seguridad en tiempo real
- Videojuegos y RA/RV: las experiencias inmersivas exigen una latencia imperceptible

**Eficiencia económica**
- Telecomunicaciones: procesamiento local de millones de lecturas de sensores IoT
- Comercio minorista: análisis en tienda sin enormes costes de ancho de banda
- Ciudades inteligentes: inteligencia distribuida entre miles de dispositivos

## Industrias transformadas por la IA en el edge

### 🏭 **Fabricación e Industria 4.0**
- **Mantenimiento predictivo**: Los modelos de IA en equipos industriales predicen fallos antes de que ocurran
- **Control de calidad**: Detección de defectos en tiempo real en las líneas de producción
- **Supervisión de seguridad**: Detección y respuesta inmediatas ante peligros
- **Cadena de suministro**: Gestión inteligente del inventario en cada nodo

**Ejemplo de caso de uso**: Un modelo local puede analizar los datos de los sensores del equipo y ayudar a señalar condiciones que el equipo de mantenimiento debe investigar.

### 🏥 **Sanidad y dispositivos médicos**
- **Diagnóstico por imágenes**: Análisis de radiografías y resonancias magnéticas con IA en el punto de atención
- **Monitorización de pacientes**: Evaluación continua de la salud mediante dispositivos ponibles
- **Asistencia quirúrgica**: Orientación en tiempo real durante los procedimientos
- **Descubrimiento de fármacos**: Procesamiento local de simulaciones moleculares

**Ejemplo de caso de uso**: Un flujo de trabajo de diagnóstico por imágenes puede ejecutar un modelo cerca del dispositivo para ayudar a priorizar imágenes para la revisión clínica. Todo uso clínico requiere validación y supervisión adecuadas.

### 🚗 **Sistemas autónomos y transporte**
- **Vehículos autónomos**: Toma de decisiones en fracciones de segundo para la navegación y la seguridad
- **Gestión del tráfico**: Control inteligente de intersecciones y optimización del flujo
- **Operaciones de flotas**: Optimización de rutas en tiempo real y supervisión del estado de los vehículos
- **Logística**: Robots autónomos de almacén y sistemas de reparto

**Ejemplo de caso de uso**: Un vehículo puede procesar datos de sensores localmente para respaldar funciones de navegación y asistencia al conductor. Los sistemas críticos para la seguridad requieren una validación rigurosa.

### 🏙️ **Ciudades e infraestructuras inteligentes**
- **Seguridad pública**: Detección de amenazas y respuesta ante emergencias en tiempo real
- **Gestión energética**: Optimización de redes eléctricas inteligentes e integración de energías renovables
- **Monitorización medioambiental**: Seguimiento de la calidad del aire, la contaminación acústica y el clima
- **Planificación urbana**: Análisis del flujo del tráfico y optimización de infraestructuras

**Ejemplo de caso de uso**: Un sistema de tráfico puede procesar localmente los datos de cámaras o sensores y compartir solo la información necesaria para la gestión del tráfico.

### 📱 **Tecnología de consumo y dispositivos móviles**
- **IA en teléfonos inteligentes**: Fotografía mejorada, asistentes de voz y personalización
- **Hogares inteligentes**: Automatización inteligente y sistemas de seguridad
- **Dispositivos ponibles**: Monitorización de la salud y optimización de la actividad física
- **Videojuegos**: Mejora de gráficos en tiempo real y optimización del juego

**Ejemplo de caso de uso**: Los teléfonos y PC pueden ejecutar modelos de imágenes y lenguaje localmente para ofrecer funciones como la mejora de imágenes o la traducción.

## Modelos de lenguaje pequeños: el motor de la IA en el edge

### ¿Qué son los modelos de lenguaje pequeños (SLM)?

Los modelos de lenguaje pequeños (SLM) son modelos de lenguaje diseñados o adaptados para utilizar menos recursos que muchos modelos de lenguaje grandes. Su tamaño y capacidades varían según el modelo:

- **Phi-4**: Un miembro de la familia de modelos con 14B parámetros, diseñado para tareas de razonamiento y lenguaje
- **Gemma 3**: La familia de modelos de Google, con distintos tamaños y capacidades según la variante
- **Mistral**: Una familia de modelos de lenguaje; comprueba la licencia y los requisitos de implementación del modelo seleccionado
- **Qwen**: Una familia de modelos multilingües cuyas capacidades y licencias varían según la versión

### Las ventajas de los SLM

| Característica | Modelos de lenguaje grandes | Modelos de lenguaje pequeños |
|------------|----------------------|----------------------|
| **Tamaño** | A menudo grande, pero varía según el modelo | A menudo más pequeño, pero varía según el modelo |
| **Memoria** | Depende del modelo, el contexto y la configuración de servicio | Depende del modelo, la cuantización, el contexto y el entorno de ejecución |
| **Velocidad de inferencia** | Mídela para el modelo y la carga de trabajo | Mídela en el dispositivo de destino y con la carga de trabajo prevista |
| **Implementación** | Normalmente se alojan en servidores | Pueden ejecutarse en PC, teléfonos o dispositivos integrados que cumplan sus requisitos |
| **Coste** | Puede incluir costes continuos de alojamiento y uso | Evita algunos costes de inferencia en la nube, pero sigue utilizando hardware y energía locales |
| **Privacidad** | El tratamiento de datos depende del servicio y su configuración | El procesamiento local puede mantener los datos en el dispositivo si la aplicación está configurada para ello |

### Una comprobación realista del rendimiento

Los SLM pueden realizar tareas útiles en hardware limitado, pero no existe una única cifra de rendimiento aplicable a todos los modelos y tareas. Compara las opciones con indicaciones representativas y mide la latencia, la calidad y el uso de recursos en el hardware donde tengas previsto implementarlas.

Según el modelo y el entorno de ejecución, las aplicaciones con SLM pueden permitir conversaciones, asistencia para programar, traducción y resumen de documentos.

## Objetivos de aprendizaje

Al completar este curso de EdgeAI para principiantes, podrás:

### 🎯 **Conocimientos básicos**
- Comprender los factores técnicos y empresariales que impulsan la adopción de la IA en el edge
- Comparar las arquitecturas de IA en el edge y en la nube, y sus casos de uso adecuados
- Identificar las características y capacidades de distintas familias de SLM
- Analizar los requisitos de hardware para implementar IA en el edge

### 🛠️ **Habilidades técnicas**
- Implementar SLM en diversas plataformas (Windows, dispositivos móviles, sistemas integrados e híbridos de nube y edge)
- Optimizar modelos para las limitaciones del edge mediante cuantización, poda y compresión
- Implementar aplicaciones de IA en el edge listas para producción, con supervisión y escalado
- Crear sistemas multiagente y marcos de llamada a funciones para flujos de trabajo complejos

### 🏗️ **Implementación práctica**
- Crear aplicaciones de chat con cambio local de modelos y gestión de conversaciones
- Desarrollar RAG (Generación aumentada por recuperación) con procesamiento local de documentos
- Crear enrutadores de modelos que seleccionen de forma inteligente entre modelos de IA especializados
- Diseñar marcos de API con transmisión en flujo, supervisión del estado y gestión de errores

### 🚀 **Implementación en producción**
- Establecer canalizaciones de SLMOps para el control de versiones, las pruebas y la implementación de modelos
- Implementar prácticas recomendadas de seguridad para aplicaciones de IA en el edge
- Diseñar arquitecturas escalables que equilibren el procesamiento en el edge y en la nube
- Crear estrategias de supervisión y mantenimiento para sistemas de IA en el edge en producción

## Resultados del aprendizaje

Al finalizar el curso, podrás:

### **Dominio técnico**
✅ **Implementar soluciones de IA en el edge listas para producción** en plataformas Windows, móviles e integradas  
✅ **Evaluar la optimización de modelos para las limitaciones del edge**, incluidos sus efectos en el tamaño, la latencia y la calidad de las tareas
✅ **Crear sistemas de agentes inteligentes** con llamadas a funciones y orquestación de varios modelos  
✅ **Crear arquitecturas híbridas escalables de edge y nube** para aplicaciones empresariales

### **Aplicaciones industriales**
✅ **Diseñar soluciones de fabricación** para el mantenimiento predictivo y el control de calidad  
✅ **Desarrollar aplicaciones sanitarias** con procesamiento de datos de pacientes que cumpla los requisitos de privacidad  
✅ **Crear sistemas automotrices** para la toma de decisiones en tiempo real y la seguridad  
✅ **Crear infraestructura para ciudades inteligentes** para la supervisión del tráfico, la seguridad y el medioambiente

### **Progreso profesional**
✅ **Arquitecto de soluciones de IA en el edge**: Diseñar estrategias integrales de IA en el edge  
✅ **Ingeniero de ML (Especialización en edge)**: Optimizar e implementar modelos en entornos edge  
✅ **Desarrollador de IA para IoT**: Crear sistemas IoT inteligentes con procesamiento local  
✅ **Desarrollador de IA móvil**: Crear aplicaciones móviles basadas en IA con inferencia local

## Estructura del curso

Este curso sigue un **enfoque de dominio progresivo**:

### **Fase 1: Fundamentos** (Módulos 01-02)
Desarrolla una comprensión conceptual y explora las familias de modelos

### **Fase 2: Implementación** (Módulos 03-04) 
Domina las técnicas de implementación y optimización

### **Fase 3: Producción** (Módulos 05-06)
Aprende SLMOps y marcos avanzados de agentes

### **Fase 4: Especialización** (Módulos 07-08)
Implementación específica para cada plataforma y ejemplos completos

## Indicadores de éxito

Haz un seguimiento de tu progreso con estos resultados concretos:

- **Proyectos de portafolio**: Completa y documenta una o más aplicaciones de ejemplo
- **Pruebas de rendimiento**: Mide la latencia del modelo y el uso de recursos en el dispositivo edge que elijas
- **Plataformas de destino**: Aplicaciones en ejecución en plataformas Windows, móviles e integradas
- **Preparación empresarial**: Soluciones con marcos de supervisión, escalado y seguridad

## Cómo empezar

¿Listo para transformar tu comprensión de la implementación de IA? Tu recorrido comienza con el **[Módulo 01: Fundamentos de EdgeAI](./Module01/README.md)**, donde explorarás los fundamentos técnicos que hacen posible la IA en el edge y examinarás casos prácticos reales de líderes del sector.

**Siguiente paso**: [📚 Módulo 01 - Fundamentos de EdgeAI →](./Module01/README.md)

---

**El futuro de la IA es local, inmediato y privado. Domina la IA en el edge para crear la próxima generación de aplicaciones inteligentes.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->