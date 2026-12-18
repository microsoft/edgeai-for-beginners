# Wprowadzenie do Edge AI dla początkujących

![Wprowadzenie do Edge AI](../../translated_images/pl/cover.eb18d1b9605d754b.webp)

Witaj na początku swojej przygody z **sztuczną inteligencją brzegową** – rewolucyjnym podejściem, które przenosi możliwości AI bezpośrednio tam, gdzie powstają dane i trzeba podejmować decyzje. To wprowadzenie stworzy podstawy do zrozumienia, dlaczego Edge AI to przyszłość inteligentnych systemów komputerowych i jak opanować jego wdrażanie.

## Czym jest Edge AI?

Edge AI stanowi zasadnicze przejście od tradycyjnego przetwarzania AI w chmurze do **lokalnej inteligencji działającej na urządzeniu**. Zamiast wysyłać dane do odległych serwerów, Edge AI przetwarza informacje bezpośrednio na urządzeniach brzegowych — smartfonach, czujnikach IoT, urządzeniach przemysłowych, pojazdach autonomicznych i systemach wbudowanych.

### Paradygmat Edge AI

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Gdy aplikacja wykonuje wnioskowanie lokalnie zamiast korzystać z usługi w chmurze, może uniknąć przesyłania danych tam i z powrotem przez sieć:
- **Niższe opóźnienie** gdy model i wymagane dane są dostępne lokalnie; rzeczywisty czas reakcji zależy od urządzenia i obciążenia
- **Większa kontrola nad danymi** ponieważ aplikacja może przetwarzać je lokalnie zamiast wysyłać do usługi w chmurze
- **Działanie offline** gdy aplikacja, model i jego zależności nie wymagają połączenia z siecią
- **Mniejszy transfer danych** i potencjalnie mniejsze wykorzystanie mocy obliczeniowej chmury, z uwzględnieniem kosztów lokalnego sprzętu, energii i konserwacji

## Dlaczego Edge AI jest dziś tak ważne

### Idealne połączenie innowacji

Zbiegły się trzy trendy technologiczne, dzięki którym Edge AI stało się nie tylko możliwe, ale wręcz niezbędne:

1. **Rewolucja sprzętowa**: Nowoczesne układy scalone (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) oferują teraz akcelerację AI w kompaktowych i energooszczędnych pakietach
2. **Optymalizacja modeli**: Małe modele językowe (SLM-y) mogą zmniejszyć wymagania wdrożeniowe, ale jakość i zużycie zasobów zależą od modelu, zadania, sprzętu i metody optymalizacji
3. **Rzeczywiste zapotrzebowanie**: Branże potrzebują natychmiastowej, prywatnej i niezawodnej AI, której nie zapewniają rozwiązania chmurowe

### Kluczowe czynniki biznesowe

**Prywatność i zgodność z przepisami**
- Ochrona informacji o pacjentach i przestrzeganie wymogów mających zastosowanie do organizacji i wdrożenia
- Finanse: Stosowanie wymogów dotyczących zarządzania danymi i ich lokalizacji podczas przetwarzania transakcji
- Produkcja: Ochrona danych operacyjnych i zastrzeżonych przed nieuprawnionym dostępem

**Wymagania dotyczące wydajności**
- Pojazdy autonomiczne: Decyzje kluczowe dla życia podejmowane w milisekundach
- Automatyka przemysłowa: Kontrola jakości i monitorowanie bezpieczeństwa w czasie rzeczywistym
- Gry i AR/VR: Wciągające doświadczenia nie mogą mieć odczuwalnych opóźnień

**Efektywność ekonomiczna**
- Telekomunikacja: Lokalne przetwarzanie milionów odczytów z czujników IoT
- Handel detaliczny: Analityka w sklepie bez ogromnych kosztów przepustowości
- Inteligentne miasta: Rozproszona inteligencja obejmująca tysiące urządzeń

## Branże, które zmienia Edge AI

