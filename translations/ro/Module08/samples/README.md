# Modulul 08 Exemple: Ghid de dezvoltare Foundry Local

## Prezentare generală

Această colecție cuprinzătoare demonstrează atât **SDK-ul Foundry Local** cât și **comenzi shell** abordările pentru crearea de aplicații AI pregătite pentru producție. Fiecare exemplu prezintă diferite aspecte ale dezvoltării AI la marginea rețelei, de la integrarea REST de bază la sisteme avansate cu mai mulți agenți.

Exemplele Python folosesc Foundry Local Python SDK 2.5.0. Acestea inițializează
`FoundryLocalManager`, descarcă explicit/un model din catalog, pornesc serviciul
HTTP opțional și folosesc `manager.urls[0]` pentru solicitări compatibile cu OpenAI.
Clienții externi pot folosi punctul final raportat de `foundry server status`.

## Abordarea de dezvoltare: SDK vs. comenzi shell

### Folosiți Foundry Local SDK când:

- **Control programatic**: Aveți nevoie de control complet asupra ciclului de viață al agentului, evaluării sau fluxurilor de lucru pentru implementare
- **Instrumente personalizate**: Creați automatizări bazate pe Foundry Local (CI/Integrare CD, orchestrare cu mai mulți agenți)
- **Acces detaliat**: Aveți nevoie de metadate detaliate ale agenților, controlul versiunilor sau control asupra instrumentului de evaluare
- **Integrare Python**: Lucrați în medii axate pe Python sau încorporați logica Foundry în aplicații mai ample
- **Fluxuri de lucru enterprise**: Implementați fluxuri de lucru modulare și conducte de evaluare reproductibile, aliniate la arhitecturile de referință Microsoft

### Folosiți comenzi shell când:

- **Testare rapidă**: Efectuați teste locale rapide, lansări manuale ale agenților sau verificări de configurare
- **Simplitatea CLI**: Aveți nevoie de operațiuni CLI simple pentru pornirea/și oprirea agenților, verificarea jurnalelor sau evaluări de bază
- **Automatizare simplă**: Scrieți scripturi pentru automatizări simple, fără a necesita integrarea completă a SDK-ului
- **Iterare rapidă**: Depanare și cicluri de dezvoltare, mai ales în medii cu resurse limitate sau implementări la nivel de grup de resurse
- **Configurare și validare**: Configurarea inițială a mediului și sarcini de verificare rapidă

## Cele mai bune practici și flux de lucru recomandat

Pe baza principiilor de gestionare a ciclului de viață al agenților, urmărire a dependențelor și reproductibilitate cu privilegii minime:

### Faza 1: Fundament și configurare
1. **Începeți cu comenzile shell** pentru configurarea inițială și validarea rapidă
2. **Verificați mediul** folosind instrumente CLI și implementarea de bază a modelelor
3. **Testați conectivitatea** cu apeluri REST simple și verificări de stare

### Faza 2: Dezvoltare și integrare
1. **Treceți la SDK** pentru fluxuri de lucru scalabile și trasabile
2. **Implementați controlul programatic** pentru interacțiuni complexe cu agenții
3. **Creați instrumente personalizate** pentru șabloane gata de utilizare de către comunitate și integrarea Azure OpenAI

### Faza 3: Producție și scalare
1. **Abordare hibridă** care combină CLI pentru operațiuni și SDK pentru logica aplicației
2. **Integrare enterprise** cu monitorizare, jurnalizare și conducte de implementare
3. **Contribuție la comunitate** prin șabloane reutilizabile și cele mai bune practici

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->