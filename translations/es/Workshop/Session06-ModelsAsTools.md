# Sesión 6: Foundry Local: modelos como herramientas

## Resumen

Trata los modelos como herramientas componibles dentro de una capa operativa de IA local. Esta sesión muestra cómo encadenar varias llamadas especializadas a SLM/y LLM, enrutar tareas de forma selectiva y exponer una superficie unificada del SDK a las aplicaciones. Crearás un enrutador ligero de modelos + planificador de tareas, lo integrarás en un script de aplicación y describirás la ruta de escalado a Azure AI Foundry para cargas de trabajo de producción.

## Objetivos de aprendizaje

- **Conceptualizar** los modelos como herramientas atómicas con capacidades declaradas
- **Enrutar** solicitudes según la intención / puntuación heurística
- **Encadenar** resultados en tareas de varios pasos (descomponer → resolver → perfeccionar)
- **Integrar** una API de cliente unificada para aplicaciones posteriores
- **Escalar** el diseño a la nube (el mismo contrato compatible con OpenAI)

## Requisitos previos

- Sesiones 1–5 completadas
- Varios modelos locales almacenados en caché (p. ej., `phi-4-mini`, `qwen2.5-coder-0.5b`, `qwen2.5-0.5b`)

### Fragmento de entorno multiplataforma

Windows PowerShell:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Remoto/acceso al servicio de VM desde macOS:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Flujo de la demostración (30 min)

### 1. Declaración de capacidades de herramientas (5 min)

Crear `samples/06-tools/models_catalog.py`:

```python
CATALOG = {
  "phi-4-mini": {
    "capabilities": ["general", "reasoning", "summarize"],
    "priority": 2
  },
  "qwen2.5-coder-0.5b": {
    "capabilities": ["code", "refactor", "explain_code"],
    "priority": 1
  },
  "qwen2.5-0.5b": {
    "capabilities": ["fast", "classification", "lightweight"],
    "priority": 3
  }
}
```

### 2. Detección de intención y enrutamiento (8 min)

Crear `samples/06-tools/router.py`:

```python
#!/usr/bin/env python3
"""Model-as-tool router using Foundry Local OpenAI-compatible endpoint."""
from openai import OpenAI
from models_catalog import CATALOG
import re

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

INTENT_RULES = [
  (re.compile(r"code|function|refactor|bug|optimi", re.I), "code"),
  (re.compile(r"summari|abstract|tl;dr", re.I), "summarize"),
  (re.compile(r"classif|label|category", re.I), "classification"),
]

def detect_intent(prompt: str) -> str:
    for pat, intent in INTENT_RULES:
        if pat.search(prompt):
            return intent
    return "general"

def select_model(intent: str) -> str:
    # Score catalog: capability match first, then priority
    scored = []
    for name, meta in CATALOG.items():
        caps = meta["capabilities"]
        match = intent in caps
        scored.append((name, match, meta["priority"]))
    # Sort: match True first, then lowest priority value
    scored.sort(key=lambda t: (not t[1], t[2]))
    return scored[0][0]

def run(prompt: str):
    intent = detect_intent(prompt)
    model = select_model(intent)
    messages = [{"role": "user", "content": prompt}]
    max_tokens = 400
    if "qwen3" in model.casefold():
        # Ask Qwen3 for a direct answer and leave room for visible text.
        messages[0]["content"] += "\n/no_think"
        max_tokens = max(max_tokens, 512)

    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
        temperature=0.5
    )
    choice = resp.choices[0]
    output = choice.message.content or ""
    if choice.finish_reason == "length":
        print("[WARN] The response may be incomplete because it reached its output limit.")
    elif not output.strip():
        print("[WARN] The model returned no visible answer.")
    return {"intent": intent, "model": model, "output": output}

if __name__ == "__main__":
    tests = [
        "Refactor this Python function for readability",
        "Summarize the importance of local AI governance",
        "Classify this feedback: 'The UI is slow and confusing'"
    ]
    for t in tests:
        r = run(t)
        print(f"Prompt: {t}\nModel: {r['model']} (intent={r['intent']})\nOutput: {r['output'][:160]}...\n")
```

### 3. Encadenamiento de tareas de varios pasos (7 min)

Crear `samples/06-tools/pipeline.py`:

