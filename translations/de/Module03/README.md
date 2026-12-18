# Kapitel 03: Bereitstellung kleiner Sprachmodelle (SLMs)

Dieses umfassende Kapitel beleuchtet den gesamten Lebenszyklus kleiner Sprachmodelle (SLMs) und ihre Bereitstellung. Dabei behandelt es theoretische Grundlagen, praktische Implementierungsstrategien und produktionsreife containerisierte Lösungen. Das Kapitel ist in drei aufeinander aufbauende Abschnitte gegliedert, die Leser von den Grundlagen bis hin zu fortgeschrittenen Bereitstellungsszenarien führen.

## Kapitelstruktur und Lernpfad

### **[Abschnitt 1: Fortgeschrittenes Lernen zu SLMs – Grundlagen und Optimierung](./01.SLMAdvancedLearning.md)**
Der erste Abschnitt legt die theoretischen Grundlagen für das Verständnis kleiner Sprachmodelle und ihrer strategischen Bedeutung für Edge-KI-Bereitstellungen. Behandelt werden:

- **Rahmenwerk zur Parameterklassifizierung**: Detaillierte Betrachtung der SLM-Kategorien, von Micro-SLMs (100 Mio.–1,4 Mrd. Parameter) bis hin zu Medium-SLMs (14–30 Mrd. Parameter), mit besonderem Augenmerk auf Modelle wie Phi-4-mini-3.8B, die Qwen3-Reihe und Google Gemma3, einschließlich einer Analyse der Hardwareanforderungen und des Speicherbedarfs für jede Modellklasse
- **Fortgeschrittene Optimierungstechniken**: Umfassende Behandlung von Quantisierungsmethoden mit den Frameworks Llama.cpp, Microsoft Olive und Apple MLX, einschließlich der hochmodernen 1-Bit-Quantisierung BitNET mit praktischen Codebeispielen zu Quantisierungspipelines und Benchmark-Ergebnissen
- **Strategien zur Modellbeschaffung**: Detaillierte Analyse des Hugging-Face-Ökosystems und des Azure AI Foundry Model Catalog für die Bereitstellung von SLMs in Unternehmen, mit Codebeispielen für das programmgesteuerte Herunterladen, Validieren und Konvertieren von Modellen
- **Entwickler-APIs**: Codebeispiele in Python, C++ und C# zeigen, wie Modelle geladen, Inferenzvorgänge ausgeführt und Integrationen mit gängigen Frameworks wie PyTorch, TensorFlow und ONNX Runtime umgesetzt werden

Dieser Grundlagenabschnitt hebt das Gleichgewicht zwischen betrieblicher Effizienz, flexibler Bereitstellung und Kosteneffektivität hervor, das SLMs ideal für Edge-Computing-Szenarien macht. Er enthält praktische Codebeispiele, die Entwickler direkt in ihren Projekten einsetzen können.

### **[Abschnitt 2: Bereitstellung in lokalen Umgebungen – Lösungen mit Datenschutz an erster Stelle](./02.DeployingSLMinLocalEnv.md)**
Der zweite Abschnitt führt von der Theorie zur praktischen Umsetzung und konzentriert sich auf lokale Bereitstellungsstrategien, bei denen Datensouveränität und betriebliche Unabhängigkeit im Vordergrund stehen. Zu den wichtigsten Themen gehören:

- **Universelle Plattform Ollama**: Umfassende Betrachtung der plattformübergreifenden Bereitstellung mit Schwerpunkt auf entwicklerfreundlichen Arbeitsabläufen, der Verwaltung des Modelllebenszyklus und der Anpassung mithilfe von Modelfiles, einschließlich vollständiger Beispiele zur REST-API-Integration und CLI-Automatisierungsskripten
- **Microsoft Foundry Local**: Bereitstellungslösungen für Unternehmen mit ONNX-basierter Optimierung, Windows ML-Integration und umfassenden Sicherheitsfunktionen, mit C# und Python-Codebeispielen für die Integration nativer Anwendungen
- **Vergleichende Analyse**: Detaillierter Framework-Vergleich zu technischer Architektur, Leistungsmerkmalen und Richtlinien zur Optimierung für verschiedene Anwendungsfälle, mit Benchmark-Code zur Bewertung von Inferenzgeschwindigkeit und Speicherverbrauch auf unterschiedlicher Hardware
- **API-Integration**: Beispielanwendungen, die zeigen, wie sich Webdienste, Chat-Anwendungen und Datenverarbeitungspipelines mit lokal bereitgestellten SLMs erstellen lassen, mit Codebeispielen in Node.js, Python Flask/FastAPI und ASP.NET Core
- **Test-Frameworks**: Ansätze für automatisierte Tests zur Qualitätssicherung von Modellen, einschließlich Unit- und Integrationstestbeispielen für SLM-Implementierungen

Dieser Abschnitt bietet praktische Anleitungen für Organisationen, die datenschutzfreundliche KI-Lösungen implementieren und dabei die volle Kontrolle über ihre Bereitstellungsumgebung behalten möchten. Die sofort einsatzbereiten Codebeispiele können Entwickler an ihre jeweiligen Anforderungen anpassen.

