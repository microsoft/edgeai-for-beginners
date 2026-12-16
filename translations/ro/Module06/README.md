# Capitolul 06: Sisteme agentice SLM: o prezentare cuprinzătoare

Acest capitol prezintă agenții AI și modelele lingvistice mici (SLM) prin trei lecții: concepte despre agenți și o integrare locală documentată, apelarea funcțiilor și Protocolul de context al modelului (MCP). Exemplele fac distincția între codul Python executabil și comparațiile conceptuale, astfel încât să poți verifica fiecare API în documentația sa actuală.

## [Secțiunea 1: Bazele agenților AI și ale modelelor lingvistice mici](./01.IntroduceAgent.md)

Prima secțiune prezintă conceptele despre agenți, modelele mici și compromisurile implementării la nivelul dispozitivului. Include un exemplu Python documentat care folosește Microsoft Agent Framework cu Foundry Local. Comparațiile cu alte medii de execuție sunt conceptuale, nu instrucțiuni de instalare sau exemple API verificate.

### Concepte-cheie abordate:
- **Concepte despre agenți**: Cum colaborează modelele, instrumentele și aplicațiile
- **Bazele SLM**: Cum influențează dimensiunea și capabilitățile modelului local cerințele dispozitivului
- **Compromisuri ale implementării la nivelul dispozitivului**: Aspecte de luat în considerare pentru formatele modelelor, hardware și inferența locală
- **Integrare documentată**: Un exemplu Python pentru conectarea unui agent la Foundry Local

Lecția descrie conceptual și alte abordări privind mediile de execuție. Nu afirmă că procesarea locală, de una singură, garantează confidențialitatea, securitatea sau funcționarea offline.

## [Secțiunea 2: Apelarea funcțiilor în modelele lingvistice mici](./02.FunctionCalling.md)

A doua secțiune analizează în profunzime **capabilitățile de apelare a funcțiilor**, mecanismul care transformă modelele lingvistice statice în agenți AI dinamici, capabili să interacționeze cu lumea reală. Această analiză tehnică aprofundată acoperă întregul flux de lucru, de la detectarea intenției până la integrarea răspunsului.

### Domenii principale de implementare:
- **Flux de lucru sistematic**: Analiză detaliată a integrării instrumentelor, definirii funcțiilor, detectării intenției, generării de rezultate JSON și execuției externe
- **Integrarea Foundry Local**: Un exemplu Python care folosește SDK-ul actual și structura unei solicitări de apelare a instrumentelor compatibilă cu OpenAI
- **Modele conceptuale**: Exemple de instrumente personalizate, fluxuri de lucru în mai mulți pași și validare la nivelul aplicației
- **Aspecte privind producția**: Strategii de limitare a ratei, jurnalizare de audit, măsuri de securitate și optimizare a performanței

Lecția diferențiază exemplul executabil Foundry Local de integrările conceptuale sau găzduite extern, care necesită propria configurare actuală a pachetelor și serviciilor.

## [Secțiunea 3: Protocolul de context al modelului (MCP) Integrare](./03.IntroduceMCP.md)

Secțiunea finală prezintă **Protocolul de context al modelului (MCP)**, un standard deschis pentru conectarea aplicațiilor AI la instrumente și date. Exemplele folosesc SDK-ul oficial pentru Python `mcp` 2.3.0 și prezintă transporturile stdio și Streamable HTTP actual.

### Aspecte importante ale integrării:
- **Arhitectura protocolului**: Gazde, clienți, servere și instrumentele, resursele și prompturile pe care acestea le expun
- **Fluxul actual al protocolului**: Metadate de descoperire, solicitări HTTP POST fără stare și răspunsuri asociate solicitărilor
- **Transporturi**: stdio pentru subprocese locale și Streamable HTTP pentru acces prin rețea; fluxul GET vechi este depășit
- **Securitate**: Validarea originii, legarea locală, autentificarea, rezultatele instrumentelor nefiabile și izolarea în sandbox

MCP nu depinde de dimensiunea modelului sau de furnizor. Conectarea unui server nu face automat sigure instrumentele acestuia; aplicația gazdă trebuie să valideze rezultatele și să controleze permisiunile.

## Implicații strategice

Împreună, aceste trei secțiuni pornesc de la bazele agenților, continuă cu apelarea funcțiilor și ajung la interoperabilitatea prin MCP:

- **Alegerea modelului** echilibrează calitatea sarcinii cu constrângerile dispozitivului
- **Instrumente controlate de aplicație** pot extinde capabilitățile unui model
- **MCP** oferă un protocol comun pentru conectarea clienților și serverelor
- **Măsurile de securitate** rămân responsabilitatea aplicației și a serverului

Lecțiile folosesc o integrare locală documentată acolo unde este disponibilă și indică clar tiparele de cod neverificate drept conceptuale. Înainte de a adapta exemplele pentru o aplicație, confirmă versiunile pachetelor, capabilitățile modelului și comportamentul de securitate.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->