```python
#!/usr/bin/env python3
"""Multi-step pipeline: plan -> solve -> refine using specialized models."""
from openai import OpenAI
from router import detect_intent, select_model

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def chat(model, content, temp=0.4):
    r = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": content}],
        max_tokens=350,
        temperature=temp
    )
    return r.choices[0].message.content

def pipeline(task: str):
    plan_model = select_model("general")
    plan = chat(plan_model, f"Break the task into 3 ordered steps. Task: {task}")
    steps = [s for s in plan.split('\n') if s.strip()][:3]
    outputs = []
    for step in steps:
        intent = detect_intent(step)
        model = select_model(intent)
        out = chat(model, step)
        outputs.append((step, model, out))
    refine_model = select_model("summarize")
    combined = '\n'.join(o[2] for o in outputs)
    refined = chat(refine_model, f"Condense results into a cohesive answer:\n{combined}")
    return {"plan": plan, "steps": outputs, "final": refined}

if __name__ == '__main__':
    result = pipeline("Generate a refactored version of a slow Python loop and summarize performance gains.")
    print("PLAN:\n", result['plan'])
    print("FINAL:\n", result['final'][:400])
```

### 4. Proyecto inicial: adaptar `06-models-as-tools` (5 min)

Mejoras:
- Añadir compatibilidad con transmisión de tokens (actualización progresiva de la interfaz de usuario)
- Añadir puntuación de confianza: coincidencia léxica o rúbrica de instrucciones
- Exportar JSON de seguimiento (intención → modelo → latencia → uso de tokens)
- Implementar reutilización de caché para subpasos repetidos

### 5. Ruta de escalado a Azure (5 min)

| Capa | Local (Foundry) | Nube (Azure AI Foundry) | Estrategia de transición |
|-------|-----------------|--------------------------|---------------------|
| Enrutamiento | Python heurístico | Microservicio duradero | Contenerizar e implementar la API |
| Modelos | SLM almacenados en caché | Implementaciones administradas | Asignar nombres locales a ID de implementación |
| Observabilidad | Estadísticas de CLI/manual | Registro y métricas centralizados | Añadir eventos de seguimiento estructurados |
| Seguridad | Solo host local | Autenticación de Azure / redes | Introducir un almacén de claves para los secretos |
| Costo | Recursos del dispositivo | Facturación por consumo | Añadir límites de presupuesto |

## Lista de verificación de validación

```powershell
foundry run phi-4-mini
foundry run qwen2.5-coder-0.5b
python samples/06-tools/router.py
python samples/06-tools/pipeline.py
```

Se espera una selección de modelo basada en la intención y un resultado final perfeccionado.

## Solución de problemas

| Problema | Causa | Solución |
|---------|-------|-----|
| Todas las tareas se enrutan al mismo modelo | Reglas débiles | Ampliar INTENT_RULES el conjunto de expresiones regulares |
| El proceso falla a mitad de un paso | No se cargó el modelo | Ejecutar `foundry run <model>` |
| Baja cohesión del resultado | No hay fase de perfeccionamiento | Añadir resumen/pasada de validación |

## Referencias

- SDK de Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- Documentación de Azure AI Foundry: https://learn.microsoft.com/azure/ai-foundry
- Patrones de calidad de instrucciones: consultar la sesión 2

---

**Duración de la sesión**: 30 min  
**Dificultad**: Experto

## Escenario de ejemplo y correspondencia con el taller

| Scripts del taller / Cuadernos | Escenario | Objetivo | Conjunto de datos / Fuente del catálogo |
|------------------------------|----------|-----------|---------------------------|
| `samples/session06/models_router.py` / `notebooks/session06_models_router.ipynb` | Asistente para desarrolladores que gestiona instrucciones de intención mixta (refactorizar, resumir, clasificar) | Enrutamiento heurístico de intención → alias de modelo con uso de tokens | En línea `CATALOG` + expresiones regulares `RULES` |
| `samples/session06/models_pipeline.py` / `notebooks/session06_models_pipeline.ipynb` | Planificación y perfeccionamiento de varios pasos para una tarea compleja de asistencia con código | Descomposición → ejecución especializada → paso de perfeccionamiento mediante resumen | Igual `CATALOG`; pasos derivados del resultado del plan |

