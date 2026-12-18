# Uzorci modula 08: vodič za lokalni razvoj uz Foundry

## Pregled

Ova sveobuhvatna zbirka prikazuje oba pristupa za izradu **Foundry Local SDK-a** i **naredbi ljuske** za izradu AI aplikacija spremnih za produkciju. Svaki uzorak prikazuje različite aspekte razvoja rubnog AI-ja, od osnovne REST integracije do naprednih sustava s više agenata.

Primjeri za Python koriste Foundry Local Python SDK 2.5.0. Inicijaliziraju
`FoundryLocalManager`, izričito preuzimaju/model iz kataloga, pokreću
neobaveznu HTTP uslugu i koriste `manager.urls[0]` za zahtjeve kompatibilne s OpenAI-jem.
Vanjski klijenti mogu koristiti krajnju točku koju prijavljuje `foundry server status`.

## Pristup razvoju: SDK ili naredbe ljuske

### Koristite Foundry Local SDK kada:

- **Programska kontrola**: Trebate potpunu kontrolu nad životnim ciklusom agenta, evaluacijom ili tijekovima rada za implementaciju
- **Prilagođeni alati**: Izrađujete automatizaciju za Foundry Local (CI/integraciju CD-a, orkestraciju više agenata)
- **Precizan pristup**: Trebate detaljne metapodatke agenta, upravljanje verzijama ili kontrolu nad pokretačem evaluacije
- **Integracija s Pythonom**: Radite u okruženjima koja se intenzivno oslanjaju na Python ili ugrađujete logiku Foundryja u šire aplikacije
- **Poslovni tijekovi rada**: Implementirate modularne tijekove rada i ponovljive cjevovode za evaluaciju usklađene s referentnim arhitekturama tvrtke Microsoft

### Koristite naredbe ljuske kada:

- **Brzo testiranje**: Provode brzo lokalno testiranje, ručno pokreću agente ili provjeravaju postavke
- **Jednostavnost CLI-ja**: Trebate jednostavne CLI operacije za pokretanje/i zaustavljanje agenata, pregled zapisnika ili osnovne evaluacije
- **Jednostavna automatizacija**: Skriptirate jednostavnu automatizaciju bez potrebe za potpunom integracijom SDK-a
- **Brze iteracije**: Otklanjate pogreške i razvijate, osobito u ograničenim okruženjima ili implementacijama na razini grupe resursa
- **Postavljanje i provjera**: Početna konfiguracija okruženja i brze provjere

## Najbolje prakse i preporučeni tijek rada

Na temelju upravljanja životnim ciklusom agenata, praćenja ovisnosti i načela ponovljivosti s najmanjim ovlastima:

### Faza 1: Temelji i postavljanje
1. **Započnite naredbama ljuske** za početno postavljanje i brzu provjeru
2. **Provjerite okruženje** pomoću CLI alata i osnovne implementacije modela
3. **Testirajte povezivost** jednostavnim REST pozivima i provjerama ispravnosti

### Faza 2: Razvoj i integracija
1. **Prijeđite na SDK** za tijekove rada koji se mogu skalirati i pratiti
2. **Implementirajte programsku kontrolu** za složene interakcije agenata
3. **Izradite prilagođene alate** za predloške spremne za zajednicu i integraciju s Azure OpenAI

### Faza 3: Produkcija i skaliranje
1. **Hibridni pristup** kombinirajući CLI za operacije, a SDK za logiku aplikacije
2. **Integracija u poslovno okruženje** s nadzorom, zapisivanjem i cjevovodima za implementaciju
3. **Doprinos zajednice** putem predložaka za višekratnu upotrebu i najboljih praksi

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->