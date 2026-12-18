# Muestra 04: Aplicaciones de chat en producción con Chainlit

Una muestra completa que presenta varios enfoques para crear aplicaciones de chat listas para producción con Microsoft Foundry Local, con interfaces web modernas, respuestas en streaming y tecnologías de navegador de vanguardia.

## Qué incluye

- **🚀 Aplicación de chat con Chainlit** (`app.py`): Aplicación de chat lista para producción con streaming
- **🌐 Demostración de WebGPU** (`webgpu-demo/`): Inferencia de IA en el navegador con aceleración de hardware
- **🎨 Integración con Open WebUI** (`open-webui-guide.md`): Interfaz profesional similar a ChatGPT
- **📚 Cuaderno educativo** (`chainlit_app.ipynb`): Materiales de aprendizaje interactivos

## Inicio rápido

### 1. Aplicación de chat con Chainlit

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Se abre en: `http://localhost:8080`

### 2. Demostración de WebGPU en el navegador

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Se abre en: `http://localhost:5173`

### 3. Configuración de Open WebUI

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Se abre en: `http://localhost:3000`

## Patrones de arquitectura

### Matriz de decisión: local o en la nube

| Escenario | Recomendación | Motivo |
|----------|----------------|--------|
| **Datos sensibles para la privacidad** | 🏠 Local (Foundry) | Los datos nunca salen del dispositivo |
| **Razonamiento complejo** | ☁️ Nube (Azure OpenAI) | Acceso a modelos más grandes |
| **Chat en tiempo real** | 🏠 Local (Foundry) | Menor latencia, respuestas más rápidas |
| **Análisis de documentos** | 🔄 Híbrido | Local para la extracción, nube para el análisis |
| **Generación de código** | 🏠 Local (Foundry) | Privacidad y modelos especializados |
| **Tareas de investigación** | ☁️ Nube (Azure OpenAI) | Se necesita una amplia base de conocimientos |

### Comparación de tecnologías

| Tecnología | Caso de uso | Ventajas | Desventajas |
|------------|----------|------|------|
| **Chainlit** | Desarrolladores de Python, creación rápida de prototipos | Configuración sencilla, compatibilidad con streaming | Solo Python |
| **WebGPU** | Máxima privacidad, escenarios sin conexión | Nativo del navegador, no requiere servidor | Tamaño de modelo limitado |
| **Open WebUI** | Implementación en producción, equipos | Interfaz profesional, administración de usuarios | Requiere Docker |

## Requisitos previos

