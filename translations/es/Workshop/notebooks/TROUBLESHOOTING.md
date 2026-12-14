# Cuadernos de taller: guía de solución de problemas

## Índice

- [Problemas comunes y soluciones](#common-issues-and-solutions)
- [Problemas específicos de la sesión 04](#session-04-specific-issues)
- [Problemas específicos de la sesión 05](#session-05-specific-issues)
- [Problemas específicos de la sesión 06](#session-06-specific-issues)
- [Problemas específicos del hardware](#hardware-specific-issues)
- [Comandos de diagnóstico](#diagnostic-commands)
- [Obtener ayuda](#getting-help)

---

## Problemas comunes y soluciones

### 🔴 Falta de memoria CUDA

**Mensaje de error:**
```
CUDA failure 2: out of memory
```

**Causa raíz:** La GPU no tiene suficiente VRAM para cargar el modelo.

**Soluciones:**

#### Opción 1: usar variantes para CPU (Recomendada)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Opción 2: usar modelos más pequeños en la GPU
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Opción 3: liberar memoria de la GPU
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Opción 4: aumentar la memoria de la GPU (si es posible)
- Cierra las pestañas del navegador, los editores de vídeo u otras aplicaciones que usen la GPU
- Reduce los efectos visuales de Windows
- Usa la GPU dedicada si tienes una integrada y otra dedicada

---

### 🔴 APIConnectionError: error de conexión

**Mensaje de error:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Causa raíz:** El servicio Foundry Local no está en ejecución o no se puede acceder a él.

**Soluciones:**

#### Paso 1: comprobar el estado del servicio
```bash
foundry server status
```

#### Paso 2: iniciar el servicio si está detenido
```bash
foundry server start
```

#### Paso 3: verificar el endpoint
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Paso 4: cargar los modelos necesarios
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Paso 5: reiniciar el kernel del notebook
Después de iniciar el servicio y cargar los modelos, reinicia el kernel del notebook y vuelve a ejecutar todas las celdas.

---

### 🔴 Modelo no encontrado en el catálogo

**Mensaje de error:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Causa raíz:** El modelo no está descargado ni cargado en Foundry Local.

**Soluciones:**

#### Opción 1: descargar y cargar los modelos
```bash
# List available models
foundry model list

# Download the model if not present
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the model into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Opción 2: usar el modo de selección automática
Actualiza tu CATALOG para usar nombres de modelos base (sin `-cpu` sufijo):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

El SDK de Foundry Local seleccionará automáticamente la mejor variante (CPU, GPU o NPU) para tu hardware.

---

### 🔴 HttpResponseError: 500: error al cargar el modelo

**Mensaje de error:**
```
HttpResponseError: 500 - Failed loading model
```

**Causa raíz:** El archivo del modelo está dañado o es incompatible con el hardware.

**Soluciones:**

#### Vuelve a descargar el modelo
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Usa una variante diferente
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: no se encontró ningún módulo

**Mensaje de error:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Causa raíz:** El paquete foundry-local-sdk no está instalado.

**Soluciones:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Primera solicitud lenta

**Síntoma:** La primera generación tarda más de 30 segundos; las solicitudes posteriores son rápidas.

**Causa raíz:** Este comportamiento es normal: el servicio carga el modelo en la memoria al recibir la primera solicitud.

**Soluciones:**

#### Precargar los modelos
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Mantener el servicio en ejecución
```bash
# Start service manually and leave it running
foundry server start
```

---

## Problemas específicos de la sesión 04

### Configuración de puerto incorrecta

**Problema:** El notebook usa un endpoint obsoleto o incorrecto.

**Solución:**

1. Comprueba qué endpoint está usando Foundry Local:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Actualiza la celda 10 del notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Reinicia el kernel y vuelve a ejecutar las celdas 6, 8, 10, 12, 16, 20 y 22

---

### Selección incorrecta del modelo

**Problema:** El notebook muestra gpt-oss-20b o qwen2.5-7b en lugar de qwen2.5-1.5b

**Solución:**

1. Reinicia el kernel del notebook (borra el estado de las variables anteriores)
2. Vuelve a ejecutar la celda 10 (Establece los alias de los modelos)
3. Vuelve a ejecutar la celda 12 (Muestra la configuración)
4. **Verifica:** La celda 12 debería mostrar `LLM Model: qwen2.5-1.5b`

---

### Falla la celda de diagnóstico

**Problema:** La celda 16 muestra "❌ No se encontró el servicio Foundry Local!"

**Solución:**

1. Verifica que el servicio esté en ejecución:
```bash
foundry server status
```

2. Prueba el endpoint manualmente:
```bash
curl http://localhost:<port>/v1/models
```

3. Si curl funciona pero el notebook no:
   - Reinicia el kernel del notebook
   - Vuelve a ejecutar las celdas en este orden: 6, 8, 10, 12, 14 y 16

4. Si curl falla:
   - Inicia el servicio: `foundry server start`
   - Carga los modelos: `foundry run phi-4-mini` y `foundry run qwen2.5-1.5b`

---

### Falla la comprobación previa

**Problema:** La celda 20 muestra errores de conexión aunque el diagnóstico haya sido correcto

**Solución:**

1. Comprueba que los modelos estén cargados:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Si faltan modelos:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Vuelve a ejecutar la celda 20 después de cargar los modelos

---

### La comparación falla y devuelve valores None

**Problema:** La celda 22 termina, pero muestra None como latencia

**Solución:**

1. Comprueba primero que la comprobación previa haya sido correcta (celda 20)
2. Vuelve a ejecutar la celda 22; puede que los modelos necesiten calentarse con la primera solicitud
3. Verifica que ambos modelos estén cargados: `foundry model list`

---

## Problemas específicos de la sesión 05

### El agente usa el modelo incorrecto

**Problema:** El agente no usa el modelo esperado

**Solución:**

Verifica la configuración:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Reinicia el kernel si los modelos no son correctos.

---

### Desbordamiento del contexto de memoria

**Problema:** Las respuestas del agente empeoran con el tiempo

**Solución:** Ya se gestiona automáticamente: los agentes conservan en memoria solo los últimos 6 mensajes.

---

## Problemas específicos de la sesión 06

### Confusión entre modelos de CPU y GPU

**Problema:** Se producen errores de CUDA al usar la configuración predeterminada

**Solución:** La configuración predeterminada ahora usa modelos para CPU. Si ves errores de CUDA:

1. Verifica que estés usando el catálogo predeterminado para CPU:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Reinicia el kernel y vuelve a ejecutar todas las celdas

---

### La detección de intenciones no funciona

**Problema:** Las solicitudes se enrutan a los modelos equivocados

**Solución:**

Prueba la detección de intenciones:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Actualiza RULES si es necesario ajustar los patrones.

---

## Problemas específicos del hardware

### GPU NVIDIA

**Comprobar el estado de la GPU:**
```bash
nvidia-smi
```

**Problemas comunes:**
- **Controlador obsoleto**: Actualiza los controladores de NVIDIA
- **Incompatibilidad de la versión de CUDA**: Reinstala Foundry Local
- **Memoria de la GPU fragmentada**: Reinicia el sistema

### NPU de Qualcomm

**Comprobar el estado de la NPU:**
```bash
foundry device info
```

**Problemas comunes:**
- **Los controladores de NPU no están instalados**: Instala los controladores de NPU de Qualcomm
- **La variante para NPU no está disponible**: Usa la variante para CPU
- **La versión de Windows es demasiado antigua**: Actualiza a la versión más reciente de Windows 11

### Sistemas que solo tienen CPU

**Modelos recomendados:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Consejos de rendimiento:**
- Usa los modelos más pequeños
- Reduce max_tokens
- Ten paciencia con la primera solicitud

---

## Comandos de diagnóstico

### Comprobar todo
```bash
# Service status
foundry server status

# List models
foundry model list

# Device info
foundry device info

# Version info
foundry --version

# Health check
curl http://localhost:<port>/health
```

### En Python
```python
# Check SDK import
try:
    from foundry_local_sdk import Configuration, FoundryLocalManager
    print('✓ SDK imported')
except ImportError as e:
    print(f'✗ SDK import failed: {e}')

# Check service connectivity
from openai import OpenAI

try:
    client = OpenAI(base_url='http://localhost:<port>/v1', api_key='test')
    models = client.models.list()
    print(f'✓ Service reachable, {len(list(models.data))} models available')
except Exception as e:
    print(f'✗ Service not reachable: {e}')
```

---

## Obtener ayuda

### 1. Comprobar los registros
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. Problemas en GitHub
- Busca problemas existentes: https://github.com/microsoft/Foundry-Local/issues
- Crea un problema nuevo con:
  - Mensaje de error (texto completo)
  - Resultado de `foundry server status`
  - Resultado de `foundry --version`
  - información de GPU/información de NPU (nvidia-smi, etc.)
  - Pasos para reproducir el problema

### 3. Documentación
- **Repositorio principal**: https://github.com/microsoft/Foundry-Local
- **SDK de Python**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referencia de la CLI**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Solución de problemas**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Lista de comprobación de soluciones rápidas

Cuando algo salga mal, prueba estas opciones en orden:

- [ ] Comprueba que el servicio esté en ejecución: `foundry server status`
- [ ] Reinicia el servicio: `foundry server stop && foundry server start`
- [ ] Verifica que el modelo exista: `foundry model list | grep phi-4-mini`
- [ ] Carga los modelos necesarios: `foundry run phi-4-mini`
- [ ] Comprueba la memoria de la GPU: `nvidia-smi` (si usas NVIDIA)
- [ ] Usa un alias base compatible con CPU, como `qwen3-0.6b`; deja que el catálogo seleccione la variante
- [ ] Reinicia el kernel del notebook
- [ ] Borra los resultados del notebook y vuelve a ejecutar todas las celdas
- [ ] Reinstala el SDK: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] Reinicia el sistema (como último recurso)

---

## Consejos de prevención

### Prácticas recomendadas

1. **Comprueba siempre primero el servicio:**
   ```bash
   foundry server status
   ```

2. **Usa variantes para CPU de forma predeterminada:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Precarga los modelos antes de ejecutar los notebooks:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Mantén el servicio en ejecución:**
   - No detengas ni/inicies el servicio innecesariamente
   - Déjalo ejecutándose en segundo plano entre sesiones

5. **Supervisa los recursos:**
   - Comprueba la memoria de la GPU antes de ejecutar
   - Cierra las aplicaciones que usen la GPU y no sean necesarias
   - Usa el Administrador de tareas / nvidia-smi

6. **Actualiza con regularidad:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Última actualización:** 8 de octubre de 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->