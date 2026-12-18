# Kapitel 06: Agentensysteme mit kleinen Sprachmodellen: Ein umfassender Überblick

Dieses Kapitel führt KI-Agenten und kleine Sprachmodelle ein (SLMs) anhand von drei Lektionen: Agentenkonzepte und eine dokumentierte lokale Integration, Funktionsaufrufe und das Model Context Protocol (MCP). Die Beispiele unterscheiden ausführbares Python von konzeptionellen Vergleichen, damit Sie jede API anhand ihrer aktuellen Dokumentation überprüfen können.

## [Abschnitt 1: Grundlagen zu KI-Agenten und kleinen Sprachmodellen](./01.IntroduceAgent.md)

Der erste Abschnitt führt in Agentenkonzepte, kleine Modelle und die Abwägungen bei der Edge-Bereitstellung ein. Er enthält ein dokumentiertes Python-Beispiel, das das Microsoft Agent Framework mit Foundry Local verbindet. Vergleiche mit anderen Laufzeitumgebungen sind konzeptioneller Natur und keine Installationsanleitungen oder verifizierten API-Beispiele.

### Behandelte Schlüsselkonzepte:
- **Agentenkonzepte**: Wie Modelle, Tools und Anwendungen zusammenarbeiten
- **Grundlagen kleiner Sprachmodelle**: Wie sich Größe und Leistungsfähigkeit lokaler Modelle auf die Geräteanforderungen auswirken
- **Abwägungen bei der Edge-Bereitstellung**: Überlegungen zu Modellformaten, Hardware und lokaler Inferenz
- **Dokumentierte Integration**: Ein Python-Beispiel zum Verbinden eines Agenten mit Foundry Local

Die Lektion beschreibt andere Ansätze für Laufzeitumgebungen auf konzeptioneller Ebene. Sie behauptet nicht, dass lokale Verarbeitung allein Datenschutz, Sicherheit oder Offlinebetrieb gewährleistet.

## [Abschnitt 2: Funktionsaufrufe in kleinen Sprachmodellen](./02.FunctionCalling.md)

Der zweite Abschnitt befasst sich ausführlich mit **den Möglichkeiten von Funktionsaufrufen**, dem Mechanismus, der statische Sprachmodelle in dynamische KI-Agenten verwandelt, die zu Interaktionen in der realen Welt fähig sind. Diese technische Vertiefung behandelt den vollständigen Ablauf von der Absichtserkennung bis zur Integration der Antwort.

### Zentrale Implementierungsbereiche:
- **Systematischer Ablauf**: Detaillierte Erläuterung der Tool-Integration, Funktionsdefinition, Absichtserkennung, JSON-Ausgabeerzeugung und externen Ausführung
- **Integration mit Foundry Local**: Ein Python-Beispiel mit dem aktuellen SDK und dem OpenAI-kompatiblen Format für Tool-Aufruf-Anfragen
- **Konzeptionelle Muster**: Beispiele für benutzerdefinierte Tools, mehrstufige Abläufe und anwendungsseitige Validierung
- **Überlegungen für den Produktionseinsatz**: Strategien zur Ratenbegrenzung, Audit-Protokollierung, Sicherheitsmaßnahmen und Leistungsoptimierung

Die Lektion unterscheidet zwischen dem ausführbaren Foundry-Local-Beispiel und konzeptionellen oder extern gehosteten Integrationen, für die eine eigene aktuelle Paket- und Diensteinrichtung erforderlich ist.

## [Abschnitt 3: Model Context Protocol (MCP) Integration](./03.IntroduceMCP.md)

Der letzte Abschnitt stellt das **Model Context Protocol (MCP)**, vor, einen offenen Standard zum Verbinden von KI-Anwendungen mit Tools und Daten. Die Beispiele verwenden das offizielle Python-SDK `mcp` 2.3.0 und behandeln stdio sowie den aktuellen Streamable-HTTP-Transport.

### Schwerpunkte der Integration:
- **Protokollarchitektur**: Hosts, Clients, Server und die von ihnen bereitgestellten Tools, Ressourcen und Prompts
- **Aktueller Protokollablauf**: Discovery-Metadaten, zustandslose HTTP-POST-Anfragen und anfragebezogene Antworten
- **Transporte**: stdio für lokale Unterprozesse und Streamable HTTP für den Netzwerkzugriff; der frühere GET-Stream ist veraltet
- **Sicherheit**: Origin-Validierung, lokale Bindung, Authentifizierung, nicht vertrauenswürdige Tool-Ausgaben und Sandboxing

MCP ist unabhängig von Modellgröße und Anbieter. Die Verbindung zu einem Server macht dessen Tools nicht automatisch sicher; die Host-Anwendung muss Ausgaben validieren und Berechtigungen kontrollieren.

## Strategische Auswirkungen

Zusammen führen diese drei Abschnitte von den Grundlagen zu Agenten über Funktionsaufrufe bis hin zur MCP-Interoperabilität:

- **Modellauswahl** wägt Aufgabenqualität und Gerätebeschränkungen gegeneinander ab
- **Anwendungsgesteuerte Tools** können die Fähigkeiten eines Modells erweitern
- **MCP** stellt ein gemeinsames Protokoll zum Verbinden von Clients und Servern bereit
- **Sicherheitskontrollen** bleiben in der Verantwortung der Anwendung und des Servers

Die Lektionen verwenden, sofern verfügbar, eine dokumentierte lokale Integration und kennzeichnen nicht verifizierte Code-Muster klar als konzeptionell. Prüfen Sie Paketversionen, Modellfähigkeiten und Sicherheitsverhalten, bevor Sie Beispiele für eine Anwendung anpassen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->