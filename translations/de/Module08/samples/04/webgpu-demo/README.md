# WebGPU + ONNX Runtime-Demo

Diese Demo zeigt, wie KI-Modelle mithilfe von WebGPU zur Hardwarebeschleunigung direkt im Browser ausgeführt werden können.

## Was diese Demo zeigt

- **Browserbasierte KI**: Modelle vollständig im Browser ausführen
- **WebGPU-Beschleunigung**: Hardwarebeschleunigte Inferenz, sofern verfügbar
- **Datenschutz an erster Stelle**: Keine Daten verlassen dein Gerät
- **Keine Installation erforderlich**: Funktioniert in jedem kompatiblen Browser
- **Reibungsloser Fallback**: Wechselt auf die CPU, wenn WebGPU nicht verfügbar ist

## Voraussetzungen

**Browserkompatibilität:**
- Chrome/Edge 113+ mit aktiviertem WebGPU
- WebGPU-Status prüfen: `chrome://gpu`
- WebGPU aktivieren: `chrome://flags/#enable-unsafe-webgpu`

## Demo ausführen

### Option 1: Lokaler Server (Empfohlen)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Option 2: VS Code Live Server

1. Die Erweiterung „Live Server“ in VS Code installieren
2. Rechtsklick `index.html` → „Mit Live Server öffnen“
3. Die Demo wird automatisch im Browser geöffnet

## Was dich erwartet

1. **WebGPU-Erkennung**: Prüft die Browserkompatibilität
2. **Modell wird geladen**: Lädt den MNIST-Klassifikator herunter und initialisiert ihn
3. **Inferenz ausführen**: Führt eine Vorhersage anhand von Beispieldaten aus
4. **Leistungskennzahlen**: Zeigt Ladezeit und Inferenzgeschwindigkeit an
5. **Ergebnisanzeige**: Vorhersagekonfidenz und Rohdaten

## Erwartete Leistung

| Ausführungsanbieter | Modell-Ladezeit | Inferenz | Hinweise |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2–5 s | ~10–50 ms | Hardwarebeschleunigt |
| **CPU (WASM)** | ~2–5 s | ~50–200 ms | Software-Fallback |

## Fehlerbehebung

**WebGPU nicht verfügbar:**
- Chrome aktualisieren auf/Edge 113+
- WebGPU aktivieren in `chrome://flags`
- Prüfe, ob die GPU-Treiber aktuell sind
- Die Demo wechselt automatisch zur CPU

**Ladefehler:**
- Stelle sicher, dass du die Demo über HTTP bereitstellst (nicht über file://)
- Prüfe die Netzwerkverbindung für den Modelldownload
- Vergewissere dich, dass CORS das ONNX-Modell nicht blockiert

**Leistungsprobleme:**
- WebGPU bietet eine erhebliche Beschleunigung gegenüber der CPU
- Beim ersten Lauf kann es aufgrund des Modelldownloads langsamer sein
- Bei späteren Durchläufen wird der Browser-Cache verwendet

## Integration mit Foundry Local

Diese WebGPU-Demo ergänzt Foundry Local und zeigt:

- **Clientseitige Inferenz** für maximalen Datenschutz
- **Offline-Funktionen** wenn keine Internetverbindung verfügbar ist  
- **Edge-Bereitstellung** für Umgebungen mit begrenzten Ressourcen
- **Hybride Architekturen** mit lokaler und serverseitiger Inferenz

Für Produktionsanwendungen solltest du Folgendes in Betracht ziehen:
- Foundry Local für serverseitige Inferenz verwenden
- WebGPU für die clientseitige Vorverarbeitung verwenden/Nachverarbeitung verwenden
- Intelligentes Routing für lokale/entfernte Inferenz implementieren

## Technische Details

**Verwendetes Modell:**
- MNIST-Ziffernklassifikator (ONNX-Format)
- Eingabe: Graustufenbilder mit 28 × 28 Pixeln
- Ausgabe: Wahrscheinlichkeitsverteilung über 10 Klassen
- Größe: ~500 KB (schneller Download)

**ONNX Runtime Web:**
- WebGPU-Ausführungsanbieter zur GPU-Beschleunigung
- WASM-Ausführungsanbieter als CPU-Fallback
- Automatische Optimierung und Graphoptimierung

**Browser-APIs:**
- WebGPU für den Hardwarezugriff
- Web Workers für die Hintergrundverarbeitung (zukünftige Erweiterung)
- WebAssembly für effiziente Berechnungen

## Nächste Schritte

- Mit benutzerdefinierten ONNX-Modellen ausprobieren
- Echten Bild-Upload und echte Klassifizierung implementieren
- Streaming-Inferenz für größere Modelle hinzufügen
- Mit Kamera integrieren/Mikrofoneingabe

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->