### 🏭 **Produkcja i Przemysł 4.0**
- **Konserwacja predykcyjna**: Modele AI działające na urządzeniach przemysłowych przewidują awarie, zanim do nich dojdzie
- **Kontrola jakości**: Wykrywanie wad na liniach produkcyjnych w czasie rzeczywistym
- **Monitorowanie bezpieczeństwa**: Natychmiastowe wykrywanie zagrożeń i reagowanie na nie
- **Łańcuch dostaw**: Inteligentne zarządzanie zapasami w każdym punkcie

**Przykładowe zastosowanie**: Model lokalny może analizować dane z czujników urządzeń i wskazywać warunki, które powinien zbadać zespół konserwacyjny.

### 🏥 **Ochrona zdrowia i urządzenia medyczne**
- **Obrazowanie diagnostyczne**: Analiza zdjęć rentgenowskich i MRI wspomagana przez AI w miejscu udzielania świadczeń
- **Monitorowanie pacjentów**: Ciągła ocena stanu zdrowia za pomocą urządzeń noszonych
- **Wsparcie chirurgiczne**: Wskazówki w czasie rzeczywistym podczas zabiegów
- **Odkrywanie leków**: Lokalne przetwarzanie symulacji molekularnych

**Przykładowe zastosowanie**: W ramach procesu obrazowania można uruchomić model w pobliżu urządzenia, aby pomógł ustalić priorytet obrazów do oceny klinicznej. Każde zastosowanie kliniczne wymaga odpowiedniej walidacji i nadzoru.

### 🚗 **Systemy autonomiczne i transport**
- **Pojazdy autonomiczne**: Podejmowanie decyzji dotyczących nawigacji i bezpieczeństwa w ułamku sekundy
- **Zarządzanie ruchem**: Inteligentne sterowanie ruchem na skrzyżowaniach i optymalizacja jego przepływu
- **Zarządzanie flotą**: Optymalizacja tras i monitorowanie stanu pojazdów w czasie rzeczywistym
- **Logistyka**: Autonomiczne roboty magazynowe i systemy dostawcze

**Przykładowe zastosowanie**: Pojazd może lokalnie przetwarzać dane z czujników, aby wspierać nawigację i funkcje wspomagania kierowcy. Systemy krytyczne dla bezpieczeństwa wymagają rygorystycznej walidacji.

### 🏙️ **Inteligentne miasta i infrastruktura**
- **Bezpieczeństwo publiczne**: Wykrywanie zagrożeń i reagowanie kryzysowe w czasie rzeczywistym
- **Zarządzanie energią**: Optymalizacja inteligentnych sieci i integracja energii odnawialnej
- **Monitorowanie środowiska**: Jakość powietrza, zanieczyszczenie hałasem i monitorowanie klimatu
- **Planowanie urbanistyczne**: Analiza przepływu ruchu i optymalizacja infrastruktury

**Przykładowe zastosowanie**: System zarządzania ruchem może lokalnie przetwarzać dane z kamer lub czujników i udostępniać tylko informacje potrzebne do zarządzania ruchem.

### 📱 **Technologie konsumenckie i urządzenia mobilne**
- **AI w smartfonach**: Lepsze zdjęcia, asystenci głosowi i personalizacja
- **Inteligentne domy**: Inteligentna automatyka i systemy bezpieczeństwa
- **Urządzenia noszone**: Monitorowanie zdrowia i optymalizacja sprawności fizycznej
- **Gry**: Ulepszanie grafiki i optymalizacja rozgrywki w czasie rzeczywistym

**Przykładowe zastosowanie**: Telefony i komputery mogą lokalnie uruchamiać modele obrazu i języka, obsługując takie funkcje jak poprawa jakości zdjęć czy tłumaczenie.

## Małe modele językowe: silnik Edge AI

### Czym są małe modele językowe (SLM-y)?

Małe modele językowe (SLM-y) to modele językowe zaprojektowane lub dostosowane tak, by zużywały mniej zasobów niż wiele dużych modeli językowych. Ich rozmiary i możliwości różnią się w zależności od modelu:

