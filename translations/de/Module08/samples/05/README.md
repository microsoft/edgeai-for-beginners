# Beispiel zu Sitzung 5: Multi-Agenten-Orchestrierung

Dieses Beispiel veranschaulicht ein Muster mit Koordinator und Spezialisten, das den OpenAI-kompatiblen Endpunkt von Foundry Local verwendet.

## Ausführen (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

Das SDK lädt das standardmäßige `qwen3-0.6b` Modell herunter und startet anschließend seinen optionalen HTTP-Dienst.

## Fehlerbehebung
- Falls VS Code `import specialists` als nicht aufgelöst in `coordinator.py`, stelle sicher, dass du es als Modul ausführst und der Interpreter auf `Module08/.venv`:
	- Ausführen: `python -m samples.05.agents.coordinator`
	- Interpreter auswählen: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Interpreter auswählen)

## Referenzen
- Foundry Local (Weitere Informationen): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Übersicht über Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Beispiel für Funktionsaufrufe (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->