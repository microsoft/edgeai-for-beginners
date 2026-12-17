# Rozdział 04: Konwersja formatów modeli i kwantyzacja — przegląd rozdziału

Pojawienie się EdgeAI sprawiło, że konwersja formatów modeli i kwantyzacja stały się niezbędnymi technologiami wdrażania zaawansowanych funkcji uczenia maszynowego na urządzeniach o ograniczonych zasobach. Ten obszerny rozdział zawiera kompletny przewodnik po rozumieniu, implementowaniu i optymalizowaniu modeli na potrzeby wdrożeń brzegowych.

## 📚 Struktura rozdziału i ścieżka nauki

Rozdział ten składa się z siedmiu kolejnych sekcji, z których każda rozwija zagadnienia omówione w poprzedniej, zapewniając kompleksowe zrozumienie optymalizacji modeli na potrzeby przetwarzania brzegowego:

---

## [Sekcja 1: Podstawy konwersji formatów modeli i kwantyzacji](./01.Introduce.md)

### 🎯 Przegląd
Ta sekcja wprowadzająca przedstawia podstawy teoretyczne optymalizacji modeli w środowiskach przetwarzania brzegowego. Omawia zakresy kwantyzacji od precyzji 1-bitowej do 8-bitowej oraz kluczowe strategie konwersji formatów.

**Kluczowe zagadnienia:**
- Klasyfikacja poziomów precyzji (ultraniska, niska, średnia precyzja)
- Zalety formatów GGUF i ONNX oraz ich zastosowania
- Korzyści z kwantyzacji w zakresie efektywności operacyjnej i elastyczności wdrażania
- Testy wydajności i porównania zapotrzebowania na pamięć

**Efekty nauki:**
- Zrozumienie zakresów i klasyfikacji kwantyzacji
- Rozpoznawanie odpowiednich technik konwersji formatów
- Poznanie zaawansowanych strategii optymalizacji na potrzeby wdrożeń brzegowych

---

## [Sekcja 2: Przewodnik po implementacji Llama.cpp](./02.Llamacpp.md)

### 🎯 Przegląd
Kompleksowy samouczek dotyczący implementacji Llama.cpp, wydajnego środowiska C++, które umożliwia wnioskowanie z użyciem dużych modeli językowych przy minimalnej konfiguracji na różnych konfiguracjach sprzętowych.

**Kluczowe zagadnienia:**
- Instalacja w systemach Windows, macOS i Linux
- Konwersja do formatu GGUF i różne poziomy kwantyzacji (Q2_K do Q8_0)
- Akceleracja sprzętowa z użyciem CUDA, Metal, OpenCL i Vulkan
- Integracja z Pythonem i strategie wdrażania produkcyjnego

**Efekty nauki:**
- Opanowanie instalacji międzyplatformowej i kompilowania ze źródeł
- Implementowanie technik kwantyzacji i optymalizacji modeli
- Wdrażanie modeli w trybie serwera z integracją REST API

---

## [Sekcja 3: Pakiet optymalizacyjny Microsoft Olive](./03.MicrosoftOlive.md)

### 🎯 Przegląd
Omówienie Microsoft Olive — uwzględniającego sprzęt zestawu narzędzi do optymalizacji modeli, który zawiera ponad 40 wbudowanych komponentów optymalizacyjnych i został zaprojektowany z myślą o wdrażaniu modeli klasy enterprise na różnych platformach sprzętowych.

**Kluczowe zagadnienia:**
- Funkcje automatycznej optymalizacji z kwantyzacją dynamiczną i statyczną
- Inteligentna optymalizacja uwzględniająca sprzęt na potrzeby wdrożeń na CPU, GPU i NPU
- Obsługa popularnych modeli (Llama, Phi, Qwen, Gemma) od razu po instalacji
- Integracja dla przedsiębiorstw z Azure ML i produkcyjnymi procesami roboczymi

