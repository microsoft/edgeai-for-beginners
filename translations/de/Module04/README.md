# Kapitel 04: Konvertierung und Quantisierung von Modellformaten – Kapitelübersicht

Das Aufkommen von EdgeAI hat die Konvertierung von Modellformaten und die Quantisierung zu unverzichtbaren Technologien für die Bereitstellung anspruchsvoller Machine-Learning-Funktionen auf Geräten mit begrenzten Ressourcen gemacht. Dieses umfassende Kapitel bietet eine vollständige Anleitung zum Verständnis, zur Implementierung und zur Optimierung von Modellen für Edge-Bereitstellungsszenarien.

## 📚 Kapitelstruktur und Lernpfad

Dieses Kapitel ist in sieben aufeinander aufbauende Abschnitte gegliedert, die gemeinsam ein umfassendes Verständnis der Modelloptimierung für Edge Computing vermitteln:

---

## [Abschnitt 1: Grundlagen der Konvertierung und Quantisierung von Modellformaten](./01.Introduce.md)

### 🎯 Übersicht
Dieser grundlegende Abschnitt vermittelt den theoretischen Rahmen für die Modelloptimierung in Edge-Computing-Umgebungen und behandelt Quantisierungsbereiche von 1-Bit- bis 8-Bit-Präzision sowie wichtige Strategien zur Formatkonvertierung.

**Zentrale Themen:**
- Klassifizierungsrahmen für Präzision (extrem niedrige, niedrige und mittlere Präzision)
- Vorteile und Anwendungsfälle der Formate GGUF und ONNX
- Vorteile der Quantisierung für betriebliche Effizienz und flexible Bereitstellung
- Leistungsbenchmarks und Vergleiche des Speicherbedarfs

**Lernergebnisse:**
- Quantisierungsbereiche und Klassifizierungen verstehen
- Geeignete Techniken zur Formatkonvertierung identifizieren
- Fortgeschrittene Optimierungsstrategien für die Edge-Bereitstellung kennenlernen

---

## [Abschnitt 2: Implementierungsleitfaden für Llama.cpp](./02.Llamacpp.md)

### 🎯 Übersicht
Ein umfassendes Tutorial zur Implementierung von Llama.cpp, einem leistungsstarken C++-Framework, das eine effiziente Inferenz mit großen Sprachmodellen bei minimalem Einrichtungsaufwand und auf unterschiedlichen Hardwarekonfigurationen ermöglicht.

**Zentrale Themen:**
- Installation auf Windows-, macOS- und Linux-Plattformen
- Konvertierung ins GGUF-Format und verschiedene Quantisierungsstufen (Q2_K bis Q8_0)
- Hardwarebeschleunigung mit CUDA, Metal, OpenCL und Vulkan
- Python-Integration und Strategien für den Produktiveinsatz

**Lernergebnisse:**
- Plattformübergreifende Installation und Kompilierung aus dem Quellcode beherrschen
- Modellquantisierungs- und Optimierungstechniken implementieren
- Modelle im Servermodus mit REST-API-Integration bereitstellen

---

## [Abschnitt 3: Microsoft Olive Optimization Suite](./03.MicrosoftOlive.md)

### 🎯 Übersicht
Ein Einblick in Microsoft Olive, ein hardwarebewusstes Toolkit zur Modelloptimierung mit mehr als 40 integrierten Optimierungskomponenten, das für die Bereitstellung von Modellen auf Unternehmensniveau auf unterschiedlichen Hardwareplattformen entwickelt wurde.

**Zentrale Themen:**
- Automatische Optimierungsfunktionen mit dynamischer und statischer Quantisierung
- Hardwarebewusste Intelligenz für die Bereitstellung auf CPU, GPU und NPU
- Unterstützung beliebter Modelle (Llama, Phi, Qwen, Gemma) sofort einsatzbereit
- Unternehmensintegration mit Azure ML und Produktionsabläufen

**Lernergebnisse:**
- Automatisierte Optimierung für verschiedene Modellarchitekturen nutzen
- Plattformübergreifende Bereitstellungsstrategien implementieren
- Optimierungspipelines für den Unternehmenseinsatz einrichten

---

## [Abschnitt 4: OpenVINO Toolkit Optimization Suite](./04.openvino.md)

### 🎯 Übersicht
Umfassende Betrachtung des OpenVINO-Toolkits von Intel, einer Open-Source-Plattform zur Bereitstellung leistungsfähiger KI-Lösungen in Cloud-, lokalen und Edge-Umgebungen, mit den erweiterten Funktionen des Neural Network Compression Framework (NNCF) .

**Zentrale Themen:**
- Plattformübergreifende Bereitstellung mit Hardwarebeschleunigung (CPU, GPU, VPU, KI-Beschleuniger)
- Neural Network Compression Framework (NNCF) für fortgeschrittene Quantisierung und Pruning
- OpenVINO GenAI zur Optimierung und Bereitstellung großer Sprachmodelle
- Modellserverfunktionen auf Unternehmensniveau und skalierbare Bereitstellungsstrategien

**Lernergebnisse:**
- Workflows zur OpenVINO-Modellkonvertierung und -optimierung beherrschen
- Fortgeschrittene Quantisierungstechniken mit NNCF implementieren
- Optimierte Modelle mit Model Server auf unterschiedlichen Hardwareplattformen bereitstellen

---

## [Abschnitt 5: Detaillierter Einblick in das Apple-MLX-Framework](./05.AppleMLX.md)

### 🎯 Übersicht
Umfassende Behandlung von Apple MLX, einem revolutionären Framework, das speziell für effizientes maschinelles Lernen auf Apple Silicon entwickelt wurde, mit Schwerpunkt auf Funktionen für große Sprachmodelle und lokaler Bereitstellung.

