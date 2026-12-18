# Beispiel 04: Produktionsreife Chat-Anwendungen mit Chainlit

Ein umfassendes Beispiel, das mehrere Ansätze zum Erstellen produktionsreifer Chat-Anwendungen mit Microsoft Foundry Local zeigt – mit modernen Weboberflächen, Streaming-Antworten und innovativen Browsertechnologien.

## Enthaltene Inhalte

- **🚀 Chainlit-Chat-App** (`app.py`): Produktionsreife Chat-Anwendung mit Streaming
- **🌐 WebGPU-Demo** (`webgpu-demo/`): Browserbasierte KI-Inferenz mit Hardwarebeschleunigung
- **🎨 Open-WebUI-Integration** (`open-webui-guide.md`): Professionelle, ChatGPT-ähnliche Benutzeroberfläche
- **📚 Lern-Notebook** (`chainlit_app.ipynb`): Interaktive Lernmaterialien

## Schnellstart

### 1. Chainlit-Chat-Anwendung

```cmd
# Navigate to Module08 directory
cd Module08

# Start your model
foundry run phi-4-mini

# Run Chainlit app (using port 8080 to avoid conflicts)
chainlit run samples\04\app.py -w --port 8080
```

Wird geöffnet unter: `http://localhost:8080`

### 2. WebGPU-Browser-Demo

```cmd
# Navigate to WebGPU demo
cd Module08\samples\04\webgpu-demo

# Serve the demo
python -m http.server 5173
```

Wird geöffnet unter: `http://localhost:5173`

### 3. Open WebUI einrichten

```cmd
# Run Open WebUI with Docker
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

Wird geöffnet unter: `http://localhost:3000`

## Architekturmuster

### Entscheidungsmatrix: lokal oder Cloud

| Szenario | Empfehlung | Begründung |
|----------|----------------|--------|
| **Datenschutzsensible Daten** | 🏠 Lokal (Foundry) | Daten verlassen das Gerät nie |
| **Komplexe Schlussfolgerungen** | ☁️ Cloud (Azure OpenAI) | Zugriff auf größere Modelle |
| **Echtzeit-Chat** | 🏠 Lokal (Foundry) | Geringere Latenz, schnellere Antworten |
| **Dokumentenanalyse** | 🔄 Hybrid | Lokal für die Extraktion, Cloud für die Analyse |
| **Codegenerierung** | 🏠 Lokal (Foundry) | Datenschutz + spezialisierte Modelle |
| **Rechercheaufgaben** | ☁️ Cloud (Azure OpenAI) | Umfassende Wissensbasis erforderlich |

### Technologievergleich

| Technologie | Anwendungsfall | Vorteile | Nachteile |
|------------|----------|------|------|
| **Chainlit** | Python-Entwickler, schnelles Prototyping | Einfache Einrichtung, Streaming-Unterstützung | Nur Python |
| **WebGPU** | Maximaler Datenschutz, Offline-Szenarien | Nativ im Browser, kein Server erforderlich | Begrenzte Modellgröße |
| **Open WebUI** | Produktionsbereitstellung, Teams | Professionelle Benutzeroberfläche, Benutzerverwaltung | Docker erforderlich |

## Voraussetzungen

