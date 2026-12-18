# Kapitel 07: EdgeAI-Beispiele

Edge AI steht für die Verbindung von künstlicher Intelligenz mit Edge Computing und ermöglicht eine intelligente Verarbeitung direkt auf Geräten, ohne auf eine Cloud-Verbindung angewiesen zu sein. Dieses Kapitel stellt fünf verschiedene EdgeAI-Implementierungen auf unterschiedlichen Plattformen und Frameworks vor und veranschaulicht die Vielseitigkeit und Leistungsfähigkeit der Ausführung von KI-Modellen am Edge.

## 1. EdgeAI auf dem NVIDIA Jetson Orin Nano

Der NVIDIA Jetson Orin Nano ist ein Durchbruch im Bereich des zugänglichen Edge-AI-Computings. Er bietet eine KI-Leistung von bis zu 67 TOPS in einem kompakten Format von der Größe einer Kreditkarte. Diese leistungsstarke Edge-AI-Plattform macht die Entwicklung generativer KI für Hobbyisten, Studierende und professionelle Entwickler gleichermaßen zugänglich.

### Hauptmerkmale
- Bietet eine KI-Leistung von bis zu 67 TOPS – eine Verbesserung um das 1,7-Fache gegenüber dem Vorgänger
- 1024 CUDA-Kerne und bis zu 32 Tensor-Kerne für die KI-Verarbeitung
- 6-Kern-64-Bit-CPU Arm Cortex-A78AE v8.2 mit einer maximalen Frequenz von 1,5 GHz
- Zum Preis von nur $249 erhalten Entwickler, Studierende und Maker eine besonders preisgünstige und zugängliche Plattform

### Anwendungen
Der Jetson Orin Nano eignet sich hervorragend für die Ausführung moderner generativer KI-Modelle, darunter Vision Transformers, große Sprachmodelle und Vision-Language-Modelle. Er wurde speziell für GenAI-Anwendungsfälle entwickelt, und inzwischen lassen sich mehrere LLMs auf einem Gerät im Taschenformat ausführen. Beliebte Einsatzgebiete sind KI-gestützte Robotik, intelligente Drohnen, intelligente Kameras und autonome Edge-Geräte.