**Efekty nauki:**
- Wykorzystywanie automatycznej optymalizacji dla różnych architektur modeli
- Implementowanie strategii wdrażania międzyplatformowego
- Tworzenie gotowych do wdrożeń enterprise potoków optymalizacyjnych

---

## [Sekcja 4: Pakiet optymalizacyjny OpenVINO Toolkit](./04.openvino.md)

### 🎯 Przegląd
Kompleksowe omówienie zestawu narzędzi OpenVINO firmy Intel — platformy open source do wdrażania wydajnych rozwiązań AI w chmurze, środowiskach lokalnych i brzegowych, oferującej zaawansowane możliwości Neural Network Compression Framework (NNCF) .

**Kluczowe zagadnienia:**
- Wdrażanie międzyplatformowe z akceleracją sprzętową (CPU, GPU, VPU, akceleratory AI)
- Neural Network Compression Framework (NNCF) na potrzeby zaawansowanej kwantyzacji i przycinania
- OpenVINO GenAI do optymalizacji i wdrażania dużych modeli językowych
- Funkcje serwera modeli klasy enterprise i skalowalne strategie wdrażania

**Efekty nauki:**
- Opanowanie procesów konwersji i optymalizacji modeli w OpenVINO
- Implementowanie zaawansowanych technik kwantyzacji za pomocą NNCF
- Wdrażanie zoptymalizowanych modeli na różnych platformach sprzętowych za pomocą Model Server

---

## [Sekcja 5: Dogłębne omówienie platformy Apple MLX](./05.AppleMLX.md)

### 🎯 Przegląd
Kompleksowe omówienie Apple MLX — przełomowej platformy zaprojektowanej specjalnie z myślą o wydajnym uczeniu maszynowym na układach Apple Silicon, ze szczególnym uwzględnieniem możliwości dużych modeli językowych i wdrożeń lokalnych.

**Kluczowe zagadnienia:**
- Zalety architektury zunifikowanej pamięci i Metal Performance Shaders
- Obsługa modeli LLaMA, Mistral, Phi-3, Qwen i Code Llama
- Dostrajanie LoRA na potrzeby wydajnego dostosowywania modeli
- Integracja z Hugging Face i obsługa kwantyzacji (4-bitowa i 8-bitowa)

**Efekty nauki:**
- Opanowanie optymalizacji pod kątem Apple Silicon na potrzeby wdrażania LLM
- Implementowanie technik dostrajania i dostosowywania modeli
- Tworzenie aplikacji AI dla przedsiębiorstw z lepszą ochroną prywatności

---

## [Sekcja 6: Synteza procesu tworzenia Edge AI](./06.workflow-synthesis.md)

### 🎯 Przegląd
Kompleksowa synteza wszystkich platform optymalizacyjnych w jednolite procesy robocze, macierze decyzyjne i najlepsze praktyki dotyczące gotowych do wdrożeń produkcyjnych rozwiązań Edge AI na różnych platformach i w różnych zastosowaniach, w tym w środowiskach mobilnych, desktopowych i chmurowych.

**Kluczowe zagadnienia:**
- Jednolita architektura procesów roboczych integrująca wiele platform optymalizacyjnych
- Drzewa decyzyjne wyboru platformy i analiza kompromisów wydajnościowych
- Weryfikacja gotowości do wdrożenia produkcyjnego i kompleksowe strategie wdrażania
- Strategie zapewniające aktualność rozwiązań wobec nowych platform sprzętowych i architektur modeli

**Efekty nauki:**
- Opanowanie systematycznego wyboru platformy na podstawie wymagań i ograniczeń
- Implementowanie potoków Edge AI klasy produkcyjnej z kompleksowym monitorowaniem
- Projektowanie elastycznych procesów roboczych, które rozwijają się wraz z nowymi technologiami i wymaganiami

---

## [Sekcja 7: Pakiet optymalizacyjny Qualcomm QNN](./07.QualcommQNN.md)