**Zentrale Themen:**
- Vorteile der einheitlichen Speicherarchitektur und Metal Performance Shaders
- Unterstützung für die Modelle LLaMA, Mistral, Phi-3, Qwen und Code Llama
- LoRA-Fine-Tuning zur effizienten Modellanpassung
- Integration mit Hugging Face und Unterstützung der Quantisierung (4-Bit und 8-Bit)

**Lernergebnisse:**
- Optimierung für Apple Silicon bei der Bereitstellung von LLMs beherrschen
- Fine-Tuning und Techniken zur Modellanpassung implementieren
- KI-Anwendungen für Unternehmen mit erweiterten Datenschutzfunktionen entwickeln

---

## [Abschnitt 6: Zusammenführung von Edge-KI-Entwicklungsworkflows](./06.workflow-synthesis.md)

### 🎯 Übersicht
Umfassende Zusammenführung aller Optimierungsframeworks in einheitliche Workflows, Entscheidungsmatrizen und Best Practices für den produktionsreifen Einsatz von Edge-KI auf unterschiedlichen Plattformen und für verschiedene Anwendungsfälle, einschließlich Mobilgeräten, Desktop- und Cloud-Umgebungen.

**Zentrale Themen:**
- Einheitliche Workflow-Architektur zur Integration mehrerer Optimierungsframeworks
- Entscheidungsbäume zur Auswahl von Frameworks und Analyse von Leistungskompromissen
- Validierung der Produktionsreife und umfassende Bereitstellungsstrategien
- Strategien zur Zukunftssicherheit für neue Hardware und Modellarchitekturen

**Lernergebnisse:**
- Systematische Auswahl von Frameworks anhand von Anforderungen und Einschränkungen beherrschen
- Produktionsreife Edge-KI-Pipelines mit umfassender Überwachung implementieren
- Anpassungsfähige Workflows entwerfen, die sich mit neuen Technologien und Anforderungen weiterentwickeln

---

## [Abschnitt 7: Qualcomm QNN Optimization Suite](./07.QualcommQNN.md)

### 🎯 Übersicht
Umfassende Betrachtung von Qualcomm QNN (Qualcomm Neural Network), einem einheitlichen KI-Inferenzframework, das Qualcomms heterogene Rechenarchitektur einschließlich Hexagon NPU, Adreno GPU und Kryo CPU nutzt, um auf Mobil- und Edge-Geräten maximale Leistung und Energieeffizienz zu erzielen.

**Zentrale Themen:**
- Heterogenes Computing mit einheitlichem Zugriff auf NPU, GPU und CPU
- Hardwarebewusste Optimierung für Snapdragon-Plattformen mit intelligenter Arbeitslastverteilung
- Fortgeschrittene Quantisierungstechniken (INT8, INT16, gemischte Präzision) für die Bereitstellung auf Mobilgeräten
- Energieeffiziente Inferenz, optimiert für akkubetriebene Geräte und Echtzeitanwendungen

**Lernergebnisse:**
- Hardwarebeschleunigung von Qualcomm für die Bereitstellung mobiler KI beherrschen
- Energieeffiziente Optimierungsstrategien für Edge Computing implementieren
- Produktionsreife Modelle mit optimaler Leistung im Qualcomm-Ökosystem bereitstellen

---

## 🎯 Lernergebnisse des Kapitels

Nach Abschluss dieses umfassenden Kapitels werden die Leser Folgendes erreicht haben:

### **Technische Kompetenz**
- Fundiertes Verständnis der Quantisierungsbereiche und ihrer praktischen Anwendungen
- Praktische Erfahrung mit mehreren Optimierungsframeworks
- Kompetenzen für die Bereitstellung in Edge-Computing-Umgebungen

### **Strategisches Verständnis**
- Fähigkeit zur Auswahl hardwarebewusster Optimierungen
- Fundierte Entscheidungen zu Leistungskompromissen treffen
- Bereitstellungs- und Überwachungsstrategien für Unternehmen

### **Leistungsbenchmarks**

| Framework | Quantisierung | Speicherverbrauch | Leistungssteigerung | Anwendungsfall |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Plattformübergreifende Bereitstellung |
| Olive | INT4 | Reduzierung um 60–75 % | 2–6x | Workflows für Unternehmen |
| OpenVINO | INT8/INT4 | Reduzierung um 50–75 % | 2–5x | Optimierung für Intel-Hardware |
| QNN | INT8/INT4 | Reduzierung um 50–80 % | 5–15x | Qualcomm-Mobilgeräte/Edge |
| MLX | 4-Bit | ~4 GB | 2–4x | Optimierung für Apple Silicon |

## 🚀 Nächste Schritte und fortgeschrittene Anwendungen

- [Optionales Labor: Quantisierte Sprachmodelle auf dem NXP FRDM-i.MX95 ausführen](./examples/frdm-imx95/README.md)
  Führen Sie ein quantisiertes GGUF-Modell mit llama.cpp auf der ARM64-CPU aus und testen Sie einen
  separaten ONNX-Benchmark mit den CPU- und Neutron-Provider-Einstellungen.

Dieses Kapitel vermittelt eine vollständige Grundlage für:
- Entwicklung benutzerdefinierter Modelle für bestimmte Fachbereiche
- Forschung zur Optimierung von Edge-KI
- Entwicklung kommerzieller KI-Anwendungen
- Edge-KI-Bereitstellungen in großem Maßstab für Unternehmen

Das Wissen aus diesen sieben Abschnitten bietet ein umfassendes Instrumentarium, um sich in der sich rasch wandelnden Landschaft der Optimierung und Bereitstellung von Edge-KI-Modellen zurechtzufinden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->