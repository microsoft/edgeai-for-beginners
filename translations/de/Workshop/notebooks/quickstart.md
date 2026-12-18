# Workshop-Notebooks – Schnellstartanleitung

## Inhaltsverzeichnis

- [Voraussetzungen](#prerequisites)
- [Ersteinrichtung](#initial-setup)
- [Sitzung 04: Modellvergleich](#session-04-model-comparison)
- [Sitzung 05: Multi-Agenten-Orchestrator](#session-05-multi-agent-orchestrator)
- [Sitzung 06: Intent-basiertes Modell-Routing](#session-06-intent-based-model-routing)
- [Umgebungsvariablen](#environment-variables)
- [Häufige Befehle](#common-commands)

---

## Voraussetzungen

### 1. Foundry Local installieren

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Installation überprüfen:**
```bash
foundry --version
```

### 2. Python-Abhängigkeiten installieren

```bash
cd Workshop
pip install -r requirements.txt
```

Oder einzeln installieren:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## Ersteinrichtung

### Foundry Local-Dienst starten

**Erforderlich, bevor ein Notebook ausgeführt wird:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Erwartete Ausgabe:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Modelle herunterladen und laden

Die Notebooks verwenden standardmäßig diese Modelle:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Einrichtung überprüfen

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Sitzung 04: Modellvergleich

### Zweck
Leistung vergleichen zwischen Small Language Models (SLM) und Large Language Models (LLM).

### Schnelleinrichtung

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Notebook ausführen

1. **Öffnen Sie** `session04_model_compare.ipynb` in VS Code oder Jupyter
2. **Kernel neu starten** (Kernel → Kernel neu starten)
3. **Alle Zellen ausführen** der Reihe nach

### Wichtige Konfiguration

**Standardmodelle:**
- **SLM:** `phi-4-mini` (~4 GB RAM, schneller)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, speicheroptimiert)

**Umgebungsvariablen (optional):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Erwartete Ausgabe

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Anpassung

**Andere Modelle verwenden:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Benutzerdefinierte Eingabeaufforderung:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Validierungs-Checkliste

- [ ] Zelle 12 zeigt die richtigen Modelle an (phi-4-mini, qwen2.5-1.5b)
- [ ] Zelle 12 zeigt den richtigen Endpunkt an (Port <port>)
- [ ] Diagnose in Zelle 16 erfolgreich (✅ Dienst wird ausgeführt)
- [ ] Vorabprüfung in Zelle 20 erfolgreich (beide Modelle ok)
- [ ] Vergleich in Zelle 22 mit Latenzwerten abgeschlossen
- [ ] Validierung in Zelle 24 zeigt 🎉 ALLE PRÜFUNGEN BESTANDEN!

### Geschätzter Zeitaufwand
- **Erster Durchlauf:** 5–10 Minuten (einschließlich Modelldownloads)
- **Nachfolgende Durchläufe:** 1–2 Minuten

---

## Sitzung 05: Multi-Agenten-Orchestrator

### Zweck
Demonstriert die Zusammenarbeit mehrerer Agenten mit dem Foundry Local SDK – die Agenten arbeiten zusammen, um verfeinerte Ergebnisse zu erstellen.

### Schnelleinrichtung

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Notebook ausführen

1. **Öffnen Sie** `session05_agents_orchestrator.ipynb`
2. **Kernel neu starten**
3. **Alle Zellen ausführen** der Reihe nach

### Wichtige Konfiguration

**Standardeinrichtung (Dasselbe Modell für beide Agenten):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Erweiterte Einrichtung (Unterschiedliche Modelle):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Architektur

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Erwartete Ausgabe

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Erweiterungen

**Weitere Agenten hinzufügen:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Stapeltests:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Geschätzter Zeitaufwand
- **Erster Durchlauf:** 3–5 Minuten
- **Nachfolgende Durchläufe:** 1–2 Minuten pro Frage

---

## Sitzung 06: Intent-basiertes Modell-Routing

### Zweck
Eingabeaufforderungen anhand des erkannten Intents intelligent an spezialisierte Modelle weiterleiten.

### Schnelleinrichtung

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Hinweis:** Sitzung 06 verwendet standardmäßig CPU-Modelle für maximale Kompatibilität.

### Notebook ausführen

1. **Öffnen Sie** `session06_models_router.ipynb`
2. **Kernel neu starten**
3. **Alle Zellen ausführen** der Reihe nach

### Wichtige Konfiguration

**Standardkatalog (CPU-Modelle):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternative (GPU-Modelle):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Intent-Erkennung

Der Router verwendet Regex-Muster zur Intent-Erkennung:

| Intent | Beispielmuster | Weiterleitung an |
|--------|-----------------|-----------|
| `code` | „refactor“, „implement function“ | phi-3.5-mini |
| `classification` | „categorize“, „classify this“ | qwen2.5-0.5b |
| `summarize` | „summarize“, „tl;dr“ | qwen3-0.6b |
| `general` | Alles andere | qwen3-0.6b |

### Erwartete Ausgabe

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Anpassung

**Benutzerdefinierten Intent hinzufügen:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Tokenverfolgung aktivieren:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### Zu GPU-Modellen wechseln

Wenn Sie über mindestens 8 GB VRAM verfügen:

1. In **Zelle #6**, CPU-Katalog auskommentieren
2. GPU-Katalog einkommentieren
3. GPU-Modelle laden:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Kernel neu starten und Notebook erneut ausführen

### Geschätzter Zeitaufwand
- **Erster Durchlauf:** 5–10 Minuten (Modellladen)
- **Nachfolgende Durchläufe:** 30–60 Sekunden pro Test

---

## Umgebungsvariablen

### Globale Konfiguration

Vor dem Start von Jupyter festlegen/VS Code:

**Windows (Eingabeaufforderung):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Konfiguration im Notebook

Am Anfang eines beliebigen Notebooks festlegen:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Häufige Befehle

### Dienstverwaltung

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Modellverwaltung

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Endpunkte testen

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Diagnosebefehle

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## Bewährte Vorgehensweisen

### Vor dem Start eines Notebooks

1. **Prüfen, ob der Dienst ausgeführt wird:**
   ```bash
   foundry server status
   ```

2. **Überprüfen, ob die Modelle geladen sind:**
   ```bash
   foundry model list
   ```

3. **Notebook-Kernel neu starten** bei erneutem Ausführen

4. **Alle Ausgaben löschen** für einen sauberen Durchlauf

### Ressourcenverwaltung

1. **Standardmäßig CPU-Modelle verwenden** für Kompatibilität
2. **Zu GPU-Modellen wechseln** nur bei mindestens 8 GB VRAM
3. **Andere GPU-Anwendungen schließen** vor dem Ausführen
4. **Dienst weiterlaufen lassen** zwischen Notebook-Sitzungen
5. **Ressourcennutzung überwachen** mit dem Task-Manager / nvidia-smi

### Fehlerbehebung

1. **Immer zuerst den Dienst überprüfen** bevor Sie Codefehler untersuchen
2. **Kernel neu starten** wenn veraltete Konfigurationen angezeigt werden
3. **Diagnosezellen erneut ausführen** nach Änderungen
4. **Modellnamen überprüfen** und mit den geladenen Modellen abgleichen
5. **Endpunkt-Port überprüfen** und mit dem Dienststatus abgleichen

---

## Kurzübersicht: Modell-Aliase

### Häufige Modelle

| Alias | Größe | Optimal für | RAM/VRAM | Varianten |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Allgemeine Chats, Zusammenfassungen | 4–6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3,5B | Codegenerierung, Refactoring | 3–5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Allgemeine Aufgaben, effizient | 3–4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1,5B | Schnell, geringer Ressourcenbedarf | 2–3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0,5B | Klassifizierung, minimaler Ressourcenbedarf | 1–2 GB | `-cpu`, `-cuda-gpu` |

### Variantenbezeichnung

- **Basisname** (z. B. `phi-4-mini`): Wählt automatisch die beste Variante für Ihre Hardware aus
- **`-cpu`**: CPU-optimiert, funktioniert überall
- **`-cuda-gpu`**: Für NVIDIA-GPUs optimiert, mindestens 8 GB VRAM erforderlich
- **`-npu`**: Für Qualcomm-NPUs optimiert, NPU-Treiber erforderlich

**Empfehlung:** Basisnamen verwenden (ohne Suffix) und Foundry Local automatisch die beste Variante auswählen lassen.

---

## Erfolgsindikatoren

Sie sind startklar, wenn Folgendes angezeigt wird:

✅ `foundry server status` zeigt „running“ an
✅ `foundry model list` zeigt die erforderlichen Modelle an
✅ Dienst ist am richtigen Endpunkt erreichbar
✅ Integritätsprüfung gibt 200 OK zurück
✅ Diagnosezellen des Notebooks werden erfolgreich ausgeführt
✅ Keine Verbindungsfehler in der Ausgabe

---

## Hilfe erhalten

### Dokumentation
- **Hauptrepository**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-Referenz**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Fehlerbehebung**: Siehe `troubleshooting.md` in diesem Verzeichnis

### GitHub-Issues
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Zuletzt aktualisiert:** 8. Oktober 2025
**Version:** Workshop-Notebooks 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->