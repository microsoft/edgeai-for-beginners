# Poglavje 05: SLMOps – celovit vodnik po operacijah z majhnimi jezikovnimi modeli

## Pregled

SLMOps (Operacije z majhnimi jezikovnimi modeli) predstavlja revolucionaren pristop k uvajanju umetne inteligence, ki daje prednost učinkovitosti, stroškovni smotrnosti in zmožnostim računalništva na robu. Ta celovit vodnik obravnava celoten življenjski cikel operacij SLM, od razumevanja temeljnih konceptov do uvajanja, pripravljenega za produkcijsko okolje.

---

## [1. poglavje: Uvod v SLMOps](./01.IntroduceSLMOps.md)

**Preobrazba operacij umetne inteligence na robu**

To temeljno poglavje predstavlja spremembo paradigme od tradicionalnih operacij umetne inteligence v velikem obsegu k operacijam z majhnimi jezikovnimi modeli (SLMOps). Spoznali boste, kako SLMOps rešuje ključne izzive uvajanja umetne inteligence v velikem obsegu ter hkrati zagotavlja stroškovno učinkovitost in skladnost z zahtevami glede zasebnosti.

**Kaj boste spoznali:**
- Pojav in pomen SLMOps v sodobni strategiji umetne inteligence
- Kako SLM-ji premostijo vrzel med zmogljivostjo in učinkovito rabo virov
- Temeljna operativna načela, vključno s pametnim upravljanjem virov in arhitekturo, ki daje prednost zasebnosti
- Izzivi pri uvajanju v praksi in njihove rešitve
- Strateški vpliv na poslovanje in konkurenčne prednosti

**Ključna ugotovitev:** SLMOps demokratizira uvajanje umetne inteligence, saj organizacijam z omejeno tehnično infrastrukturo omogoča dostop do naprednih zmožnosti jezikovne obdelave ter s tem hitrejše razvojne cikle in bolj predvidljive operativne stroške.

---

## [2. poglavje: Destilacija modelov – od teorije do prakse](./02.SLMOps-Distillation.md)

**Ustvarjanje učinkovitih modelov s prenosom znanja**

Destilacija modelov je temeljna tehnika za ustvarjanje manjših in učinkovitejših modelov, ki ohranijo zmogljivost svojih večjih različic. To poglavje ponuja celovit vodnik za uvedbo delovnih tokov destilacije, ki prenašajo znanje iz velikih učiteljskih modelov v kompaktne študentske modele.

**Kaj boste spoznali:**
- Temeljne koncepte in prednosti destilacije modelov
- Dvostopenjski postopek destilacije: generiranje sintetičnih podatkov in učenje študentskega modela
- Praktične strategije uvajanja z uporabo najsodobnejših modelov, kot sta DeepSeek V3 in Phi-4-mini
- Delovne tokove destilacije v Azure ML s praktičnimi primeri
- Najboljše prakse za uglaševanje hiperparametrov in strategije vrednotenja
- Študije primerov iz prakse, ki prikazujejo znatne izboljšave stroškov in zmogljivosti

**Ključna ugotovitev:** Z destilacijo modelov lahko organizacije skrajšajo čas izvajanja sklepanja za 85 % in zmanjšajo porabo pomnilnika za 95 %, pri tem pa ohranijo 92 % izvirne natančnosti modela, zaradi česar je napredne zmožnosti umetne inteligence mogoče praktično uvesti.

---

## [3. poglavje: Prilagajanje s finim uglaševanjem – prilagajanje modelov za določena opravila](./03.SLMOps-Finetuing.md)

**Prilagoditev vnaprej naučenih modelov vašim posebnim zahtevam**

S fino prilagoditvijo se modeli za splošno rabo spremenijo v specializirane rešitve, prilagojene vašim specifičnim primerom uporabe in področjem. To poglavje obravnava vse od osnovnega prilagajanja parametrov do naprednih tehnik, kot sta LoRA in QLoRA, za učinkovito prilagajanje modelov.

**Kaj boste spoznali:**
- Celovit pregled metodologij finega uglaševanja in njihove uporabe
- Različne vrste finega uglaševanja: celovito fino uglaševanje, fino uglaševanje z učinkovito rabo parametrov (PEFT), in pristopi, specifični za posamezna opravila
- Praktično uvajanje z uporabo Microsoft Olive in konkretnimi primeri
- Napredne tehnike, vključno z učenjem z več adapterji in optimizacijo hiperparametrov
- Najboljše prakse za pripravo podatkov, konfiguracijo učenja in upravljanje virov
- Pogosti izzivi in preverjene rešitve za uspešne projekte finega uglaševanja

**Ključna ugotovitev:** S finim uglaševanjem z orodji, kot je Microsoft Olive, lahko organizacije učinkovito prilagodijo vnaprej naučene modele svojim potrebam ter hkrati optimizirajo njihovo zmogljivost in porabo virov, s čimer omogočijo dostop do najsodobnejše umetne inteligence za različne uporabe.

---

## [4. poglavje: Uvajanje – implementacija modelov, pripravljena za produkcijsko okolje](./04.SLMOps.Deployment.md)

**Uvedba fino uglašenih modelov v produkcijsko okolje s Foundry Local**

Zadnje poglavje se osredotoča na ključno fazo uvajanja ter obravnava pretvorbo modelov, kvantizacijo in konfiguracijo produkcijskega okolja. Naučili se boste uvajati fino uglašene kvantizirane modele s storitvijo Foundry Local za optimalno zmogljivost in izrabo virov.

**Kaj boste spoznali:**
- Celoten postopek priprave okolja in namestitve orodij
- Tehnike pretvorbe in kvantizacije modelov za različne scenarije uvajanja
- Konfiguracijo uvajanja v Foundry Local z optimizacijami za posamezne modele
- Metodologije primerjalnega preizkušanja zmogljivosti in preverjanja kakovosti
- Odpravljanje pogostih težav pri uvajanju in strategije optimizacije
- Najboljše prakse za spremljanje in vzdrževanje produkcijskega okolja

**Ključna ugotovitev:** S pravilno konfiguracijo uvajanja in tehnikami kvantizacije je mogoče velikost zmanjšati za do 75 %, pri tem pa ohraniti sprejemljivo kakovost modela, kar omogoča učinkovito uvajanje v produkcijsko okolje na različnih konfiguracijah strojne opreme.

---

## Kako začeti

Ta vodnik vas bo popeljal skozi celotno pot SLMOps, od razumevanja temeljnih konceptov do uvajanja, pripravljenega za produkcijsko okolje. Vsako poglavje nadgrajuje prejšnje ter ponuja tako teoretično razumevanje kot praktična znanja za implementacijo.

Ne glede na to, ali ste podatkovni znanstvenik, ki želi optimizirati uvajanje modelov, inženir DevOps, ki uvaja operacije umetne inteligence, ali tehnični vodja, ki ocenjuje SLMOps za svojo organizacijo, vam ta celovit vodnik ponuja znanje in orodja, potrebna za uspešno uvedbo operacij z majhnimi jezikovnimi modeli.

**Ste pripravljeni začeti?** Začnite s 1. poglavjem, da spoznate temeljna načela SLMOps in si ustvarite osnovo za napredne tehnike uvajanja, obravnavane v naslednjih poglavjih.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->