- **Phi-4**: Model z rodziny o 14 mld parametrów, przeznaczony do zadań związanych z rozumowaniem i językiem
- **Gemma 3**: Rodzina modeli Google, obejmująca warianty o różnych rozmiarach i możliwościach
- **Mistral**: Rodzina modeli językowych; sprawdź licencję i wymagania wdrożeniowe wybranego modelu
- **Qwen**: Wielojęzyczna rodzina modeli o możliwościach i licencjach zależnych od wersji

### Zalety SLM-ów

| Cecha | Duże modele językowe | Małe modele językowe |
|------------|----------------------|----------------------|
| **Rozmiar** | Często duży, ale różni się w zależności od modelu | Często mniejszy, ale różni się w zależności od modelu |
| **Pamięć** | Zależy od modelu, kontekstu i konfiguracji obsługi | Zależy od modelu, kwantyzacji, kontekstu i środowiska uruchomieniowego |
| **Szybkość wnioskowania** | Należy ją zmierzyć dla danego modelu i obciążenia | Należy ją zmierzyć na docelowym urządzeniu i dla docelowego obciążenia |
| **Wdrożenie** | Zazwyczaj hostowane na serwerach | Mogą działać na komputerach, telefonach lub urządzeniach wbudowanych spełniających ich wymagania |
| **Koszt** | Może obejmować bieżące koszty hostingu i użytkowania | Pozwala uniknąć części kosztów wnioskowania w chmurze, ale nadal wymaga lokalnego sprzętu i energii |
| **Prywatność** | Sposób przetwarzania danych zależy od usługi i konfiguracji | Przetwarzanie lokalne może utrzymywać dane na urządzeniu, jeśli aplikacja jest odpowiednio skonfigurowana |

### Weryfikacja rzeczywistej wydajności

SLM-y mogą wykonywać użyteczne zadania na sprzęcie o ograniczonych zasobach, ale nie istnieje jedna miara wydajności odpowiednia dla wszystkich modeli i zadań. Porównuj kandydatów na reprezentatywnych promptach i mierz opóźnienie, jakość oraz zużycie zasobów na sprzęcie, na którym planujesz wdrożenie.

W zależności od modelu i środowiska uruchomieniowego aplikacje SLM mogą obsługiwać konwersacje, pomoc w programowaniu, tłumaczenie i streszczanie dokumentów.

## Cele edukacyjne

Po ukończeniu kursu Edge AI dla początkujących będziesz potrafić:

### 🎯 **Podstawowa wiedza**
- Zrozumieć techniczne i biznesowe czynniki sprzyjające wdrażaniu Edge AI
- Porównywać architektury AI brzegowej i chmurowej oraz odpowiednie dla nich zastosowania
- Rozpoznawać cechy i możliwości różnych rodzin SLM-ów
- Analizować wymagania sprzętowe dotyczące wdrażania Edge AI

### 🛠️ **Umiejętności techniczne**
- Wdrażać SLM-y na różnych platformach (Windows, urządzenia mobilne, systemy wbudowane, rozwiązania hybrydowe chmura–brzeg)
- Optymalizować modele pod kątem ograniczeń urządzeń brzegowych za pomocą kwantyzacji, przycinania i kompresji
- Tworzyć gotowe do wdrożenia aplikacje Edge AI z monitorowaniem i skalowaniem
- Budować systemy wieloagentowe i rozwiązania oparte na wywoływaniu funkcji dla złożonych przepływów pracy

### 🏗️ **Wdrożenie praktyczne**
- Tworzyć aplikacje czatowe z lokalnym przełączaniem modeli i zarządzaniem konwersacjami
- Tworzyć systemy RAG (generowania wspomaganego wyszukiwaniem) z lokalnym przetwarzaniem dokumentów
- Budować routery modeli, które inteligentnie wybierają spośród wyspecjalizowanych modeli AI
- Projektować struktury API obejmujące przesyłanie strumieniowe, monitorowanie kondycji i obsługę błędów

