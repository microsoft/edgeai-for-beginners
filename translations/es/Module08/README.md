# Módulo 08: práctica con Microsoft Foundry Local: kit completo para desarrolladores

## Descripción general

[Microsoft Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) representa la próxima generación del desarrollo de IA en el edge y ofrece a los desarrolladores herramientas potentes para crear, implementar y escalar aplicaciones de IA localmente, a la vez que mantiene una integración fluida con Azure AI Foundry. Este módulo ofrece una cobertura integral de Foundry Local, desde la instalación hasta el desarrollo avanzado de agentes.

**Tecnologías clave:**
- CLI y SDK de Microsoft Foundry Local
- Integración con Azure AI Foundry
- Inferencia de modelos en el dispositivo
- Almacenamiento en caché y optimización de modelos locales
- Arquitecturas basadas en agentes

## Objetivos de aprendizaje

Al completar este módulo, podrás:

- **Dominar Foundry Local**: Instalar, configurar y optimizar el entorno de desarrollo para Windows 11
- **Implementar diversos modelos**: Ejecutar localmente modelos phi, qwen, deepseek y GPT con comandos de CLI
- **Crear soluciones listas para producción**: Crear aplicaciones de IA con ingeniería avanzada de prompts e integración de datos
- **Aprovechar el ecosistema de código abierto**: Integrar modelos de Hugging Face y contribuciones de la comunidad
- **Desarrollar agentes de IA**: Crear agentes inteligentes con capacidades de fundamentación y orquestación
- **Implementar patrones empresariales**: Crear soluciones de IA modulares y escalables para su implementación en producción

## Estructura de las sesiones

### [1: Primeros pasos con Foundry Local](./01.FoundryLocalSetup.md)
**Enfoque**: Instalación, configuración de CLI, implementación de modelos y optimización de hardware

**Temas clave**: Instalación completa • Comandos de CLI • Almacenamiento en caché de modelos • Aceleración de hardware • Implementación de varios modelos

**Ejemplo**: [Inicio rápido de chat REST](./samples/01/README.md) • [Integración con OpenAI SDK](./samples/02/README.md) • [Detección y evaluación comparativa de modelos](./samples/03/README.md)

**Duración**: 2-3 horas | **Nivel**: Principiante

---

### [2: Crear soluciones de IA con Azure AI Foundry](./02.AzureAIFoundryIntegration.md)
**Enfoque**: Ingeniería avanzada de prompts, integración de datos y conectividad en la nube

**Temas clave**: Ingeniería de prompts • Integración de datos • Flujos de trabajo de Azure • Optimización del rendimiento • Supervisión

**Ejemplo**: [Aplicación RAG con Chainlit](./samples/04/README.md)

**Duración**: 2-3 horas | **Nivel**: Intermedio

---

### [3: Modelos de código abierto en Foundry Local](./03.OpenSourceModels.md)
**Enfoque**: Integración con Hugging Face, estrategias BYOM y modelos comunitarios

**Temas clave**: Integración con HuggingFace • Trae tu propio modelo • Novedades de Model Mondays • Contribuciones de la comunidad • Selección de modelos

**Ejemplo**: [Orquestación multiagente](./samples/05/README.md)

**Duración**: 2-3 horas | **Nivel**: Intermedio

---

### [4: Explorar modelos de vanguardia](./04.CuttingEdgeModels.md)
**Enfoque**: LLM frente a SLM, implementación de EdgeAI y demostraciones avanzadas

**Temas clave**: Comparación de modelos • Inferencia en el edge frente a la nube • Phi + ONNX Runtime • Aplicación RAG con Chainlit • Optimización de WebGPU

**Ejemplo**: [Enrutador de modelos como herramientas](./samples/06/README.md)

**Duración**: 3-4 horas | **Nivel**: Avanzado

---

### [5: Crear rápidamente agentes basados en IA](./05.AIPoweredAgents.md)
**Enfoque**: Arquitecturas de agentes, prompts del sistema, fundamentación y orquestación

**Temas clave**: Patrones de diseño de agentes • Ingeniería de prompts del sistema • Técnicas de fundamentación • Sistemas multiagente • Implementación en producción

**Ejemplo**: [Orquestación multiagente](./samples/05/README.md) • [Sistema multiagente avanzado](./samples/09/README.md)

**Duración**: 3-4 horas | **Nivel**: Avanzado

---

### [6: Foundry Local: modelos como herramientas](./06.ModelsAsTools.md)
**Enfoque**: Soluciones de IA modulares, escalado empresarial y patrones de producción

**Temas clave**: Modelos como herramientas • Implementación en el dispositivo • SDK/Integración de API • Arquitecturas empresariales • Estrategias de escalado

