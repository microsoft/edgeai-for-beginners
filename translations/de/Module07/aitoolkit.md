# AI Toolkit für Visual Studio Code – Leitfaden zur Edge-AI-Entwicklung

## Einführung

Willkommen zu diesem umfassenden Leitfaden zur Verwendung des AI Toolkit für Visual Studio Code in der Edge-AI-Entwicklung. Da künstliche Intelligenz zunehmend von zentralisiertem Cloud-Computing auf verteilte Edge-Geräte verlagert wird, benötigen Entwickler leistungsstarke, integrierte Tools, die den besonderen Herausforderungen der Edge-Bereitstellung gewachsen sind – von begrenzten Ressourcen bis hin zu Anforderungen an den Offline-Betrieb.

Das AI Toolkit für Visual Studio Code schließt diese Lücke, indem es eine vollständige Entwicklungsumgebung bereitstellt, die speziell für die Erstellung, das Testen und die Optimierung von KI-Anwendungen entwickelt wurde, die effizient auf Edge-Geräten ausgeführt werden. Ganz gleich, ob Sie für IoT-Sensoren, Mobilgeräte, eingebettete Systeme oder Edge-Server entwickeln: Dieses Toolkit optimiert Ihren gesamten Entwicklungsworkflow in der vertrauten VS-Code-Umgebung.

Dieser Leitfaden führt Sie durch die grundlegenden Konzepte, Tools und bewährten Methoden zur Nutzung des AI Toolkit in Ihren Edge-AI-Projekten – von der anfänglichen Modellauswahl bis zur Bereitstellung in der Produktion.

## Übersicht

Das AI Toolkit für Visual Studio Code ist eine leistungsstarke Erweiterung, die die Entwicklung von Agents und KI-Anwendungen vereinfacht. Das Toolkit bietet umfassende Funktionen zum Erkunden, Bewerten und Bereitstellen von KI-Modellen von Anbietern wie Microsoft Foundry Models, Anthropic, OpenAI und Google und unterstützt zugleich die lokale Modellausführung mit ONNX und Ollama.

Das Besondere am AI Toolkit ist sein umfassender Ansatz für den gesamten KI-Entwicklungslebenszyklus. Anders als herkömmliche KI-Entwicklungstools, die sich auf einzelne Bereiche konzentrieren, bietet das AI Toolkit eine integrierte Umgebung für die Modellsuche, das Experimentieren, die Agent-Entwicklung, die Bewertung und die Bereitstellung – alles in der vertrauten VS-Code-Umgebung.

Die Plattform wurde speziell für schnelles Prototyping und die Bereitstellung in der Produktion entwickelt und bietet Funktionen wie Prompt-Generierung, Schnellstarts, nahtlose MCP (Model Context Protocol) -Toolintegrationen und umfassende Bewertungsfunktionen. Für die Edge-AI-Entwicklung bedeutet das, dass Sie KI-Anwendungen für Edge-Bereitstellungsszenarien effizient entwickeln, testen und optimieren können und dabei den gesamten Entwicklungsworkflow in VS Code beibehalten.

## Lernziele

Am Ende dieses Leitfadens können Sie:

### Grundlegende Kompetenzen
- **Installieren und konfigurieren** das AI Toolkit für Visual Studio Code für Edge-AI-Entwicklungsworkflows
- **Die Oberfläche des AI Toolkit erkunden und nutzen** einschließlich Modellkatalog, Playground und Agent Builder
- **KI-Modelle auswählen und bewerten** die sich anhand von Leistung und Ressourcenbeschränkungen für die Edge-Bereitstellung eignen
- **Modelle konvertieren und optimieren** mithilfe des ONNX-Formats und von Quantisierungstechniken für Edge-Geräte

### Kompetenzen in der Edge-AI-Entwicklung
- **Edge-AI-Anwendungen entwerfen und implementieren** mit der integrierten Entwicklungsumgebung
- **Modelltests durchführen** unter edge-ähnlichen Bedingungen mithilfe lokaler Inferenz und Ressourcenüberwachung
- **KI-Agents erstellen und anpassen** die für Edge-Bereitstellungsszenarien optimiert sind
- **Modellleistung bewerten** anhand von für Edge-Computing relevanten Metriken (Latenz, Speicherverbrauch, Genauigkeit)

### Optimierung und Bereitstellung
- **Quantisierung und Pruning anwenden** um die Modellgröße zu verringern und dabei eine akzeptable Leistung beizubehalten
- **Modelle optimieren** für bestimmte Edge-Hardwareplattformen, einschließlich CPU-, GPU- und NPU-Beschleunigung
- **Bewährte Methoden implementieren** für die Edge-AI-Entwicklung, einschließlich Ressourcenverwaltung und Fallback-Strategien
- **Modelle und Anwendungen vorbereiten** für die Bereitstellung in der Produktion auf Edge-Geräten

