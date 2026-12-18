# EdgeAI dla początkujących 


![Obraz okładki kursu](../../translated_images/pl/cover.eb18d1b9605d754b.webp)

[![Współtwórcy GitHub](https://img.shields.io/github/contributors/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/graphs/contributors)
[![Zgłoszenia GitHub](https://img.shields.io/github/issues/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/issues)
[![Pull requesty GitHub](https://img.shields.io/github/issues-pr/microsoft/edgeai-for-beginners.svg)](https://GitHub.com/microsoft/edgeai-for-beginners/pulls)
[![Zapraszamy do przesyłania PR-ów](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)

[![Forki GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Wykonaj poniższe kroki, aby rozpocząć korzystanie z tych zasobów:

1. **Utwórz fork repozytorium**: Kliknij [![Forki GitHub](https://img.shields.io/github/forks/microsoft/edgeai-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/edgeai-for-beginners/fork)
2. **Sklonuj repozytorium**:   `git clone https://github.com/microsoft/edgeai-for-beginners.git`
3. [**Dołącz do Discorda Azure AI Foundry i poznaj ekspertów oraz innych programistów**](https://discord.com/invite/ByRwuEEgH4)


### 🌐 Obsługa wielu języków

#### Tłumaczenia utrzymywane za pomocą [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bułgarski](../bg/README.md) | [Birmański (Mjanma)](../my/README.md) | [Chiński (Uproszczony)](../zh-CN/README.md) | [Chiński (Tradycyjny, Hongkong)](../zh-HK/README.md) | [Chiński (Tradycyjny, Makau)](../zh-MO/README.md) | [Chiński (Tradycyjny, Tajwan)](../zh-TW/README.md) | [Chorwacki](../hr/README.md) | [Czeski](../cs/README.md) | [Duński](../da/README.md) | [Niderlandzki](../nl/README.md) | [Estoński](../et/README.md) | [Fiński](../fi/README.md) | [Francuski](../fr/README.md) | [Niemiecki](../de/README.md) | [Grecki](../el/README.md) | [Hebrajski](../he/README.md) | [Hindi](../hi/README.md) | [Węgierski](../hu/README.md) | [Indonezyjski](../id/README.md) | [Włoski](../it/README.md) | [Japoński](../ja/README.md) | [Kannada](../kn/README.md) | [Khmerski](../km/README.md) | [Koreański](../ko/README.md) | [Litewski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigeryjski pidżyn](../pcm/README.md) | [Norweski](../no/README.md) | [Perski (Farsi)](../fa/README.md) | [Polski](./README.md) | [Portugalski (Brazylia)](../pt-BR/README.md) | [Portugalski (Portugalia)](../pt-PT/README.md) | [Pendżabski (Gurmukhi)](../pa/README.md) | [Rumuński](../ro/README.md) | [Rosyjski](../ru/README.md) | [Serbski (Cyrylica)](../sr/README.md) | [Słowacki](../sk/README.md) | [Słoweński](../sl/README.md) | [Hiszpański](../es/README.md) | [Suahili](../sw/README.md) | [Szwedzki](../sv/README.md) | [Tagalski (Filipiński)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajski](../th/README.md) | [Turecki](../tr/README.md) | [Ukraiński](../uk/README.md) | [Urdu](../ur/README.md) | [Wietnamski](../vi/README.md)

> **Wolisz sklonować repozytorium lokalnie??**
>
> To repozytorium zawiera tłumaczenia na ponad 50 języków, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować repozytorium bez tłumaczeń, użyj rzadkiego pobierania (sparse checkout):
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/edgeai-for-beginners.git
> cd edgeai-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dzięki temu pobierzesz wszystko, czego potrzebujesz, aby ukończyć kurs, znacznie szybciej.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Jeśli chcesz skorzystać z dodatkowych tłumaczeń, obsługiwane języki są wymienione [tutaj](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md)**
## Wprowadzenie

Witamy w kursie **EdgeAI dla początkujących** – kompleksowej podróży po transformacyjnym świecie sztucznej inteligencji brzegowej. Kurs ten łączy potężne możliwości AI z praktycznym wdrażaniem w rzeczywistych warunkach na urządzeniach brzegowych, umożliwiając wykorzystanie potencjału AI bezpośrednio tam, gdzie powstają dane i podejmowane są decyzje.

### Czego się nauczysz

Kurs prowadzi od podstawowych pojęć do wdrożeń gotowych do użycia w środowisku produkcyjnym. Obejmuje:
- **Małe modele językowe (SLM)** zoptymalizowane pod kątem wdrażania na urządzeniach brzegowych
- **Optymalizację uwzględniającą sprzęt** na różnych platformach
- **Wnioskowanie w czasie rzeczywistym** z funkcjami chroniącymi prywatność
- **Wdrażanie produkcyjne** strategie dla aplikacji korporacyjnych

### Dlaczego EdgeAI ma znaczenie

Przetwarzanie brzegowe AI stanowi zmianę paradygmatu, która odpowiada na kluczowe współczesne wyzwania:
- **Prywatność i bezpieczeństwo**: Przetwarzaj wrażliwe dane lokalnie, bez przesyłania ich do chmury
- **Wydajność w czasie rzeczywistym**: Eliminuj opóźnienia sieciowe w aplikacjach, w których liczy się czas
- **Efektywność kosztowa**: Ogranicz koszty przepustowości i przetwarzania w chmurze
- **Niezawodne działanie**: Zachowaj funkcjonalność podczas awarii sieci
- **Zgodność z przepisami**: Spełniaj wymagania dotyczące suwerenności danych

### Edge AI

Edge AI polega na lokalnym uruchamianiu algorytmów AI i modeli językowych na sprzęcie znajdującym się blisko miejsca generowania danych, bez korzystania z zasobów chmurowych do wnioskowania. Zmniejsza opóźnienia, zwiększa prywatność i umożliwia podejmowanie decyzji w czasie rzeczywistym.

### Podstawowe zasady:
- **Wnioskowanie na urządzeniu**: Modele AI działają na urządzeniach brzegowych (telefonach, routerach, mikrokontrolerach i przemysłowych komputerach PC)
- **Możliwość pracy offline**: Działa bez stałego połączenia z internetem
- **Niskie opóźnienia**: Natychmiastowe odpowiedzi odpowiednie dla systemów działających w czasie rzeczywistym
- **Suwerenność danych**: Dane wrażliwe pozostają lokalnie, co zwiększa bezpieczeństwo i ułatwia zachowanie zgodności z przepisami

### Małe modele językowe (SLM)

Modele SLM, takie jak Phi-4, Mistral-7B i Gemma, to zoptymalizowane wersje większych modeli LLM, wytrenowane lub uzyskane przez destylację pod kątem:
- **Mniejszego zapotrzebowania na pamięć**: Efektywnego wykorzystania ograniczonej pamięci urządzeń brzegowych
- **Mniejszych wymagań obliczeniowych**: Optymalizacji pod kątem wydajności procesorów CPU i procesorów graficznych urządzeń brzegowych
- **Krótszego czasu uruchamiania**: Szybkiej inicjalizacji, zapewniającej responsywność aplikacji

Umożliwiają korzystanie z zaawansowanych funkcji NLP przy zachowaniu ograniczeń:
- **Systemów wbudowanych**: Urządzeń IoT i sterowników przemysłowych
- **Urządzeń mobilnych**: Smartfonów i tabletów z możliwością pracy offline
- **Urządzeń IoT**: Czujników i inteligentnych urządzeń o ograniczonych zasobach
- **Serwerów brzegowych**: Lokalnych jednostek przetwarzających o ograniczonych zasobach GPU
- **Komputerów osobistych**: Scenariuszy wdrożeń na komputerach stacjonarnych i laptopach

## Moduły kursu i nawigacja

| Moduł | Temat | Obszar tematyczny | Najważniejsze zagadnienia | Poziom | Czas trwania |
|--------|-------|------------|-------------|--------|----------|
| [📖 00 ](./introduction.md) | [Wprowadzenie do EdgeAI](./introduction.md) | Podstawy i kontekst | Przegląd EdgeAI • Zastosowania w branży • Wprowadzenie do SLM • Cele nauki | Początkujący | 1–2 godz. |
| [📚 01](../../Module01) | [Podstawy EdgeAI](./Module01/README.md) | Porównanie AI w chmurze i na urządzeniach brzegowych | Podstawy EdgeAI • Studium przypadków z życia wziętych • Przewodnik wdrożeniowy • Wdrażanie na urządzeniach brzegowych | Początkujący | 3–4 godz. |
| [🧠 02](../../Module02) | [Podstawy modeli SLM](./Module02/README.md) | Rodziny modeli i architektura | Rodzina Phi • Rodzina Qwen • Rodzina Gemma • BitNET • μModel • Phi-Silica | Początkujący | 4–5 godz. |
| [🚀 03](../../Module03) | [Ćwiczenia z wdrażania SLM](./Module03/README.md) | Wdrażanie lokalne i w chmurze | Zaawansowana nauka • Środowisko lokalne • Wdrażanie w chmurze | Średnio zaawansowany | 4–5 godz. |
| [⚙️ 04](../../Module04) | [Zestaw narzędzi do optymalizacji modeli](./Module04/README.md) | Optymalizacja międzyplatformowa | Wprowadzenie • Llama.cpp • Microsoft Olive • OpenVINO • Apple MLX • Synteza przepływu pracy | Średnio zaawansowany | 5–6 godz. |
| [🔧 05](../../Module05) | [Operacje produkcyjne SLM](./Module05/README.md) | Operacje produkcyjne | Wprowadzenie do SLMOps • Destylacja modeli • Dostrajanie • Wdrażanie produkcyjne | Zaawansowany | 5–6 godz. |
| [🤖 06](../../Module06) | [Agenci AI i wywoływanie funkcji](./Module06/README.md) | Platformy agentowe i MCP | Wprowadzenie do agentów • Wywoływanie funkcji • Model Context Protocol | Zaawansowany | 4–5 godz. |
| [💻 07](../../Module07) | [Implementacja na platformach](./Module07/README.md) | Przykłady międzyplatformowe | AI Toolkit • Foundry Local • Programowanie dla systemu Windows | Zaawansowany | 3–4 godz. |
| [🏭 08](../../Module08) | [Zestaw narzędzi Foundry Local](./Module08/README.md) | Przykłady gotowe do użycia w środowisku produkcyjnym | Przykładowe aplikacje (szczegóły poniżej) | Ekspert | Różnie; zobacz szacunkowy czas w poszczególnych sekcjach |

### 🏭 **Moduł 08: Przykładowe aplikacje**

- [01: Szybki start z czatem REST](./Module08/samples/01/README.md)
- [02: Integracja z OpenAI SDK](./Module08/samples/02/README.md)
- [03: Wyszukiwanie modeli i testy porównawcze](./Module08/samples/03/README.md)
- [04: Aplikacja RAG w Chainlit](./Module08/samples/04/README.md)
- [05: Orkiestracja wielu agentów](./Module08/samples/05/README.md)
- [06: Router modeli jako narzędzi](./Module08/samples/06/README.md)
- [07: Bezpośredni klient API](./Module08/samples/07/README.md)
- [08: Aplikacja czatu dla systemu Windows 11](./Module08/samples/08/README.md)
- [09: Zaawansowany system wielu agentów](./Module08/samples/09/README.md)
- [10: Framework Foundry Tools](./Module08/samples/10/README.md)

### 🎓 **Warsztaty: praktyczna ścieżka nauki**

Kompleksowe materiały warsztatowe z praktycznymi ćwiczeniami i implementacjami gotowymi do użycia w środowisku produkcyjnym:

- **[Przewodnik warsztatowy](./Workshop/Readme.md)** - Pełne cele i efekty nauki oraz nawigacja po zasobach
- **Przykłady w Pythonie** (6 sesji) - Zaktualizowane o najlepsze praktyki, obsługę błędów i obszerną dokumentację
- **Notatniki Jupyter** (8 interaktywnych) - Samouczki krok po kroku z testami porównawczymi i monitorowaniem wydajności
- **Przewodniki po sesjach** - Szczegółowe przewodniki w formacie Markdown do każdej sesji warsztatowej
- **Narzędzia walidacyjne** - Skrypty do sprawdzania jakości kodu i uruchamiania testów dymnych

**Co zbudujesz:**
- Lokalne aplikacje czatu AI z obsługą przesyłania strumieniowego
- Potoki RAG z oceną jakości (RAGAS)
- Narzędzia do testów porównawczych i porównywania wielu modeli
- Systemy orkiestracji wielu agentów
- Inteligentne kierowanie zapytań do modeli z wyborem na podstawie zadania

### 🎙️ **Warsztaty o agentach: praktyka — studio podcastowe AI**

Zbuduj od podstaw potok produkcji podcastów oparty na AI! Podczas tych angażujących warsztatów nauczysz się tworzyć kompletny system wielu agentów, który przekształca pomysły w profesjonalne odcinki podcastów.

**[🎬 Rozpocznij warsztaty w studiu podcastowym AI](./WorkshopForAgentic/README.md)**

**Twoja misja**: Uruchom „Future Bytes” — podcast technologiczny w całości tworzony przez agentów AI, których samodzielnie zbudujesz. Bez zależności od chmury i kosztów API — wszystko działa lokalnie na Twoim komputerze.

**Co wyróżnia te warsztaty:**
- **🤖 Rzeczywista orkiestracja wielu agentów** - Twórz wyspecjalizowanych agentów AI, którzy prowadzą badania, piszą i produkują dźwięk
- **🎯 Kompletny potok produkcyjny** - Od wyboru tematu po gotowy plik audio podcastu
- **💻 Wdrożenie w 100% lokalne** - Wykorzystuje Ollama i modele lokalne (Qwen-3-8B) zapewniający pełną prywatność i kontrolę
- **🎤 Integracja zamiany tekstu na mowę** - Przekształcaj skrypty w naturalnie brzmiące rozmowy wielu osób
- **✋ Przepływy pracy z udziałem człowieka** - Etapy zatwierdzania zapewniają jakość przy zachowaniu automatyzacji

**Trzyaktowa ścieżka nauki:**

| Akt | Zakres | Kluczowe umiejętności | Czas trwania |
|-----|-------|------------|----------|
| **[Akt 1: Poznaj swoich asystentów AI](./WorkshopForAgentic/md/01.BuildAIAgentWithSLM.md)** | Zbuduj swojego pierwszego agenta AI | Integracja narzędzi • Wyszukiwanie w sieci • Rozwiązywanie problemów • Rozumowanie agentowe | 2–3 godz. |
| **[Akt 2: Zbierz swój zespół produkcyjny](./WorkshopForAgentic/md/02.AIAgentOrchestrationAndWorkflows.md)** | Koordynuj wielu agentów | Koordynacja zespołu • Przepływy zatwierdzania • Interfejs DevUI • Nadzór człowieka | 3–4 godz. |
| **[Akt 3: Ożyw swój podcast](./WorkshopForAgentic/md/03.Multi-SpeakerPodcastGenerationWithVibeVoice.md)** | Generuj dźwięk podcastu | Zamiana tekstu na mowę • Synteza wielu głosów • Długie nagrania audio • Pełna automatyzacja | 2–3 godz. |

**Wykorzystywane technologie:**
- **Microsoft Agent Framework** - Orkiestracja i koordynacja wielu agentów
- **Ollama** - Lokalne środowisko uruchomieniowe modeli AI (nie wymaga chmury)
- **Qwen-3-8B** - Otwarty model językowy zoptymalizowany pod kątem zadań agentowych
- **Interfejsy API zamiany tekstu na mowę** - Naturalna synteza głosu do generowania podcastów

**Obsługa sprzętu:**
- ✅ **Tryb CPU** - Działa na każdym nowoczesnym komputerze (zalecane co najmniej 8 GB RAM)
- 🚀 **Akceleracja GPU** - Znacznie szybsze wnioskowanie z użyciem układów NVIDIA/AMD
- ⚡ **Obsługa NPU** - Akceleracja z użyciem jednostek przetwarzania neuronowego nowej generacji

**Idealne dla:**
- Programistów uczących się systemów AI wykorzystujących wielu agentów
- Osób zainteresowanych automatyzacją AI i przepływami pracy
- Twórców treści poznających produkcję wspomaganą przez AI
- Studentów poznających praktyczne wzorce orkiestracji AI

**Zacznij tworzyć**: [🎙️ Warsztaty: AI Podcast Studio →](./WorkshopForAgentic/README.md)

### 📊 **Podsumowanie ścieżki nauki**
- **Ścieżka dla początkujących**: Moduły 01–02: podstawy Edge AI i rodziny modeli SLM
- **Ścieżka średniozaawansowana**: Moduły 03–04: wdrażanie lokalne i w chmurze oraz optymalizacja modeli
- **Ścieżka zaawansowana**: Moduły 05–07: SLMOps, agenci AI i wdrażanie platformy
- **Ścieżka ekspercka**: Moduł 08 z dziesięcioma przykładami Foundry Local

## Co zbudujesz

### 🎯 Kluczowe kompetencje
- **Architektura Edge AI**: Projektowanie systemów AI stawiających na działanie lokalne i zintegrowanych z chmurą
- **Optymalizacja modeli**: Kwantyzuj i kompresuj modele na potrzeby wdrożeń brzegowych, a następnie mierz jakość i wydajność na urządzeniu docelowym
- **Wdrażanie na wielu platformach**: Systemy Windows, urządzenia mobilne, systemy wbudowane i hybrydowe systemy chmurowo-brzegowe
- **Operacje produkcyjne**: Monitorowanie, skalowanie i utrzymywanie produkcyjnych systemów Edge AI

### 🏗️ Projekty praktyczne
- **Aplikacje czatu Foundry Local**: Natywna aplikacja dla systemu Windows 11 z możliwością przełączania modeli
- **Systemy wieloagentowe**: Koordynator i agenci specjalistyczni do złożonych przepływów pracy  
- **Aplikacje RAG**: Lokalne przetwarzanie dokumentów z wyszukiwaniem wektorowym
- **Routery modeli**: Inteligentny wybór modeli na podstawie analizy zadań
- **Struktury API**: Gotowi do użycia w produkcji klienci z przesyłaniem strumieniowym i monitorowaniem kondycji
- **Narzędzia wieloplatformowe**: LangChain/wzorce integracji z Semantic Kernel

### 🏢 Zastosowania w branżach
**Produkcja** • **Ochrona zdrowia** • **Pojazdy autonomiczne** • **Inteligentne miasta** • **Aplikacje mobilne**

## Szybki start

**Zalecana ścieżka nauki** (czas zależy od wybranych modułów, przykładów i ćwiczeń):

0. **📖 Wprowadzenie** ([Introduction.md](./introduction.md)): podstawy EdgeAI + kontekst branżowy + ramy nauki
1. **📚 Podstawy** (Moduły 01–02): koncepcje EdgeAI + rodziny modeli SLM
2. **⚙️ Optymalizacja** (Moduły 03–04): wdrażanie + struktury kwantyzacji  
3. **🚀 Produkcja** (Moduły 05–06): SLMOps + agenci AI + wywoływanie funkcji
4. **💻 Implementacja** (Moduły 07–08): przykłady platformy + zestaw narzędzi Foundry Local

Każdy moduł obejmuje teorię, ćwiczenia praktyczne i gotowe do użycia w produkcji przykłady kodu.

## Wpływ na karierę

**Role techniczne**: Architekt rozwiązań EdgeAI • Inżynier ML (Edge) • Programista AI dla IoT • Programista AI dla urządzeń mobilnych

**Sektory branżowe**: Produkcja 4.0 • Technologie medyczne • Systemy autonomiczne • FinTech • Elektronika użytkowa

**Projekty do portfolio**: Systemy wieloagentowe • Produkcyjne aplikacje RAG • Wdrażanie wieloplatformowe • Optymalizacja wydajności

## Struktura repozytorium

```
edgeai-for-beginners/
├── 📖 introduction.md  # Foundation: EdgeAI Overview & Learning Framework
├── 📚 Module01-04/     # Fundamentals → SLMs → Deployment → Optimization  
├── 🔧 Module05-06/     # SLMOps → AI Agents → Function Calling
├── 💻 Module07/        # Platform Samples (VS Code, Windows, Jetson, Mobile)
├── 🏭 Module08/        # Foundry Local Toolkit + 10 Comprehensive Samples
│   ├── samples/01-06/  # Foundation: REST, SDK, RAG, Agents, Routing
│   └── samples/07-10/  # Advanced: API Client, Windows App, Enterprise Agents, Tools
├── 🌐 translations/    # Multi-language support (50+ languages)
└── 📋 STUDY_GUIDE.md   # Structured learning paths & time allocation
```

## Najważniejsze cechy kursu

✅ **Stopniowe przyswajanie wiedzy**: Teoria → praktyka → wdrażanie produkcyjne  
✅ **Rzeczywiste studia przypadków**: Microsoft, Japan Airlines, wdrożenia w przedsiębiorstwach  
✅ **Przykłady praktyczne**: 10 przykładów Foundry Local, 6 sesji warsztatowych w Pythonie i 8 zeszytów ćwiczeń
✅ **Nacisk na wydajność**: Mierz jakość modeli, opóźnienia i zużycie zasobów na urządzeniu docelowym
✅ **Wiele platform**: Windows, urządzenia mobilne, systemy wbudowane, hybrydowe systemy chmurowo-brzegowe  
✅ **Gotowe do użycia w produkcji**: Monitorowanie, skalowanie, bezpieczeństwo, struktury zgodności

📖 **[Dostępny przewodnik do nauki](STUDY_GUIDE.md)**: Uporządkowane ścieżki nauki i narzędzia do samooceny; wybierz aktywności dopasowane do dostępnego czasu.

---

**EdgeAI to przyszłość wdrażania AI**: stawiająca na działanie lokalne, chroniąca prywatność i wydajna. Opanuj te umiejętności, aby tworzyć nową generację inteligentnych aplikacji.

## Pozostałe kursy

Nasz zespół tworzy także inne kursy! Sprawdź:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j dla początkujących](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js dla początkujących](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain dla początkujących](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenci
[![AZD dla początkujących](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI dla początkujących](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP dla początkujących](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenci AI dla początkujących](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria o generatywnej AI
[![Generatywna AI dla początkujących](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Podstawowa ścieżka nauki
[![Uczenie maszynowe dla początkujących](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Nauka o danych dla początkujących](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI dla początkujących](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbezpieczeństwo dla początkujących](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tworzenie stron internetowych dla początkujących](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT dla początkujących](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Tworzenie XR dla początkujących](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria Copilot
[![Copilot do programowania w parach z AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot dla C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Przygoda z Copilotem](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## Uzyskiwanie pomocy

Jeśli napotkasz trudności lub masz pytania dotyczące tworzenia aplikacji AI, dołącz do:

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Jeśli chcesz przekazać opinię o produkcie lub zgłosić błędy napotkane podczas tworzenia, odwiedź:

[![Forum deweloperów Microsoft Foundry](https://img.shields.io/badge/GitHub-Microsoft_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->