**Ejemplo**: [Enrutador de modelos como herramientas](./samples/06/README.md) • [Marco de herramientas de Foundry](./samples/10/README.md)

**Duración**: 3-4 horas | **Nivel**: Experto

---

### [7: Patrones de integración directa de API](./samples/07/README.md)
**Enfoque**: Integración pura mediante API REST, sin dependencias de SDK, para obtener el máximo control

**Temas clave**: Implementación de cliente HTTP • Autenticación personalizada • Supervisión del estado de los modelos • Respuestas en streaming • Gestión de errores en producción

**Ejemplo**: [Cliente de API directa](./samples/07/README.md)

**Duración**: 2-3 horas | **Nivel**: Intermedio

---

### [8: Aplicación de chat nativa para Windows 11](./samples/08/README.md)
**Enfoque**: Creación de aplicaciones de chat nativas modernas con integración de Foundry Local

**Temas clave**: Desarrollo con Electron • Fluent Design System • Integración nativa con Windows • Streaming en tiempo real • Diseño de interfaz de chat

**Ejemplo**: [Aplicación de chat para Windows 11](./samples/08/README.md)

**Duración**: 3-4 horas | **Nivel**: Avanzado

---

### [9: Orquestación multiagente avanzada](./samples/09/README.md)
**Enfoque**: Coordinación sofisticada de agentes, delegación de tareas especializadas y flujos de trabajo colaborativos de IA

**Temas clave**: Coordinación inteligente de agentes • Patrones de invocación de funciones • Comunicación entre agentes • Orquestación de flujos de trabajo • Mecanismos de control de calidad

**Ejemplo**: [Sistema multiagente avanzado](./samples/09/README.md)

**Duración**: 4-5 horas | **Nivel**: Experto

---

### [10: Foundry Local como marco de herramientas](./samples/10/README.md)
**Enfoque**: Arquitectura centrada en herramientas para integrar Foundry Local en aplicaciones y marcos existentes

**Temas clave**: Integración con LangChain • Funciones de Semantic Kernel • Marcos de API REST • Herramientas de CLI • Integración con Jupyter • Patrones de implementación en producción

**Ejemplo**: [Marco de herramientas de Foundry](./samples/10/README.md)

**Duración**: 4-5 horas | **Nivel**: Experto

## Requisitos previos

Foundry Local asigna un puerto dinámico de forma predeterminada. Los ejemplos de Python que utilizan la versión v2 del
SDK inician el servicio HTTP opcional y leen su URL desde `manager.urls`; los clientes externos
pueden necesitar el puerto que se muestra en `foundry server status`.

### Requisitos del sistema
- **Sistema operativo**: Windows 11 (22H2 o posterior)
- **Memoria**: 16 GB de RAM (Se recomiendan 32 GB para modelos más grandes)
- **Almacenamiento**: 50 GB de espacio libre para almacenar modelos en caché
- **Hardware**: Se recomienda un dispositivo con NPU (Copilot+ PC), GPU opcional
- **Red**: Conexión a Internet de alta velocidad para las descargas iniciales de modelos

### Entorno de desarrollo
- Visual Studio Code con la extensión AI Toolkit
- Python 3.11–3.13 y pip (compatible con los requisitos compartidos de Module08)
- Git para el control de versiones
- PowerShell o Símbolo del sistema
- Azure CLI (opcional para la integración con la nube)

### Conocimientos previos
- Comprensión básica de la IA/Conceptos de ML
- Familiaridad con la línea de comandos
- Fundamentos de programación en Python
- Conceptos de API REST
- Conocimientos básicos de prompting e inferencia de modelos

## Cronograma del módulo

**Estimación total de las secciones**: 28-38 horas al sumar las estimaciones de las diez secciones. Varias secciones reutilizan los mismos ejemplos, por lo que esta suma no representa el tiempo necesario para completar cada ejemplo único una sola vez.

| Sesión | Área de enfoque | Ejemplos | Tiempo | Complejidad |
|---------|------------|---------|------|------------|
|  1 | Configuración y fundamentos | 01, 02, 03 | 2-3 horas | Principiante |
|  2 | Soluciones de IA | 04 | 2-3 horas | Intermedio |
|  3 | Código abierto | 05 | 2-3 horas | Intermedio |
|  4 | Modelos avanzados | 06 | 3-4 horas | Avanzado |
|  5 | Agentes de IA | 05, 09 | 3-4 horas | Avanzado |
|  6 | Herramientas empresariales | 06, 10 | 3-4 horas | Experto |
|  7 | Integración directa de API | 07 | 2-3 horas | Intermedio |
|  8 | Aplicación de chat para Windows 11 | 08 | 3-4 horas | Avanzado |
|  9 | Multiagente avanzado | 09 | 4-5 horas | Experto |
| 10 | Marco de herramientas | 10 | 4-5 horas | Experto |

