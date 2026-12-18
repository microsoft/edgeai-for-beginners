# Rozdział 02: Podstawy małych modeli językowych 

Ten obszerny rozdział wprowadzający zawiera niezbędne omówienie małych modeli językowych (SLM), obejmujące zasady teoretyczne, praktyczne strategie wdrażania oraz gotowe do użycia w produkcji rozwiązania wdrożeniowe. Rozdział przedstawia kluczową wiedzę niezbędną do zrozumienia nowoczesnych, wydajnych architektur AI oraz ich strategicznego wdrażania w różnych środowiskach obliczeniowych.

## Struktura rozdziału i progresywny program nauki

### **[Sekcja 1: Podstawy rodziny modeli Microsoft Phi](./01.PhiFamily.md)**
W pierwszej sekcji przedstawiono przełomową rodzinę modeli Phi firmy Microsoft, pokazując, jak kompaktowe i wydajne modele osiągają znakomite wyniki przy znacznie mniejszych wymaganiach obliczeniowych. Ta sekcja wprowadzająca obejmuje:

- **Ewolucję filozofii projektowania**: Kompleksowe omówienie rozwoju rodziny Phi firmy Microsoft — od Phi-1 do Phi-4 — ze szczególnym uwzględnieniem rewolucyjnej metody treningu opartej na „podręcznikowej jakości” oraz skalowania w czasie wnioskowania
- **Architektura stawiająca wydajność na pierwszym miejscu**: Szczegółowa analiza optymalizacji wydajności parametrów, możliwości integracji multimodalnej oraz optymalizacji pod kątem sprzętu CPU, GPU i urządzeń brzegowych
- **Wyspecjalizowane możliwości**: Szczegółowe omówienie wariantów modeli Phi, a także osobne wprowadzenie do Phi Silica i obsługującego go interfejsu API systemu Windows

Ta sekcja przedstawia podstawową zasadę: wydajność modelu i jego możliwości mogą iść w parze dzięki innowacyjnym metodom treningu i optymalizacji architektury.

### **[Sekcja 2: Podstawy rodziny Qwen](./02.QwenFamily.md)**
W drugiej sekcji przedstawiono rodzinę modeli Qwen firmy Alibaba i dostępne warianty wag. Przed użyciem modelu lub jego redystrybucją sprawdź licencję konkretnego wariantu. Najważniejsze zagadnienia to:

- **Przegląd rodziny modeli**: Wprowadzenie do wybranych generacji Qwen i ich udokumentowanych możliwości
- **Zaawansowana architektura rozumowania**: Szczegółowe omówienie innowacyjnych możliwości „trybu myślenia” w Qwen3, implementacji typu mixture of experts oraz wyspecjalizowanych wariantów do programowania (Qwen-Coder) i matematyki (Qwen-Math)
- **Elastyczne opcje wdrażania**: Szczegółowa analiza zakresu wielkości modeli — od 0,5B do 235B parametrów — umożliwiającego wdrożenia od urządzeń mobilnych po klastry korporacyjne

Ta sekcja podkreśla znaczenie wyboru modelu, dostępnych opcji wdrożenia oraz sprawdzania karty modelu i licencji każdego wariantu.

### **[Sekcja 3: Podstawy rodziny Gemma](./03.GemmaFamily.md)**
W trzeciej sekcji przedstawiono modele open-weight Gemma firmy Google, udostępniane na warunkach Google Gemma Terms. Sekcja obejmuje:

- **Innowacje oparte na badaniach**: Kompleksowe omówienie architektur Gemma 3 i Gemma 3n, wykorzystujących przełomowe osadzenia na poziomie warstw (PLE) oraz strategie optymalizacji z myślą przede wszystkim o urządzeniach mobilnych
- **Doskonałość multimodalna**: Szczegółowe omówienie integracji modeli wizyjno-językowych, możliwości przetwarzania dźwięku oraz funkcji wywoływania funkcji, które umożliwiają tworzenie wszechstronnych rozwiązań AI
- **Modele przeznaczone do urządzeń mobilnych**: Przegląd wariantów Gemma 3n i przypomnienie o konieczności sprawdzenia wymagań dotyczących pamięci dla konkretnego środowiska wykonawczego

