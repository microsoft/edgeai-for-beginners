# Poglavlje 06: Agentski sustavi SLM-ova: sveobuhvatan pregled

Ovo poglavlje predstavlja AI agente i male jezične modele (SLM-ove) kroz tri lekcije: koncepte agenata i dokumentiranu lokalnu integraciju, pozivanje funkcija te Protokol konteksta modela (MCP). Primjeri razlikuju izvršivi Python kod od konceptualnih usporedbi kako biste svaki API mogli provjeriti prema njegovoj aktualnoj dokumentaciji.

## [Odjeljak 1: Temelji AI agenata i malih jezičnih modela](./01.IntroduceAgent.md)

Prvi odjeljak predstavlja koncepte agenata, male modele i kompromise povezane s implementacijom na rubnim uređajima. Sadrži jedan dokumentirani primjer u Pythonu koji koristi Microsoft Agent Framework s alatom Foundry Local. Usporedbe s drugim okruženjima za izvođenje konceptualne su prirode, a ne upute za instalaciju ni provjereni primjeri API-ja.

### Ključni obuhvaćeni pojmovi:
- **Koncepti agenata**: Kako modeli, alati i aplikacije djeluju zajedno
- **Osnove SLM-ova**: Kako veličina i mogućnosti lokalnog modela utječu na zahtjeve uređaja
- **Kompromisi pri implementaciji na rubnim uređajima**: Razmatranja o formatima modela, hardveru i lokalnom zaključivanju
- **Dokumentirana integracija**: Primjer u Pythonu za povezivanje agenta s alatom Foundry Local

Lekcija na konceptualnoj razini opisuje i druge pristupe s različitim okruženjima za izvođenje. Ne tvrdi da sama lokalna obrada jamči privatnost, sigurnost ili rad bez mrežne veze.

## [Odjeljak 2: Pozivanje funkcija u malim jezičnim modelima](./02.FunctionCalling.md)

Drugi odjeljak detaljno obrađuje **mogućnosti pozivanja funkcija**, mehanizam koji statične jezične modele pretvara u dinamične AI agente sposobne za interakciju sa stvarnim svijetom. Ovaj tehnički detaljni pregled obuhvaća cijeli tijek rada, od otkrivanja namjere do integracije odgovora.

### Ključna područja implementacije:
- **Sustavni tijek rada**: Detaljan prikaz integracije alata, definiranja funkcija, otkrivanja namjere, generiranja JSON izlaza i vanjskog izvršavanja
- **Integracija s alatom Foundry Local**: Primjer u Pythonu koji koristi aktualni SDK i oblik zahtjeva za pozivanje alata kompatibilan s OpenAI API-jem
- **Konceptualni obrasci**: Primjeri prilagođenih alata, višekoračnih tijekova rada i provjere valjanosti na strani aplikacije
- **Razmatranja za produkciju**: Ograničavanje učestalosti zahtjeva, zapisivanje revizijskih tragova, sigurnosne mjere i strategije optimizacije performansi

Lekcija razlikuje izvršivi primjer s alatom Foundry Local od konceptualnih integracija ili integracija s vanjskim uslugama za koje je potrebno zasebno postaviti aktualni paket i uslugu.

## [Odjeljak 3: Protokol konteksta modela (MCP) integracija](./03.IntroduceMCP.md)

Završni odjeljak predstavlja **Protokol konteksta modela (MCP)**, otvoreni standard za povezivanje AI aplikacija s alatima i podacima. Primjeri koriste službeni Python SDK `mcp` verzije 2.3.0 te obrađuju stdio i aktualni prijenos Streamable HTTP.

### Ključne značajke integracije:
- **Arhitektura protokola**: Glavna računala, klijenti, poslužitelji te alati, resursi i upiti koje izlažu
- **Aktualni tijek protokola**: Metapodaci za otkrivanje, bezstanjeni HTTP POST zahtjevi i odgovori vezani uz pojedinačni zahtjev
- **Prijenosi**: stdio za lokalne podprocese i Streamable HTTP za mrežni pristup; stari tok GET zastario je
- **Sigurnost**: Provjera valjanosti izvora, lokalno vezivanje, autentifikacija, nepouzdan izlaz alata i izolirano okruženje

MCP ne ovisi o veličini modela ni o pružatelju. Povezivanje poslužitelja ne čini automatski njegove alate sigurnima; glavna aplikacija mora provjeravati izlaze i upravljati dopuštenjima.

## Strateške implikacije

Ova tri odjeljka zajedno grade znanje od osnova agenata preko pozivanja funkcija do interoperabilnosti putem MCP-a:

- **Odabir modela** uravnotežuje kvalitetu izvršavanja zadataka i ograničenja uređaja
- **Alati kojima upravlja aplikacija** mogu proširiti mogućnosti modela
- **MCP** omogućuje zajednički protokol za povezivanje klijenata i poslužitelja
- **Sigurnosne kontrole** i dalje su odgovornost aplikacije i poslužitelja

Lekcije koriste dokumentiranu lokalnu integraciju gdje je ona dostupna, a neprovjerene obrasce koda jasno označavaju kao konceptualne. Prije prilagodbe primjera aplikaciji provjerite verzije paketa, mogućnosti modela i sigurnosno ponašanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->