### **[Abschnitt 3: Containerisierte Cloud-Bereitstellung – Lösungen für den produktiven Einsatz im großen Maßstab](./03.DeployingSLMinCloud.md)**
Der letzte Abschnitt behandelt fortgeschrittene Strategien für die containerisierte Bereitstellung. Als zentrale Fallstudie dient Microsofts Phi-4-mini-instruct. Behandelt werden:

- **vLLM-Bereitstellung**: Hochleistungsoptimierung der Inferenz mit OpenAI-kompatiblen APIs, fortgeschrittener GPU-Beschleunigung und produktionsreifen Konfigurationen, einschließlich vollständiger Dockerfiles, Kubernetes-Manifeste und Parameter zur Leistungsoptimierung
- **Containerorchestrierung mit Ollama**: Vereinfachte Bereitstellungsabläufe mit Docker Compose, Varianten zur Modelloptimierung und Web-UI-Integration, mit Beispielen für CI/CD-Pipelines zur automatisierten Bereitstellung und zum Testen
- **Implementierung mit ONNX Runtime**: Für Edge-Geräte optimierte Bereitstellung mit umfassender Modellkonvertierung, Quantisierungsstrategien und plattformübergreifender Kompatibilität, einschließlich detaillierter Codebeispiele zur Modelloptimierung und Bereitstellung
- **Lastverteilung und Beobachtbarkeit**: Implementierung von Prometheus/und Grafana-Dashboards mit benutzerdefinierten Metriken zur Überwachung der SLM-Leistung, einschließlich Alarmkonfigurationen und Protokollaggregation
- **Lastverteilung und Skalierung**: Praktische Beispiele für horizontale und vertikale Skalierungsstrategien mit Autoscaling-Konfigurationen auf Grundlage der CPU-/GPU-Auslastung und Anfragemuster
- **Sicherheitsoptimierung**: Bewährte Verfahren zur Containersicherheit, darunter die Einschränkung von Berechtigungen, Netzwerkrichtlinien und die Verwaltung von Geheimnissen für API-Schlüssel und Zugangsdaten für den Modellzugriff

Jeder Bereitstellungsansatz wird anhand vollständiger Konfigurationsbeispiele, Testverfahren, Checklisten zur Produktionsreife und Infrastructure-as-Code-Vorlagen vorgestellt, die Entwickler direkt in ihre Bereitstellungsabläufe übernehmen können.

## Zentrale Lernergebnisse

Nach Abschluss dieses Kapitels können Leser:

1. **Strategische Modellauswahl**: Parametergrenzen verstehen und geeignete SLMs anhand von Ressourcenbeschränkungen und Leistungsanforderungen auswählen
2. **Souveräner Umgang mit Optimierung**: Fortgeschrittene Quantisierungstechniken in verschiedenen Frameworks implementieren, um ein optimales Gleichgewicht zwischen Leistung und Effizienz zu erzielen
3. **Flexible Bereitstellung**: Je nach Anforderungen der Organisation zwischen lokalen, datenschutzorientierten Lösungen und skalierbaren containerisierten Bereitstellungen wählen
4. **Produktionsreife**: Überwachungs-, Sicherheits- und Skalierungssysteme für die unternehmensgerechte Bereitstellung von SLMs konfigurieren

## Praxisorientierung und Anwendungen aus der realen Welt

Das Kapitel ist durchgehend stark praxisorientiert und umfasst:

- **Praktische Beispiele**: Vollständige Konfigurationsdateien, Verfahren zum Testen von APIs und Bereitstellungsskripte
- **Leistungsbenchmarking**: Detaillierte Vergleiche von Inferenzgeschwindigkeit, Speicherverbrauch und Ressourcenanforderungen
- **Sicherheitsaspekte**: Sicherheitspraktiken für Unternehmen, Compliance-Rahmenwerke und Strategien zum Datenschutz
- **Bewährte Verfahren**: In der Produktion bewährte Richtlinien für Überwachung, Skalierung und Wartung

## Blick in die Zukunft

Das Kapitel schließt mit einem Ausblick auf neue Trends, darunter:

- Fortgeschrittene Modellarchitekturen mit verbesserten Effizienzverhältnissen
- Engere Hardwareintegration mit spezialisierten KI-Beschleunigern
- Weiterentwicklung des Ökosystems hin zu Standardisierung und Interoperabilität
- Muster der Einführung in Unternehmen, angetrieben durch Datenschutz- und Compliance-Anforderungen

Dieser umfassende Ansatz stellt sicher, dass Leser sowohl für aktuelle Herausforderungen bei der Bereitstellung von SLMs als auch für zukünftige technologische Entwicklungen gut gerüstet sind. So können sie fundierte Entscheidungen treffen, die zu den spezifischen Anforderungen und Rahmenbedingungen ihrer Organisation passen.

Das Kapitel dient sowohl als praktische Anleitung für die sofortige Umsetzung als auch als strategische Ressource für die langfristige Planung von KI-Bereitstellungen. Es betont das entscheidende Gleichgewicht zwischen Leistungsfähigkeit, Effizienz und betrieblicher Exzellenz, das erfolgreiche SLM-Bereitstellungen auszeichnet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->