Ta sekcja pokazuje, jak najnowsze odkrycia naukowe można przekładać na praktyczne i dostępne rozwiązania AI, umożliwiające tworzenie nowych kategorii aplikacji.

### **[Sekcja 4: Podstawy rodziny BitNet](./04.BitNETFamily.md)**
Czwarta sekcja przedstawia rewolucyjne podejście firmy Microsoft do kwantyzacji 1-bitowej, wyznaczające granice ultraoszczędnego wdrażania AI. Ta zaawansowana sekcja obejmuje:

- **Rewolucyjna kwantyzacja**: Kompleksowe omówienie kwantyzacji 1,58-bitowej z użyciem wag trójwartościowych {-1, 0, +1}, zapewniającej przyspieszenie od 1,37× do 6,17× i redukcję zużycia energii o 55–82%
- **Zoptymalizowana platforma wnioskowania**: Szczegółowe omówienie implementacji bitnet.cpp z [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), wyspecjalizowanych jąder i optymalizacji wieloplatformowych, zapewniających bezprecedensowy wzrost wydajności
- **Zrównoważony rozwój AI**: Szczegółowa analiza korzyści dla środowiska, możliwości upowszechnienia wdrożeń oraz nowych scenariuszy zastosowań, które umożliwia wyjątkowa wydajność

Ta sekcja pokazuje, jak rewolucyjne techniki kwantyzacji mogą znacznie zwiększyć wydajność AI przy zachowaniu konkurencyjnych wyników.

### **[Sekcja 5: Podstawy modelu Microsoft Mu](./05.mumodel.md)**
Piąta sekcja omawia przełomowy model Mu firmy Microsoft, zaprojektowany specjalnie z myślą o wdrażaniu na urządzeniach z systemem Windows. Ta wyspecjalizowana sekcja obejmuje:

- **Architektura zaprojektowana z myślą o urządzeniu**: Kompleksowe omówienie wyspecjalizowanego modelu firmy Microsoft, wbudowanego w urządzenia z systemem Windows 11 i działającego bezpośrednio na nich
- **Integracja z systemem**: Szczegółowa analiza głębokiej integracji z systemem Windows 11, pokazująca, jak natywna implementacja AI może usprawnić działanie systemu
- **Projekt z myślą o ochronie prywatności**: Szczegółowe omówienie działania w trybie offline, przetwarzania lokalnego i architektury stawiającej prywatność na pierwszym miejscu, dzięki której dane użytkownika pozostają na urządzeniu

Ta sekcja przedstawia Phi Silica na potrzeby tworzenia aplikacji dla systemu Windows. Dostępność i akceleracja zależą od obsługiwanej wersji systemu Windows i urządzenia; przed wyborem celu wdrożenia sprawdź oficjalną dokumentację.

### **[Sekcja 6: Podstawy Phi Silica](./06.phisilica.md)**
W sekcji końcowej przedstawiono Phi Silica firmy Microsoft — model działający na urządzeniu, dostępny za pośrednictwem interfejsów API Windows AI na obsługiwanych urządzeniach. Sekcja obejmuje:

- **Obsługa urządzeń**: Jak sprawdzić aktualne wymagania dotyczące systemu Windows i sprzętu
- **Wydajność**: Dlaczego wyniki pomiarów zależą od urządzenia i obciążenia oraz od tego, czy wnioskowanie odbywa się na NPU, czy na GPU
- **Integracja dla programistów**: Odnośniki do obsługiwanego interfejsu API Windows AI i jego aktualnych przykładów

Ta sekcja odsyła do aktualnej dokumentacji systemu Windows i nie zakłada stałej szybkości, poboru mocy ani zestawu funkcji API.

## Kompleksowe efekty nauki

Po ukończeniu tego rozdziału wprowadzającego czytelnicy będą biegle posługiwać się następującymi zagadnieniami:

1. **Zrozumienie architektury**: Dogłębne zrozumienie różnych filozofii projektowania SLM i ich znaczenia dla scenariuszy wdrożeniowych
2. **Równowaga między wydajnością a efektywnością**: Umiejętność podejmowania strategicznych decyzji dotyczących wyboru odpowiednich architektur modeli na podstawie ograniczeń obliczeniowych i wymagań dotyczących wydajności
3. **Elastyczność wdrażania**: Porównywanie możliwości modeli, wymagań sprzętowych i warunków licencji w rodzinach Phi, Qwen, Gemma, BitNet i μModel
4. **Gotowość na przyszłość**: Wiedza o nowych trendach w wydajnych architekturach AI i ich wpływie na strategie wdrażania kolejnych generacji

