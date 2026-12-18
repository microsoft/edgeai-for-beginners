# Modul 08: Beispiele – Leitfaden zur lokalen Entwicklung mit Foundry

## Übersicht

Diese umfassende Sammlung zeigt sowohl **Foundry Local SDK** als auch **Shell-Befehle** als Ansätze zum Erstellen produktionsreifer KI-Anwendungen. Jedes Beispiel veranschaulicht unterschiedliche Aspekte der Edge-KI-Entwicklung, von der einfachen REST-Integration bis hin zu fortgeschrittenen Multi-Agent-Systemen.

Python-Beispiele verwenden Foundry Local Python SDK 2.5.0. Sie initialisieren
`FoundryLocalManager`, laden explizit/ein Katalogmodell, starten den
optionalen HTTP-Dienst und verwenden `manager.urls[0]` für OpenAI-kompatible Anfragen.
Externe Clients können den von `foundry server status`.

## Entwicklungsansatz: SDK oder Shell-Befehle

### Verwenden Sie Foundry Local SDK, wenn:

- **Programmgesteuerte Steuerung**: Sie die vollständige Kontrolle über den Lebenszyklus von Agents, die Evaluierung oder Bereitstellungsworkflows benötigen
- **Benutzerdefinierte Tools**: Sie Automatisierungen rund um Foundry Local erstellen (CI/CD-Integration und Multi-Agent-Orchestrierung)
- **Detaillierter Zugriff**: Sie detaillierte Agent-Metadaten, Versionsverwaltung oder die Steuerung des Evaluierungs-Runner benötigen
- **Python-Integration**: Sie in Python-lastigen Umgebungen arbeiten oder Foundry-Logik in umfassendere Anwendungen einbetten
- **Unternehmensworkflows**: Sie modulare Workflows und reproduzierbare Evaluierungspipelines implementieren, die an Microsoft-Referenzarchitekturen ausgerichtet sind

### Verwenden Sie Shell-Befehle, wenn:

- **Schnelle Tests**: Sie schnelle lokale Tests, manuelle Agent-Starts oder die Überprüfung der Einrichtung durchführen
- **Einfache CLI-Bedienung**: Sie unkomplizierte CLI-Befehle zum Starten/und Beenden von Agents, Überprüfen von Protokollen oder Durchführen einfacher Evaluierungen benötigen
- **Schlanke Automatisierung**: Sie einfache Automatisierungen skripten, ohne eine vollständige SDK-Integration zu benötigen
- **Schnelle Iteration**: Sie Debugging- und Entwicklungszyklen durchführen, insbesondere in eingeschränkten Umgebungen oder bei Bereitstellungen auf Ressourcengruppenebene
- **Einrichtung und Validierung**: Sie die anfängliche Umgebungskonfiguration und schnelle Überprüfungen durchführen

## Bewährte Methoden und empfohlener Workflow

Basierend auf den Prinzipien des Agent-Lebenszyklusmanagements, der Abhängigkeitsverfolgung und der reproduzierbaren Implementierung mit den geringstmöglichen Berechtigungen:

### Phase 1: Grundlagen und Einrichtung
1. **Mit Shell-Befehlen beginnen** für die anfängliche Einrichtung und schnelle Validierung
2. **Umgebung überprüfen** mithilfe von CLI-Tools und einer einfachen Modellbereitstellung
3. **Konnektivität testen** mit einfachen REST-Aufrufen und Integritätsprüfungen

### Phase 2: Entwicklung und Integration
1. **Zum SDK wechseln** für skalierbare, nachvollziehbare Workflows
2. **Programmgesteuerte Steuerung implementieren** für komplexe Interaktionen mit Agents
3. **Benutzerdefinierte Tools erstellen** für vorlagen, die für die Community geeignet sind, und die Integration mit Azure OpenAI

### Phase 3: Produktion und Skalierung
1. **Hybrider Ansatz** mit CLI für den Betrieb und SDK für die Anwendungslogik
2. **Unternehmensintegration** mit Überwachung, Protokollierung und Bereitstellungspipelines
3. **Beiträge zur Community** durch wiederverwendbare Vorlagen und bewährte Methoden

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->