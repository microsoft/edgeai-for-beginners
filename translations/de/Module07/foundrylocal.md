# Foundry Local unter Windows und Mac

Dieser Leitfaden hilft Ihnen bei der Installation, Ausführung und Integration von Microsoft Foundry Local unter Windows und Mac. Alle Schritte und Befehle wurden anhand der Microsoft Learn-Dokumentation überprüft.

- Erste Schritte: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektur: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- CLI-Referenz: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- SDKs integrieren: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- HF-Modelle kompilieren (Eigenes Modell verwenden): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokal oder Cloud: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Installieren / Unter Windows aktualisieren

- Installation:
```cmd
winget install Microsoft.FoundryLocal
```
- Aktualisieren:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Versionsprüfung:
```cmd
foundry --version
```
     
**Installation / Mac**

**macOS**: 
Öffnen Sie ein Terminal und führen Sie den folgenden Befehl aus:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) CLI-Grundlagen (Drei Kategorien)

- Modell:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Dienst:
```cmd
foundry server --help
foundry server status
foundry status
```
- Cache:
```cmd
foundry cache --help
foundry cache list
```

Hinweise:
- Der Dienst stellt eine OpenAI-kompatible REST-API bereit. Der Port des Endpunkts wird dynamisch zugewiesen; verwenden Sie `foundry server status` um ihn zu ermitteln.
- Verwenden Sie der Einfachheit halber die SDKs; sofern unterstützt, ermitteln diese den Endpunkt automatisch.
- Für Windows Foundry Local v2.5.0 wird der Alias small-chat `qwen3-0.6b` aufgelöst zu `qwen3-0.6b-generic-cpu:4`. Verwenden Sie den Alias mit der CLI und die aufgelöste Varianten-ID in OpenAI-kompatiblen Anfragen. Katalogeinträge und nutzbare Varianten hängen vom Gerät, der Hardware und der Verfügbarkeit im Katalog ab; prüfen Sie `foundry model list` auf dem Zielcomputer.
- Siehe die [Versionshinweise zu Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [SDK-Schnellstarts für v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), und [aktuelle SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Lokalen Endpunkt ermitteln (Dynamischer Port)

Foundry Local weist jedes Mal, wenn der Dienst gestartet wird, einen dynamischen Port zu:
```cmd
foundry server status
```
Verwenden Sie den gemeldeten `http://localhost:<PORT>` als Ihren `base_url` mit OpenAI-kompatiblen Pfaden (zum Beispiel, `/v1/chat/completions`).

## 4) Schnelltest mit dem OpenAI Python SDK

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Referenzen:
- SDK-Integration: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Eigenes Modell verwenden (Mit Olive kompilieren)

Wenn Sie ein Modell benötigen, das nicht im Katalog enthalten ist, kompilieren Sie es mit Olive für Foundry Local in das ONNX-Format.

Ablauf auf hoher Ebene (Schritte finden Sie in der Dokumentation):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentation:
- BYOM-Kompilierung: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Fehlerbehebung

- Dienststatus und Protokolle prüfen:
```cmd
foundry server status
foundry status
```
- Cache leeren oder verschieben:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Auf die neueste Vorschauversion aktualisieren:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Verwandte Themen zur Windows-Entwicklerumgebung

- Optionen für lokale KI unter Windows oder KI in der Cloud, einschließlich Foundry Local und Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- VS Code AI Toolkit mit Foundry Local (verwenden Sie `foundry server status` um die Chat-Endpunkt-URL abzurufen):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Nächster Beitrag für Windows-Entwickler](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->