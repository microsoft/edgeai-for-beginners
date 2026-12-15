# Poglavlje 05: SLMOps – sveobuhvatan vodič za operacije s malim jezičnim modelima

## Pregled

SLMOps (operacije s malim jezičnim modelima) predstavlja revolucionaran pristup implementaciji umjetne inteligencije koji daje prednost učinkovitosti, isplativosti i mogućnostima računalstva na rubu mreže. Ovaj sveobuhvatan vodič obuhvaća cijeli životni ciklus operacija sa SLM-ovima, od razumijevanja temeljnih pojmova do implementacije rješenja spremnih za produkciju.

---

## [Odjeljak 1: Uvod u SLMOps](./01.IntroduceSLMOps.md)

**Revolucioniranje operacija umjetne inteligencije na rubu mreže**

Ovo temeljno poglavlje uvodi pomak paradigme s tradicionalnih operacija umjetne inteligencije velikih razmjera na operacije malih jezičnih modela (SLMOps). Otkrit ćete kako SLMOps rješava ključne izazove implementacije umjetne inteligencije u velikom opsegu uz istodobno očuvanje isplativosti i usklađenosti sa zahtjevima privatnosti.

**Što ćete naučiti:**
- Pojavu i važnost SLMOpsa u suvremenoj strategiji umjetne inteligencije
- Kako SLM-ovi premošćuju jaz između performansi i učinkovitog korištenja resursa
- Temeljna operativna načela, uključujući inteligentno upravljanje resursima i arhitekturu kojoj je privatnost na prvom mjestu
- Izazove implementacije u stvarnim uvjetima i njihova rješenja
- Strateški poslovni učinak i konkurentske prednosti

**Ključna poruka:** SLMOps demokratizira implementaciju umjetne inteligencije tako što napredne mogućnosti jezične obrade čini dostupnima organizacijama s ograničenom tehničkom infrastrukturom, omogućujući brže razvojne cikluse i predvidljivije operativne troškove.

---

## [Odjeljak 2: Destilacija modela – od teorije do prakse](./02.SLMOps-Distillation.md)

**Stvaranje učinkovitih modela prijenosom znanja**

Destilacija modela temeljna je tehnika za stvaranje manjih i učinkovitijih modela koji zadržavaju performanse svojih većih inačica. Ovo poglavlje donosi sveobuhvatan vodič za implementaciju postupaka destilacije kojima se znanje prenosi s velikih modela učitelja na kompaktne modele učenike.

**Što ćete naučiti:**
- Temeljne pojmove i prednosti destilacije modela
- Dvostupanjski postupak destilacije: generiranje sintetičkih podataka i treniranje modela učenika
- Praktične strategije implementacije uz suvremene modele kao što su DeepSeek V3 i Phi-4-mini
- Postupke destilacije u Azure ML-u s praktičnim primjerima
- Najbolje prakse za prilagodbu hiperparametara i strategije evaluacije
- Studije slučaja iz stvarnog svijeta koje pokazuju znatna poboljšanja troškova i performansi

**Ključna poruka:** Destilacija modela omogućuje organizacijama da smanje vrijeme izvođenja zaključivanja za 85 % i potrebe za memorijom za 95 %, uz zadržavanje 92 % izvorne točnosti modela, čime napredne mogućnosti umjetne inteligencije postaju praktično primjenjive.

---

## [Odjeljak 3: Fino podešavanje – prilagodba modela određenim zadacima](./03.SLMOps-Finetuing.md)

**Prilagodba unaprijed treniranih modela vašim posebnim zahtjevima**

Fino podešavanje pretvara modele opće namjene u specijalizirana rješenja prilagođena vašim konkretnim slučajevima upotrebe i domenama. Ovo poglavlje obuhvaća sve, od osnovne prilagodbe parametara do naprednih tehnika kao što su LoRA i QLoRA za učinkovitu prilagodbu modela.

**Što ćete naučiti:**
- Sveobuhvatan pregled metodologija finog podešavanja i njihove primjene
- Različite vrste finog podešavanja: potpuno fino podešavanje, fino podešavanje s učinkovitim korištenjem parametara (PEFT), i pristupi specifični za zadatak
- Praktična implementacija pomoću alata Microsoft Olive s konkretnim primjerima
- Napredne tehnike, uključujući treniranje s više adaptera i optimizaciju hiperparametara
- Najbolje prakse za pripremu podataka, konfiguraciju treniranja i upravljanje resursima
- Uobičajeni izazovi i provjerena rješenja za uspješne projekte finog podešavanja

**Ključna poruka:** Fino podešavanje pomoću alata kao što je Microsoft Olive omogućuje organizacijama da učinkovito prilagode unaprijed trenirane modele svojim posebnim potrebama, uz optimizaciju performansi i ograničenja resursa, čime se najsuvremenija umjetna inteligencija čini dostupnom u raznim primjenama.

---

## [Odjeljak 4: Implementacija – primjena modela spremnih za produkciju](./04.SLMOps.Deployment.md)

**Uvođenje fino podešenih modela u produkciju pomoću alata Foundry Local**

Završno poglavlje usredotočeno je na ključnu fazu implementacije te obuhvaća pretvorbu modela, kvantizaciju i konfiguraciju za produkciju. Naučit ćete kako implementirati fino podešene kvantizirane modele pomoću alata Foundry Local radi optimalnih performansi i iskorištenja resursa.

**Što ćete naučiti:**
- Cjelovite postupke postavljanja okruženja i instalacije alata
- Tehnike pretvorbe i kvantizacije modela za različite scenarije implementacije
- Konfiguraciju implementacije u alatu Foundry Local s optimizacijama za pojedine modele
- Metodologije usporednog testiranja performansi i provjere kvalitete
- Otklanjanje uobičajenih problema pri implementaciji i strategije optimizacije
- Najbolje prakse za nadzor i održavanje produkcijskog okruženja

**Ključna poruka:** Pravilnom konfiguracijom implementacije uz tehnike kvantizacije moguće je smanjiti veličinu do 75 % uz zadržavanje prihvatljive kvalitete modela, što omogućuje učinkovitu primjenu u produkciji na različitim hardverskim konfiguracijama.

---

## Početak rada

Ovaj vodič provest će vas kroz cijelo putovanje SLMOpsom, od razumijevanja temeljnih pojmova do implementacije rješenja spremnih za produkciju. Svako se poglavlje nadovezuje na prethodno te pruža teorijsko razumijevanje i praktične vještine implementacije.

Bilo da ste podatkovni znanstvenik koji želi optimizirati implementaciju modela, DevOps inženjer koji uvodi operacije umjetne inteligencije ili tehnički voditelj koji procjenjuje SLMOps za svoju organizaciju, ovaj sveobuhvatan vodič pruža znanje i alate potrebne za uspješnu implementaciju operacija s malim jezičnim modelima.

**Jeste li spremni započeti?** Započnite s 1. poglavljem kako biste razumjeli temeljna načela SLMOpsa i izgradili osnovu za napredne tehnike implementacije obrađene u sljedećim poglavljima.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->