## Praktyczne podejście do wdrażania

Rozdział przez cały czas kładzie duży nacisk na praktyczne zastosowania i zawiera:

- **Kompletne przykłady kodu**: Gotowe do użycia w produkcji przykłady implementacji dla każdej rodziny modeli, obejmujące procedury dostrajania, strategie optymalizacji i konfiguracje wdrożeniowe
- **Kompleksowe testy porównawcze**: Szczegółowe porównania wydajności różnych architektur modeli, uwzględniające wskaźniki efektywności, ocenę możliwości i optymalizację pod kątem zastosowań
- **Bezpieczeństwo korporacyjne**: Zabezpieczenia klasy produkcyjnej, strategie monitorowania i sprawdzone metody niezawodnego wdrażania
- **Integracja z platformami**: Praktyczne wskazówki dotyczące integracji z popularnymi platformami, w tym Hugging Face Transformers, vLLM, ONNX Runtime i wyspecjalizowanymi narzędziami optymalizacyjnymi

## Strategiczna mapa drogowa technologii

Rozdział kończy się analizą perspektyw na przyszłość, obejmującą:

- **Ewolucja architektury**: Nowe trendy w projektowaniu i optymalizacji wydajnych modeli
- **Integracja sprzętowa**: Postępy w rozwoju wyspecjalizowanych akceleratorów AI i ich wpływ na strategie wdrażania
- **Rozwój ekosystemu**: Działania na rzecz standaryzacji i poprawy interoperacyjności między różnymi rodzinami modeli
- **Wdrażanie w przedsiębiorstwach**: Strategiczne kwestie dotyczące planowania wdrożeń AI w organizacjach

## Scenariusze zastosowań w rzeczywistych warunkach

Każda sekcja kompleksowo omawia praktyczne zastosowania, w tym:

- **Obliczenia mobilne i brzegowe**: Zoptymalizowane strategie wdrażania w środowiskach o ograniczonych zasobach
- **Zastosowania korporacyjne**: Skalowalne rozwiązania na potrzeby analizy biznesowej, automatyzacji i obsługi klienta
- **Technologie edukacyjne**: Dostępna AI wspierająca spersonalizowaną naukę i generowanie treści
- **Wdrażanie globalne**: Wielojęzyczne i międzykulturowe zastosowania AI

## Standardy doskonałości technicznej

Rozdział podkreśla znaczenie wdrożeń gotowych do użycia w produkcji, obejmujących:

- **Biegłość w optymalizacji**: Zaawansowane techniki kwantyzacji, optymalizację wnioskowania i zarządzanie zasobami
- **Monitorowanie wydajności**: Kompleksowe gromadzenie metryk, systemy alertów i analitykę wydajności
- **Wdrażanie zabezpieczeń**: Zabezpieczenia klasy korporacyjnej, ochronę prywatności i ramy zapewniania zgodności
- **Planowanie skalowalności**: Strategie skalowania poziomego i pionowego w odpowiedzi na rosnące zapotrzebowanie na moc obliczeniową

Ten rozdział wprowadzający stanowi niezbędny warunek wstępny do poznania zaawansowanych strategii wdrażania SLM. Zapewnia zarówno wiedzę teoretyczną, jak i praktyczne umiejętności potrzebne do skutecznego wdrażania. Jego kompleksowy zakres przygotowuje czytelników do podejmowania świadomych decyzji dotyczących architektury oraz implementowania solidnych i wydajnych rozwiązań AI, które odpowiadają konkretnym wymaganiom ich organizacji i pozwalają przygotować się na przyszłe zmiany technologiczne.

Rozdział łączy najnowsze osiągnięcia badań nad AI z praktycznymi realiami wdrażania, podkreślając, że nowoczesne architektury SLM mogą zapewniać wyjątkową wydajność, a jednocześnie pozostawać efektywne operacyjnie, opłacalne i przyjazne dla środowiska.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->