**Weitere Informationen**: [NVIDIAs Jetson Orin Nano SuperComputer: Das nächste große Ding im Bereich EdgeAI](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI in mobilen Anwendungen mit .NET MAUI und ONNX Runtime GenAI

Diese Lösung zeigt, wie sich generative KI und große Sprachmodelle (LLMs) mithilfe von .NET MAUI (Multi-platform App UI) und ONNX Runtime GenAI in plattformübergreifende mobile Anwendungen integrieren lassen. Dieser Ansatz ermöglicht .NET-Entwicklern, anspruchsvolle KI-gestützte mobile Anwendungen zu erstellen, die nativ auf Android- und iOS-Geräten ausgeführt werden.

### Hauptmerkmale
- Basiert auf dem .NET-MAUI-Framework und bietet eine gemeinsame Codebasis für Android- und iOS-Anwendungen
- Die Integration von ONNX Runtime GenAI ermöglicht die direkte Ausführung generativer KI-Modelle auf Mobilgeräten
- Unterstützt verschiedene auf Mobilgeräte zugeschnittene Hardwarebeschleuniger, darunter CPU, GPU und spezielle mobile KI-Prozessoren
- Plattformspezifische Optimierungen wie CoreML für iOS und NNAPI für Android über ONNX Runtime
- Implementiert den gesamten Ablauf generativer KI, einschließlich Vor- und Nachverarbeitung, Inferenz, Logits-Verarbeitung, Suche und Sampling sowie Verwaltung des KV-Caches

### Vorteile für die Entwicklung
Mit dem .NET-MAUI-Ansatz können Entwickler ihre vorhandenen C# und .NET-Kenntnisse nutzen und gleichzeitig plattformübergreifende KI-Anwendungen entwickeln. Das ONNX Runtime GenAI-Framework unterstützt zahlreiche Modellarchitekturen, darunter Llama, Mistral, Phi, Gemma und viele weitere. Optimierte ARM64-Kernels beschleunigen die quantifizierte INT4-Matrixmultiplikation und sorgen für eine effiziente Leistung auf mobiler Hardware, während die vertraute .NET-Entwicklungsumgebung erhalten bleibt.

### Anwendungsfälle
Diese Lösung eignet sich ideal für Entwickler, die mit .NET-Technologien KI-gestützte mobile Anwendungen erstellen möchten, darunter intelligente Chatbots, Bilderkennungs-Apps, Übersetzungstools und personalisierte Empfehlungssysteme, die vollständig auf dem Gerät ausgeführt werden und so mehr Datenschutz sowie Offline-Funktionalität bieten.

**Weitere Informationen**: [.NET MAUI ONNX Runtime GenAI-Beispiel](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI in Azure mit einer Engine für kleine Sprachmodelle

Die Azure-basierte EdgeAI-Lösung von Microsoft konzentriert sich auf die effiziente Bereitstellung kleiner Sprachmodelle (SLMs) in hybriden Cloud-Edge-Umgebungen. Dieser Ansatz schließt die Lücke zwischen KI-Diensten im Cloud-Maßstab und den Anforderungen der Edge-Bereitstellung.

### Architekturvorteile
- Nahtlose Integration mit Azure-KI-Diensten
- SLMs ausführen/LLMs und multimodale Modelle mit ONNX Runtime auf dem Gerät und in der Cloud ausführen
- Für den Einsatz in Unternehmen optimiert
- Unterstützung für kontinuierliche Modellaktualisierungen und -verwaltung

### Anwendungsfälle
Die Azure-EdgeAI-Implementierung eignet sich hervorragend für Szenarien, die eine KI-Bereitstellung auf Unternehmensniveau mit Cloud-Verwaltungsfunktionen erfordern. Dazu gehören die intelligente Dokumentenverarbeitung, Echtzeitanalysen und hybride KI-Workflows, die sowohl Cloud- als auch Edge-Computing-Ressourcen nutzen.

**Weitere Informationen**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI mit Windows ML](./windowdeveloper.md)

Windows ML ist Microsofts hochmoderne Laufzeitumgebung, die für leistungsstarke Modellinferenz auf dem Gerät und eine vereinfachte Bereitstellung optimiert ist. Sie bildet die Grundlage von Windows AI Foundry. Mit dieser Plattform können Entwickler KI-gestützte Windows-Anwendungen erstellen, die das gesamte Spektrum der PC-Hardware nutzen.

### Plattformfunktionen
- Funktioniert auf allen Windows-11-PCs mit Version 24H2 (Build 26100) oder höher
- Funktioniert auf allen x64- und ARM64-PCs, auch auf PCs ohne NPU oder GPU
- Ermöglicht Entwicklern, eigene Modelle mitzubringen und sie effizient im gesamten Silizium-Partnerökosystem bereitzustellen, darunter auf CPUs, GPUs und NPUs von AMD, Intel, NVIDIA und Qualcomm
- Dank Infrastruktur-APIs müssen Entwickler nicht mehr mehrere Builds ihrer App erstellen, um unterschiedliche Siliziumplattformen zu unterstützen

### Vorteile für Entwickler
Windows ML abstrahiert die Hardware und die Ausführungsanbieter, sodass Sie sich ganz auf Ihren Code konzentrieren können. Außerdem wird Windows ML automatisch aktualisiert, um die jeweils neuesten NPUs, GPUs und CPUs zu unterstützen. Die Plattform bietet ein einheitliches Framework für die KI-Entwicklung im vielfältigen Windows-Hardwareökosystem.

**Weitere Informationen**: 
- [Überblick über Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Windows EdgeAI-Entwicklungsleitfaden](./windowdeveloper.md) – Umfassender Leitfaden zur Windows-Edge-AI-Entwicklung

## [5. EdgeAI mit Foundry Local-Anwendungen](./foundrylocal.md)

Foundry Local ermöglicht es Windows- und Mac-Entwicklern, Anwendungen zur erweiterten Suche und Generierung (RAG) mit lokalen Ressourcen in .NET zu erstellen und dabei lokale Sprachmodelle mit semantischen Suchfunktionen zu verbinden. Dieser Ansatz ermöglicht datenschutzorientierte KI-Lösungen, die vollständig auf lokaler Infrastruktur ausgeführt werden.

### Technische Architektur
- Verbindet das Phi-Sprachmodell, lokale Embeddings und Semantic Kernel zu einem RAG-Szenario
- Verwendet Embeddings als Vektor (Arrays) aus Gleitkommawerten, die Inhalte und deren semantische Bedeutung darstellen
- Semantic Kernel dient als zentraler Orchestrator und integriert Phi und Smart Components zu einer nahtlosen RAG-Pipeline
- Unterstützung für lokale Vektordatenbanken wie SQLite und Qdrant

### Vorteile der Implementierung
RAG, also Retrieval Augmented Generation, bedeutet einfach gesagt: „ein paar Informationen nachschlagen und in den Prompt einfügen“. Diese lokale Implementierung gewährleistet den Datenschutz und liefert zugleich intelligente Antworten, die auf benutzerdefinierten Wissensdatenbanken basieren. Dieser Ansatz ist besonders wertvoll in Unternehmensszenarien, die Datensouveränität und Offline-Betrieb erfordern.

**Weitere Informationen**: 
- [Foundry Local](./foundrylocal.md)
- [Foundry Local-RAG-Beispiele](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local stellt einen OpenAI-kompatiblen REST-Server bereit, der von ONNX Runtime unterstützt wird und Modelle lokal unter Windows ausführt. Im Folgenden finden Sie eine kurze, geprüfte Zusammenfassung; ausführliche Informationen finden Sie in der offiziellen Dokumentation.

- Erste Schritte: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-Referenz: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Vollständiger Windows-Leitfaden in diesem Repository: [foundrylocal.md](./foundrylocal.md)

Unter Windows installieren oder aktualisieren (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

CLI-Kategorien erkunden:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Ein Modell ausführen und den dynamischen Endpunkt ermitteln:
```cmd
foundry run qwen3-0.6b
foundry server status
```

Im Beispiel für Windows Foundry Local v2.5.0 `qwen3-0.6b` ist der CLI-Alias. Die Verfügbarkeit von Modellen und Varianten kann vom Zielgerät abhängen; weitere Informationen finden Sie im [Foundry Local-Leitfaden](./foundrylocal.md) zu den Katalogdetails.

Schnellprüfung der REST-API zum Auflisten von Modellen (PORT durch den Wert aus dem Status ersetzen):
```cmd
curl -s http://localhost:PORT/v1/models
```

Tipps:
- SDK-Integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Eigenes Modell mitbringen (kompilieren): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Windows EdgeAI-Entwicklungsressourcen

Für Entwickler, die speziell auf die Windows-Plattform abzielen, haben wir einen umfassenden Leitfaden erstellt, der das gesamte Windows-EdgeAI-Ökosystem abdeckt. Diese Ressource enthält detaillierte Informationen zu Windows AI Foundry, einschließlich APIs, Tools und bewährter Vorgehensweisen für die EdgeAI-Entwicklung unter Windows.

### Windows-AI-Foundry-Plattform
Die Windows-AI-Foundry-Plattform bietet eine umfassende Sammlung von Tools und APIs, die speziell für die Edge-AI-Entwicklung auf Windows-Geräten entwickelt wurden. Dazu gehören spezielle Unterstützung für NPU-beschleunigte Hardware, die Integration von Windows ML und plattformspezifische Optimierungstechniken.

**Umfassender Leitfaden**: [Windows EdgeAI-Entwicklungsleitfaden](./windowdeveloper.md)

Dieser Leitfaden behandelt:
- Überblick über die Windows-AI-Foundry-Plattform und ihre Komponenten
- Phi Silica API für effiziente Inferenz auf NPU-Hardware
- Computer-Vision-APIs für Bildverarbeitung und OCR
- Integration und Optimierung der Windows-ML-Laufzeitumgebung
- Foundry Local CLI für lokale Entwicklung und Tests
- Strategien zur Hardwareoptimierung für Windows-Geräte
- Praktische Implementierungsbeispiele und bewährte Vorgehensweisen

### [AI Toolkit für die Edge-AI-Entwicklung](./aitoolkit.md)
Für Entwickler, die Visual Studio Code verwenden, bietet die AI-Toolkit-Erweiterung eine umfassende Entwicklungsumgebung, die speziell für das Erstellen, Testen und Bereitstellen von Edge-AI-Anwendungen konzipiert ist. Dieses Toolkit optimiert den gesamten Edge-AI-Entwicklungsworkflow in VS Code.

**Entwicklungsleitfaden**: [AI Toolkit für die Edge-AI-Entwicklung](./aitoolkit.md)

Der AI-Toolkit-Leitfaden behandelt:
- Auffinden und Auswählen von Modellen für die Edge-Bereitstellung
- Workflows für lokale Tests und Optimierungen
- Integration von ONNX und Ollama für Edge-Modelle
- Techniken zur Modellkonvertierung und Quantisierung
- Entwicklung von Agents für Edge-Szenarien
- Leistungsbewertung und Überwachung
- Vorbereitung der Bereitstellung und bewährte Vorgehensweisen

## Fazit

Diese fünf EdgeAI-Implementierungen zeigen, wie ausgereift und vielfältig die heute verfügbaren Edge-AI-Lösungen sind. Von hardwarebeschleunigten Edge-Geräten wie dem Jetson Orin Nano bis hin zu Software-Frameworks wie ONNX Runtime GenAI und Windows ML haben Entwickler heute beispiellose Möglichkeiten, intelligente Anwendungen am Edge bereitzustellen. 

Allen diesen Plattformen ist gemeinsam, dass sie KI-Funktionen zugänglicher machen und anspruchsvolles maschinelles Lernen Entwicklern mit unterschiedlichen Kenntnissen und Anwendungsfällen zugänglich machen. Ob mobile Anwendungen, Desktop-Software oder eingebettete Systeme – diese EdgeAI-Lösungen bieten die Grundlage für die nächste Generation intelligenter Anwendungen, die effizient und datenschutzfreundlich am Edge arbeiten.

Jede Plattform bietet einzigartige Vorteile: Jetson Orin Nano für hardwarebeschleunigtes Edge-Computing, ONNX Runtime GenAI für die plattformübergreifende mobile Entwicklung, Azure EdgeAI für die Integration von Cloud und Edge in Unternehmen, Windows ML für native Windows-Anwendungen und Foundry Local für datenschutzorientierte RAG-Implementierungen. Zusammen bilden sie ein umfassendes Ökosystem für die EdgeAI-Entwicklung.

[Weiter: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->