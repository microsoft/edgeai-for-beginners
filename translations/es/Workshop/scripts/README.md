# Scripts del taller

Este directorio contiene scripts de automatización y soporte que se usan para mantener la calidad y la coherencia de los materiales del taller.

## Contenido

| Archivo | Propósito |
|------|---------|
| `lint_markdown_cli.py` | Comprueba los bloques de código Markdown para impedir patrones obsoletos de comandos de Foundry Local CLI. |
| `export_benchmark_markdown.py` | Ejecuta una prueba de latencia con varios modelos y genera informes en Markdown y JSON. |

## 1. Linter de patrones de CLI en Markdown

`lint_markdown_cli.py` analiza todos los archivos que no sean de traducción `.md` en busca de patrones no permitidos de Foundry Local CLI **dentro de bloques de código delimitados** (``` ... ```). El texto informativo puede mencionar comandos obsoletos para aportar contexto histórico.

### Patrones obsoletos (Bloqueados dentro de bloques de código)

El linter bloquea los patrones obsoletos de CLI. Usa alternativas modernas.

### Reemplazos obligatorios
| Obsoleto | Usar en su lugar |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Script de benchmark + herramientas del sistema (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Códigos de salida
| Código | Significado |
|------|---------|
| 0 | No se detectaron infracciones |
| 1 | Se encontró uno o más patrones obsoletos |

### Ejecución local
Desde la raíz del repositorio (recomendado):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Hook de precommit (Opcional)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Esto impide confirmar cambios que introduzcan patrones obsoletos.

### Integración con CI
Un flujo de trabajo de GitHub Actions (`.github/workflows/markdown-cli-lint.yml`) ejecuta el linter en cada envío y solicitud de incorporación de cambios a `main` y `Reactor` las ramas. Los trabajos fallidos deben corregirse antes de la fusión.

### Añadir nuevos patrones obsoletos
1. Abre `lint_markdown_cli.py`.
2. Añade una tupla `(regex, suggestion)` a la `DEPRECATED` lista. Usa una cadena sin procesar e incluye `\b` límites de palabra cuando corresponda.
3. Ejecuta el linter localmente para verificar la detección.
4. Confirma y envía los cambios; CI aplicará la nueva regla.

Ejemplo de adición:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Permitir menciones explicativas
Como solo se aplican las reglas a los bloques de código delimitados, puedes describir con seguridad los comandos obsoletos en el texto narrativo. Si *debes* mostrarlos dentro de un bloque delimitado para contrastarlos, añade un bloque delimitado **sin** comillas invertidas triples (por ejemplo, indentándolo o citándolo) o reescríbelo como pseudocódigo.

### Omitir archivos específicos (Avanzado)
Si es necesario, coloca los ejemplos heredados en un archivo aparte fuera del repositorio o, mientras preparas el borrador, cambia su extensión. Las omisiones intencionales de las copias traducidas se aplican automáticamente a las (rutas que contienen `translations`).

### Solución de problemas
| Problema | Causa | Resolución |
|-------|-------|-----------|
| El linter marca una línea que actualizaste | La expresión regular es demasiado amplia | Restringe el patrón con un límite de palabra adicional (`\b`) o anclas |
| CI falla, pero la ejecución local pasa | Versión distinta de Python o cambios sin confirmar | Vuelve a ejecutarlo localmente, asegúrate de que el árbol de trabajo esté limpio y comprueba la versión de Python del flujo de trabajo (3.11) |
| Necesito omitirlo temporalmente | Corrección urgente | Aplica la corrección inmediatamente después; considera usar una rama temporal y una solicitud de incorporación de cambios de seguimiento (evita añadir opciones para omitir la comprobación) |

### Justificación
Mantener la documentación alineada con la *actual* interfaz estable de CLI evita problemas durante el taller, previene confusiones entre los participantes y centraliza la medición del rendimiento mediante scripts de Python mantenidos, en lugar de subcomandos de CLI que cambian con el tiempo.

---
Se mantiene como parte de la cadena de herramientas de calidad del taller. Para proponer mejoras (por ejemplo, sugerencias de corrección automática o generación de informes HTML), abre un issue o envía una solicitud de incorporación de cambios.

## 2. Script de validación de ejemplos

`validate_samples.py` valida la sintaxis, las importaciones y el cumplimiento de las prácticas recomendadas de todos los archivos de ejemplo de Python.

### Uso
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Qué comprueba
- ✅ Validez de la sintaxis de Python
- ✅ Presencia de las importaciones requeridas
- ✅ Implementación del manejo de errores (modo detallado)
- ✅ Uso de anotaciones de tipos (modo detallado)
- ✅ Docstrings de funciones (modo detallado)
- ✅ Enlaces de referencia del SDK (modo detallado)

### Variables de entorno
- `SKIP_IMPORT_CHECK=1` - Omitir la validación de importaciones
- `SKIP_SYNTAX_CHECK=1` - Omitir la validación de sintaxis

### Códigos de salida
- `0` - Todos los ejemplos pasaron la validación
- `1` - Uno o más ejemplos no pasaron la validación

## 3. Ejecutor de pruebas de ejemplos

`test_samples.py` ejecuta pruebas de humo en todos los ejemplos para verificar que se ejecuten sin errores.

### Uso
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Requisitos previos
- Servicio de Foundry Local en ejecución: `foundry server start`
- Modelos cargados: `foundry run phi-4-mini`
- Dependencias instaladas: `pip install -r requirements.txt`

### Qué comprueba
- ✅ El ejemplo se ejecuta sin errores en tiempo de ejecución
- ✅ Se genera la salida requerida
- ✅ Manejo adecuado de errores en caso de fallo
- ✅ Rendimiento (tiempo de ejecución)

### Variables de entorno
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Modelo que se usará para las pruebas
- `TEST_TIMEOUT=30` - Tiempo de espera por ejemplo, en segundos

### Fallos previstos
Algunas pruebas pueden fallar si no están instaladas las dependencias opcionales (por ejemplo, `ragas`, `sentence-transformers`). Instálalas con:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Códigos de salida
- `0` - Todas las pruebas pasaron
- `1` - Una o más pruebas fallaron

## 4. Exportador de benchmarks a Markdown

Script: `export_benchmark_markdown.py`

Genera una tabla de rendimiento reproducible para un conjunto de modelos.

### Uso
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Resultados
| Archivo | Descripción |
|------|-------------|
| `benchmark_report.md` | Tabla Markdown (promedio, p95, tokens/s, primer token opcional) |
| `benchmark_report.json` | Matriz de métricas sin procesar para comparar diferencias y consultar el historial |

### Opciones
| Opción | Descripción | Valor predeterminado |
|------|-------------|---------|
| `--models` | Alias de modelos separados por comas | (obligatorio) |
| `--prompt` | Prompt utilizado en cada ronda | (obligatorio) |
| `--rounds` | Rondas por modelo | 3 |
| `--output` | Archivo de salida Markdown | `benchmark_report.md` |
| `--json` | Archivo de salida JSON | `benchmark_report.json` |
| `--fail-on-empty` | Salir con un código distinto de cero si fallan todos los benchmarks | desactivado |

Variable de entorno `BENCH_STREAM=1` añade la medición de latencia hasta el primer token.

### Notas
- Reutiliza `workshop_utils` para mantener la coherencia en el arranque de modelos y el almacenamiento en caché.
- Si se ejecuta desde un directorio de trabajo distinto, el script intenta usar rutas alternativas para localizar `workshop_utils`.
- Para comparar GPU: ejecútalo una vez, activa la aceleración mediante la configuración de CLI, vuelve a ejecutarlo y compara las diferencias en el JSON.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->