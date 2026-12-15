# Modul 08 Primeri: Vodnik za razvoj z Foundry Local

## Pregled

Ta obsežna zbirka prikazuje tako **Foundry Local SDK** kot **ukaze lupine** pristopa za izdelavo produkcijsko pripravljenih aplikacij z umetno inteligenco. Vsak primer prikazuje različne vidike razvoja robne umetne inteligence, od osnovne integracije REST do naprednih sistemov z več agenti.

Primeri v Pythonu uporabljajo Foundry Local Python SDK 2.5.0. Inicializirajo
`FoundryLocalManager`, izrecno prenesejo/naložijo model iz kataloga, zaženejo
neobvezno storitev HTTP in uporabijo `manager.urls[0]` za zahteve, združljive z OpenAI.
Zunanji odjemalci lahko uporabijo končno točko, ki jo sporoči `foundry server status`.

## Razvojni pristop: SDK ali ukazi lupine

### Uporabite Foundry Local SDK, kadar:

- **Programski nadzor**: potrebujete popoln nadzor nad življenjskim ciklom agenta, vrednotenjem ali poteki dela pri uvajanju
- **Orodja po meri**: gradite avtomatizacijo okoli Foundry Local (neprekinjena integracija (CI)/neprekinjena dostava (CD), orkestracija več agentov)
- **Podroben dostop**: potrebujete podrobne metapodatke o agentih, upravljanje različic ali nadzor nad izvajalnikom vrednotenja
- **Integracija s Pythonom**: delate v okoljih, kjer se veliko uporablja Python, ali vgrajujete logiko Foundry v širše aplikacije
- **Poslovni poteki dela**: uvajate modularne poteke dela in ponovljive cevovode vrednotenja, usklajene z referenčnimi arhitekturami Microsofta

### Uporabite ukaze lupine, kadar:

- **Hitro testiranje**: izvajate hitro lokalno testiranje, ročno zaganjate agente ali preverjate nastavitev
- **Preprostost CLI**: potrebujete preproste operacije CLI za zagon/in zaustavljanje agentov, preverjanje dnevnikov ali osnovna vrednotenja
- **Lahka avtomatizacija**: pišete skripte za preprosto avtomatizacijo brez potrebe po popolni integraciji s SDK
- **Hitra iteracija**: cikli odpravljanja napak in razvoja, zlasti v omejenih okoljih ali pri uvajanju na ravni skupine virov
- **Nastavitev in preverjanje**: začetna konfiguracija okolja in hitra preverjanja

## Najboljše prakse in priporočeni potek dela

Na podlagi načel upravljanja življenjskega cikla agentov, sledenja odvisnostim in ponovljivosti z najmanjšimi potrebnimi pravicami:

### Faza 1: Osnove in nastavitev
1. **Začnite z ukazi lupine** za začetno nastavitev in hitro preverjanje
2. **Preverite okolje** z orodji CLI in osnovno uvedbo modela
3. **Preizkusite povezljivost** s preprostimi klici REST in preverjanji stanja

### Faza 2: Razvoj in integracija
1. **Preidite na SDK** za razširljive poteke dela, ki jim je mogoče slediti
2. **Uvedite programski nadzor** za zapletene interakcije z agenti
3. **Izdelajte orodja po meri** za predloge, pripravljene za skupnost, in integracijo z Azure OpenAI

### Faza 3: Produkcija in obseg
1. **Hibridni pristop** ki združuje CLI za operacije in SDK za logiko aplikacije
2. **Integracija v podjetju** z nadzorom, beleženjem in cevovodi za uvajanje
3. **Prispevanje skupnosti** z uporabo ponovno uporabljivih predlog in najboljših praks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->