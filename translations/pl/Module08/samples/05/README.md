# Przykład z sesji 5: Orkiestracja wielu agentów

Ten przykład demonstruje wzorzec koordynator + specjaliści, wykorzystując zgodny z OpenAI punkt końcowy Foundry Local.

## Uruchom (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

SDK pobiera i ładuje domyślny `qwen3-0.6b` model, a następnie uruchamia opcjonalną usługę HTTP.

## Rozwiązywanie problemów
- Jeśli VS Code zgłasza `import specialists` jako nierozpoznane w `coordinator.py`, upewnij się, że uruchamiasz jako moduł, a interpreter wskazuje na `Module08/.venv`:
	- Uruchom: `python -m samples.05.agents.coordinator`
	- Wybierz interpreter: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Select Interpreter)

## Materiały
- Foundry Local (Dowiedz się): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Omówienie Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Przykład wywoływania funkcji (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->