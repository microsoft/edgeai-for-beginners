# Rozdział 05: SLMOps — kompleksowy przewodnik po operacjach związanych z małymi modelami językowymi

## Przegląd

SLMOps (operacje związane z małymi modelami językowymi) to rewolucyjne podejście do wdrażania AI, które stawia na wydajność, opłacalność i możliwości przetwarzania brzegowego. Ten kompleksowy przewodnik obejmuje cały cykl życia operacji SLM — od poznania podstawowych pojęć po wdrażanie rozwiązań gotowych do użycia w środowisku produkcyjnym.

---

## [Sekcja 1: Wprowadzenie do SLMOps](./01.IntroduceSLMOps.md)

**Rewolucja w operacjach AI na brzegu sieci**

Ten podstawowy rozdział przedstawia zmianę paradygmatu: odejście od tradycyjnych operacji AI na dużą skalę na rzecz operacji związanych z małymi modelami językowymi (SLMOps). Dowiesz się, jak SLMOps pomaga sprostać kluczowym wyzwaniom związanym z wdrażaniem AI na dużą skalę, przy jednoczesnym zachowaniu efektywności kosztowej i zgodności z wymogami ochrony prywatności.

**Czego się nauczysz:**
- Powstanie i znaczenie SLMOps we współczesnej strategii AI
- Jak SLM-y wypełniają lukę między wydajnością a efektywnym wykorzystaniem zasobów
- Podstawowe zasady operacyjne, w tym inteligentne zarządzanie zasobami i architektura stawiająca prywatność na pierwszym miejscu
- Wyzwania związane z wdrażaniem w rzeczywistych warunkach i sposoby ich rozwiązywania
- Strategiczny wpływ na działalność i przewaga konkurencyjna

**Najważniejszy wniosek:** SLMOps demokratyzuje wdrażanie AI, udostępniając zaawansowane możliwości przetwarzania języka organizacjom o ograniczonej infrastrukturze technicznej. Umożliwia to szybsze cykle rozwoju i bardziej przewidywalne koszty operacyjne.

---

## [Sekcja 2: Destylacja modeli — od teorii do praktyki](./02.SLMOps-Distillation.md)

**Tworzenie wydajnych modeli poprzez transfer wiedzy**

Destylacja modeli to podstawowa technika tworzenia mniejszych i wydajniejszych modeli, które zachowują skuteczność swoich większych odpowiedników. W tym rozdziale znajdziesz kompleksowy przewodnik po wdrażaniu procesów destylacji, które przenoszą wiedzę z dużych modeli nauczycielskich do kompaktowych modeli uczniowskich.

**Czego się nauczysz:**
- Podstawowe pojęcia związane z destylacją modeli i jej zalety
- Dwuetapowy proces destylacji: generowanie danych syntetycznych i trenowanie modelu uczniowskiego
- Praktyczne strategie wdrażania z użyciem najnowocześniejszych modeli, takich jak DeepSeek V3 i Phi-4-mini
- Procesy destylacji w Azure ML wraz z praktycznymi przykładami
- Najlepsze praktyki dostrajania hiperparametrów i strategie oceny
- Studia przypadków z rzeczywistego świata pokazujące znaczną poprawę kosztów i wydajności

**Najważniejszy wniosek:** Destylacja modeli pozwala organizacjom skrócić czas wnioskowania o 85% i zmniejszyć wymagania dotyczące pamięci o 95%, przy zachowaniu 92% pierwotnej dokładności modelu. Dzięki temu zaawansowane możliwości AI można praktycznie wdrażać.

---

## [Sekcja 3: Dostrajanie — dostosowywanie modeli do konkretnych zadań](./03.SLMOps-Finetuing.md)

**Dostosowywanie wstępnie wytrenowanych modeli do własnych wymagań**