### Fortgeschrittene Edge-AI-Konzepte
- **Mit Edge-AI-Frameworks integrieren** einschließlich ONNX Runtime, Windows ML und TensorFlow Lite
- **Architekturen mit mehreren Modellen implementieren** und Szenarien für föderiertes Lernen in Edge-Umgebungen
- **Häufige Probleme mit Edge AI beheben** einschließlich Speicherbeschränkungen, Inferenzgeschwindigkeit und Hardwarekompatibilität
- **Überwachungs- und Protokollierungsstrategien entwerfen** für Edge-AI-Anwendungen in der Produktion

### Praktische Anwendung
- **End-to-End-Edge-AI-Lösungen entwickeln** von der Modellauswahl bis zur Bereitstellung
- **Kompetenz nachweisen** bei Edge-spezifischen Entwicklungsworkflows und Optimierungstechniken
- **Erlernte Konzepte anwenden** auf praxisnahe Edge-AI-Anwendungsfälle, einschließlich IoT-, Mobil- und eingebetteter Anwendungen
- **Verschiedene Edge-AI-Bereitstellungsstrategien bewerten und vergleichen** und ihre jeweiligen Kompromisse

## Wichtige Funktionen für die Edge-AI-Entwicklung

### 1. Modellkatalog und Suche
- **Unterstützung mehrerer Anbieter**: KI-Modelle von Microsoft Foundry Models, Anthropic, OpenAI, Google und anderen Anbietern durchsuchen und darauf zugreifen
- **Integration lokaler Modelle**: Vereinfachte Suche nach ONNX- und Ollama-Modellen für die Edge-Bereitstellung
- **Microsoft Foundry Models**: Verbindung zu bereitgestellten Modellen über einen Foundry-Projektendpunkt und einen API-Schlüssel oder die Microsoft Entra-Authentifizierung herstellen
- **Modellvergleich**: Modelle nebeneinander vergleichen, um das optimale Verhältnis für die Beschränkungen von Edge-Geräten zu finden

### 2. Interaktiver Playground
- **Interaktive Testumgebung**: Schnelles Experimentieren mit den Modellfunktionen in einer kontrollierten Umgebung
- **Unterstützung mehrerer Modalitäten**: Mit Bildern, Text und anderen für Edge-Szenarien typischen Eingaben testen
- **Experimente in Echtzeit**: Sofortiges Feedback zu Modellantworten und Leistung
- **Parameteroptimierung**: Modellparameter für die Anforderungen der Edge-Bereitstellung feinabstimmen

### 3. Prompt- (Agent-) Builder
- **Generierung in natürlicher Sprache**: Aus Beschreibungen in natürlicher Sprache Starter-Prompts generieren
- **Iterative Verfeinerung**: Prompts anhand von Modellantworten und Leistung verbessern
- **Aufgabenzerlegung**: Komplexe Aufgaben mit Prompt-Verkettung und strukturierten Ausgaben aufteilen
- **Variablenunterstützung**: Variablen in Prompts verwenden, um das Agent-Verhalten dynamisch zu gestalten
- **Generierung von produktionsreifem Code**: Produktionsreifen Code für die schnelle App-Entwicklung generieren

### 4. Massenläufe und Auswertung
- **Tests mit mehreren Modellen**: Mehrere Prompts gleichzeitig mit ausgewählten Modellen ausführen
- **Effizientes Testen im großen Maßstab**: Verschiedene Eingaben und Konfigurationen effizient testen
- **Benutzerdefinierte Testfälle**: Agents mit Testfällen ausführen, um ihre Funktionalität zu überprüfen
- **Leistungsvergleich**: Ergebnisse verschiedener Modelle und Konfigurationen vergleichen

### 5. Modellbewertung mit Datensätzen
- **Standardmetriken**: KI-Modelle mit integrierten Evaluatoren testen (F1-Wert, Relevanz, Ähnlichkeit, Kohärenz)
- **Benutzerdefinierte Evaluatoren**: Eigene Bewertungsmetriken für spezifische Anwendungsfälle erstellen
- **Datensatzintegration**: Modelle anhand umfassender Datensätze testen
- **Leistungsmessung**: Modellleistung für Entscheidungen zur Edge-Bereitstellung quantifizieren

### 6. Feinabstimmungsfunktionen
- **Modellanpassung**: Modelle an bestimmte Anwendungsfälle und Bereiche anpassen
- **Spezialisierte Anpassung**: Modelle an spezialisierte Bereiche und Anforderungen anpassen
- **Edge-Optimierung**: Modelle gezielt für die Beschränkungen der Edge-Bereitstellung feinabstimmen
- **Bereichsspezifisches Training**: Modelle erstellen, die auf bestimmte Edge-Anwendungsfälle zugeschnitten sind