### Narrativa del escenario
Una herramienta de productividad de ingeniería recibe tareas heterogéneas: refactorizar código, resumir notas de arquitectura y clasificar comentarios. Para minimizar la latencia y el uso de recursos, un modelo general pequeño planifica y resume, un modelo especializado en código se encarga de la refactorización y un modelo ligero con capacidad de clasificación etiqueta los comentarios. El script del proceso demuestra el encadenamiento + perfeccionamiento; el script del enrutador aísla el enrutamiento adaptativo de una sola instrucción.

### Instantánea del catálogo
```python
CATALOG = {
    "phi-4-mini": {"capabilities": ["general", "summarize"], "priority": 2},
    "qwen2.5-coder-0.5b": {"capabilities": ["code", "refactor"], "priority": 1},
    "qwen2.5-0.5b": {"capabilities": ["classification", "fast"], "priority": 3}
}
```

### Ejemplos de instrucciones de prueba
```json
[
    "Refactor this Python function for readability",
    "Summarize the importance of small language models",
    "Classify this feedback: The UI is slow but pretty",
    "Generate a refactored version of a slow Python loop and summarize performance gains."
]
```

### Extensión del seguimiento (Opcional)
Añadir líneas JSON de seguimiento por paso para `models_pipeline.py`:
```python
trace.append({
    "step": step_idx,
    "intent": intent,
    "alias": alias,
    "latency_ms": round((end-start)*1000,2),
    "tokens": getattr(usage,'total_tokens',None)
})
```

### Heurística de escalamiento (Idea)
Si el plan contiene palabras clave como «optimizar», «seguridad» o la longitud del paso > 280 caracteres → escalar a un modelo más grande (p. ej., `gpt-oss-20b`) solo para ese paso.

### Mejoras opcionales

| Área | Mejora | Valor | Sugerencia |
|------|-------------|-------|------|
| Almacenamiento en caché | Reutilizar el administrador + los objetos de cliente | Menor latencia, menos sobrecarga | Usar `workshop_utils.get_client` |
| Métricas de uso | Capturar tokens y latencia por paso | Elaboración de perfiles y optimización | Medir el tiempo de cada llamada enrutada; almacenarlo en la lista de seguimiento |
| Enrutamiento adaptativo | Confianza / con consideración del costo | Mejor equilibrio entre calidad y costo | Añadir puntuación: si la instrucción > tiene N caracteres o coincide con el dominio según las expresiones regulares → escalar a un modelo más grande |
| Registro dinámico de capacidades | Recargar el catálogo en caliente | Sin reiniciar la implementación | Cargar `catalog.json` en tiempo de ejecución; vigilar la marca de tiempo del archivo |
| Estrategia de respaldo | Robustez ante fallos | Mayor disponibilidad | Probar el alias principal → si hay una excepción, usar el alias de respaldo |
| Proceso de transmisión | Comentarios anticipados | Mejora de la experiencia de usuario | Transmitir cada paso y almacenar en búfer la entrada del perfeccionamiento final |
| Inserciones vectoriales de intención | Enrutamiento con más matices | Mayor precisión de intención | Insertar la instrucción, agruparla y asignar el centroide → capacidad |
| Exportación del seguimiento | Cadena auditable | Cumplimiento/informes | Emitir líneas JSON: paso, intención, modelo, latency_ms, tokens |
| Simulación de costos | Estimación previa a la nube | Planificación del presupuesto | Asignar un costo teórico/por token para cada modelo y agregarlo por tarea |
| Modo determinista | Reproducibilidad | Pruebas comparativas estables | Entorno: `temperature=0`, cantidad fija de pasos |

#### Ejemplo de estructura de seguimiento

```python
trace.append({
  "step": idx,
  "intent": intent,
  "alias": alias,
  "latency_ms": round((end-start)*1000,2),
  "tokens": getattr(usage,'total_tokens',None)
})
```

#### Esquema de escalamiento adaptativo

```python
if len(prompt) > 280 or 'compliance' in prompt.lower():
    # escalate to larger reasoning model if available
    alias = 'gpt-oss-20b'
```

#### Recarga en caliente del catálogo de modelos

```python
import json, time, os
CATALOG_PATH = 'catalog.json'
last_mtime = 0
def get_catalog():
    global last_mtime, CATALOG
    m = os.path.getmtime(CATALOG_PATH)
    if m != last_mtime:
        CATALOG = json.load(open(CATALOG_PATH))
        last_mtime = m
    return CATALOG
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->