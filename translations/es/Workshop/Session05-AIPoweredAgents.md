# Sesión 5: Crea agentes con IA rápidamente con Foundry Local

## Resumen

Diseña y orquesta agentes de IA con múltiples roles aprovechando el entorno de ejecución de baja latencia y que preserva la privacidad de Foundry Local. Definirás roles de agentes, estrategias de memoria, patrones de invocación de herramientas y grafos de ejecución. En la sesión se presentan patrones de andamiaje que puedes ampliar con Chainlit o LangGraph. El proyecto inicial amplía el ejemplo de arquitectura de agentes existente para añadir persistencia de memoria y mecanismos de evaluación.

## Objetivos de aprendizaje

- **Definir roles**: Prompts del sistema y límites de capacidad
- **Implementar memoria**: A corto plazo (conversación), a largo plazo (vectorial / archivo), blocs de notas temporales
- **Crear flujos de trabajo**: Pasos de agente secuenciales, ramificados y paralelos
- **Integrar herramientas**: Patrón ligero de invocación de herramientas mediante funciones
- **Evaluar**: Seguimiento básico y puntuación de resultados basada en rúbricas

## Requisitos previos

- Sesiones 1–4 completadas
- Python con `foundry-local-sdk`, `openai`, opcional `chainlit`
- Modelos locales en ejecución (como mínimo `qwen3-0.6b`)

### Fragmento de entorno multiplataforma

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Si ejecutas agentes desde macOS contra un servicio host remoto de Windows:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Flujo de la demostración (30 min)

### 1. Definir roles de agente y memoria (7 min)

Crea `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. Patrón de andamiaje de CLI (3 min)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Añadir invocación de herramientas (7 min)

Amplía con `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Modifica `agents_core.py` para permitir una sintaxis sencilla de herramientas: el usuario escribe `#tool:get_time` y el agente amplía el resultado de la herramienta en el contexto antes de generar la respuesta.

### 4. Flujo de trabajo orquestado (6 min)

Crea `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Proyecto inicial: amplía `05-agent-architecture` (7 min)

Añade:
1. Capa de memoria persistente (p. ej., añadir conversaciones a un archivo JSON Lines)
2. Rúbrica de evaluación sencilla: veracidad / claridad / marcadores de posición de estilo
3. Interfaz opcional con Chainlit (dos pestañas: conversación y trazas)
4. Máquina de estados opcional al estilo de LangGraph (si se añade una dependencia) para decisiones de ramificación

## Lista de verificación

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Se espera una salida de canalización estructurada con una nota sobre la inyección de herramientas.

## Descripción general de las estrategias de memoria

| Capa | Propósito | Ejemplo |
|-------|---------|---------|
| A corto plazo | Continuidad del diálogo | Últimos N mensajes |
| Episódica | Recuerdo de la sesión | JSON por sesión |
| Semántica | Recuperación a largo plazo | Almacén vectorial de resúmenes |
| Bloc de notas temporal | Pasos de razonamiento | Cadena de pensamiento en línea (privada) |

## Mecanismos de evaluación (Conceptual)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Solución de problemas

| Problema | Causa | Solución |
|-------|------|------------|
| Respuestas repetitivas | Ventana de contexto demasiado grande/pequeña | Ajusta el parámetro de la ventana de memoria |
| No se invocó la herramienta | Sintaxis incorrecta | Usa el formato `#tool:tool_name` formato |
| Orquestación lenta | Varios modelos sin precargar | Ejecuta prompts de calentamiento previamente |

## Referencias

- SDK de Foundry Local: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (concepto opcional): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Duración de la sesión**: 30 min  
**Dificultad**: Avanzada

## Escenario de ejemplo y correspondencia con el taller

| Guion del taller | Escenario | Objetivo | Prompt de ejemplo |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Bot de investigación de conocimientos que genera resúmenes fáciles de entender para ejecutivos | Canalización de dos agentes (investigación → revisión editorial) con modelos distintos opcionales | Explica por qué la inferencia en el perímetro es importante para el cumplimiento normativo. |
| (Ampliado) `tools.py` concepto | Añadir herramientas para estimar tiempo y tokens | Demostrar un patrón ligero de invocación de herramientas | #herramienta:get_time |

### Narrativa del escenario
El equipo de documentación de cumplimiento necesita informes internos rápidos basados en conocimientos locales, sin enviar borradores a servicios en la nube. Un agente de investigación recopila viñetas concisas y basadas en hechos; un agente editor las reescribe con claridad para ejecutivos. Se pueden asignar alias de modelo distintos para optimizar la latencia (SLM rápido) frente al refinamiento estilístico (un modelo más grande solo cuando sea necesario).

### Ejemplo de entorno multimodelo
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### Estructura de la traza (Opcional)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Guarda cada paso en un archivo JSONL para puntuarlo posteriormente con una rúbrica.

### Mejoras opcionales

| Tema | Mejora | Beneficio | Esquema de implementación |
|-------|------------|---------|-----------------------|
| Roles multimodelo | Modelos distintos para cada agente (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Especialización y velocidad | Selecciona variables de entorno de alias, llama a `chat_once` con un alias por rol |
| Trazas estructuradas | Traza JSON de cada acción(herramienta, entrada, latencia, tokens) | Depuración y evaluación | Añade el diccionario a una lista; escribe `.jsonl` al final |
| Persistencia de memoria | Contexto de diálogo recargable | Continuidad de la sesión | Vuelca `Agent.memory` en `sessions/<ts>.json` |
| Registro de herramientas | Detección dinámica de herramientas | Extensibilidad | Mantén `TOOLS` el diccionario e inspecciona los nombres/descripción |
| Reintentos y espera incremental | Cadenas largas robustas | Reducir los fallos transitorios | Envuelve `act` con try/except y espera incremental exponencial |
| Puntuación con rúbrica | Etiquetas cualitativas automatizadas | Seguimiento de mejoras | Segunda pasada con el prompt al modelo: «Puntúa la claridad del 1 al 5» |
| Memoria vectorial | Recuerdo semántico | Contexto enriquecido a largo plazo | Incorpora resúmenes y recupera los top-k en el mensaje del sistema |
| Respuestas en streaming | Respuesta percibida más rápida | Mejora de la experiencia de usuario | Usa streaming cuando esté disponible y envía los tokens parciales |
| Pruebas deterministas | Control de regresiones | Integración continua estable | Ejecuta con `temperature=0`, semillas de prompt fijas |
| Ramificación paralela | Exploración más rápida | Rendimiento | Usa `concurrent.futures` para pasos de agente independientes |

#### Ejemplo de registro de traza

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Prompt de evaluación sencillo

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Guarda (`answer`, `rating`) pares para crear un gráfico histórico de calidad.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->