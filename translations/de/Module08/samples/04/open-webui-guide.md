# Integrationsleitfaden für Open WebUI und Foundry Local

Dieser Leitfaden zeigt, wie Sie Open WebUI mit Microsoft Foundry Local verbinden und eine professionelle, ChatGPT-ähnliche Oberfläche erhalten, die von Ihren lokalen KI-Modellen unterstützt wird.

## Übersicht

Open WebUI bietet eine moderne, benutzerfreundliche Chat-Oberfläche, die sich mit jeder OpenAI-kompatiblen API verbinden lässt. Durch die Verbindung mit Foundry Local erhalten Sie:

- **Professionelle Oberfläche**: ChatGPT-ähnliche Oberfläche mit modernem Design
- **Lokaler Datenschutz**: Die gesamte Verarbeitung erfolgt auf Ihrem Gerät
- **Modellwechsel**: Einfacher Wechsel zwischen verschiedenen lokalen Modellen
- **Unterhaltungsverlauf**: Dauerhafter Chatverlauf und Kontext
- **Datei-Uploads**: Funktionen zur Dokumentenanalyse und Dateiverarbeitung
- **Individuelle Personas**: System-Prompts und Anpassung von Rollen

## Voraussetzungen

### Erforderliche Software

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Ein Modell laden

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Schnelleinrichtung (Empfohlen)

### Schritt 1: Open WebUI mit Docker ausführen

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### Schritt 2: Ersteinrichtung

1. **Browser öffnen**: Navigieren Sie zu `http://localhost:3000`
2. **Konto erstellen**: Administratorbenutzer einrichten (der erste Benutzer wird Administrator)
3. **Verbindung überprüfen**: Modelle sollten automatisch im Dropdown-Menü angezeigt werden

### Schritt 3: Verbindung testen

1. Wählen Sie Ihr Modell aus dem Dropdown-Menü aus (z. B. „qwen3-0.6b“)
2. Geben Sie eine Testnachricht ein: „Hallo! Kannst du dich vorstellen?“
3. Sie sollten eine gestreamte Antwort von Ihrem lokalen Modell sehen

## Erweiterte Konfiguration

### Umgebungsvariablen

| Variable | Zweck | Standardwert | Beispiel |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local-Endpunkt | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API-Schlüssel (erforderlich, wird aber lokal nicht verwendet) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Sitzungsverschlüsselungsschlüssel | automatisch generiert | `your-secret-key` |
| `ENABLE_SIGNUP` | Registrierung neuer Benutzer zulassen | `True` | `False` |

### Manuelle Konfiguration (Alternative)

Falls Umgebungsvariablen nicht funktionieren, konfigurieren Sie die Verbindung manuell:

1. **Einstellungen öffnen**: Klicken Sie auf „Einstellungen“ (Zahnradsymbol)
2. **Zu „Verbindungen“ navigieren**: Einstellungen → Verbindungen → OpenAI
3. **API-Details festlegen**:
   - API-Basis-URL: `http://host.docker.internal:<port>/v1`
   - API-Schlüssel: `foundry-local-key` (jeder Wert funktioniert)
4. **Speichern und testen**: Klicken Sie auf „Speichern“ und testen Sie anschließend mit einem Modell

### Dauerhafte Datenspeicherung

So speichern Sie Unterhaltungen und Einstellungen dauerhaft:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Fehlerbehebung

### Verbindungsprobleme

**Problem**: "Verbindung verweigert“ oder Modelle werden nicht geladen

**Lösungen**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Modell wird nicht angezeigt

**Problem**: Open WebUI zeigt keine Modelle im Dropdown-Menü an

**Fehlerbehebungsschritte**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Lösung**: Stellen Sie sicher, dass das Modell korrekt geladen wurde:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Probleme mit dem Docker-Netzwerk

**Problem**: `host.docker.internal` wird nicht aufgelöst

**Windows-Lösung**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternative**: Ermitteln Sie die IP-Adresse Ihres Computers:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Leistungsprobleme

**Langsame Antworten**:
1. Prüfen Sie, ob das Modell die GPU-Beschleunigung nutzt: `foundry model ls`
2. Stellen Sie sicher, dass genügend Systemressourcen verfügbar sind (RAM/GPU-Speicher)
3. Verwenden Sie zum Testen ein kleineres Modell

**Speicherprobleme**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Bedienungsanleitung

### Einfacher Chat

1. **Modell auswählen**: Wählen Sie ein Modell aus dem Dropdown-Menü (zeigt Foundry Local-Modelle an)
2. **Nachricht eingeben**: Verwenden Sie das Texteingabefeld unten
3. **Senden**: Drücken Sie die Eingabetaste oder klicken Sie auf die Schaltfläche „Senden“
4. **Antwort anzeigen**: Die gestreamte Antwort in Echtzeit ansehen

### Erweiterte Funktionen

**Datei-Upload**:
1. Klicken Sie auf das Büroklammer-Symbol
2. Dokument hochladen (PDF, TXT usw.)
3. Stellen Sie Fragen zum Inhalt
4. Das Modell analysiert das Dokument und antwortet auf dieser Grundlage

**Benutzerdefinierte System-Prompts**:
1. Einstellungen → Personalisierung
2. Benutzerdefinierten System-Prompt festlegen
3. Erzeugt eine konsistente KI-Persönlichkeit/Verhalten

**Unterhaltungen verwalten**:
- **Neuer Chat**: Klicken Sie auf „+“, um eine neue Unterhaltung zu beginnen
- **Chatverlauf**: Über die Seitenleiste auf frühere Unterhaltungen zugreifen
- **Exportieren**: Chatverlauf als Text herunterladen/JSON

**Modelle vergleichen**:
1. Öffnen Sie mehrere Browser-Tabs mit derselben Open WebUI-Instanz
2. Wählen Sie in jedem Tab ein anderes Modell aus
3. Vergleichen Sie die Antworten auf dieselben Prompts

### Integrationsmuster

**Entwicklungsworkflow**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Produktionsbereitstellung

### Sichere Einrichtung

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Einrichtung für mehrere Benutzer

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### Überwachung und Protokollierung

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Bereinigung

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Nächste Schritte

### Ideen für Erweiterungen

1. **Benutzerdefinierte Modelle**: Fügen Sie Ihre eigenen feinabgestimmten Modelle zu Foundry Local hinzu
2. **API-Integration**: Verbinden Sie über Open WebUI-Funktionen externe APIs
3. **Dokumentenverarbeitung**: Richten Sie erweiterte RAG-Pipelines ein
4. **Multimodalität**: Konfigurieren Sie Vision-Modelle für die Bildanalyse

### Überlegungen zur Skalierung

- **Lastverteilung**: Mehrere Foundry Local-Instanzen hinter einem Reverse-Proxy
- **Modell-Routing**: Verschiedene Modelle für verschiedene Anwendungsfälle
- **Ressourcenverwaltung**: Optimierung des GPU-Speichers für gleichzeitige Benutzer
- **Backup-Strategie**: Regelmäßige Sicherung von Unterhaltungsdaten und Konfigurationen

## Referenzen

- [Open WebUI-Dokumentation](https://docs.openwebui.com/)
- [Open WebUI-GitHub-Repository](https://github.com/open-webui/open-webui)
- [Foundry Local-Dokumentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker-Installationsanleitung](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->