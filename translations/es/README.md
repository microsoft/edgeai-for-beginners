# EdgeAI para principiantes 


![Imagen de portada del curso](../../translated_images/es/cover.eb18d1b9605d754b.webp)

[![Colaboradores de GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Problemas de GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Solicitudes de incorporación de cambios de GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Se aceptan solicitudes de incorporación de cambios](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Sigue estos pasos para empezar a usar estos recursos:

1. **Bifurca el repositorio**: Haz clic en [![Bifurcaciones de GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Clona el repositorio**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Únete a Discord de Azure AI Foundry y conoce a expertos y otros desarrolladores**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Compatibilidad con varios idiomas

#### Traducciones mantenidas con [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (Simplificado)](../zh-CN/README.md) | [Chino (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (Tradicional, Macao)](../zh-MO/README.md) | [Chino (Tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malayalam](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Panyabí (Gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **¿Prefieres clonar localmente??**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonar sin las traducciones, usa una extracción dispersa:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Así tendrás todo lo necesario para completar el curso con una descarga mucho más rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Si quieres que se admitan otros idiomas, puedes ver la lista [aquí](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Introducción

Te damos la bienvenida a **EdgeAI para principiantes** : tu recorrido integral por el transformador mundo de la inteligencia artificial en el borde. Este curso conecta las potentes capacidades de la IA con su implementación práctica y real en dispositivos de borde, y te permite aprovechar el potencial de la IA directamente donde se generan los datos y deben tomarse decisiones.

### Lo que aprenderás

Este curso te lleva desde los conceptos fundamentales hasta las implementaciones listas para producción e incluye:
- **Modelos de lenguaje pequeños (SLM)** optimizados para su implementación en el borde
- **Optimización adaptada al hardware** en diversas plataformas
- **Inferencia en tiempo real** con capacidades de protección de la privacidad
- **Implementación en producción** estrategias para aplicaciones empresariales

### Por qué es importante la IA en el borde

La IA en el borde supone un cambio de paradigma que aborda desafíos actuales fundamentales:
- **Privacidad y seguridad**: Procesa datos confidenciales localmente, sin exponerlos a la nube
- **Rendimiento en tiempo real**: Elimina la latencia de red en aplicaciones donde el tiempo es crítico
- **Eficiencia de costos**: Reduce los gastos de ancho de banda y computación en la nube
- **Operaciones resilientes**: Mantén la funcionalidad durante las interrupciones de red
- **Cumplimiento normativo**: Cumple los requisitos de soberanía de datos

### IA en el borde

La IA en el borde consiste en ejecutar algoritmos de IA y modelos de lenguaje localmente en hardware, cerca de donde se generan los datos, sin depender de recursos en la nube para la inferencia. Reduce la latencia, mejora la privacidad y permite tomar decisiones en tiempo real.

### Principios fundamentales:
- **Inferencia en el dispositivo**: Los modelos de IA se ejecutan en dispositivos de borde (teléfonos, enrutadores, microcontroladores y PC industriales)
- **Capacidad sin conexión**: Funciona sin una conexión permanente a Internet
- **Baja latencia**: Respuestas inmediatas adecuadas para sistemas en tiempo real
- **Soberanía de datos**: Mantiene los datos confidenciales localmente, mejorando la seguridad y el cumplimiento normativo

### Modelos de lenguaje pequeños (SLM)

Los SLM, como Phi-4, Mistral-7B y Gemma, son versiones optimizadas de LLM más grandes, entrenadas o destiladas para ofrecer:
- **Menor uso de memoria**: Uso eficiente de la memoria limitada de los dispositivos de borde
- **Menor demanda de recursos de cómputo**: Optimizados para el rendimiento de CPU y GPU de borde
- **Tiempos de inicio más rápidos**: Inicialización rápida para aplicaciones con gran capacidad de respuesta

Permiten aprovechar capacidades avanzadas de PLN sin dejar de cumplir las limitaciones de:
- **Sistemas integrados**: Dispositivos de IoT y controladores industriales
- **Dispositivos móviles**: Teléfonos inteligentes y tabletas con capacidades sin conexión
- **Dispositivos de IoT**: Sensores y dispositivos inteligentes con recursos limitados
- **Servidores de borde**: Unidades de procesamiento local con recursos de GPU limitados
- **Computadoras personales**: Escenarios de implementación en equipos de escritorio y portátiles

## Módulos del curso y navegación

| Módulo | Tema | Área de enfoque | Contenido clave | Nivel | Duración |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Introducción a EdgeAI](./introduction.md) | Fundamentos y contexto | Descripción general de EdgeAI • Aplicaciones industriales • Introducción a SLM • Objetivos de aprendizaje | Principiante | 1-2 horas |
| [📚 01](../../Module01) | [Fundamentos de EdgeAI](./Module01/README.md) | Comparación entre la IA en la nube y en el borde | Fundamentos de EdgeAI • Casos prácticos del mundo real • Guía de implementación • Implementación en el borde | Principiante | 3-4 horas |
| [🧠 02](../../Module02) | [Fundamentos de los modelos SLM](./Module02/README.md) | Familias de modelos y arquitectura | Familia Phi • Familia Qwen • Familia Gemma • BitNET • μModel • Phi-Silica | Principiante | 4-5 horas |
| [🚀 03](../../Module03) | [Práctica de implementación de SLM](./Module03/README.md) | Implementación local y en la nube | Aprendizaje avanzado • Entorno local • Implementación en la nube | Intermedio | 4-5 horas |
| [⚙️ 04](../../Module04) | [Kit de herramientas para la optimización de modelos](./Module04/README.md) | Optimización multiplataforma | Introducción • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Síntesis del flujo de trabajo | Intermedio | 5-6 horas |
| [🔧 05](../../Module05) | [SLMOps en producción](./Module05/README.md) | Operaciones de producción | Introducción a SLMOps • Destilación de modelos • Ajuste fino • Implementación en producción | Avanzado | 5-6 horas |
| [🤖 06](../../Module06) | [Agentes de IA y llamadas a funciones](./Module06/README.md) | Marcos de trabajo de agentes y MCP | Introducción a los agentes • Llamadas a funciones • Protocolo de contexto de modelo | Avanzado | 4-5 horas |
| [💻 07](../../Module07) | [Implementación en plataformas](./Module07/README.md) | Ejemplos multiplataforma | AI Toolkit • Foundry Local • Desarrollo para Windows | Avanzado | 3-4 horas |
| [🏭 08](../../Module08) | [Kit de herramientas de Foundry Local](./Module08/README.md) | Ejemplos listos para producción | Aplicaciones de ejemplo (consulta los detalles a continuación) | Experto | Variable; consulta las estimaciones por sección |

### 🏭 **Módulo 08: Aplicaciones de ejemplo**

- [01: Inicio rápido de chat REST](./Module08/samples/01/README.md)
- [02: Integración del SDK de OpenAI](./Module08/samples/02/README.md)
- [03: Detección y evaluación comparativa de modelos](./Module08/samples/03/README.md)
- [04: Aplicación RAG con Chainlit](./Module08/samples/04/README.md)
- [05: Orquestación multiagente](./Module08/samples/05/README.md)
- [06: Enrutador de modelos como herramientas](./Module08/samples/06/README.md)
- [07: Cliente de API directo](./Module08/samples/07/README.md)
- [08: Aplicación de chat para Windows 11](./Module08/samples/08/README.md)
- [09: Sistema multiagente avanzado](./Module08/samples/09/README.md)
- [10: Marco de trabajo de Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Taller: ruta de aprendizaje práctica**

Materiales completos para el taller práctico, con implementaciones listas para producción:

- **[Guía del taller](./Workshop/Readme.md)** - Objetivos de aprendizaje, resultados y navegación por los recursos completos
- **Ejemplos de Python** (6 sesiones) - Actualizados con prácticas recomendadas, manejo de errores y documentación completa
- **Cuadernos de Jupyter** (8 interactivos) - Tutoriales paso a paso con evaluaciones comparativas y supervisión del rendimiento
- **Guías de las sesiones** - Guías detalladas en Markdown para cada sesión del taller
- **Herramientas de validación** - Scripts para verificar la calidad del código y ejecutar pruebas básicas

**Lo que crearás:**
- Aplicaciones de chat de IA local con compatibilidad con transmisión en tiempo real
- Canalizaciones RAG con evaluación de calidad (RAGAS)
- Herramientas de evaluación comparativa y comparación de varios modelos
- Sistemas de orquestación multiagente
- Enrutamiento inteligente de modelos con selección basada en tareas

### 🎙️ **Taller práctico sobre agentes: AI Podcast Studio**

Crea desde cero una canalización de producción de pódcast impulsada por IA! En este taller inmersivo aprenderás a crear un sistema multiagente completo que transforma ideas en episodios de pódcast profesionales.

**[🎬 Inicia el taller de AI Podcast Studio](./WorkshopForAgentic/README.md)**

**Tu misión**: Lanza «Future Bytes», un pódcast tecnológico impulsado por completo por los agentes de IA que tú mismo crearás. Sin dependencias de la nube ni costos de API: todo se ejecuta localmente en tu equipo.

**Qué hace que esto sea único:**
- **🤖 Orquestación multiagente real** - Crea agentes de IA especializados que investigan, escriben y producen audio
- **🎯 Canalización de producción completa** - Desde la selección del tema hasta el audio final del pódcast
- **💻 Implementación 100 % local** - Usa Ollama y modelos locales (Qwen-3-8B) para disfrutar de privacidad y control totales
- **🎤 Integración de texto a voz** - Convierte guiones en conversaciones naturales con varios interlocutores
- **✋ Flujos de trabajo con intervención humana** - Los pasos de aprobación garantizan la calidad sin dejar de automatizar

**Recorrido de aprendizaje en tres actos:**

| Acto | Enfoque | Habilidades clave | Duración |
|-----|-------|------------|----------|
| **[Acto 1: Conoce a tus asistentes de IA](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Crea tu primer agente de IA | Integración de herramientas • Búsqueda web • Resolución de problemas • Razonamiento agéntico | 2-3 h |
| **[Acto 2: Forma tu equipo de producción](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Orquesta varios agentes | Coordinación de equipos • Flujos de aprobación • Interfaz DevUI • Supervisión humana | 3-4 h |
| **[Acto 3: Da vida a tu podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Genera audio para podcasts | Texto a voz • Síntesis con varios interlocutores • Audio de formato largo • Automatización completa | 2-3 h |

**Tecnologías utilizadas:**
- **Microsoft Agent Framework** - Orquestación y coordinación multiagente
- **Ollama** - Entorno de ejecución de modelos de IA locales (no se requiere la nube)
- **Qwen-3-8B** - Modelo de lenguaje de código abierto optimizado para tareas agénticas
- **API de texto a voz** - Síntesis de voz natural para generar podcasts

**Compatibilidad con hardware:**
- ✅ **Modo CPU** - Funciona en cualquier computadora moderna (Se recomiendan 8 GB o más de RAM)
- 🚀 **Aceleración de GPU** - Inferencia significativamente más rápida con GPU de/AMD y NVIDIA
- ⚡ **Compatibilidad con NPU** - Aceleración de unidades de procesamiento neuronal de nueva generación

**Ideal para:**
- Desarrolladores que estén aprendiendo sobre sistemas de IA multiagente
- Cualquier persona interesada en la automatización y los flujos de trabajo de IA
- Creadores de contenido que exploran la producción asistida por IA
- Estudiantes que estudian patrones prácticos de orquestación de IA

**Empieza a crear**: [🎙️ Taller de estudio de podcasts con IA →](./WorkshopForAgentic/README.md)

### 📊 **Resumen de la ruta de aprendizaje**
- **Ruta para principiantes**: Módulos 01-02, que abarcan los fundamentos de Edge AI y las familias de modelos SLM
- **Ruta intermedia**: Módulos 03-04, que abarcan la implementación local y en la nube, y la optimización de modelos
- **Ruta avanzada**: Módulos 05-07, que abarcan SLMOps, agentes de IA y la implementación de plataformas
- **Ruta experta**: Módulo 08, con diez ejemplos de Foundry Local

## Lo que crearás

### 🎯 Competencias básicas
- **Arquitectura de Edge AI**: Diseña sistemas de IA que prioricen el procesamiento local con integración en la nube
- **Optimización de modelos**: Cuantiza y comprime modelos para implementarlos en el borde; después, mide la calidad y el rendimiento en el dispositivo de destino
- **Implementación multiplataforma**: Sistemas híbridos de Windows, móviles, integrados y de nube y borde
- **Operaciones en producción**: Supervisión, escalado y mantenimiento de IA en el borde en producción

### 🏗️ Proyectos prácticos
- **Aplicaciones de chat con Foundry Local**: Aplicación nativa para Windows 11 con cambio de modelos
- **Sistemas multiagente**: Coordinador con agentes especializados para flujos de trabajo complejos  
- **Aplicaciones RAG**: Procesamiento local de documentos con búsqueda vectorial
- **Enrutadores de modelos**: Selección inteligente de modelos según el análisis de la tarea
- **Marcos de API**: Clientes listos para producción con transmisión y supervisión del estado
- **Herramientas multiplataforma**: LangChain/Patrones de integración de Semantic Kernel

### 🏢 Aplicaciones industriales
**Manufactura** • **Atención médica** • **Vehículos autónomos** • **Ciudades inteligentes** • **Aplicaciones móviles**

## Inicio rápido

**Ruta de aprendizaje recomendada** (el tiempo depende de los módulos, ejemplos y ejercicios que elijas):

0. **📖 Introducción** ([Introduction.md](./introduction.md)): Fundamentos de EdgeAI + contexto industrial + marco de aprendizaje
1. **📚 Fundamentos** (Módulos 01-02): Conceptos de EdgeAI + familias de modelos SLM
2. **⚙️ Optimización** (Módulos 03-04): Marcos de implementación + cuantización  
3. **🚀 Producción** (Módulos 05-06): SLMOps + agentes de IA + llamada a funciones
4. **💻 Implementación** (Módulos 07-08): Ejemplos de plataforma + conjunto de herramientas de Foundry Local

Cada módulo incluye teoría, ejercicios prácticos y ejemplos de código listos para producción.

## Impacto profesional

**Cargos técnicos**: Arquitecto de soluciones de EdgeAI • Ingeniero de ML (Edge) • Desarrollador de IA para IoT • Desarrollador de IA móvil

**Sectores industriales**: Manufactura 4.0 • Tecnología para la atención médica • Sistemas autónomos • Tecnología financiera • Electrónica de consumo

**Proyectos para tu portafolio**: Sistemas multiagente • Aplicaciones RAG para producción • Implementación multiplataforma • Optimización del rendimiento

## Estructura del repositorio

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Aspectos destacados del curso

✅ **Aprendizaje progresivo**: Teoría → Práctica → Implementación en producción  
✅ **Casos reales**: Implementaciones de Microsoft, Japan Airlines y empresas  
✅ **Ejemplos prácticos**: 10 ejemplos de Foundry Local, 6 sesiones de Python del taller y 8 cuadernos
✅ **Enfoque en el rendimiento**: Mide la calidad del modelo, la latencia y el uso de recursos en tu dispositivo de destino
✅ **Multiplataforma**: Windows, dispositivos móviles, sistemas integrados e híbridos de nube y borde  
✅ **Listo para producción**: Supervisión, escalado, seguridad y marcos de cumplimiento

📖 **[Guía de estudio disponible](STUDY_GUIDE.md)**: Rutas de aprendizaje estructuradas y herramientas de autoevaluación; elige actividades que se ajusten al tiempo del que dispones.

---

**EdgeAI representa el futuro de la implementación de la IA**: prioriza el procesamiento local, protege la privacidad y es eficiente. Domina estas habilidades para crear la próxima generación de aplicaciones inteligentes.

## Otros cursos

Nuestro equipo ofrece otros cursos! Echa un vistazo:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j para principiantes](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js para principiantes](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain para principiantes](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentes
[![AZD para principiantes](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI para principiantes](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP para principiantes](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agentes de IA para principiantes](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie de IA generativa
[![IA generativa para principiantes](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA generativa (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA generativa (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA generativa (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Aprendizaje fundamental
[![Aprendizaje automático para principiantes](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciencia de datos para principiantes](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA para principiantes](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Ciberseguridad para principiantes](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Desarrollo web para principiantes](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT para principiantes](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Desarrollo de XR para principiantes](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Serie Copilot
[![Programación en pareja con IA con Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot para C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Aventura con Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Obtener ayuda

Si te atascas o tienes preguntas sobre cómo crear aplicaciones de IA, únete a:

[![Discord de Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Si tienes comentarios sobre el producto o encuentras errores durante el desarrollo, visita:

[![Foro para desarrolladores de Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->