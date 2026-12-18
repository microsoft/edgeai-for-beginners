# Sitzung 6 – Beispiel: Modelle als Werkzeuge

Dieses Beispiel implementiert einen einfachen Router und ein Tool-Register, das anhand der Benutzeranfrage ein Modell auswählt und den OpenAI-kompatiblen Endpunkt von Foundry Local aufruft.

## Dateien
- `router.py`: einfaches Register und heuristische Weiterleitung; Endpunkterkennung und Zustandsprüfung.

## Ausführen (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Hinweise
- Der Router lädt jedes konfigurierte Katalogmodell, ermittelt dessen Varianten-ID, startet optional den SDK-Webdienst und leitet Anfragen anhand dieser IDs weiter.
- Über Umgebungsvariablen konfigurieren:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referenzen
- Foundry Local (Lernen): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Mit Inferenz-SDKs integrieren: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->