## Recursos clave

**Documentación oficial:**
- [GitHub de Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Código fuente y ejemplos oficiales
- [Documentación de Azure AI Foundry](https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/) - Guía completa de configuración y uso
- [Serie Model Mondays](https://aka.ms/model-mondays) - Novedades semanales sobre modelos y tutoriales

**Comunidad y asistencia:**
- [Debates sobre Foundry Local](https://github.com/microsoft/Foundry-Local/discussions) - Preguntas y respuestas de la comunidad y solicitudes de funciones
- [Comunidad de desarrolladores de Microsoft AI](https://techcommunity.microsoft.com/category/artificialintelligence) - Últimas noticias y prácticas recomendadas

## Resultados de aprendizaje

Al completar este módulo, tendrás las habilidades necesarias para:

### Dominio técnico
- **Implementar y administrar**: instalaciones de Foundry Local en entornos de desarrollo y producción
- **Integrar modelos**: Trabajar sin problemas con diversas familias de modelos de Microsoft, Hugging Face y fuentes comunitarias
- **Crear aplicaciones**: Crear aplicaciones de IA listas para producción, con funciones avanzadas y optimizaciones
- **Desarrollar agentes**: Implementar agentes de IA sofisticados con fundamentación, razonamiento e integración de herramientas

### Comprensión estratégica
- **Decisiones de arquitectura**: Tomar decisiones fundamentadas entre la implementación local y en la nube
- **Optimización del rendimiento**: Optimizar el rendimiento de la inferencia en distintas configuraciones de hardware
- **Escalado empresarial**: Diseñar aplicaciones que puedan crecer desde prototipos locales hasta implementaciones empresariales
- **Privacidad y seguridad**: Implementar soluciones de IA que protejan la privacidad mediante inferencia local

### Capacidades de innovación
- **Creación rápida de prototipos**: Crear y probar rápidamente conceptos de aplicaciones de IA con los 10 patrones de ejemplo
- **Integración con la comunidad**: Aprovechar modelos de código abierto y contribuir al ecosistema
- **Patrones avanzados**: Implementar patrones de IA de vanguardia, incluidos RAG, agentes e integración de herramientas
- **Dominio de marcos de trabajo**: Integración de nivel experto con LangChain, Semantic Kernel, Chainlit y Electron
- **Implementación en producción**: Implementar soluciones de IA escalables, desde prototipos locales hasta sistemas empresariales
- **Desarrollo preparado para el futuro**: Crear aplicaciones preparadas para las tecnologías y los patrones de IA emergentes

## Primeros pasos

1. **Configuración del entorno**: Asegúrate de contar con Windows 11 y el hardware recomendado (consulta los requisitos previos)
2. **Instalar Foundry Local**: Sigue la sesión 1 para completar la instalación y la configuración
3. **Ejecutar el ejemplo 01**: Empieza con la integración básica de la API REST para verificar la configuración
4. **Avanzar por los ejemplos**: Completa los ejemplos 01-10 para lograr un dominio integral

## Indicadores de éxito

Haz un seguimiento de tu progreso en los 10 ejemplos integrales:

### Nivel básico (Ejemplos 01-03)
- [ ] Instalar y configurar Foundry Local correctamente
- [ ] Completar la integración de la API REST (Ejemplo 01)
- [ ] Implementar la compatibilidad con OpenAI SDK (Ejemplo 02)
- [ ] Realizar la detección y la evaluación comparativa de modelos (Ejemplo 03)

### Nivel de aplicaciones (Ejemplos 04-06)
- [ ] Implementar y ejecutar al menos 4 familias de modelos diferentes
- [ ] Crear una aplicación de chat RAG funcional (Ejemplo 04)
- [ ] Crear un sistema de orquestación multiagente (Ejemplo 05)
- [ ] Implementar el enrutamiento inteligente de modelos (Ejemplo 06)

### Nivel de integración avanzada (Ejemplos 07-10)
- [ ] Crear un cliente de API listo para producción (Ejemplo 07)
- [ ] Desarrollar una aplicación de chat nativa para Windows 11 (Ejemplo 08)
- [ ] Implementar un sistema multiagente avanzado (Ejemplo 09)
- [ ] Crear un marco integral de herramientas (Ejemplo 10)

### Indicadores de dominio
- [ ] Ejecutar correctamente los 10 ejemplos sin errores
- [ ] Personalizar al menos 3 ejemplos para casos de uso específicos
- [ ] Implementar más de 2 ejemplos en entornos similares a producción
- [ ] Contribuir con mejoras o extensiones al código de ejemplo
- [ ] Integrar los patrones de Foundry Local en proyectos/personales y profesionales

## Guía de inicio rápido: los 10 ejemplos

### Configuración del entorno (Requerida para todos los ejemplos)

```powershell
# 1. Clone and navigate to Module08
cd Module08

# 2. Create Python virtual environment
py -m venv .venv
.\.venv\Scripts\activate

# 3. Install base dependencies
pip install -r requirements.txt

# 4. Install Foundry Local (if not already installed)
winget install Microsoft.FoundryLocal

# 5. Verify Foundry Local and its catalog
foundry --version
foundry model ls
```

### Ejemplos básicos fundamentales (01-06)

**Ejemplo 01: Inicio rápido de chat REST**
```powershell
# The SDK downloads/loads its catalog model and starts the optional HTTP service.
python samples/01/chat_quickstart.py
```

**Ejemplo 02: Integración con OpenAI SDK**
```powershell
# Run SDK demo
python samples/02/sdk_quickstart.py
```

**Ejemplo 03: Detección y evaluación comparativa de modelos**
```powershell
# Run comprehensive model testing
samples/03/list_and_bench.cmd

# Or run individual components
foundry model ls
foundry run qwen2.5-0.5b
python Workshop/samples/session03/benchmark_oss_models.py
```

**Ejemplo 04: Aplicación RAG con Chainlit**
```powershell
# Start RAG chat application
chainlit run samples/04/app.py -w
# Opens browser at http://localhost:<port>
```

**Ejemplo 05: Orquestación multiagente**
```powershell
# Run agent coordinator demo
python -m samples.05.agents.coordinator

# Run specific agent examples
python samples/05/examples/specialists_demo.py
```

**Ejemplo 06: Enrutador de modelos como herramientas**
```powershell
# Optional catalog alias overrides
set GENERAL_MODEL=qwen3-0.6b
set CODE_MODEL=qwen2.5-0.5b

# Run intelligent router
python samples/06/router.py "Analyze this Python code for performance issues"
```

### Ejemplos de integración avanzada (07-10)

**Ejemplo 07: Cliente de API directa**
```powershell
# Navigate to sample directory
cd samples/07

# Install additional dependencies
pip install -r requirements.txt

# Run basic API examples
python examples/basic_usage.py

# Try streaming responses
python examples/streaming.py

# Test production patterns
python examples/production.py
```

**Ejemplo 08: Aplicación de chat para Windows 11**
```powershell
# Navigate to sample directory
cd samples/08

# Install Node.js dependencies
npm install

# Start Electron application
npm start

# Or build for production
npm run build
```

**Ejemplo 09: Sistema multiagente avanzado**
```powershell
# Navigate to sample directory
cd samples/09

# Install agent system dependencies
pip install -r requirements.txt

# Run basic coordination example
python examples/basic_coordination.py

# Try complex workflow
python examples/complex_workflow.py

# Interactive agent demo
python examples/interactive_demo.py
```

**Ejemplo 10: Marco de Foundry Tools**
```powershell
# Navigate to sample directory
cd samples/10

# Install framework dependencies
pip install -r requirements.txt

# Run basic tools demo
python examples/basic_tools.py

# Start REST API server
python examples/rest_api_server.py
# API available at http://localhost:8080

# Try CLI application
python examples/cli_application.py --help

# Launch Jupyter notebook
jupyter notebook examples/jupyter_notebook.ipynb

# Test LangChain integration
python examples/langchain_demo.py
```

### Solución de problemas comunes

**Errores de conexión de Foundry Local**
```powershell
# Check service status
foundry model ls

# Restart if needed
foundry restart

# Verify endpoint accessibility
curl http://localhost:<port>/v1/models
```

**Problemas al cargar modelos**
```powershell
# Inspect catalog aliases with `foundry model ls`; Python SDK samples download
# and load their selected models through their catalog model handles.
```

**Problemas de dependencias**
```powershell
# Upgrade pip and reinstall
python -m pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# For Node.js samples
npm cache clean --force
npm install
```

## Resumen

Este módulo representa la vanguardia del desarrollo de IA perimetral y combina las herramientas de nivel empresarial de Microsoft con la flexibilidad y la innovación del ecosistema de código abierto. Al dominar Foundry Local mediante los 10 ejemplos exhaustivos, estarás a la vanguardia del desarrollo de aplicaciones de IA.

**Ruta de aprendizaje completa:**
- **Fundamentos** (Ejemplos 01-03): integración de API y administración de modelos
- **Aplicaciones** (Ejemplos 04-06): RAG, agentes y enrutamiento inteligente 
- **Avanzado** (Ejemplos 07-10): marcos de producción e integración empresarial

Para la integración con Azure OpenAI (Sesión 2), consulta los archivos README de cada ejemplo para conocer las variables de entorno necesarias y la configuración de la versión de API.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->