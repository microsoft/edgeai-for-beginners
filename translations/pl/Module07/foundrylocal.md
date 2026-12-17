# Foundry Local w systemach Windows i Mac

Ten przewodnik pomoże Ci zainstalować i uruchomić Microsoft Foundry Local oraz zintegrować go z systemami Windows i Mac. Wszystkie kroki i polecenia zostały zweryfikowane na podstawie dokumentacji Microsoft Learn.

- Pierwsze kroki: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Architektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Dokumentacja CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integracja z SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Kompilowanie modeli HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Windows AI: lokalnie czy w chmurze: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalacja / Aktualizacja w systemie Windows

- Instalacja:
```cmd
winget install Microsoft.FoundryLocal
```
- Aktualizacja:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Sprawdzenie wersji:
```cmd
foundry --version
```
     
**Instalacja / Mac**

**macOS**: 
Otwórz terminal i uruchom następujące polecenie:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Podstawy CLI (Trzy kategorie)

- Model:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Usługa:
```cmd
foundry server --help
foundry server status
foundry status
```
- Pamięć podręczna:
```cmd
foundry cache --help
foundry cache list
```

Uwagi:
- Usługa udostępnia interfejs REST API zgodny z OpenAI. Port punktu końcowego jest przydzielany dynamicznie; użyj `foundry server status` aby go ustalić.
- Dla wygody korzystaj z SDK; tam, gdzie jest to obsługiwane, automatycznie ustalają punkt końcowy.
- W Foundry Local v2.5.0 dla systemu Windows alias small-chat `qwen3-0.6b` jest mapowany na `qwen3-0.6b-generic-cpu:4`. Użyj aliasu w CLI, a rozpoznanego identyfikatora wariantu w żądaniach zgodnych z OpenAI. Wpisy w katalogu i dostępne warianty zależą od urządzenia, sprzętu i dostępności katalogu; sprawdź `foundry model list` na komputerze docelowym.
- Zobacz [informacje o wydaniu Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [przewodniki szybkiego startu SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), a także [aktualną dokumentację SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Ustalanie lokalnego punktu końcowego (Port dynamiczny)

Foundry Local przydziela dynamiczny port przy każdym uruchomieniu usługi:
```cmd
foundry server status
```
Użyj podanej wartości `http://localhost:<PORT>` jako `base_url` ze ścieżkami zgodnymi z OpenAI (na przykład, `/v1/chat/completions`).

## 4) Szybki test za pomocą SDK OpenAI dla języka Python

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
Materiały:
- Integracja z SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Używanie własnego modelu (Kompilowanie za pomocą Olive)

Jeśli potrzebujesz modelu, którego nie ma w katalogu, skompiluj go do ONNX dla Foundry Local za pomocą Olive.

Przebieg pracy w skrócie (instrukcje znajdziesz w dokumentacji):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Dokumentacja:
- Kompilowanie BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Rozwiązywanie problemów

- Sprawdź stan usługi i dzienniki:
```cmd
foundry server status
foundry status
```
- Wyczyść pamięć podręczną lub przenieś ją:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Zaktualizuj do najnowszej wersji zapoznawczej:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Powiązane zagadnienia z obszaru Windows Developer Experience

- Możliwości korzystania ze sztucznej inteligencji lokalnie i w chmurze w systemie Windows, w tym Foundry Local i Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Zestaw narzędzi AI dla VS Code z Foundry Local (użyj `foundry server status` aby uzyskać adres URL punktu końcowego czatu):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Następne: Windows Developer](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->