Dostrajanie przekształca modele ogólnego przeznaczenia w wyspecjalizowane rozwiązania dostosowane do konkretnych zastosowań i dziedzin. W tym rozdziale omówiono wszystko — od podstawowej regulacji parametrów po zaawansowane techniki, takie jak LoRA i QLoRA, służące do wydajnego dostosowywania modeli.

**Czego się nauczysz:**
- Kompleksowy przegląd metod dostrajania i ich zastosowań
- Różne rodzaje dostrajania: pełne dostrajanie, dostrajanie efektywne parametrowo (PEFT), a także podejścia dostosowane do konkretnych zadań
- Praktyczne wdrażanie z użyciem Microsoft Olive wraz z przykładami
- Zaawansowane techniki, w tym trenowanie z wieloma adapterami i optymalizacja hiperparametrów
- Najlepsze praktyki przygotowywania danych, konfiguracji treningu i zarządzania zasobami
- Typowe wyzwania i sprawdzone rozwiązania wspierające powodzenie projektów dostrajania

**Najważniejszy wniosek:** Dostrajanie za pomocą narzędzi takich jak Microsoft Olive pozwala organizacjom wydajnie dostosowywać wstępnie wytrenowane modele do konkretnych potrzeb, optymalizując je pod kątem wydajności i ograniczeń zasobów. Dzięki temu najnowocześniejsza AI staje się dostępna w różnorodnych zastosowaniach.

---

## [Sekcja 4: Wdrażanie — implementacja modeli gotowych do użycia w środowisku produkcyjnym](./04.SLMOps.Deployment.md)

**Wdrażanie dostrojonych modeli w środowisku produkcyjnym za pomocą Foundry Local**

Ostatni rozdział skupia się na kluczowym etapie wdrażania i omawia konwersję modeli, kwantyzację oraz konfigurację środowiska produkcyjnego. Dowiesz się, jak wdrażać dostrojone, skwantyzowane modele za pomocą Foundry Local, aby uzyskać optymalną wydajność i wykorzystanie zasobów.

**Czego się nauczysz:**
- Kompletna konfiguracja środowiska i procedury instalacji narzędzi
- Techniki konwersji i kwantyzacji modeli dla różnych scenariuszy wdrażania
- Konfiguracja wdrażania w Foundry Local z optymalizacjami dostosowanymi do konkretnych modeli
- Metody testowania wydajności i weryfikacji jakości
- Rozwiązywanie typowych problemów z wdrażaniem i strategie optymalizacji
- Najlepsze praktyki monitorowania i utrzymania środowiska produkcyjnego

**Najważniejszy wniosek:** Prawidłowa konfiguracja wdrożenia z zastosowaniem technik kwantyzacji może zmniejszyć rozmiar modelu nawet o 75%, zachowując jego akceptowalną jakość. Umożliwia to wydajne wdrażanie w środowisku produkcyjnym na różnych konfiguracjach sprzętowych.

---

## Pierwsze kroki

Ten przewodnik przeprowadzi Cię przez cały proces wdrażania SLMOps — od poznania podstawowych pojęć po wdrażanie rozwiązań gotowych do użycia w środowisku produkcyjnym. Każdy rozdział rozwija zagadnienia omówione w poprzednim, zapewniając zarówno wiedzę teoretyczną, jak i praktyczne umiejętności wdrożeniowe.

Niezależnie od tego, czy jesteś analitykiem danych chcącym zoptymalizować wdrażanie modeli, inżynierem DevOps wdrażającym operacje AI, czy liderem technicznym oceniającym SLMOps dla swojej organizacji, ten kompleksowy przewodnik dostarczy Ci wiedzy i narzędzi potrzebnych do skutecznego wdrożenia operacji związanych z małymi modelami językowymi.

**Chcesz zacząć?** Zacznij od rozdziału 1, aby poznać podstawowe zasady SLMOps i zbudować fundament pod zaawansowane techniki wdrożeniowe omawiane w kolejnych rozdziałach.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->