# Przykład z sesji 6: modele jako narzędzia

Ten przykład implementuje minimalny router i rejestr narzędzi, które wybierają model na podstawie promptu użytkownika i wywołują zgodny z OpenAI punkt końcowy Foundry Local.

## Pliki
- `router.py`: prosty rejestr i heurystyczne kierowanie; wykrywanie punktu końcowego i kontrola jego stanu.

## Uruchamianie (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Uwagi
- Router ładuje każdy skonfigurowany model z katalogu, rozpoznaje jego identyfikator wariantu, uruchamia opcjonalną usługę internetową SDK i kieruje żądania, używając tych identyfikatorów.
- Skonfiguruj za pomocą zmiennych środowiskowych:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Materiały
- Foundry Local (Dowiedz się więcej): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integracja z zestawami SDK do inferencji: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->