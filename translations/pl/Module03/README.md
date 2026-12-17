# Rozdział 03: Wdrażanie małych modeli językowych (SLM)

W tym obszernym rozdziale omówiono pełny cykl życia małych modeli językowych (SLM) — od wdrażania, przez podstawy teoretyczne i praktyczne strategie implementacji, po gotowe do produkcji rozwiązania konteneryzowane. Rozdział podzielono na trzy kolejne sekcje, które prowadzą czytelników od podstawowych koncepcji do zaawansowanych scenariuszy wdrażania.

## Struktura rozdziału i ścieżka nauki

### **[Sekcja 1: Zaawansowana nauka o SLM — podstawy i optymalizacja](./01.SLMAdvancedLearning.md)**
Pierwsza sekcja przedstawia podstawy teoretyczne niezbędne do zrozumienia małych modeli językowych i ich strategicznego znaczenia we wdrożeniach brzegowej sztucznej inteligencji. Obejmuje ona:

- **Klasyfikacja parametrów**: Szczegółowe omówienie kategorii SLM — od mikromodeli SLM (100 mln–1,4 mld parametrów) po średnie modele SLM (14–30 mld parametrów), ze szczególnym uwzględnieniem modeli takich jak Phi-4-mini-3.8B, seria Qwen3 i Google Gemma3, w tym wymagań sprzętowych i analizy zajętości pamięci dla każdej klasy modeli
- **Zaawansowane techniki optymalizacji**: Kompleksowe omówienie metod kwantyzacji z użyciem platform Llama.cpp, Microsoft Olive i Apple MLX, w tym najnowocześniejszej kwantyzacji BitNET 1-bitowej, wraz z praktycznymi przykładami kodu przedstawiającymi potoki kwantyzacji i wyniki testów porównawczych
- **Strategie pozyskiwania modeli**: Dogłębna analiza ekosystemu Hugging Face i katalogu modeli Azure AI Foundry pod kątem wdrażania SLM w przedsiębiorstwach, wraz z przykładami kodu do programowego pobierania, weryfikacji i konwersji formatów modeli
- **Interfejsy API dla programistów**: Przykłady kodu w językach Python, C++ i C# pokazujące, jak ładować modele, przeprowadzać wnioskowanie i integrować je z popularnymi platformami, takimi jak PyTorch, TensorFlow i ONNX Runtime

Ta podstawowa sekcja podkreśla znaczenie równowagi między wydajnością operacyjną, elastycznością wdrażania i opłacalnością, dzięki której SLM-y doskonale sprawdzają się w scenariuszach przetwarzania brzegowego. Zawiera też praktyczne przykłady kodu, które programiści mogą bezpośrednio wykorzystać w swoich projektach.

### **[Sekcja 2: Wdrażanie w środowisku lokalnym — rozwiązania stawiające prywatność na pierwszym miejscu](./02.DeployingSLMinLocalEnv.md)**
Druga sekcja przechodzi od teorii do praktycznej implementacji i skupia się na strategiach wdrażania lokalnego, które stawiają na suwerenność danych i niezależność operacyjną. Najważniejsze zagadnienia to:

- **Uniwersalna platforma Ollama**: Kompleksowe omówienie wdrażania na wielu platformach, ze szczególnym uwzględnieniem przyjaznych programistom procesów pracy, zarządzania cyklem życia modeli i dostosowywania za pomocą plików Modelfile, w tym kompletne przykłady integracji z REST API i skrypty automatyzacji CLI
- **Microsoft Foundry Local**: Rozwiązania wdrożeniowe klasy korporacyjnej z optymalizacją opartą na ONNX, integracją z Windows ML i kompleksowymi funkcjami bezpieczeństwa, wraz z przykładami kodu w C# i Pythonie do natywnej integracji z aplikacjami
- **Analiza porównawcza**: Szczegółowe porównanie platform obejmujące architekturę techniczną, charakterystykę wydajności i wytyczne dotyczące optymalizacji pod kątem zastosowań, wraz z kodem testów porównawczych do oceny szybkości wnioskowania i zużycia pamięci na różnym sprzęcie
- **Integracja z API**: Przykładowe aplikacje pokazujące, jak tworzyć usługi internetowe, aplikacje czatowe i potoki przetwarzania danych z użyciem lokalnie wdrożonych SLM, wraz z przykładami kodu w Node.js i Python Flask/FastAPI i ASP.NET Core
- **Platformy testowe**: Zautomatyzowane metody testowania jakości modeli, w tym przykłady testów jednostkowych i integracyjnych dla implementacji SLM

Ta sekcja zawiera praktyczne wskazówki dla organizacji, które chcą wdrażać rozwiązania AI chroniące prywatność, zachowując pełną kontrolę nad środowiskiem wdrożeniowym. Przedstawia też gotowe przykłady kodu, które programiści mogą dostosować do własnych wymagań.

