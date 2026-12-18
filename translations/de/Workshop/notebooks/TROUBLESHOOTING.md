# Workshop-Notebooks – Leitfaden zur Fehlerbehebung

## Inhaltsverzeichnis

- [Häufige Probleme und Lösungen](#common-issues-and-solutions)
- [Spezifische Probleme in Sitzung 04](#session-04-specific-issues)
- [Spezifische Probleme in Sitzung 05](#session-05-specific-issues)
- [Spezifische Probleme in Sitzung 06](#session-06-specific-issues)
- [Hardwarespezifische Probleme](#hardware-specific-issues)
- [Diagnosebefehle](#diagnostic-commands)
- [Hilfe erhalten](#getting-help)

---

## Häufige Probleme und Lösungen

### 🔴 CUDA-Arbeitsspeicher voll

**Fehlermeldung:**
```
CUDA failure 2: out of memory
```

**Ursache:** Der GPU fehlt ausreichend VRAM, um das Modell zu laden.

**Lösungen:**

#### Option 1: CPU-Varianten verwenden (Empfohlen)
```python
# In your notebook, update the CATALOG to use CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

#### Option 2: Kleinere Modelle auf der GPU verwenden
```python
# Use only the smallest model
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['general','code','summarize','classification'],'priority':1},
}
```

#### Option 3: GPU-Arbeitsspeicher freigeben
```bash
# Close other GPU-intensive applications
# Check GPU memory usage
nvidia-smi

# Restart Foundry Local service
foundry server stop
foundry server start
```

#### Option 4: GPU-Arbeitsspeicher vergrößern (falls möglich)
- Schließen Sie Browser-Tabs, Videobearbeitungsprogramme oder andere GPU-Anwendungen.
- Reduzieren Sie die visuellen Effekte von Windows.
- Verwenden Sie die dedizierte GPU, falls Sie eine integrierte und eine dedizierte GPU haben.

---

### 🔴 APIConnectionError: Verbindungsfehler

**Fehlermeldung:**
```
APIConnectionError: Connection error
[Retry 1/2] Setup failed for 'phi-4-mini': APIConnectionError: Connection error.
```

**Ursache:** Der Foundry Local-Dienst wird nicht ausgeführt oder ist nicht erreichbar.

**Lösungen:**

#### Schritt 1: Dienststatus überprüfen
```bash
foundry server status
```

#### Schritt 2: Dienst starten, falls er angehalten wurde
```bash
foundry server start
```

#### Schritt 3: Endpunkt überprüfen
```bash
# Check what port the service is using
foundry server status

# Test with curl (adjust port if different)
curl http://localhost:<port>/health
curl http://localhost:<port>/health
```

#### Schritt 4: Erforderliche Modelle laden
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

#### Schritt 5: Notebook-Kernel neu starten
Starten Sie nach dem Start des Dienstes und dem Laden der Modelle den Notebook-Kernel neu und führen Sie alle Zellen erneut aus.

---

### 🔴 Modell im Katalog nicht gefunden

**Fehlermeldung:**
```
ValueError: Model phi-3.5-mini not found in the catalog.
[ERROR] Model 'phi-4-mini' not found in the catalog
```

**Ursache:** Das Modell wurde in Foundry Local nicht heruntergeladen oder geladen.

**Lösungen:**

#### Option 1: Modelle herunterladen und laden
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

#### Option 2: Automatische Auswahl verwenden
Aktualisieren Sie Ihren CATALOG, sodass Basismodellnamen verwendet werden (ohne `-cpu` Suffix):

```python
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

Das Foundry Local SDK wählt automatisch die beste Variante aus (CPU, GPU oder NPU) für Ihre Hardware.

---

### 🔴 HttpResponseError: 500 – Modell konnte nicht geladen werden

**Fehlermeldung:**
```
HttpResponseError: 500 - Failed loading model
```

**Ursache:** Die Modelldatei ist beschädigt oder mit der Hardware nicht kompatibel.

**Lösungen:**

#### Modell erneut herunterladen
```bash
# Remove corrupted model
foundry cache remove phi-3.5-mini

# Download fresh copy
foundry model download phi-3.5-mini
```

#### Andere Variante verwenden
```bash
# Try CPU variant instead
foundry run phi-3.5-mini
```

---

### 🔴 ImportError: Modul nicht gefunden

**Fehlermeldung:**
```
ModuleNotFoundError: No module named 'foundry_local_sdk'
```

**Ursache:** Das Paket foundry-local-sdk ist nicht installiert.

**Lösungen:**

```bash
# Install SDK
pip install foundry-local-sdk==2.5.0

# Verify installation
pip show foundry-local-sdk
python -c "from foundry_local_sdk import Configuration, FoundryLocalManager; print('SDK OK')"
```

---

### � Langsame erste Anfrage

**Symptom:** Die erste Generierung dauert über 30 Sekunden, nachfolgende Anfragen sind schnell.

**Ursache:** Das ist normales Verhalten – der Dienst lädt das Modell bei der ersten Anfrage in den Arbeitsspeicher.

**Lösungen:**

#### Modelle vorab laden
```bash
# Download models you'll use before running notebooks
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini

# Load the models you need
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

#### Dienst weiterlaufen lassen
```bash
# Start service manually and leave it running
foundry server start
```

---

## Spezifische Probleme in Sitzung 04

### Falsche Portkonfiguration

**Problem:** Das Notebook verwendet einen veralteten oder falschen Endpunkt.

**Lösung:**

1. Überprüfen Sie, welchen Endpunkt Foundry Local verwendet:
```bash
foundry server status
# Use the URL shown in the status output.
```

2. Aktualisieren Sie Zelle 10 im Notebook:
```python
ENDPOINT = os.getenv('FOUNDRY_LOCAL_ENDPOINT', 'http://localhost:<port>/v1')
# Replace <port> with your actual port
```

3. Starten Sie den Kernel neu und führen Sie die Zellen 6, 8, 10, 12, 16, 20 und 22 erneut aus.

---

### Falsche Modellauswahl

**Problem:** Im Notebook wird gpt-oss-20b oder qwen2.5-7b statt qwen2.5-1.5b angezeigt.

**Lösung:**

1. Notebook-Kernel neu starten (setzt den alten Variablenstatus zurück)
2. Zelle 10 erneut ausführen (Modell-Aliase festlegen)
3. Zelle 12 erneut ausführen (Konfiguration anzeigen)
4. **Überprüfen:** Zelle 12 sollte Folgendes anzeigen `LLM Model: qwen2.5-1.5b`

---

### Diagnosezelle schlägt fehl

**Problem:** In Zelle 16 wird „❌ Foundry Local-Dienst nicht gefunden“ angezeigt!"

**Lösung:**

1. Überprüfen Sie, ob der Dienst ausgeführt wird:
```bash
foundry server status
```

2. Testen Sie den Endpunkt manuell:
```bash
curl http://localhost:<port>/v1/models
```

3. Wenn curl funktioniert, das Notebook aber nicht:
   - Notebook-Kernel neu starten
   - Zellen der Reihe nach erneut ausführen: 6, 8, 10, 12, 14, 16

4. Wenn curl fehlschlägt:
   - Dienst starten: `foundry server start`
   - Modelle laden: `foundry run phi-4-mini` und `foundry run qwen2.5-1.5b`

---

### Vorabprüfung schlägt fehl

**Problem:** In Zelle 20 werden Verbindungsfehler angezeigt, obwohl die Diagnose erfolgreich war.

**Lösung:**

1. Überprüfen Sie, ob die Modelle geladen sind:
```bash
foundry model list
# Should show phi-4-mini and qwen2.5-1.5b
```

2. Wenn Modelle fehlen:
```bash
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

3. Führen Sie Zelle 20 erneut aus, nachdem die Modelle geladen wurden.

---

### Vergleich schlägt mit None-Werten fehl

**Problem:** Zelle 22 wird ausgeführt, aber die Latenz wird als None angezeigt.

**Lösung:**

1. Überprüfen Sie zuerst, ob die Vorabprüfung erfolgreich war (Zelle 20)
2. Führen Sie Zelle 22 erneut aus – die Modelle müssen sich möglicherweise bei der ersten Anfrage erst aufwärmen.
3. Überprüfen Sie, ob beide Modelle geladen sind: `foundry model list`

---

## Spezifische Probleme in Sitzung 05

### Agent verwendet falsches Modell

**Problem:** Agent verwendet nicht das erwartete Modell

**Lösung:**

Konfiguration überprüfen:
```python
# Check which models are assigned
print(f"Researcher: {researcher.model_id}")
print(f"Editor: {editor.model_id}")
```

Starten Sie den Kernel neu, wenn die Modelle nicht korrekt sind.

---

### Speicherkontext läuft über

**Problem:** Antworten des Agenten werden mit der Zeit schlechter.

**Lösung:** Wird bereits automatisch gehandhabt – Agenten behalten nur die letzten 6 Nachrichten im Speicher.

---

## Spezifische Probleme in Sitzung 06

### Verwechslung zwischen CPU- und GPU-Modellen

**Problem:** Bei Verwendung der Standardkonfiguration treten CUDA-Fehler auf.

**Lösung:** Die Standardkonfiguration verwendet jetzt CPU-Modelle. Wenn CUDA-Fehler auftreten:

1. Überprüfen Sie, ob Sie den standardmäßigen CPU-Katalog verwenden:
```python
# Cell should show CPU variants
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

2. Starten Sie den Kernel neu und führen Sie alle Zellen erneut aus.

---

### Absichtserkennung funktioniert nicht

**Problem:** Prompts werden an die falschen Modelle weitergeleitet.

**Lösung:**

Absichtserkennung testen:
```python
# Run the intent detection test cell
for prompt in test_prompts:
    intent = detect_intent(prompt)
    print(f"{prompt[:50]}... → {intent}")
```

Aktualisieren Sie RULES, falls die Muster angepasst werden müssen.

---

## Hardwarespezifische Probleme

### NVIDIA-GPU

**GPU-Status überprüfen:**
```bash
nvidia-smi
```

**Häufige Probleme:**
- **Treiber veraltet**: Aktualisieren Sie die NVIDIA-Treiber.
- **CUDA-Versionskonflikt**: Foundry Local neu installieren
- **GPU-Arbeitsspeicher fragmentiert**: System neu starten

### Qualcomm-NPU

**NPU-Status überprüfen:**
```bash
foundry device info
```

**Häufige Probleme:**
- **NPU-Treiber nicht installiert**: Qualcomm-NPU-Treiber installieren
- **NPU-Variante nicht verfügbar**: CPU-Variante verwenden
- **Windows-Version zu alt**: Auf die neueste Version von Windows 11 aktualisieren

### Systeme ohne GPU

**Empfohlene Modelle:**
```python
CATALOG = {
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','general'],'priority':2},
}
```

**Leistungstipps:**
- Kleinste Modelle verwenden
- Reduzieren Sie max_tokens
- Bei der ersten Anfrage mehr Geduld haben

---

## Diagnosebefehle

### Alles überprüfen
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

### In Python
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

## Hilfe erhalten

### 1. Protokolle überprüfen
```bash
# Windows
foundry server logs

# Or check Windows Event Viewer
# Application Logs -> Microsoft-FoundryLocal
```

### 2. GitHub-Issues
- Vorhandene Issues durchsuchen: https://github.com/microsoft/Foundry-Local/issues
- Neues Issue erstellen mit:
  - Fehlermeldung (vollständiger Text)
  - Ausgabe von `foundry server status`
  - Ausgabe von `foundry --version`
  - GPU-/NPU-Informationen (nvidia-smi usw.)
  - Schritte zur Reproduktion

### 3. Dokumentation
- **Hauptrepository**: https://github.com/microsoft/Foundry-Local
- **Python-SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI-Referenz**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Fehlerbehebung**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-troubleshooting.md

---

## Checkliste für schnelle Lösungen

Wenn etwas schiefgeht, versuchen Sie diese Schritte der Reihe nach:

- [ ] Überprüfen, ob der Dienst ausgeführt wird: `foundry server status`
- [ ] Dienst neu starten: `foundry server stop && foundry server start`
- [ ] Überprüfen, ob das Modell vorhanden ist: `foundry model list | grep phi-4-mini`
- [ ] Erforderliche Modelle laden: `foundry run phi-4-mini`
- [ ] GPU-Arbeitsspeicher überprüfen: `nvidia-smi` (bei NVIDIA)
- [ ] Einen CPU-fähigen Basis-Alias verwenden, z. B. `qwen3-0.6b`; den Katalog die Variante auswählen lassen
- [ ] Notebook-Kernel neu starten
- [ ] Notebook-Ausgaben löschen und alle Zellen erneut ausführen
- [ ] SDK neu installieren: `pip install --upgrade --force-reinstall foundry-local-sdk==2.5.0`
- [ ] System neu starten (als letzte Maßnahme)

---

## Tipps zur Vorbeugung

### Bewährte Vorgehensweisen

1. **Immer zuerst den Dienst überprüfen:**
   ```bash
   foundry server status
   ```

2. **Standardmäßig CPU-Varianten verwenden:**
   ```python
   CATALOG = {
       'qwen3-0.6b': {...},
       'qwen2.5-0.5b': {...},
   }
   ```

3. **Modelle vor der Ausführung von Notebooks vorab laden:**
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-1.5b
   ```

4. **Dienst weiterlaufen lassen:**
   - Dienst nicht unnötig anhalten/und starten
   - Zwischen den Sitzungen im Hintergrund laufen lassen

5. **Ressourcen überwachen:**
   - GPU-Arbeitsspeicher vor der Ausführung überprüfen
   - Nicht benötigte GPU-Anwendungen schließen
   - Task-Manager verwenden / nvidia-smi

6. **Regelmäßig aktualisieren:**
   ```bash
   winget upgrade Microsoft.FoundryLocal
   pip install --upgrade foundry-local-sdk==2.5.0
   ```

---

**Zuletzt aktualisiert:** 8. Oktober 2025

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->