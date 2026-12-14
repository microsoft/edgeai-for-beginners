# AGENTS.md

> **Guía para desarrolladores que contribuyen a EdgeAI for Beginners**
> 
> Este documento ofrece información completa para desarrolladores, agentes de IA y colaboradores que trabajan con este repositorio. Abarca la configuración, los flujos de trabajo de desarrollo, las pruebas y las prácticas recomendadas.
> 
> **Última actualización**: 12 de diciembre de 2026 | **Versión del documento**: 3.1

## Tabla de contenido

- [Descripción general del proyecto](#project-overview)
- [Estructura del repositorio](#repository-structure)
- [Requisitos previos](#prerequisites)
- [Comandos de configuración](#setup-commands)
- [Flujo de trabajo de desarrollo](#development-workflow)
- [Instrucciones de prueba](#testing-instructions)
- [Directrices de estilo de código](#code-style-guidelines)
- [Directrices para solicitudes de incorporación de cambios](#pull-request-guidelines)
- [Sistema de traducción](#translation-system)
- [Integración con Foundry Local](#foundry-local-integration)
- [Compilación e implementación](#build-and-deployment)
- [Problemas frecuentes y solución de problemas](#common-issues-and-troubleshooting)
- [Recursos adicionales](#additional-resources)
- [Notas específicas del proyecto](#project-specific-notes)
- [Obtener ayuda](#getting-help)

## Descripción general del proyecto

EdgeAI for Beginners es un repositorio educativo integral que enseña desarrollo de IA perimetral con modelos de lenguaje pequeños (MLP). El curso abarca los fundamentos de la IA perimetral, la implementación de modelos, técnicas de optimización e implementaciones listas para producción mediante Microsoft Foundry Local y diversos marcos de IA.

**Tecnologías clave:**
- Python 3.8+ para ejemplos generales; Python 3.11+ para ejemplos del SDK de Foundry Local
- .NET C# (IA/Ejemplos de aprendizaje automático)
- JavaScript/Node.js con Electron (para aplicaciones de escritorio)
- SDK de Microsoft Foundry Local
- Microsoft Windows ML 
- VSCode AI Toolkit
- SDK de OpenAI
- Marcos de IA: LangChain, Semantic Kernel, Chainlit
- Optimización de modelos: Llama.cpp, Microsoft Olive, OpenVINO, Apple MLX

**Tipo de repositorio:** Repositorio de contenido educativo con 8 módulos y 10 aplicaciones de ejemplo integrales

**Arquitectura:** Itinerario de aprendizaje con varios módulos y ejemplos prácticos que muestran patrones de implementación de IA perimetral

## Estructura del repositorio

```
edgeai-for-beginners/
├── introduction.md          # Course introduction and overview
├── Module01-07/            # Core educational modules (Markdown)
├── Module08/               # Foundry Local toolkit with 10 samples
│   ├── samples/01-06/     # Foundation samples (Python)
│   ├── samples/07/        # API client (Python)
│   ├── samples/08/        # Windows 11 chat app (Electron)
│   └── samples/09-10/     # Advanced multi-agent systems (Python)
├── Workshop/               # Hands-on workshop materials
│   ├── samples/           # Workshop Python samples with utilities
│   │   ├── session01/     # Chat bootstrap samples
│   │   ├── session02-06/  # Progressive workshop sessions
│   │   └── util/          # Workshop utility modules
│   ├── notebooks/         # Jupyter notebook tutorials
│   └── scripts/           # Validation and testing tools
├── translations/          # Multi-language translations (50+ languages)
├── translated_images/     # Localized images
└── imgs/                  # Course images and assets
```

## Requisitos previos

### Herramientas necesarias

- **Python 3.11+** - Para ejemplos del SDK de Foundry Local 2.5.0; otros ejemplos pueden tener sus propios requisitos
- **Node.js 16+** - Para la aplicación de ejemplo de Electron
- **Git** - Para el control de versiones
- **Microsoft Foundry Local** - Para ejecutar modelos de IA localmente

### Herramientas recomendadas

- **Visual Studio Code** - Con las extensiones Python, Jupyter y Pylance
- **Windows Terminal** - Para una mejor experiencia con la línea de comandos (usuarios de Windows)
- **Docker** - Para el desarrollo en contenedores (opcional)

### Requisitos del sistema

- **RAM**: 8 GB como mínimo; se recomiendan 16 GB o más para escenarios con varios modelos
- **Almacenamiento**: Más de 10 GB de espacio libre para modelos y dependencias
- **Sistema operativo**: Windows 10/11, macOS 11+ o Linux (Ubuntu 20.04+)
- **Hardware**: CPU con compatibilidad con AVX2; GPU (CUDA, NPU de Qualcomm) opcional, pero recomendado

### Conocimientos previos

- Conocimientos básicos de programación en Python
- Familiaridad con las interfaces de línea de comandos
- Comprensión de conceptos de IA/aprendizaje automático (para desarrollar ejemplos)
- Flujos de trabajo de Git y procesos de solicitudes de incorporación de cambios

## Comandos de configuración

### Configuración del repositorio

```bash
# Clone the repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners

# No build step required - this is primarily an educational content repository
```

### Configuración de ejemplos de Python (Ejemplos de Module08 y Workshop)

```bash
# Create and activate virtual environment
python -m venv .venv
# On Windows
.venv\Scripts\activate
# On macOS/Linux
source .venv/bin/activate

# Install Foundry Local SDK and dependencies
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"

# Install additional dependencies for Module08 samples
cd Module08
pip install -r requirements.txt

# Install Workshop dependencies
cd ../Workshop
pip install -r requirements.txt
```

### Configuración de ejemplos de Node.js (Ejemplo 08: aplicación de chat para Windows)

```bash
cd Module08/samples/08
npm install

# Start in development mode
npm run dev

# Build for production
npm run build

# Create installer
npm run dist
```

### Configuración de Foundry Local

Foundry Local es necesario para ejecutar los ejemplos. Descárguelo e instálelo desde el repositorio oficial:

**Instalación:**
- **Windows**: `winget install Microsoft.FoundryLocal`
- **macOS**: `brew tap microsoft/foundrylocal && brew install foundrylocal`
- **Manual**: Descargar desde la [página de versiones](https://github.com/microsoft/Foundry-Local/releases)

**Inicio rápido:**
```bash
# Run a small model in the current Foundry Local catalog
foundry run qwen3-0.6b

# List available models
foundry model list

# Check service status
foundry server status
```

**Nota**: Foundry Local selecciona automáticamente la variante de modelo más adecuada para el hardware (GPU CUDA, NPU de Qualcomm o CPU).

### Estado de disponibilidad general y recomendaciones sobre la API

- Microsoft anunció que Foundry Local está disponible con carácter general, pero no dé por sentado que todos los SDK o herramientas tienen el mismo ciclo de vida. Al 13-12-2026, el paquete más reciente de Python, `foundry-local-sdk` 2.5.0, está clasificado como Alpha en PyPI; el paquete anterior, 1.2.4, también está clasificado como Alpha. Use el paquete fijado 2.5.0 para estos ejemplos, pero describa su API de Python como Alpha hasta que los metadatos oficiales del paquete indiquen una versión GA.
- La CLI de Foundry Local está en versión preliminar en Microsoft Learn. La versión más reciente de la CLI es `cli-preview-0.14.0`; describa las instrucciones de la CLI como versión preliminar, no como GA.
- Los ejemplos del curso que usan la nube de Azure emplean la API compatible con OpenAI de Microsoft Foundry Models v1, disponible con carácter general. Establezca la URL base en `<resource-endpoint>/openai/v1/`; no agregue el parámetro `api-version` . Actualmente, el curso no lo usa `azure-ai-projects`, así que no lo agregue como dependencia sin uso.
- La versión mínima del cliente de OpenAI para Python en los entornos del curso es `3.68.0`. Mantenga esa versión mínima alineada en los archivos de requisitos y las celdas de instalación de los notebooks.

Referencias oficiales sobre el estado:

- [Anuncio de disponibilidad general de Foundry Local](https://devblogs.microsoft.com/foundry/foundry-local-ga/)
- [SDK de Foundry Local para Python en PyPI](https://pypi.org/project/foundry-local-sdk/)
- [Referencia de la CLI de Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli)
- [Ciclo de vida de la API Microsoft Foundry Models v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
- [SDK de OpenAI para Python en PyPI](https://pypi.org/project/openai/)

## Flujo de trabajo de desarrollo

### Desarrollo de contenido

Este repositorio contiene principalmente **contenido educativo en Markdown**. Al realizar cambios:

1. Edite los `.md` archivos de los directorios de módulos correspondientes
2. Siga los patrones de formato existentes
3. Asegúrese de que los ejemplos de código sean correctos y estén probados
4. Actualice el contenido traducido correspondiente si es necesario (o deje que la automatización se encargue)

### Desarrollo de aplicaciones de ejemplo

Para los ejemplos de Python de Module08 (ejemplos 01-07 y 09-10):
```bash
cd Module08
python samples/01/chat_quickstart.py "Test message"
```

Para los ejemplos de Python de Workshop:
```bash
cd Workshop/samples/session01
python chat_bootstrap.py "Test message"
```

Para el ejemplo de Electron (ejemplo 08):
```bash
cd Module08/samples/08
npm run dev  # Development with hot reload
```

### Pruebas de las aplicaciones de ejemplo

Los ejemplos de Python no tienen pruebas automatizadas, pero se pueden validar ejecutándolos:
```bash
# Test basic chat functionality
python samples/01/chat_quickstart.py "Hello"

# Test with specific model
set MODEL=phi-4-mini
python samples/02/openai_sdk_client.py
```

El ejemplo de Electron cuenta con infraestructura de pruebas:
```bash
cd Module08/samples/08
npm test           # Run unit tests
npm run test:e2e   # Run end-to-end tests
npm run lint       # Check code style
```

## Instrucciones de prueba

### Validación del contenido

El repositorio utiliza flujos de trabajo de traducción automatizados. No es necesario realizar pruebas manuales para las traducciones.

**Validación manual de los cambios de contenido:**
1. Revise la representación de Markdown con la vista previa de los `.md` archivos
2. Verifique que todos los vínculos dirijan a destinos válidos
3. Pruebe los fragmentos de código incluidos en la documentación
4. Compruebe que las imágenes se carguen correctamente

### Pruebas de las aplicaciones de ejemplo

**Module08/ejemplos/08 (aplicación de Electron) cuenta con pruebas exhaustivas:**
```bash
cd Module08/samples/08

# Run all tests
npm test

# Run unit tests only
npm test -- --testPathPattern=unit

# Run integration tests
npm run test:integration

# Run E2E tests
npm run test:e2e

# Check test coverage
npm test -- --coverage
```

**Los ejemplos de Python deben probarse manualmente:**
```bash
# Module08 samples
python samples/01/chat_quickstart.py "Test prompt"
python samples/04/chainlit_rag.py
python samples/09/multi_agent_system.py

# Workshop samples
cd Workshop/samples/session01
python chat_bootstrap.py "Test prompt"

# Use Workshop validation tools
cd Workshop/scripts
python validate_samples.py  # Validate syntax and imports
python test_samples.py      # Run smoke tests
```

## Directrices de estilo de código

### Contenido Markdown

- Use una jerarquía coherente de encabezados (# para el título, ## para las secciones principales, ### para las subsecciones)
- Incluya bloques de código con especificadores de lenguaje: ```python, ```bash, ```javascript
- Siga el formato existente para tablas, listas y énfasis
- Procure que las líneas sean legibles (apunte a ~entre 80 y 100 caracteres, aunque no es una regla estricta)
- Use vínculos relativos para las referencias internas

### Estilo de código de Python

- Siga las convenciones de PEP 8
- Use sugerencias de tipo cuando corresponda
- Incluya docstrings para las funciones y clases
- Use nombres de variables descriptivos
- Procure que las funciones sean específicas y concisas

### JavaScript/Estilo de código de Node.js

```bash
# Electron sample follows ESLint configuration
cd Module08/samples/08
npm run lint        # Check for style issues
npm run lint:fix    # Auto-fix style issues
npm run format      # Format with Prettier
```

**Convenciones clave:**
- La configuración de ESLint se proporciona en el ejemplo 08
- Prettier para dar formato al código
- Use la sintaxis moderna de ES6+
- Siga los patrones existentes en el código base

## Directrices para solicitudes de incorporación de cambios

### Flujo de trabajo de contribución

1. **Bifurque el repositorio** y cree una rama nueva a partir de `main`
2. **Realice los cambios** siguiendo las directrices de estilo de código
3. **Pruebe todo exhaustivamente** siguiendo las instrucciones de prueba anteriores
4. **Confirme los cambios con mensajes claros** siguiendo el formato de Conventional Commits
5. **Envíe los cambios a su bifurcación** y cree una solicitud de incorporación de cambios
6. **Responda a los comentarios** de los responsables del mantenimiento durante la revisión

### Convención para nombrar ramas

- `feature/<module>-<description>` - Para nuevas funciones o contenido
- `fix/<module>-<description>` - Para correcciones de errores
- `docs/<description>` - Para mejoras de la documentación
- `refactor/<description>` - Para refactorización de código

### Formato de los mensajes de confirmación

Siga [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

**Ejemplos:**
```
feat(Module08): add intent-based routing notebook
docs(AGENTS): update Foundry Local setup instructions
fix(samples/08): resolve Electron build issue
```

### Formato del título
```
[ModuleXX] Brief description of change
```
o
```
[Module08/samples/XX] Description for sample changes
```

### Código de conducta

Todos los colaboradores deben cumplir el [Código de conducta de código abierto de Microsoft](https://opensource.microsoft.com/codeofconduct/). Revise [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) antes de contribuir.

### Antes de enviar

**Para cambios de contenido:**
- Obtenga una vista previa de todos los archivos Markdown modificados
- Verifique que los vínculos y las imágenes funcionen
- Compruebe si hay errores tipográficos y gramaticales

**Para cambios en el código de ejemplo (Module08/ejemplos/08):**
```bash
npm run lint
npm test
```

**Para cambios en ejemplos de Python:**
- Pruebe que el ejemplo se ejecute correctamente
- Verifique que el manejo de errores funcione
- Compruebe la compatibilidad con Foundry Local

### Proceso de revisión

- Los cambios en el contenido educativo se revisan para comprobar su precisión y claridad
- Se prueba que los ejemplos de código funcionen
- Las actualizaciones de traducción se gestionan automáticamente mediante GitHub Actions

## Sistema de traducción

**IMPORTANTE:** Este repositorio utiliza traducción automatizada mediante GitHub Actions.

- Las traducciones están en el `/translations/` directorio (más de 50 idiomas)
- Automatizadas mediante el `co-op-translator.yml` flujo de trabajo
- **NO edite manualmente los archivos de traducción** - se sobrescribirán
- Edite solo los archivos de origen en inglés de los directorios raíz y de módulos
- Las traducciones se generan automáticamente al enviar cambios a la rama `main` rama

## Integración con Foundry Local

La mayoría de los ejemplos de Module08 requieren que Microsoft Foundry Local esté en ejecución.

### Instalación y configuración

**Instalar Foundry Local:**
```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Instalar el SDK de Python:**
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

### Iniciar Foundry Local
```bash
# Start the runtime and run a small model from the current catalog
foundry run qwen3-0.6b

# Check service status
foundry server status

# List available models
foundry model list
```

### Uso del SDK (Python)
```python
from foundry_local_sdk import (
    ChatSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    TextItem,
)

FoundryLocalManager.initialize(Configuration(app_name="EdgeAIForBeginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen3-0.6b")
if model is None:
    raise RuntimeError("The qwen3-0.6b alias is not available in this catalog.")
model.download()
model.load()

with ChatSession(model) as session:
    with Request().add_item(MessageItem.user("Hello!")) as request:
        with session.process_request(request) as response:
            for item in response:
                if isinstance(item, TextItem):
                    print(item.text)

model.unload()
manager.close()
```

### Verificar Foundry Local
```bash
# Service status and endpoint
foundry server status

# List loaded models (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models

# Note: Port is displayed when running 'foundry server status'
```

### Variables de entorno para los ejemplos

La mayoría de los ejemplos usan estas variables de entorno:
```bash
# Foundry Local configuration
# Model alias used by the local samples
set MODEL=qwen3-0.6b
# The in-process SDK does not require an API key. HTTP samples may use a
# placeholder key when they explicitly start the optional local web service.
set API_KEY=none

# Optional HTTP endpoint (only for samples using the web service).
# Replace PORT with the port reported by the running service.
set BASE_URL=http://localhost:PORT

# Microsoft Foundry project clients use this endpoint with Microsoft Entra ID.
set FOUNDRY_PROJECT_ENDPOINT=https://your-resource.services.ai.azure.com/api/projects/your-project

# OpenAI-compatible Microsoft Foundry endpoints accept a key or bearer token.
set AZURE_INFERENCE_CREDENTIAL=your-key-or-token
```

**Nota**: El SDK de Foundry Local 2.5.0 ejecuta la inferencia en el mismo proceso de forma predeterminada. Los ejemplos que usan HTTP compatible con OpenAI deben iniciar explícitamente el servicio web opcional y usar la URL que este indique. Los alias del catálogo y las variantes disponibles dependen del hardware y pueden cambiar con el tiempo. El paquete de Python está clasificado como Alpha; la CLI está en versión preliminar.

## Compilación e implementación

### Implementación del contenido

Este repositorio es principalmente documentación; no se requiere ningún proceso de compilación para el contenido.

### Compilación de aplicaciones de ejemplo

**Aplicación de Electron (Module08/ejemplos/08):**
```bash
cd Module08/samples/08

# Development build
npm run dev

# Production build
npm run build

# Create Windows installer
npm run dist

# Create portable executable
npm run pack
```

**Ejemplos de Python:**
No se requiere ningún proceso de compilación: los ejemplos se ejecutan directamente con el intérprete de Python.

## Problemas frecuentes y solución de problemas

> **Consejo**: Consulte [GitHub Issues](https://github.com/microsoft/edgeai-for-beginners/issues) para encontrar problemas conocidos y soluciones.

### Problemas críticos (Bloqueante)

#### Foundry Local no está en ejecución
**Problema:** Los ejemplos fallan con errores de conexión

**Solución:**
```bash
# Check if service is running
foundry server status

# Start service with a model
foundry run qwen3-0.6b

# Or explicitly start service
foundry server start

# List loaded models
foundry model list

# Verify via REST API (replace PORT with the value shown by server status)
curl http://localhost:PORT/v1/models
```

### Problemas frecuentes (Moderado)

#### Problemas con el entorno virtual de Python
**Problema:** Errores al importar módulos

**Solución:**
```bash
# Ensure virtual environment is activated
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

#### Problemas de compilación de Electron
**Problema:** Fallos de npm install o de compilación

**Solución:**
```bash
cd Module08/samples/08
# Clean install
npm run clean
rm -rf node_modules package-lock.json
npm install
```

### Problemas de flujo de trabajo (Menor)

#### Conflictos en el flujo de trabajo de traducción
**Problema:** La solicitud de incorporación de cambios de traducción entra en conflicto con sus cambios

**Solución:**
- Edite solo los archivos de origen en inglés
- Deje que el flujo de trabajo de traducción automatizado gestione las traducciones
- Si se producen conflictos, combine `main` en su rama después de que se hayan combinado las traducciones

#### Fallos en la descarga de modelos
**Problema:** Foundry Local no puede descargar los modelos

**Solución:**
```bash
# Check internet connectivity
# Clear model cache and retry
foundry cache remove <model-alias>
foundry run <model-alias>

# Check available disk space (models can be 2-16GB)
# Verify firewall settings allow downloads
```

## Recursos adicionales

### Itinerarios de aprendizaje
- **Itinerario para principiantes:** Módulos 01-02 (7-9 horas)
- **Itinerario intermedio:** Módulos 03-04 (9-11 horas)
- **Itinerario avanzado:** Módulos 05-07 (12-15 horas)
- **Itinerario experto:** Módulo 08 (8-10 horas)
- **Taller práctico:** Materiales del taller (6-8 horas)

### Contenido clave de los módulos
- **Module01:** Fundamentos de la IA perimetral y estudios de casos del mundo real
- **Module02:** Modelo de lenguaje pequeño (MLP) familias y arquitecturas
- **Module03:** Estrategias de implementación local y en la nube
- **Module04:** Optimización de modelos con varios frameworks (Llama.cpp, Microsoft Olive, OpenVINO, Qualcomm QNN, Apple MLX)
- **Module05:** SLMOps: operaciones de producción
- **Module06:** Agentes de IA y llamadas a funciones
- **Module07:** Implementaciones específicas de cada plataforma
- **Module08:** Kit de herramientas Foundry Local con 10 ejemplos completos

### Dependencias externas
- [Microsoft Foundry Local](https://github.com/microsoft/Foundry-Local) - Entorno de ejecución de modelos de IA local con API compatible con OpenAI
  - [Documentación](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
  - [SDK de Python 2.5.0](https://github.com/microsoft/Foundry-Local/blob/releases/rel-2.5.0/sdk_v2/python/README.md)
  - [SDK de JavaScript](https://github.com/microsoft/Foundry-Local/tree/main/sdk/javascript)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp) - Framework de optimización
- [Microsoft Olive](https://microsoft.github.io/Olive/) - Kit de herramientas para la optimización de modelos
- [OpenVINO](https://docs.openvino.ai/) - Kit de optimización de Intel

## Notas específicas del proyecto

### Aplicaciones de ejemplo del Module08

El repositorio incluye 10 aplicaciones de ejemplo completas:

1. **Inicio rápido de chat con REST (01)** - Integración básica con el SDK de OpenAI
2. **Integración con el SDK de OpenAI (02)** - Funciones avanzadas del SDK
3. **Detección y evaluación comparativa de modelos (03)** - Herramientas para comparar modelos
4. **Aplicación RAG con Chainlit (04)** - Generación aumentada por recuperación
5. **Orquestación multiagente (05)** - Coordinación básica de agentes
6. **Enrutador de modelos como herramientas (06)** - Enrutamiento inteligente de modelos
7. **Cliente directo de API (07)** - Integración de bajo nivel con la API
8. **Aplicación de chat para Windows 11 (08)** - Aplicación de escritorio nativa con Electron
9. **Sistema multiagente avanzado (09)** - Orquestación compleja de agentes
10. **Framework Foundry Tools (10)** - LangChain/integración con Semantic Kernel

### Aplicaciones de ejemplo del taller

El taller incluye 6 sesiones progresivas con implementaciones prácticas:

1. **Sesión 01** - Configuración inicial del chat con integración de Foundry Local
2. **Sesión 02** - Canalización RAG y evaluación con RAGAS
3. **Sesión 03** - Evaluación comparativa de modelos de código abierto
4. **Sesión 04** - Comparación y selección de modelos
5. **Sesión 05** - Sistemas de orquestación multiagente
6. **Sesión 06** - Enrutamiento de modelos y gestión de canalizaciones

Cada ejemplo demuestra distintos aspectos del desarrollo de IA en el borde con Foundry Local.

### Consideraciones de rendimiento

- Los SLM están optimizados para implementarse en el borde (2-16 GB de RAM)
- La inferencia local ofrece tiempos de respuesta de 50-500 ms
- Las técnicas de cuantización reducen el tamaño en un 75 % y conservan el 85 % del rendimiento
- Capacidades de conversación en tiempo real con modelos locales

### Seguridad y privacidad

- Todo el procesamiento se realiza localmente: no se envían datos a la nube
- Adecuado para aplicaciones que requieren privacidad (atención médica, finanzas)
- Cumple los requisitos de soberanía de datos
- Foundry Local se ejecuta íntegramente en hardware local

## Obtener ayuda

### Documentación

- **README principal**: [README.md](README.md) - Descripción general del repositorio y rutas de aprendizaje
- **Guía de estudio**: [STUDY_GUIDE.md](STUDY_GUIDE.md) - Recursos de aprendizaje y cronograma
- **Asistencia**: [SUPPORT.md](SUPPORT.md) - Cómo obtener ayuda
- **Seguridad**: [SECURITY.md](SECURITY.md) - Cómo informar de problemas de seguridad

### Asistencia de la comunidad

- **Problemas de GitHub**: [Informar de errores o solicitar funciones](https://github.com/microsoft/edgeai-for-beginners/issues)
- **Debates de GitHub**: [Hacer preguntas y compartir ideas](https://github.com/microsoft/edgeai-for-beginners/discussions)
- **Problemas de Foundry Local**: [Problemas técnicos con Foundry Local](https://github.com/microsoft/Foundry-Local/issues)

### Contacto

- **Responsables del mantenimiento**: Consulta [CODEOWNERS](https://github.com/microsoft/edgeai-for-beginners/blob/main/.github/CODEOWNERS)
- **Problemas de seguridad**: Sigue el proceso de divulgación responsable indicado en [SECURITY.md](SECURITY.md)
- **Soporte de Microsoft**: Para obtener soporte empresarial, contacta con el servicio de atención al cliente de Microsoft

### Recursos adicionales

- **Microsoft Learn**: [Rutas de aprendizaje sobre IA y aprendizaje automático](https://learn.microsoft.com/training/browse/?products=ai-services)
- **Documentación de Foundry Local**: [Documentación oficial](https://github.com/microsoft/Foundry-Local/blob/main/docs/README.md)
- **Ejemplos de la comunidad**: Consulta [Debates de GitHub](https://github.com/microsoft/edgeai-for-beginners/discussions) para ver las contribuciones de la comunidad

---

**Este es un repositorio educativo centrado en enseñar el desarrollo de IA en el borde. La forma principal de contribuir consiste en mejorar el contenido educativo y añadir y/mejorar aplicaciones de ejemplo que demuestran conceptos de IA en el borde.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->