### 7. MCP-Toolintegration
- **Verbindung zu externen Tools**: Agents über Model Context Protocol-Server mit externen Tools verbinden
- **Aktionen in der Praxis**: Agents ermöglichen, Datenbanken abzufragen, auf APIs zuzugreifen oder benutzerdefinierte Logik auszuführen
- **Vorhandene MCP-Server**: Tools über die Protokolle (stdio) oder HTTP (Server-Sent Events) verwenden
- **Benutzerdefinierte MCP-Entwicklung**: Neue MCP-Server erstellen und mit dem Agent Builder als Gerüst anlegen und testen

### 8. Agent-Entwicklung und -Tests
- **Unterstützung für Function Calling**: Agents dynamisch externe Funktionen aufrufen lassen
- **Integrationstests in Echtzeit**: Integrationen mit Echtzeitläufen und Toolverwendung testen
- **Agent-Versionierung**: Versionskontrolle für Agents mit Vergleichsfunktionen für Bewertungsergebnisse
- **Debugging und Tracing**: Lokale Tracing- und Debugging-Funktionen für die Agent-Entwicklung

## Workflow für die Edge-AI-Entwicklung

### Phase 1: Modellsuche und -auswahl
1. **Modellkatalog erkunden**: Im Modellkatalog Modelle finden, die sich für die Edge-Bereitstellung eignen
2. **Leistung vergleichen**: Modelle anhand von Größe, Genauigkeit und Inferenzgeschwindigkeit bewerten
3. **Lokal testen**: Ollama- oder ONNX-Modelle verwenden, um sie vor der Edge-Bereitstellung lokal zu testen
4. **Ressourcenanforderungen bewerten**: Speicher- und Rechenbedarf für die vorgesehenen Edge-Geräte bestimmen

### Phase 2: Modelloptimierung
1. **In ONNX konvertieren**: Ausgewählte Modelle zur Kompatibilität mit Edge-Geräten in das ONNX-Format konvertieren
2. **Quantisierung anwenden**: Modellgröße durch INT8- oder INT4-Quantisierung verringern
3. **Hardwareoptimierung**: Für die vorgesehene Edge-Hardware optimieren (ARM, x86, spezialisierte Beschleuniger)
4. **Leistungsvalidierung**: Sicherstellen, dass optimierte Modelle eine akzeptable Genauigkeit beibehalten

### Phase 3: Anwendungsentwicklung
1. **Agent-Entwurf**: Mit dem Agent Builder Edge-optimierte KI-Agents erstellen
2. **Prompt Engineering**: Prompts entwickeln, die effektiv mit kleineren Edge-Modellen funktionieren
3. **Integrationstests**: Agents unter simulierten Edge-Bedingungen testen
4. **Codegenerierung**: Für die Edge-Bereitstellung optimierten Produktionscode generieren

### Phase 4: Bewertung und Tests
1. **Batchbewertung**: Mehrere Konfigurationen testen, um optimale Edge-Einstellungen zu finden
2. **Leistungsprofilierung**: Inferenzgeschwindigkeit, Speicherverbrauch und Genauigkeit analysieren
3. **Edge-Simulation**: Unter Bedingungen testen, die der vorgesehenen Edge-Bereitstellungsumgebung ähneln
4. **Belastungstests**: Leistung unter verschiedenen Lastbedingungen bewerten

### Phase 5: Vorbereitung der Bereitstellung
1. **Abschließende Optimierung**: Anhand der Testergebnisse abschließende Optimierungen vornehmen
2. **Bereitstellungspaket**: Modelle und Code für die Edge-Bereitstellung paketieren
3. **Dokumentation**: Bereitstellungsanforderungen und Konfiguration dokumentieren
4. **Überwachung einrichten**: Überwachung und Protokollierung für die Edge-Bereitstellung vorbereiten

## Zielgruppe für die Edge-AI-Entwicklung

### Edge-AI-Entwickler
- Anwendungsentwickler, die KI-gestützte Edge-Geräte und IoT-Lösungen erstellen
- Entwickler eingebetteter Systeme, die KI-Funktionen in ressourcenbeschränkte Geräte integrieren
- Entwickler mobiler Anwendungen, die KI-Anwendungen für Smartphones und Tablets mit lokaler Ausführung erstellen

### Edge-AI-Ingenieure
- KI-Ingenieure, die Modelle für die Edge-Bereitstellung optimieren und Inferenzpipelines verwalten
- DevOps-Ingenieure, die KI-Modelle in verteilten Edge-Infrastrukturen bereitstellen und verwalten
- Leistungsingenieure, die KI-Workloads für die Hardwarebeschränkungen von Edge-Geräten optimieren

### Forscher und Lehrkräfte
- KI-Forscher, die effiziente Modelle und Algorithmen für Edge-Computing entwickeln
- Lehrkräfte, die Edge-AI-Konzepte vermitteln und Optimierungstechniken veranschaulichen
- Studierende, die Herausforderungen und Lösungen bei der Edge-AI-Bereitstellung kennenlernen

## Anwendungsfälle für Edge AI