### 🚀 **Wdrożenie produkcyjne**
- Tworzyć potoki SLMOps do wersjonowania, testowania i wdrażania modeli
- Stosować najlepsze praktyki bezpieczeństwa w aplikacjach Edge AI
- Projektować skalowalne architektury równoważące przetwarzanie brzegowe i chmurowe
- Tworzyć strategie monitorowania i konserwacji produkcyjnych systemów Edge AI

## Efekty nauki

Po ukończeniu kursu będziesz przygotowany do:

### **Biegłość techniczna**
✅ **Wdrażania gotowych do produkcji rozwiązań Edge AI** na platformach Windows, mobilnych i wbudowanych  
✅ **Oceny optymalizacji modeli pod kątem ograniczeń urządzeń brzegowych**, w tym jej wpływu na rozmiar, opóźnienie i jakość wykonywania zadań
✅ **Budowania inteligentnych systemów agentowych** z wywoływaniem funkcji i orkiestracją wielu modeli  
✅ **Tworzenia skalowalnych architektur hybrydowych brzeg–chmura** na potrzeby aplikacji korporacyjnych

### **Zastosowania branżowe**
✅ **Projektowania rozwiązań dla przemysłu** do konserwacji predykcyjnej i kontroli jakości  
✅ **Tworzenia aplikacji dla ochrony zdrowia** z przetwarzaniem danych pacjentów zgodnym z wymogami prywatności  
✅ **Budowania systemów motoryzacyjnych** do podejmowania decyzji w czasie rzeczywistym i zapewniania bezpieczeństwa  
✅ **Tworzenia infrastruktury inteligentnych miast** do monitorowania ruchu, bezpieczeństwa i środowiska

### **Rozwój kariery**
✅ **Architekt rozwiązań Edge AI**: Projektowanie kompleksowych strategii Edge AI  
✅ **Inżynier uczenia maszynowego (Specjalizacja Edge AI)**: Optymalizowanie i wdrażanie modeli w środowiskach brzegowych  
✅ **Programista AI dla IoT**: Tworzenie inteligentnych systemów IoT z lokalnym przetwarzaniem  
✅ **Programista AI dla urządzeń mobilnych**: Tworzenie aplikacji mobilnych opartych na AI z lokalnym wnioskowaniem

## Struktura kursu

Kurs opiera się na **stopniowym rozwijaniu biegłości**:

### **Etap 1: Podstawy** (Moduły 01–02)
Zbuduj podstawy pojęciowe i poznaj rodziny modeli

### **Etap 2: Wdrożenie** (Moduły 03–04) 
Opanuj techniki wdrażania i optymalizacji

### **Etap 3: Produkcja** (Moduły 05–06)
Poznaj SLMOps i zaawansowane struktury agentowe

### **Etap 4: Specjalizacja** (Moduły 07–08)
Wdrożenia specyficzne dla platform i kompleksowe przykłady

## Kryteria sukcesu

Śledź swoje postępy, korzystając z następujących konkretnych rezultatów:

- **Projekty do portfolio**: Ukończ i udokumentuj co najmniej jedną przykładową aplikację
- **Testy wydajności**: Zmierz opóźnienie modelu i zużycie zasobów na wybranym urządzeniu brzegowym
- **Docelowe platformy wdrożeniowe**: Aplikacje działające na platformach Windows, mobilnych i wbudowanych
- **Gotowość do wdrożeń w przedsiębiorstwie**: Rozwiązania obejmujące monitorowanie, skalowanie i mechanizmy bezpieczeństwa

## Pierwsze kroki

Chcesz lepiej zrozumieć wdrażanie AI? Twoja przygoda zaczyna się od **[Moduł 01: Podstawy Edge AI](./Module01/README.md)**, w którym poznasz techniczne podstawy umożliwiające działanie Edge AI oraz przeanalizujesz rzeczywiste przykłady zastosowań czołowych firm z branży.

**Następny krok**: [📚 Moduł 01 - Podstawy Edge AI →](./Module01/README.md)

---

**Przyszłość AI jest lokalna, natychmiastowa i prywatna. Opanuj Edge AI, aby tworzyć nową generację inteligentnych aplikacji.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->