- **Foundry Local**: Instalado y en ejecución ([Descargar](https://aka.ms/foundry-local-installer))
- **Python**: De 3.11 a 3.13 con entorno virtual
- **Chainlit**: 2.12.0, instalado desde `Module08/requirements.txt`
- **Modelo**: Un modelo local compatible, como `qwen3-0.6b`
- **Navegador**: Chrome/Edge con compatibilidad con WebGPU para las demostraciones
- **Docker**: Para Open WebUI (opcional)

## Instalación y configuración

### 1. Configuración del entorno de Python

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configuración de Foundry Local

```cmd
# Verify Foundry Local installation
foundry --version

# Start the service
foundry server start

# Load a model
foundry run phi-4-mini

# Verify model is running
foundry status
```

## Aplicaciones de muestra

### Aplicación de chat con Chainlit

**Características:**
- 🚀 **Streaming en tiempo real**: Los tokens aparecen a medida que se generan
- 🛡️ **Gestión robusta de errores**: Degradación gradual y recuperación
- 🎨 **Interfaz de usuario moderna**: Interfaz de chat profesional lista para usar
- 🔧 **Configuración flexible**: Variables de entorno y detección automática
- 📱 **Diseño adaptable**: Funciona en computadoras de escritorio y dispositivos móviles

**Inicio rápido:**
```cmd
# Run with default settings (recommended)
chainlit run samples\04\app.py -w --port 8080

# Use specific model
set MODEL=qwen2.5-7b
chainlit run samples\04\app.py -w --port 8080

# Manual endpoint configuration
set BASE_URL=http://localhost:<port>
set API_KEY=your-api-key
chainlit run samples\04\app.py -w --port 8080
```

### Demostración de WebGPU en el navegador

**Características:**
- 🌐 **IA nativa del navegador**: No requiere servidor; se ejecuta completamente en el navegador
- ⚡ **Aceleración de WebGPU**: Aceleración de hardware cuando está disponible
- 🔒 **Máxima privacidad**: Los datos nunca salen de tu dispositivo
- 🎯 **Sin instalación**: Funciona en cualquier navegador compatible
- 🔄 **Alternativa gradual**: Recurre a la CPU si WebGPU no está disponible

**Ejecución:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Integración con Open WebUI

**Características:**
- 🎨 **Interfaz similar a ChatGPT**: Interfaz profesional y familiar
- 👥 **Compatibilidad con varios usuarios**: Cuentas de usuario e historial de conversaciones
- 📁 **Procesamiento de archivos**: Carga y análisis de documentos
- 🔄 **Cambio de modelo**: Cambio sencillo entre distintos modelos
- 🐳 **Implementación con Docker**: Configuración en contenedores lista para producción

**Configuración rápida:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Referencia de configuración

### Variables de entorno

| Variable | Descripción | Valor predeterminado | Ejemplo |
|----------|-------------|---------|----------|
| `MODEL` | Alias del modelo que se utilizará | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Punto de conexión de Foundry Local | Detección automática | `http://localhost:<port>` |
| `API_KEY` | Clave de API (opcional para uso local) | `""` | `your-api-key` |

## Solución de problemas

### Problemas comunes

**Aplicación de Chainlit:**

1. **Servicio no disponible:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Conflictos de puertos:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Problemas con el entorno de Python:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**Demostración de WebGPU:**

1. **WebGPU no es compatible:**
   - Actualiza a Chrome/Edge 113 o posterior
   - Habilita WebGPU: `chrome://flags/#enable-unsafe-webgpu`
   - Comprueba el estado de la GPU: `chrome://gpu`
   - La demostración recurrirá automáticamente a la CPU

2. **Errores al cargar el modelo:**
   - Asegúrate de tener conexión a Internet para descargar el modelo
   - Comprueba si hay errores de CORS en la consola del navegador
   - Asegúrate de servir el contenido mediante HTTP (no file://)

**Open WebUI:**

1. **Conexión rechazada:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Los modelos no aparecen:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Lista de comprobación de validación

```cmd
# ✅ 1. Foundry Local Setup
foundry --version                    # Should show version
foundry server status               # Should show "running"
foundry model list                   # Should show loaded models
curl http://localhost:<port>/v1/models  # Should return JSON

# ✅ 2. Python Environment  
python --version                     # Should be 3.10+
pip list | findstr chainlit         # Should show chainlit package
pip list | findstr openai           # Should show openai package

# ✅ 3. Application Testing
chainlit run samples\04\app.py -w --port 8080  # Should open browser
# Test WebGPU demo at localhost:5173
# Test Open WebUI at localhost:3000
```

## Uso avanzado

### Optimización del rendimiento

**Chainlit:**
- Usa streaming para mejorar el rendimiento percibido
- Implementa la agrupación de conexiones para una alta concurrencia
- Almacena en caché las respuestas del modelo para consultas repetidas
- Supervisa el uso de memoria con historiales de conversación extensos

**WebGPU:**
- Usa WebGPU para obtener la máxima privacidad y velocidad
- Implementa la cuantización de modelos para usar modelos más pequeños
- Usa Web Workers para el procesamiento en segundo plano
- Almacena en caché los modelos compilados en el almacenamiento del navegador

**Open WebUI:**
- Usa volúmenes persistentes para el historial de conversaciones
- Configura límites de recursos para el contenedor de Docker
- Implementa estrategias de copia de seguridad para los datos de usuario
- Configura un proxy inverso para finalizar SSL

### Patrones de integración

**Híbrido local/Nube:**
```python
# Route based on complexity and privacy requirements
async def intelligent_routing(prompt: str, metadata: dict):
    if metadata.get("contains_pii"):
        return await foundry_local_completion(prompt)  # Privacy-sensitive
    elif len(prompt.split()) > 200:
        return await azure_openai_completion(prompt)   # Complex reasoning
    else:
        return await foundry_local_completion(prompt)  # Default local
```

**Canalización multimodal:**
```python
# Combine different AI capabilities
async def analyze_document(file_path: str):
    # 1. OCR with WebGPU (browser-based)
    text = await webgpu_ocr(file_path)
    
    # 2. Analysis with Foundry Local (private)
    summary = await foundry_local_analyze(text)
    
    # 3. Enhancement with cloud (if needed)
    if summary.confidence < 0.8:
        summary = await azure_openai_enhance(summary)
    
    return summary
```

## Implementación en producción

### Consideraciones de seguridad

- **Claves de API**: Usa variables de entorno; nunca las incluyas directamente en el código
- **Red**: Usa HTTPS en producción y considera una VPN para el acceso del equipo
- **Control de acceso**: Implementa la autenticación para Open WebUI
- **Privacidad de los datos**: Audita qué datos permanecen en local y cuáles se envían a la nube
- **Actualizaciones**: Mantén Foundry Local y los contenedores actualizados

### Supervisión y mantenimiento

- **Comprobaciones de estado**: Implementa la supervisión de los puntos de conexión
- **Registro**: Centraliza los registros de todos los componentes
- **Métricas**: Haz seguimiento de los tiempos de respuesta, las tasas de error y el uso de recursos
- **Copia de seguridad**: Realiza copias de seguridad periódicas de los datos de conversaciones y las configuraciones

## Referencias y recursos

### Documentación
- [Documentación de Chainlit](https://docs.chainlit.io/) - Guía completa del framework
- [Documentación de Foundry Local](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Documentación oficial de Microsoft
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - Integración con WebGPU
- [Documentación de Open WebUI](https://docs.openwebui.com/) - Configuración avanzada

### Archivos de muestra
- [`app.py`](../../../../../Module08/samples/04/app.py) - Aplicación de Chainlit para producción
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Cuaderno educativo
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Inferencia de IA en el navegador
- [`open-webui-guide.md`](./open-webui-guide.md) - Configuración completa de Open WebUI

### Muestras relacionadas
- [Documentación de la sesión 4](../../04.CuttingEdgeModels.md) - Guía completa de la sesión
- [Muestras de Foundry Local](https://github.com/microsoft/foundry-local/tree/main/samples) - Muestras oficiales

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->