### Intelligente IoT-Geräte
- **Bilderkennung in Echtzeit**: Computer-Vision-Modelle auf IoT-Kameras und -Sensoren bereitstellen
- **Sprachverarbeitung**: Spracherkennung und Verarbeitung natürlicher Sprache auf intelligenten Lautsprechern implementieren
- **Vorausschauende Wartung**: Anomalieerkennungsmodelle auf industriellen Edge-Geräten ausführen
- **Umweltüberwachung**: Modelle zur Analyse von Sensordaten für Umweltanwendungen bereitstellen

### Mobile und eingebettete Anwendungen
- **Übersetzung auf dem Gerät**: Sprachübersetzungsmodelle implementieren, die offline funktionieren
- **Erweiterte Realität**: Echtzeit-Objekterkennung und -verfolgung für AR-Anwendungen bereitstellen
- **Gesundheitsüberwachung**: Modelle zur Gesundheitsanalyse auf Wearables und medizinischen Geräten ausführen
- **Autonome Systeme**: Entscheidungsmodelle für Drohnen, Roboter und Fahrzeuge implementieren

### Edge-Computing-Infrastruktur
- **Edge-Rechenzentren**: KI-Modelle für Anwendungen mit geringer Latenz in Edge-Rechenzentren bereitstellen
- **CDN-Integration**: KI-Verarbeitungsfunktionen in Content Delivery Networks integrieren
- **5G-Edge**: 5G-Edge-Computing für KI-gestützte Anwendungen nutzen
- **Fog-Computing**: KI-Verarbeitung in Fog-Computing-Umgebungen implementieren

## Installation und Einrichtung

### Erweiterung installieren
Installieren Sie die Erweiterung AI Toolkit direkt aus dem Visual Studio Code Marketplace:

**Erweiterungs-ID**: `ms-windows-ai-studio.windows-ai-studio`