### **[Sekcja 3: Wdrażanie w chmurze z użyciem kontenerów — rozwiązania dla środowisk produkcyjnych na dużą skalę](./03.DeployingSLMinCloud.md)**
Ostatnia sekcja prowadzi do zaawansowanych strategii wdrażania konteneryzowanego, wykorzystując model Phi-4-mini-instruct firmy Microsoft jako główne studium przypadku. Obejmuje ona:

- **Wdrażanie z użyciem vLLM**: Wysokowydajna optymalizacja wnioskowania z interfejsami API zgodnymi z OpenAI, zaawansowanym przyspieszaniem GPU i konfiguracją klasy produkcyjnej, w tym kompletne pliki Dockerfile, manifesty Kubernetes i parametry dostrajania wydajności
- **Orkiestracja kontenerów Ollama**: Uproszczone procesy wdrażania z użyciem Docker Compose, wariantów optymalizacji modeli i integracji z interfejsem WWW, wraz z przykładami potoków CI/CD do automatycznego wdrażania i testowania
- **Implementacja ONNX Runtime**: Wdrożenia zoptymalizowane pod kątem urządzeń brzegowych, obejmujące kompleksową konwersję modeli, strategie kwantyzacji i zgodność międzyplatformową, w tym szczegółowe przykłady kodu do optymalizacji i wdrażania modeli
- **Monitorowanie i obserwowalność**: Implementacja Prometheus/i pulpitów Grafana z niestandardowymi metrykami do monitorowania wydajności SLM, w tym konfiguracjami alertów i agregacją dzienników
- **Równoważenie obciążenia i skalowanie**: Praktyczne przykłady strategii skalowania poziomego i pionowego z konfiguracjami automatycznego skalowania opartymi na użyciu procesora/GPU i wzorcach żądań
- **Wzmacnianie zabezpieczeń**: Najlepsze praktyki w zakresie bezpieczeństwa kontenerów, w tym ograniczanie uprawnień, zasady sieciowe i zarządzanie poufnymi danymi, takimi jak klucze API i poświadczenia dostępu do modeli

Każde podejście do wdrażania przedstawiono wraz z kompletnymi przykładami konfiguracji, procedurami testowania, listami kontrolnymi gotowości do produkcji i szablonami infrastruktury jako kodu, które programiści mogą bezpośrednio zastosować w swoich procesach wdrożeniowych.

## Najważniejsze efekty nauki

Po ukończeniu tego rozdziału czytelnicy będą potrafili:

1. **Strategicznie dobierać modele**: Rozumieć zakresy liczby parametrów i wybierać odpowiednie SLM-y w zależności od ograniczeń zasobów i wymagań dotyczących wydajności
2. **Biegle optymalizować**: Stosować zaawansowane techniki kwantyzacji w różnych platformach, aby osiągnąć optymalną równowagę między wydajnością a efektywnością
3. **Elastycznie wdrażać**: Wybierać między lokalnymi rozwiązaniami stawiającymi na prywatność a skalowalnymi wdrożeniami konteneryzowanymi, zgodnie z potrzebami organizacji
4. **Przygotowywać rozwiązania do środowiska produkcyjnego**: Konfigurować systemy monitorowania, zabezpieczeń i skalowania na potrzeby wdrożeń SLM klasy korporacyjnej

## Praktyczne podejście i zastosowania w świecie rzeczywistym

Rozdział konsekwentnie kładzie duży nacisk na praktykę i obejmuje:

- **Praktyczne przykłady**: Kompletne pliki konfiguracyjne, procedury testowania API i skrypty wdrożeniowe
- **Testy porównawcze wydajności**: Szczegółowe porównania szybkości wnioskowania, zużycia pamięci i wymagań dotyczących zasobów
- **Zagadnienia związane z bezpieczeństwem**: Praktyki bezpieczeństwa klasy korporacyjnej, ramy zgodności i strategie ochrony danych
- **Najlepsze praktyki**: Sprawdzone w środowiskach produkcyjnych wytyczne dotyczące monitorowania, skalowania i konserwacji

## Perspektywa przygotowana na przyszłość

Rozdział kończy się omówieniem przyszłości, w tym pojawiających się trendów:

- Zaawansowane architektury modeli o lepszej efektywności
- Głębsza integracja sprzętowa ze specjalizowanymi akceleratorami AI
- Rozwój ekosystemu w kierunku standaryzacji i interoperacyjności
- Wzorce wdrażania w przedsiębiorstwach, kształtowane przez wymagania dotyczące prywatności i zgodności

To kompleksowe podejście zapewnia czytelnikom przygotowanie do radzenia sobie zarówno z obecnymi wyzwaniami związanymi z wdrażaniem SLM, jak i przyszłym rozwojem technologicznym oraz podejmowania świadomych decyzji zgodnych z konkretnymi wymaganiami i ograniczeniami organizacji.

Rozdział stanowi zarówno praktyczny przewodnik ułatwiający natychmiastowe wdrożenie, jak i strategiczne źródło wiedzy pomocne w długoterminowym planowaniu wdrażania AI. Podkreśla kluczową równowagę między możliwościami, efektywnością i doskonałością operacyjną, która przesądza o powodzeniu wdrożeń SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->