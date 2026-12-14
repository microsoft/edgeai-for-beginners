# Ejemplos de talleres: guía de referencia rápida

**Última actualización**: 8 de octubre de 2025

---

## 🚀 Inicio rápido

```bash
# 1. Ensure Foundry Local is running
foundry server status
foundry run qwen3-0.6b

# 2. Install dependencies
pip install -r Workshop/requirements.txt

# 3. Run a sample
cd Workshop/samples
python -m session01.chat_bootstrap "What is edge AI?"
```

---

## 📂 Resumen de ejemplos

| Sesión | Ejemplo | Propósito | Duración |
|---------|--------|---------|------|
| 01 | `chat_bootstrap.py` | Chat básico + streaming | ~30 s |
| 02 | `rag_pipeline.py` | RAG con embeddings | ~45 s |
| 02 | `rag_eval_ragas.py` | Evaluación de RAG | ~60 s |
| 03 | `benchmark_oss_models.py` | Evaluación comparativa de modelos | ~2 min |
| 04 | `model_compare.py` | SLM frente a LLM | ~45 s |
| 05 | `agents_orchestrator.py` | Sistema multiagente | ~60 s |
| 06 | `models_router.py` | Enrutamiento por intención | ~45 s |
| 06 | `models_pipeline.py` | Flujo de varios pasos | ~60 s |

---

## 🛠️ Variables de entorno

### Esenciales
```bash
# Choose model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Connect to an existing service (optional)
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1

# Or bind the local SDK service to a custom port
set FOUNDRY_LOCAL_BIND_URL=http://127.0.0.1:<port>

# Show token usage
set SHOW_USAGE=1
```

### Específicas de la sesión
```bash
# Session 02: RAG
set RAG_QUESTION="What is local inference?"
set EMBED_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Session 03: Benchmarking
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
set BENCH_STREAM=1

# Session 04: Comparison
set SLM_ALIAS=qwen3-0.6b
set LLM_ALIAS=qwen2.5-7b

# Session 05: Agents
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_QUESTION="Why use edge AI?"

# Session 06: Pipeline
set PIPELINE_TASK="Your task here"
```

---

## ✅ Validación y pruebas

```bash
# Validate syntax and imports
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Run smoke tests
python scripts/test_samples.py --quick

# Verbose testing
python scripts/test_samples.py --verbose
```

---

## 🐛 Solución de problemas

### Error de conexión
```bash
# Check Foundry Local
foundry server status

# Start if needed
foundry server start
foundry run qwen3-0.6b
```

### Error de importación
```bash
# Install missing dependencies
pip install sentence-transformers ragas==0.4.4 datasets

# Or install all
pip install -r Workshop/requirements.txt
```

### Modelo no encontrado
```bash
# List available models
foundry model list

# Download model
foundry model download qwen3-0.6b
```

### Rendimiento lento
```bash
# Use smaller model
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b

# Reduce benchmark rounds
set BENCH_ROUNDS=1
```

---

## 📖 Patrones comunes

### Chat básico
```python
from workshop_utils import chat_once

text, usage = chat_once(
    'phi-4-mini',
    messages=[{"role": "user", "content": "Hello"}],
    max_tokens=100,
    temperature=0.7
)
```

### Obtener cliente
```python
from workshop_utils import get_client

manager, client, model_id = get_client(
    alias='phi-4-mini',
    endpoint=None  # Auto-detect
)
```

### Gestión de errores
```python
try:
    manager, client, model_id = get_client(alias)
except Exception as e:
    print(f"[ERROR] Failed: {e}")
    print("[INFO] Check: foundry server status")
    sys.exit(1)
```

### Streaming
```python
stream = client.chat.completions.create(
    model=model_id,
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
```

---

## 📊 Selección de modelos

| Modelo | Tamaño | Ideal para | Velocidad |
|-------|------|----------|-------|
| `qwen2.5-0.5b` | 0,5B | Clasificación rápida | ⚡⚡⚡ |
| `qwen2.5-coder-0.5b` | 0,5B | Generación rápida de código | ⚡⚡⚡ |
| `qwen3-1.7b` | 1,7B | Escritura creativa | ⚡⚡ |
| `phi-3.5-mini` | 3,5B | Código y refactorización | ⚡⚡ |
| `qwen3-0.6b` | 0,6B | Uso general, resúmenes | ⚡⚡⚡ |
| `phi-4-mini` | 4B | Uso general, resúmenes | ⚡⚡ |
| `qwen2.5-7b` | 7B | Razonamiento complejo | ⚡ |

---

## 🔗 Recursos

- **Documentación del SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **Referencia rápida**: `Workshop/FOUNDRY_SDK_QUICKREF.md`

---

## 💡 Consejos

1. **Almacena en caché los clientes**: `workshop_utils` almacena en caché por ti
2. **Usa modelos más pequeños**: Empieza con `qwen3-0.6b` para las pruebas
3. **Activa las estadísticas de uso**: Configura `SHOW_USAGE=1` para llevar un seguimiento de los tokens
4. **Procesamiento por lotes**: Procesa varias instrucciones secuencialmente
5. **Reduce max_tokens**: Reduce la latencia para obtener respuestas rápidas

---

## 🎯 Flujos de trabajo de ejemplo

### Probar todo
```bash
python scripts/validate_samples.py
python scripts/test_samples.py --quick
```

### Evaluar modelos
```bash
cd samples
set BENCH_MODELS=qwen3-0.6b,qwen2.5-0.5b
set BENCH_ROUNDS=3
python -m session03.benchmark_oss_models
```

### Flujo de RAG
```bash
cd samples
set RAG_QUESTION="What is RAG?"
python -m session02.rag_pipeline
```

### Sistema multiagente
```bash
cd samples
set AGENT_QUESTION="Why edge AI for healthcare?"
python -m session05.agents_orchestrator
```

---

**Ayuda rápida**: Ejecuta cualquier ejemplo con `--help` del directorio `samples` o consulta la docstring:
```bash
python -c "import session01.chat_bootstrap; help(session01.chat_bootstrap)"
```

---

**Todos los ejemplos se actualizaron en octubre de 2025 con las prácticas recomendadas del SDK de Foundry Local** ✨

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->