### 🎯 Przegląd
Kompleksowe omówienie Qualcomm QNN (Qualcomm Neural Network), zunifikowanej platformy wnioskowania AI zaprojektowanej do wykorzystania heterogenicznej architektury obliczeniowej Qualcomm, obejmującej NPU Hexagon, GPU Adreno i CPU Kryo, w celu uzyskania maksymalnej wydajności i efektywności energetycznej na urządzeniach mobilnych i brzegowych.

**Kluczowe zagadnienia:**
- Obliczenia heterogeniczne z zunifikowanym dostępem do NPU, GPU i CPU
- Optymalizacja uwzględniająca sprzęt dla platform Snapdragon z inteligentnym rozdzielaniem obciążenia
- Zaawansowane techniki kwantyzacji (INT8, INT16, mieszana precyzja) na potrzeby wdrożeń mobilnych
- Energooszczędne wnioskowanie zoptymalizowane pod kątem urządzeń zasilanych baterią i aplikacji czasu rzeczywistego

**Efekty nauki:**
- Opanowanie akceleracji sprzętowej Qualcomm na potrzeby wdrażania AI na urządzeniach mobilnych
- Implementowanie energooszczędnych strategii optymalizacji na potrzeby przetwarzania brzegowego
- Wdrażanie gotowych do produkcji modeli w całym ekosystemie Qualcomm z optymalną wydajnością

---

## 🎯 Efekty nauki w ramach rozdziału

Po ukończeniu tego obszernego rozdziału czytelnicy osiągną następujące cele:

### **Biegłość techniczna**
- Dogłębne zrozumienie zakresów kwantyzacji i ich praktycznych zastosowań
- Praktyczne doświadczenie z wieloma platformami optymalizacyjnymi
- Umiejętności wdrażania produkcyjnego w środowiskach przetwarzania brzegowego

### **Zrozumienie strategiczne**
- Umiejętność doboru optymalizacji uwzględniającej sprzęt
- Świadome podejmowanie decyzji dotyczących kompromisów wydajnościowych
- Strategie wdrażania i monitorowania gotowe do zastosowań enterprise

### **Testy wydajności**

| Platforma | Kwantyzacja | Użycie pamięci | Przyspieszenie | Zastosowanie |
|-----------|-------------|--------------|-------------------|----------|
| Llama.cpp | Q4_K_M | ~4 GB | 2–3x | Wdrażanie międzyplatformowe |
| Olive | INT4 | redukcja o 60–75% | 2–6x | Procesy robocze dla przedsiębiorstw |
| OpenVINO | INT8/INT4 | redukcja o 50–75% | 2–5x | Optymalizacja pod kątem sprzętu Intel |
| QNN | INT8/INT4 | redukcja o 50–80% | 5–15x | Urządzenia mobilne Qualcomm/urządzenia brzegowe |
| MLX | 4-bitowa | ~4 GB | 2–4x | Optymalizacja pod kątem Apple Silicon |

## 🚀 Kolejne kroki i zaawansowane zastosowania

- [Laboratorium opcjonalne: uruchamianie skwantyzowanych modeli językowych na NXP FRDM-i.MX95](./examples/frdm-imx95/README.md)
  Uruchom skwantyzowany model GGUF na procesorze ARM64 za pomocą llama.cpp i wykonaj
  osobny test porównawczy ONNX z ustawieniami procesora CPU i dostawcy Neutron.

Ten rozdział stanowi kompletną podstawę do:
- Tworzenia modeli niestandardowych dla określonych dziedzin
- Prowadzenia badań nad optymalizacją brzegowej sztucznej inteligencji
- Tworzenia komercyjnych aplikacji AI
- Wdrażania brzegowej sztucznej inteligencji w przedsiębiorstwach na dużą skalę

Wiedza z tych siedmiu sekcji zapewnia kompleksowy zestaw narzędzi, który pozwala poruszać się po szybko zmieniającym się obszarze optymalizacji i wdrażania modeli brzegowej sztucznej inteligencji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->