**Installationsmethoden**:
1. **VS-Code-Marketplace**: Suchen Sie in der Ansicht „Erweiterungen“ nach „AI Toolkit“
2. **Befehlszeile**: `code --install-extension ms-windows-ai-studio.windows-ai-studio`
3. **Direktinstallation**: Herunterladen aus dem [VS-Code-Marketplace](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Voraussetzungen für die Edge-AI-Entwicklung
- **Visual Studio Code**: Die neueste Version wird empfohlen
- **Python-Umgebung**: Python 3.8+ mit den erforderlichen KI-Bibliotheken
- **ONNX Runtime** (Optional): Für die Inferenz mit ONNX-Modellen
- **Ollama** (Optional): Für das lokale Bereitstellen von Modellen
- **Tools zur Hardwarebeschleunigung**: CUDA, OpenVINO oder plattformspezifische Beschleuniger

### Erste Konfiguration
1. **Erweiterung aktivieren**: Öffnen Sie VS Code und überprüfen Sie, ob AI Toolkit in der Aktivitätsleiste angezeigt wird
2. **Modellanbieter einrichten**: Zugriff auf Microsoft Foundry Models, OpenAI, Anthropic oder andere Modellanbieter konfigurieren
3. **Lokale Umgebung**: Python-Umgebung einrichten und erforderliche Pakete installieren
4. **Hardwarebeschleunigung**: GPU konfigurieren/NPU-Beschleunigung, falls verfügbar
5. **MCP-Integration**: Bei Bedarf Model Context Protocol-Server einrichten

### Checkliste für die Ersteinrichtung
- [ ] AI Toolkit-Erweiterung installiert und aktiviert
- [ ] Modellkatalog zugänglich und Modelle auffindbar
- [ ] Playground für Modelltests funktionsfähig
- [ ] Agent Builder für die Prompt-Entwicklung zugänglich
- [ ] Lokale Entwicklungsumgebung konfiguriert
- [ ] Hardwarebeschleunigung (falls verfügbar) ordnungsgemäß konfiguriert

## Erste Schritte mit AI Toolkit

### Schnellstartanleitung

Microsoft Foundry Models ist der empfohlene Weg in diesem Leitfaden, um Cloud-Modelle zu nutzen. GitHub Models wurde am 30. Juli 2026 eingestellt; daher sind Playground, Katalog und Inferenz-API nicht mehr verfügbar. Verwenden Sie stattdessen den Foundry-Projektendpunkt und einen API-Schlüssel oder die Microsoft Entra-Authentifizierung.

1. **Installation**: Folgen Sie der [Installationsanleitung](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup) um AI Toolkit für Ihr Gerät einzurichten
2. **Modellsuche**: Wählen Sie in der Strukturansicht der Erweiterung **KATALOG > Modelle** aus, um die verfügbaren Modelle zu erkunden
3. **Mit Foundry verbinden**: Wählen Sie in der Chat-Ansicht **Sprachmodelle verwalten**, und wählen Sie **Modelle hinzufügen** > **Azure**, aus. Geben Sie dann wie im Migrationsleitfaden beschrieben den Foundry-Projektendpunkt und den API-Schlüssel ein.
4. **Tests im Playground**: Wählen Sie auf einer beliebigen Modellkarte **Im Playground testen** aus, um mit den Modellfunktionen zu experimentieren

Der Foundry-Projektendpunkt und der OpenAI-kompatible Ressourcenendpunkt sind unterschiedliche URLs. Ein Projektendpunkt hat das Format `https://<resource>.services.ai.azure.com/api/projects/<project>` und wird mit dem Foundry-Projekt-SDK verwendet. Das OpenAI-SDK stellt stattdessen eine Verbindung zu `https://<resource>.openai.azure.com/openai/v1/`.

her. Beispielsweise kann das Foundry-Projekt-SDK die Microsoft Entra-Authentifizierung verwenden:

```python
import os
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

project = AIProjectClient(
    endpoint=os.environ["PROJECT_ENDPOINT"],
    credential=DefaultAzureCredential(),
)
openai = project.get_openai_client()
```

Legen Sie für Anwendungen, die das OpenAI-SDK direkt verwenden, `model` auf den Bereitstellungsnamen fest. Legen Sie `AZURE_INFERENCE_CREDENTIAL` auf den Foundry-API-Schlüssel fest oder verwenden Sie stattdessen einen Microsoft Entra-Tokenanbieter.

**Richtlinie zur Bereitstellungsprüfung:** Für diese Prüfung müssen ab dem 12. Dezember 2026 noch mindestens acht Monate verbleiben. Stellen Sie nur ein genaues GA-Modell von Microsoft Foundry/Version/Angebot/Region bereit, wenn offizielle Informationen zum Lebenszyklus belegen, dass es vor dem 12. August 2027 nicht eingestellt wird. Prüfen Sie den aktuellen [Zeitplan für die Einstellung von Microsoft Foundry-Modellen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule) und die [Verfügbarkeit in der Region](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability). Ein Einstellungsdatum nach dem Stichtag belegt kein späteres Veraltungsdatum. Wenn die Quellen die erforderliche Laufzeit nicht nachweisen, lassen Sie die Bereitstellung als Platzhalter bestehen und behaupten Sie nicht, die Anforderungen zu erfüllen.

```python
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://<resource>.openai.azure.com/openai/v1/",
    api_key=os.environ["AZURE_INFERENCE_CREDENTIAL"],
)

response = client.chat.completions.create(
    model="<deployment-name>",
    messages=[{"role": "user", "content": "Hello!"}],
)
print(response.choices[0].message.content)
```

So bleibt der vertraute OpenAI-SDK-Workflow erhalten: Der Ressourcenendpunkt identifiziert die Foundry-Ressource, die Umgebungsvariable stellt den Schlüssel bereit und `model` bezeichnet die Bereitstellung. Einzelheiten zur Migration finden Sie unter [Von GitHub Models zu Microsoft Foundry Models migrieren](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models), [Mit dem Microsoft Foundry-SDK beginnen](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)sowie [Zum OpenAI-SDK migrieren](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration).

### Schrittweise Entwicklung von Edge-KI

#### Schritt 1: Modelle erkunden und auswählen
1. Öffnen Sie die Ansicht AI Toolkit in der Aktivitätsleiste von VS Code.
2. Durchsuchen Sie den Modellkatalog nach Modellen, die sich für die Bereitstellung am Netzwerkrand eignen.
3. Filtern Sie nach Anbieter (Microsoft Foundry Models, ONNX, Ollama) entsprechend Ihren Edge-Anforderungen
4. Verwenden Sie **Im Playground ausprobieren** um die Modellfunktionen sofort zu testen

#### Schritt 2: Agentenentwicklung
1. Verwenden Sie den **Prompt (Agent) Builder** um für Edge optimierte KI-Agenten zu erstellen
2. Erstellen Sie erste Prompts anhand von Beschreibungen in natürlicher Sprache.
3. Überarbeiten und verfeinern Sie Prompts anhand der Modellantworten.
4. Integrieren Sie MCP-Tools, um die Funktionen von Agenten zu erweitern.

#### Schritt 3: Testen und Auswerten
1. Verwenden Sie **Bulk Run** um mehrere Prompts für ausgewählte Modelle zu testen
2. Führen Sie Agenten mit Testfällen aus, um ihre Funktionalität zu überprüfen.
3. Bewerten Sie Genauigkeit und Leistung anhand integrierter oder benutzerdefinierter Metriken.
4. Vergleichen Sie verschiedene Modelle und Konfigurationen.

#### Schritt 4: Feinabstimmung und Optimierung
1. Passen Sie Modelle für bestimmte Edge-Anwendungsfälle an.
2. Wenden Sie eine domänenspezifische Feinabstimmung an.
3. Optimieren Sie für die Einschränkungen der Edge-Bereitstellung.
4. Versionieren und vergleichen Sie verschiedene Agentenkonfigurationen.

#### Schritt 5: Vorbereitung der Bereitstellung
1. Generieren Sie mit dem Agent Builder produktionsreifen Code.
2. Richten Sie MCP-Serververbindungen für den Produktionseinsatz ein.
3. Bereiten Sie Bereitstellungspakete für Edge-Geräte vor.
4. Konfigurieren Sie Überwachungs- und Bewertungsmetriken.

## Beispiele für AI Toolkit 

Probieren Sie unsere Beispiele aus
Die [AI Toolkit-Beispiele](https://github.com/Azure-Samples/AI_Toolkit_Samples) sollen Entwicklern und Forschenden helfen, KI-Lösungen effektiv zu erkunden und umzusetzen. 

Unsere Beispiele umfassen:

Beispielcode: Vorgefertigte Beispiele zur Veranschaulichung von KI-Funktionen, etwa zum Trainieren und Bereitstellen von Modellen oder zu ihrer Integration in Anwendungen.
Dokumentation: Anleitungen und Tutorials, die Nutzern helfen, die Funktionen von AI Toolkit zu verstehen und anzuwenden.
Voraussetzungen

- Visual Studio Code
- AI Toolkit für Visual Studio Code
- Endpunkt des Microsoft Foundry-Projekts
- Foundry-API-Schlüssel oder Microsoft Entra-Authentifizierung
- Foundry Local

## Bewährte Methoden für die Entwicklung von Edge-KI

### Modellauswahl
- **Größenbeschränkungen**: Wählen Sie Modelle, die in die Speicherbeschränkungen der Zielgeräte passen.
- **Inferenzgeschwindigkeit**: Bevorzugen Sie für Echtzeitanwendungen Modelle mit kurzen Inferenzzeiten.
- **Kompromisse bei der Genauigkeit**: Wägen Sie Modellgenauigkeit gegen Ressourcenbeschränkungen ab.
- **Formatkompatibilität**: Bevorzugen Sie für die Edge-Bereitstellung ONNX- oder hardwareoptimierte Formate.

### Optimierungstechniken
- **Quantisierung**: Verwenden Sie INT8- oder INT4-Quantisierung, um die Modellgröße zu verringern und die Geschwindigkeit zu erhöhen.
- **Pruning**: Entfernen Sie unnötige Modellparameter, um den Rechenaufwand zu verringern.
- **Wissensdestillation**: Erstellen Sie kleinere Modelle, die die Leistung größerer Modelle beibehalten.
- **Hardwarebeschleunigung**: Nutzen Sie verfügbare NPUs, GPUs oder spezialisierte Beschleuniger.

### Entwicklungsworkflow
- **Iteratives Testen**: Testen Sie während der Entwicklung regelmäßig unter Edge-ähnlichen Bedingungen.
- **Leistungsüberwachung**: Überwachen Sie kontinuierlich den Ressourcenverbrauch und die Inferenzgeschwindigkeit.
- **Versionskontrolle**: Verfolgen Sie Modellversionen und Optimierungseinstellungen.
- **Dokumentation**: Dokumentieren Sie alle Optimierungsentscheidungen und Leistungskompromisse.

### Überlegungen zur Bereitstellung
- **Ressourcenüberwachung**: Überwachen Sie im Produktivbetrieb die Speicher-, CPU- und Energieauslastung.
- **Fallback-Strategien**: Implementieren Sie Fallback-Mechanismen für den Fall eines Modellausfalls.
- **Aktualisierungsmechanismen**: Planen Sie Modellaktualisierungen und die Versionsverwaltung.
- **Sicherheit**: Implementieren Sie geeignete Sicherheitsmaßnahmen für Edge-KI-Anwendungen.

## Integration in Edge-KI-Frameworks

### ONNX Runtime
- **Plattformübergreifende Bereitstellung**: Stellen Sie ONNX-Modelle auf verschiedenen Edge-Plattformen bereit.
- **Hardwareoptimierung**: Nutzen Sie die hardwarespezifischen Optimierungen von ONNX Runtime.
- **Unterstützung für Mobilgeräte**: Verwenden Sie ONNX Runtime Mobile für Smartphone- und Tablet-Anwendungen.
- **IoT-Integration**: Stellen Sie Anwendungen mit schlanken ONNX-Runtime-Distributionen auf IoT-Geräten bereit.

### Windows ML
- **Windows-Geräte**: Optimieren Sie für Windows-basierte Edge-Geräte und PCs.
- **NPU-Beschleunigung**: Nutzen Sie Neural Processing Units auf Windows-Geräten.
- **DirectML**: Verwenden Sie DirectML zur GPU-Beschleunigung auf Windows-Plattformen.
- **UWP-Integration**: Integrieren Sie Anwendungen in die Universal Windows Platform.

### TensorFlow Lite
- **Optimierung für Mobilgeräte**: Stellen Sie TensorFlow Lite-Modelle auf Mobil- und Embedded-Geräten bereit.
- **Hardwaredelegaten**: Verwenden Sie spezialisierte Hardwaredelegaten zur Beschleunigung.
- **Mikrocontroller**: Stellen Sie Modelle mit TensorFlow Lite Micro auf Mikrocontrollern bereit.
- **Plattformübergreifende Unterstützung**: Stellen Sie Anwendungen auf Android, iOS und Embedded-Linux-Systemen bereit.

### Azure IoT Edge
- **Hybride Cloud-Edge-Lösung**: Kombinieren Sie Cloud-Training mit Edge-Inferenz.
- **Modulbereitstellung**: Stellen Sie KI-Modelle als IoT Edge-Module bereit.
- **Geräteverwaltung**: Verwalten Sie Edge-Geräte und Modellaktualisierungen aus der Ferne.
- **Telemetrie**: Erfassen Sie Leistungsdaten und Modellmetriken aus Edge-Bereitstellungen.

## Fortgeschrittene Edge-KI-Szenarien

### Bereitstellung mehrerer Modelle
- **Modellensembles**: Stellen Sie mehrere Modelle für höhere Genauigkeit oder Redundanz bereit.
- **A/B-Tests**: Testen Sie verschiedene Modelle gleichzeitig auf Edge-Geräten.
- **Dynamische Auswahl**: Wählen Sie Modelle anhand der aktuellen Gerätezustände aus.
- **Gemeinsame Ressourcennutzung**: Optimieren Sie die Ressourcennutzung über mehrere bereitgestellte Modelle hinweg.

### Föderiertes Lernen
- **Verteiltes Training**: Trainieren Sie Modelle auf mehreren Edge-Geräten.
- **Schutz der Privatsphäre**: Speichern Sie Trainingsdaten lokal und teilen Sie zugleich Modellverbesserungen.
- **Kollaboratives Lernen**: Ermöglichen Sie Geräten, aus gemeinsamen Erfahrungen zu lernen.
- **Edge-Cloud-Koordination**: Koordinieren Sie das Lernen zwischen Edge-Geräten und der Cloud-Infrastruktur.

### Echtzeitverarbeitung
- **Streamverarbeitung**: Verarbeiten Sie kontinuierliche Datenströme auf Edge-Geräten.
- **Inferenz mit geringer Latenz**: Optimieren Sie auf minimale Inferenzlatenz.
- **Stapelverarbeitung**: Verarbeiten Sie Datenstapel auf Edge-Geräten effizient.
- **Adaptive Verarbeitung**: Passen Sie die Verarbeitung an die aktuellen Gerätefähigkeiten an.

## Fehlerbehebung bei der Entwicklung von Edge-KI

### Häufige Probleme
- **Speicherbeschränkungen**: Das Modell ist zu groß für den Speicher des Zielgeräts.
- **Inferenzgeschwindigkeit**: Die Modellinferenz ist für Echtzeitanforderungen zu langsam.
- **Verschlechterung der Genauigkeit**: Die Optimierung verringert die Modellgenauigkeit inakzeptabel stark.
- **Hardwarekompatibilität**: Das Modell ist nicht mit der Zielhardware kompatibel.

### Debugging-Strategien
- **Leistungsprofilierung**: Verwenden Sie die Tracing-Funktionen von AI Toolkit, um Engpässe zu erkennen.
- **Ressourcenüberwachung**: Überwachen Sie während der Entwicklung die Speicher- und CPU-Auslastung.
- **Schrittweises Testen**: Testen Sie Optimierungen schrittweise, um Probleme einzugrenzen.
- **Hardwaresimulation**: Simulieren Sie die Zielhardware mithilfe von Entwicklungstools.

### Optimierungslösungen
- **Weitere Quantisierung**: Wenden Sie aggressivere Quantisierungstechniken an.
- **Modellarchitektur**: Ziehen Sie andere, für Edge optimierte Modellarchitekturen in Betracht.
- **Optimierung der Vorverarbeitung**: Optimieren Sie die Datenvorverarbeitung im Hinblick auf Edge-Beschränkungen.
- **Inferenzoptimierung**: Verwenden Sie hardwarespezifische Inferenzoptimierungen.

## Ressourcen und nächste Schritte

### Offizielle Dokumentation
- [AI Toolkit-Entwicklerdokumentation](https://aka.ms/AIToolkit/doc)
- [Installations- und Einrichtungshandbuch](https://code.visualstudio.com/docs/intelligentapps/overview#_install-and-setup)
- [Dokumentation zu intelligenten Apps in VS Code](https://code.visualstudio.com/docs/intelligentapps)
- [Von GitHub Models zu Microsoft Foundry Models migrieren](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/quickstart-github-models)
- [Endpunkte von Microsoft Foundry Models](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints)
- [Zeitplan für die Einstellung von Microsoft Foundry-Modellen](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/model-retirement-schedule)
- [Vom Azure AI Inference SDK zum OpenAI-SDK migrieren](https://learn.microsoft.com/en-us/azure/foundry/how-to/model-inference-to-openai-migration)
- [Mit dem Microsoft Foundry-SDK beginnen](https://learn.microsoft.com/en-us/azure/foundry/quickstarts/get-started-code)
- [Model Context Protocol (MCP) Dokumentation](https://modelcontextprotocol.io/)

### Community und Support
- [AI Toolkit-GitHub-Repository](https://github.com/microsoft/vscode-ai-toolkit)
- [GitHub-Probleme und Funktionsanfragen](https://aka.ms/AIToolkit/feedback)
- [Azure AI Foundry-Discord-Community](https://aka.ms/azureaifoundry/discord)
- [VS Code-Erweiterungsmarktplatz](https://marketplace.visualstudio.com/items?itemName=ms-windows-ai-studio.windows-ai-studio)

### Technische Ressourcen
- [ONNX Runtime-Dokumentation](https://onnxruntime.ai/)
- [Ollama-Dokumentation](https://ollama.ai/)
- [Windows ML-Dokumentation](https://docs.microsoft.com/en-us/windows/ai/)
- [Azure AI Foundry-Dokumentation](https://learn.microsoft.com/en-us/azure/ai-foundry/)

### Lernpfade
- [Kurs zu den Grundlagen von Edge-KI](../Module01/README.md)
- [Leitfaden zu kleinen Sprachmodellen](../Module02/README.md)
- [Strategien für die Edge-Bereitstellung](../Module03/README.md)
- [Entwicklung von Edge-KI für Windows](./windowdeveloper.md)

### Zusätzliche Ressourcen
- **Repository-Statistiken**: Über 1,8 Tsd. Sterne, über 150 Forks, über 18 Mitwirkende
- **Lizenz**: MIT-Lizenz
- **Sicherheit**: Es gelten die Sicherheitsrichtlinien von Microsoft.
- **Telemetrie**: Berücksichtigt die Telemetrieeinstellungen von VS Code.

## Fazit

AI Toolkit für Visual Studio Code ist eine umfassende Plattform für die moderne KI-Entwicklung und bietet optimierte Funktionen zur Agentenentwicklung, die besonders für Edge-KI-Anwendungen wertvoll sind. Mit seinem Modellkatalog, der Anbieter wie Microsoft Foundry Models, Anthropic, OpenAI und Google unterstützt, sowie der lokalen Ausführung über ONNX und Ollama bietet das Toolkit die nötige Flexibilität für vielfältige Edge-Bereitstellungsszenarien.

Die Stärke des Toolkits liegt in seinem integrierten Ansatz: von der Modellentdeckung und dem Experimentieren im Playground über die anspruchsvolle Agentenentwicklung mit dem Prompt Builder und umfassende Bewertungsmöglichkeiten bis hin zur nahtlosen Integration von MCP-Tools. Für Edge-KI-Entwickler bedeutet dies, KI-Agenten vor der Bereitstellung am Netzwerkrand schnell zu prototypisieren und zu testen, sie zügig weiterzuentwickeln und für Umgebungen mit begrenzten Ressourcen zu optimieren.

Zu den wichtigsten Vorteilen für die Entwicklung von Edge-KI gehören:
- **Schnelles Experimentieren**: Testen Sie Modelle und Agenten schnell, bevor Sie sich für eine Edge-Bereitstellung entscheiden.
- **Flexibilität durch mehrere Anbieter**: Nutzen Sie Modelle aus verschiedenen Quellen, um optimale Edge-Lösungen zu finden.
- **Lokale Entwicklung**: Testen Sie mit ONNX und Ollama für Offline-Entwicklung und mehr Datenschutz.
- **Produktionsreife**: Generieren Sie produktionsreifen Code und integrieren Sie externe Tools über MCP.
- **Umfassende Bewertung**: Validieren Sie die Leistung von Edge-KI mit integrierten und benutzerdefinierten Metriken.

Da sich KI zunehmend in Richtung Edge-Bereitstellung entwickelt, bietet AI Toolkit für VS Code die Entwicklungsumgebung und den Workflow, die zum Erstellen, Testen und Optimieren intelligenter Anwendungen für Umgebungen mit begrenzten Ressourcen erforderlich sind. Ganz gleich, ob Sie IoT-Lösungen, mobile KI-Anwendungen oder eingebettete intelligente Systeme entwickeln – der umfassende Funktionsumfang und der integrierte Workflow des Toolkits unterstützen den gesamten Entwicklungslebenszyklus von Edge-KI.

Dank kontinuierlicher Weiterentwicklung und einer aktiven Community (über 1,8 Tsd. GitHub-Sternen)bleibt AI Toolkit führend unter den KI-Entwicklungstools und entwickelt sich kontinuierlich weiter, um den Anforderungen moderner KI-Entwickler gerecht zu werden, die Lösungen für Edge-Bereitstellungsszenarien entwickeln.

[Weiter: Foundry Local](./foundrylocal.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->