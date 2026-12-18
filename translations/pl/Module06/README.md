# Rozdział 06: Agentowe systemy SLM — kompleksowy przegląd

W tym rozdziale przedstawiono agentów AI i małe modele językowe (SLM) w ramach trzech lekcji: koncepcje agentów i udokumentowana integracja lokalna, wywoływanie funkcji oraz protokół Model Context Protocol (MCP). Przykłady odróżniają wykonywalny kod w języku Python od porównań koncepcyjnych, dzięki czemu możesz sprawdzić każde API w jego aktualnej dokumentacji.

## [Sekcja 1: Podstawy agentów AI i małych modeli językowych](./01.IntroduceAgent.md)

Pierwsza sekcja wprowadza koncepcje agentów, małe modele i kompromisy związane z wdrażaniem na urządzeniach brzegowych. Zawiera jeden udokumentowany przykład w języku Python, wykorzystujący Microsoft Agent Framework z Foundry Local. Porównania z innymi środowiskami uruchomieniowymi mają charakter koncepcyjny i nie stanowią instrukcji instalacji ani zweryfikowanych przykładów API.

### Omawiane kluczowe pojęcia:
- **Koncepcje agentów**: Jak modele, narzędzia i aplikacje współpracują ze sobą
- **Podstawy SLM**: Jak rozmiar i możliwości lokalnego modelu wpływają na wymagania dotyczące urządzenia
- **Kompromisy związane z wdrażaniem na urządzeniach brzegowych**: Kwestie dotyczące formatów modeli, sprzętu i lokalnego wnioskowania
- **Udokumentowana integracja**: Przykład w języku Python pokazujący, jak połączyć agenta z Foundry Local

Lekcja omawia inne podejścia do środowisk uruchomieniowych na poziomie koncepcyjnym. Nie twierdzi, że samo lokalne przetwarzanie zapewnia prywatność, bezpieczeństwo lub działanie w trybie offline.

## [Sekcja 2: Wywoływanie funkcji w małych modelach językowych](./02.FunctionCalling.md)

Druga sekcja szczegółowo omawia **możliwości wywoływania funkcji**, — mechanizm, który przekształca statyczne modele językowe w dynamicznych agentów AI zdolnych do interakcji ze światem rzeczywistym. Ta szczegółowa analiza techniczna obejmuje cały przepływ pracy — od wykrywania intencji po integrację odpowiedzi.

### Główne obszary implementacji:
- **Systematyczny przepływ pracy**: Szczegółowe omówienie integracji narzędzi, definiowania funkcji, wykrywania intencji, generowania danych wyjściowych JSON i zewnętrznego wykonywania
- **Integracja z Foundry Local**: Przykład w języku Python wykorzystujący aktualny SDK i zgodny z OpenAI format żądania wywołania narzędzia
- **Wzorce koncepcyjne**: Przykłady narzędzi niestandardowych, wieloetapowych przepływów pracy i walidacji po stronie aplikacji
- **Zagadnienia dotyczące środowiska produkcyjnego**: Ograniczanie liczby żądań, rejestrowanie audytowe, środki bezpieczeństwa i strategie optymalizacji wydajności

Lekcja odróżnia wykonywalny przykład z Foundry Local od koncepcyjnych integracji lub integracji hostowanych zewnętrznie, które wymagają własnej, aktualnej konfiguracji pakietu i usługi.

## [Sekcja 3: Model Context Protocol (MCP) — integracja](./03.IntroduceMCP.md)

Ostatnia sekcja przedstawia **Model Context Protocol (MCP)**, — otwarty standard łączenia aplikacji AI z narzędziami i danymi. W przykładach wykorzystano oficjalny SDK dla języka Python `mcp` w wersji 2.3.0 oraz omówiono transport stdio i aktualny transport Streamable HTTP.

### Najważniejsze zagadnienia integracji:
- **Architektura protokołu**: Hosty, klienci, serwery oraz udostępniane przez nie narzędzia, zasoby i prompty
- **Aktualny przepływ protokołu**: Metadane wykrywania, bezstanowe żądania HTTP POST i odpowiedzi powiązane z konkretnymi żądaniami
- **Transporty**: stdio dla lokalnych podprocesów i Streamable HTTP dla dostępu sieciowego; dawny strumień GET jest przestarzały
- **Bezpieczeństwo**: Walidacja Origin, lokalne nasłuchiwanie, uwierzytelnianie, niezaufane dane wyjściowe narzędzi i izolacja w piaskownicy

MCP jest niezależny od rozmiaru modelu i dostawcy. Połączenie z serwerem nie sprawia automatycznie, że jego narzędzia są bezpieczne; aplikacja hosta musi walidować wyniki i kontrolować uprawnienia.

## Znaczenie strategiczne

Te trzy sekcje prowadzą od podstaw agentów, przez wywoływanie funkcji, po współdziałanie za pośrednictwem MCP:

- **Wybór modelu** pozwala zrównoważyć jakość realizacji zadań z ograniczeniami urządzenia
- **Narzędzia kontrolowane przez aplikację** mogą rozszerzać możliwości modelu
- **MCP** zapewnia wspólny protokół łączenia klientów i serwerów
- **Kontrola bezpieczeństwa** pozostaje obowiązkiem aplikacji i serwera

W lekcjach wykorzystano udokumentowaną integrację lokalną, gdy była dostępna, a niezweryfikowane wzorce kodu wyraźnie oznaczono jako koncepcyjne. Przed dostosowaniem przykładów do aplikacji sprawdź wersje pakietów, możliwości modelu i jego zachowanie pod względem bezpieczeństwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->