- **Foundry Local**: Installiert und in Betrieb ([Herunterladen](https://aka.ms/foundry-local-installer))
- **Python**: 3.11 bis 3.13 mit virtueller Umgebung
- **Chainlit**: 2.12.0, installiert von `Module08/requirements.txt`
- **Modell**: Ein kompatibles lokales Modell, zum Beispiel `qwen3-0.6b`
- **Browser**: Chrome/Edge mit WebGPU-Unterstützung für Demos
- **Docker**: Für Open WebUI (optional)

## Installation und Einrichtung

### 1. Python-Umgebung einrichten

```cmd
# Navigate to Module08 directory
cd Module08

# Create and activate virtual environment
py -m venv .venv
.venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Foundry Local einrichten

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

## Beispielanwendungen

### Chainlit-Chat-Anwendung

**Funktionen:**
- 🚀 **Echtzeit-Streaming**: Tokens werden während ihrer Generierung angezeigt
- 🛡️ **Robuste Fehlerbehandlung**: Sanfter Rückfall und Wiederherstellung
- 🎨 **Moderne Benutzeroberfläche**: Professionelle Chat-Oberfläche direkt einsatzbereit
- 🔧 **Flexible Konfiguration**: Umgebungsvariablen und automatische Erkennung
- 📱 **Responsives Design**: Funktioniert auf Desktop- und Mobilgeräten

**Schnellstart:**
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

### WebGPU-Browser-Demo

**Funktionen:**
- 🌐 **KI nativ im Browser**: Kein Server erforderlich, vollständig im Browser ausgeführt
- ⚡ **WebGPU-Beschleunigung**: Hardwarebeschleunigung, sofern verfügbar
- 🔒 **Maximaler Datenschutz**: Daten verlassen Ihr Gerät niemals
- 🎯 **Keine Installation**: Funktioniert in jedem kompatiblen Browser
- 🔄 **Reibungsloser Rückfall**: Wechselt zur CPU, wenn WebGPU nicht verfügbar ist

**Ausführung:**
```cmd
cd samples\04\webgpu-demo
python -m http.server 5173
# Open http://localhost:5173
```

### Open-WebUI-Integration

**Funktionen:**
- 🎨 **ChatGPT-ähnliche Benutzeroberfläche**: Professionelle, vertraute Benutzeroberfläche
- 👥 **Unterstützung mehrerer Benutzer**: Benutzerkonten und Gesprächsverlauf
- 📁 **Dateiverarbeitung**: Dokumente hochladen und analysieren
- 🔄 **Modellwechsel**: Einfacher Wechsel zwischen verschiedenen Modellen
- 🐳 **Docker-Bereitstellung**: Produktionsreife Container-Einrichtung

**Schnelleinrichtung:**
```cmd
docker run -d --name open-webui -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Konfigurationsreferenz

### Umgebungsvariablen

| Variable | Beschreibung | Standardwert | Beispiel |
|----------|-------------|---------|----------|
| `MODEL` | Zu verwendender Modellalias | `phi-4-mini` | `qwen2.5-7b` |
| `BASE_URL` | Foundry-Local-Endpunkt | Automatisch erkannt | `http://localhost:<port>` |
| `API_KEY` | API-Schlüssel (bei lokaler Verwendung optional) | `""` | `your-api-key` |

## Fehlerbehebung

### Häufige Probleme

**Chainlit-Anwendung:**

1. **Dienst nicht verfügbar:**
   ```cmd
   # Check Foundry Local status
   foundry server status
   foundry status
   
   # Validate API endpoint; replace <port> with the value from `foundry server status`.
   curl http://localhost:<port>/v1/models
   ```

2. **Portkonflikte:**
   ```cmd
   # Check what's using port 8080
   netstat -ano | findstr :8080
   
   # Use different port if needed
   chainlit run samples\04\app.py -w --port 3000
   ```

3. **Probleme mit der Python-Umgebung:**
   ```cmd
   # Verify correct interpreter in VS Code
   # Ctrl+Shift+P → Python: Select Interpreter
   # Choose: Module08/.venv/Scripts/python.exe
   
   # Reinstall dependencies
   pip install -r requirements.txt
   ```

**WebGPU-Demo:**

1. **WebGPU wird nicht unterstützt:**
   - Aktualisieren Sie auf Chrome/Edge 113+
   - WebGPU aktivieren: `chrome://flags/#enable-unsafe-webgpu`
   - GPU-Status überprüfen: `chrome://gpu`
   - Die Demo wechselt automatisch zur CPU

2. **Fehler beim Laden des Modells:**
   - Stellen Sie für den Modelldownload eine Internetverbindung sicher
   - Prüfen Sie in der Browserkonsole, ob CORS-Fehler vorliegen
   - Stellen Sie sicher, dass Sie die Inhalte über HTTP bereitstellen (nicht über file://)

**Open WebUI:**

1. **Verbindung abgelehnt:**
   ```cmd
   # Check Docker is running
   docker --version
   
   # Check container status
   docker ps | findstr open-webui
   
   # View container logs
   docker logs open-webui
   ```

2. **Modelle werden nicht angezeigt:**
   ```cmd
   # Verify Foundry Local endpoint
   curl http://localhost:<port>/v1/models
   
   # Restart Open WebUI
   docker restart open-webui
   ```

### Validierungscheckliste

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

## Erweiterte Verwendung

### Leistungsoptimierung

**Chainlit:**
- Verwenden Sie Streaming, um die wahrgenommene Leistung zu verbessern
- Implementieren Sie Connection-Pooling für hohe Parallelität
- Zwischenspeichern von Modellantworten für wiederholte Abfragen
- Überwachen Sie die Speichernutzung bei langen Gesprächsverläufen

**WebGPU:**
- Verwenden Sie WebGPU für maximalen Datenschutz und hohe Geschwindigkeit
- Implementieren Sie die Modellquantisierung für kleinere Modelle
- Verwenden Sie Web Workers für die Hintergrundverarbeitung
- Zwischenspeichern kompilierter Modelle im Browserspeicher

**Open WebUI:**
- Verwenden Sie persistente Volumes für den Gesprächsverlauf
- Konfigurieren Sie Ressourcenlimits für den Docker-Container
- Implementieren Sie Sicherungsstrategien für Benutzerdaten
- Richten Sie einen Reverse-Proxy für die SSL-Terminierung ein

### Integrationsmuster

**Hybrid: lokal/Cloud:**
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

**Multimodale Pipeline:**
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

## Produktionsbereitstellung

### Sicherheitsüberlegungen

- **API-Schlüssel**: Verwenden Sie Umgebungsvariablen, niemals hartcodierte Werte
- **Netzwerk**: Verwenden Sie in der Produktion HTTPS und erwägen Sie für den Teamzugriff ein VPN
- **Zugriffskontrolle**: Implementieren Sie die Authentifizierung für Open WebUI
- **Datenschutz**: Prüfen Sie, welche Daten lokal bleiben und welche in die Cloud übertragen werden
- **Updates**: Halten Sie Foundry Local und Container auf dem neuesten Stand

### Überwachung und Wartung

- **Integritätsprüfungen**: Implementieren Sie die Überwachung von Endpunkten
- **Protokollierung**: Zentralisieren Sie Protokolle aller Komponenten
- **Metriken**: Erfassen Sie Antwortzeiten, Fehlerraten und Ressourcennutzung
- **Sicherung**: Regelmäßige Sicherung von Gesprächsdaten und Konfigurationen

## Referenzen und Ressourcen

### Dokumentation
- [Chainlit-Dokumentation](https://docs.chainlit.io/) - Vollständiger Framework-Leitfaden
- [Foundry-Local-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) - Offizielle Microsoft-Dokumentation
- [ONNX Runtime Web](https://onnxruntime.ai/docs/get-started/with-javascript/web.html) - WebGPU-Integration
- [Open-WebUI-Dokumentation](https://docs.openwebui.com/) - Erweiterte Konfiguration

### Beispieldateien
- [`app.py`](../../../../../Module08/samples/04/app.py) - Produktionsreife Chainlit-Anwendung
- [`chainlit_app.ipynb`](./chainlit_app.ipynb) - Lern-Notebook
- [`webgpu-demo/`](../../../../../Module08/samples/04/webgpu-demo) - Browserbasierte KI-Inferenz
- [`open-webui-guide.md`](./open-webui-guide.md) - Vollständige Open-WebUI-Einrichtung

### Verwandte Beispiele
- [Dokumentation zu Sitzung 4](../../04.CuttingEdgeModels.md) - Vollständiger Sitzungsleitfaden
- [Foundry-Local-Beispiele](https://github.com/microsoft/foundry-local/tree/main/samples) - Offizielle Beispiele

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->