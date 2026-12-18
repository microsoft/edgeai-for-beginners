# Poglavje 06: Sistemi agentov SLM: celovit pregled

To poglavje predstavlja agente umetne inteligence in male jezikovne modele (SLMs) skozi tri lekcije: koncepte agentov in dokumentirano lokalno integracijo, klicanje funkcij ter protokol Model Context Protocol (MCP). Primeri ločujejo izvedljivo kodo Python od konceptualnih primerjav, tako da lahko vsak API preverite glede na njegovo trenutno dokumentacijo.

## [1. sklop: Osnove agentov umetne inteligence in malih jezikovnih modelov](./01.IntroduceAgent.md)

Prvi sklop predstavlja koncepte agentov, majhne modele in kompromise pri uvajanju na robne naprave. Vključuje en dokumentiran primer v Pythonu, ki uporablja Microsoft Agent Framework s Foundry Local. Primerjave z drugimi izvajalnimi okolji so konceptualne, ne pa navodila za namestitev ali preverjeni primeri API-jev.

### Obravnavani ključni koncepti:
- **Koncepti agentov**: Kako modeli, orodja in aplikacije delujejo skupaj
- **Osnove SLM**: Kako velikost in zmogljivost lokalnega modela vplivata na zahteve naprave
- **Kompromisi pri uvajanju na robne naprave**: Premisleki glede formatov modelov, strojne opreme in lokalnega sklepanja
- **Dokumentirana integracija**: Primer v Pythonu za povezovanje agenta s Foundry Local

Lekcija druge pristope izvajalnih okolij opiše na konceptualni ravni. Ne trdi, da lokalna obdelava sama po sebi zagotavlja zasebnost, varnost ali delovanje brez povezave.

## [2. sklop: Klicanje funkcij v malih jezikovnih modelih](./02.FunctionCalling.md)

Drugi sklop se podrobno posveti **zmožnostim klicanja funkcij**, mehanizmu, ki statične jezikovne modele spreminja v dinamične agente umetne inteligence, sposobne interakcije z resničnim svetom. Ta tehnična poglobljena obravnava zajema celoten potek dela, od zaznavanja namere do vključitve odziva.

### Ključna področja implementacije:
- **Sistematični potek dela**: Podrobna obravnava integracije orodij, opredelitve funkcij, zaznavanja namere, ustvarjanja izhoda JSON in zunanjega izvajanja
- **Integracija s Foundry Local**: Primer v Pythonu, ki uporablja aktualni SDK in obliko zahteve za klicanje orodij, združljivo z OpenAI
- **Konceptualni vzorci**: Primeri orodij po meri, večstopenjskih potekov dela in preverjanja na strani aplikacije
- **Premisleki za produkcijsko okolje**: Omejevanje hitrosti zahtev, beleženje za revizijo, varnostni ukrepi in strategije optimizacije zmogljivosti

Lekcija razlikuje med izvedljivim primerom za Foundry Local in konceptualnimi integracijami ali integracijami, gostovanimi zunaj, ki zahtevajo lastno aktualno nastavitev paketov in storitev.

## [3. sklop: Model Context Protocol (MCP) integracija](./03.IntroduceMCP.md)

Zadnji sklop predstavlja **Model Context Protocol (MCP)**, odprt standard za povezovanje aplikacij umetne inteligence z orodji in podatki. Primeri uporabljajo uradni SDK za Python `mcp` različice 2.3.0 ter obravnavajo prenosa stdio in trenutno možnost Streamable HTTP.

### Poudarki integracije:
- **Arhitektura protokola**: Gostitelji, odjemalci, strežniki ter orodja, viri in pozivi, ki jih izpostavljajo
- **Trenutni potek protokola**: Metapodatki za odkrivanje, brezstanja zahteve HTTP POST in odzivi, vezani na posamezno zahtevo
- **Prenosi**: stdio za lokalne podprocese in Streamable HTTP za omrežni dostop; stari tok GET je zastarel
- **Varnost**: Preverjanje izvora, lokalna vezava, preverjanje pristnosti, nezaupanja vreden izhod orodij in peskovniško izvajanje

MCP ni odvisen od velikosti modela ali ponudnika. Povezava s strežnikom njegovih orodij ne naredi samodejno varnih; gostiteljska aplikacija mora preverjati izhode in nadzorovati dovoljenja.

## Strateške posledice

Ti trije sklopi skupaj gradijo znanje od osnov agentov prek klicanja funkcij do interoperabilnosti MCP:

- **Izbira modela** uravnoteži kakovost izvajanja nalog z omejitvami naprave
- **Orodja pod nadzorom aplikacije** lahko razširijo zmogljivosti modela
- **MCP** zagotavlja skupni protokol za povezovanje odjemalcev in strežnikov
- **Varnostni nadzorni ukrepi** ostajajo odgovornost aplikacije in strežnika

Lekcije uporabljajo dokumentirano lokalno integracijo, kjer je ta na voljo, in jasno označijo nepreverjene vzorce kode kot konceptualne. Pred prilagajanjem primerov za aplikacijo preverite različice paketov, zmogljivosti modela in varnostno obnašanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->