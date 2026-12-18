# Primjer chata za Windows 11 – Foundry Local

Ovaj primjer za Electron pruža jednostavno sučelje za chat na radnoj površini s modelom koji se izvodi
na vašem računalu. Electron objedinjuje web-sučelje i aplikaciju za radnu površinu.
Ovdje možete istražiti učitavanje modela, zahtjeve za chat i ograničeni most
između sučelja i glavnog procesa aplikacije.

Primjer koristi Foundry Local JavaScript SDK **2.5.0**. Pokreće neobaveznu SDK-ovu
lokalnu HTTP uslugu i šalje zahtjeve kompatibilne s OpenAI-jem koristeći **razriješeni ID
modela**, a ne pseudonim iz kataloga. Ne koristi model u oblaku niti zahtijeva ključ za oblak.

## Preduvjeti

Koristite Windows 11 na x64 ili ARM64 hardveru, s najmanje 8 GB RAM-a i 10 GB slobodnog
prostora za pohranu. Veći modeli zahtijevaju više memorije. Za instalaciju ovisnosti i
preuzimanje modela potreban je pristup internetu; odgovori se generiraju lokalno.

Instalirajte [Node.js 26 LTS](https://nodejs.org/en/download) s npm-om **verzije 11.21.3 ili novije**,
i Git. Za provjere u nastavku korišteni su Node.js 26.15.0 i npm 11.21.3. Paket
podržava Node.js 22.12 ili noviji, no koristite podržano izdanje LTS umjesto
izdanja kojem je istekla podrška. Electron je ovisnost projekta, stoga ne morate
globalno instalirati Electron.

Za neobavezne provjere kataloga putem naredbenog retka instalirajte Foundry Local **2.5.0**
prema uputama na stranici [Foundry Local](https://foundrylocal.ai).
Aplikacija koristi vlastiti upravitelj SDK-a; pokretanje zasebnog CLI poslužitelja
ne konfigurira krajnju točku aplikacije.

## Postavljanje i pokretanje

Otvorite PowerShell u kloniranom repozitoriju, a zatim prijeđite u direktorij primjera.
Sve naredne naredbe pokrećite iz tog direktorija kako bi koristile manifest primjera.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instalira točne verzije ovisnosti navedene u `package-lock.json`. U
manifestu je zabilježeno i odobrenje za izvornu instalacijsku skriptu Foundry Local
za novija izdanja npm-a. Ovaj primjer izrađuje NSIS instalacijske programe i
prijenosne izvršne datoteke, stoga mu nisu potrebni paketi instalacijskog programa Squirrel za electron-builder.
Postavka `.npmrc` primjera postavlja `legacy-peer-deps=true`, čime se sprječava da npm automatski instalira
te neiskorištene pakete peer ovisnosti. Naredbe npm pokrećite iz ovog direktorija
kako bi npm upotrijebio tu postavku.

Pri prvom pokretanju preuzimaju se i učitavaju `qwen3-0.6b` prije otvaranja prozora.
To može potrajati nekoliko minuta. Dostupnost kataloga ovisi o vašem hardveru
i može se promijeniti; navedeni lokalni model ne jamči nikakva pravila životnog ciklusa
ili zastarijevanja modela u oblaku.

Odaberite **Lokalni model** i **Učitaj model** za promjenu modela. Unesite pitanje i
odaberite **Pošalji poruku**. Odgovori se prikazuju kada generiranje završi (ovo sučelje
ne prikazuje tokene tijekom generiranja). **Novi razgovor** briše kontekst trenutačnog chata.
Promjenom modela započinje i novi razgovor.

### Verzije ovisnosti

Datoteka lock bilježi dolje navedene testirane verzije (provjerene 13. prosinca 2026.).
Electron i OpenAI u manifestu koriste raspon verzija s oznakom caret, što dopušta ažuriranja unutar
iste glavne verzije kada namjerno ažurirate datoteku lock. `npm ci`
i dalje koristi testirane verzije.

| Paket | Testirana verzija | Provjereno najnovije GA izdanje |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Najnovija GA izdanja Electrona 45.7.0 i OpenAI-ja 7.74.0 još nisu
provjerena s ovim primjerom. Pretpregledni paketi nisu potrebni. Aplikacija koristi
ugrađeni modul Node.js `crypto.randomUUID()` umjesto zasebne ovisnosti UUID.

## Kako je primjer sastavljen

Renderer je web-stranica prikazana unutar Electrona. Ne može izravno pristupiti Node.js-u ni
modelu. Skripta preload izlaže mali skup metoda za
međuprocesnu komunikaciju ((IPC)) kako bi stranica mogla zatražiti učitavanje modela i chat.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK razrješava pseudonim iz kataloga, preuzima i učitava odabrani model te
pokreće ugrađenu web-uslugu. Glavni proces prosljeđuje `model.id` klijentu OpenAI
SDK-a. Ručke modela ostaju u glavnom procesu; mostom IPC-a prelaze samo
informacije o modelu koje se mogu serijalizirati.

OpenAI SDK i dalje podržava `chat.completions.create()`, što odgovara krajnjoj točki
usluge Foundry Local `/v1/chat/completions` . Ažuriranje klijenta ne zahtijeva
prelazak ovog primjera na API oblaka. `electron-store` sada izlaže zadani izvoz ES modula
, kojem se pristupa kao `.default` iz glavnog procesa CommonJS.

## Razvoj i pakiranje

Koristite razvojni način rada da biste otvorili razvojne alate Electrona. Jedinični testovi koriste
ugrađeni pokretač testova Node.js-a i ne zahtijevaju zaseban okvir za testiranje.

```powershell
npm run dev
npm test
npm run test:smoke
```

Test dimnog ispitivanja otvara stvarnu aplikaciju s privremenim profilom postavki,
učitava izvorni SDK, provjerava katalog i most preload te se zatvara. Ne
preuzima model niti generira odgovor, a spremljeni razgovori ostaju
nepromijenjeni. Jedinični testovi šalju i stvarni zahtjev OpenAI SDK-a lokalnom testnom
poslužitelju; ta provjera ne testira izvođenje modela. Nije konfigurirana naredba
za lintanje JavaScripta.

Izradu za Windows obavljajte u sustavu Windows, koristeći istu arhitekturu kao na
računalu na kojem ste instalirali ovisnosti (x64 na x64, ARM64 na ARM64). Korak
instalacije SDK-a priprema izvorne biblioteke za to računalo; nemojte ponovno koristiti njegov
`node_modules` direktorij za drugu arhitekturu. Koristi se zadana ikona Electrona;
nisu potrebne prilagođene ikone ni resursi instalacijskog programa. Arhiva aplikacije Electron
(ASAR) onemogućena je za ovaj primjer kako bi putanje do izvorne biblioteke SDK-a upućivale na
stvarne datoteke na disku.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Izlaz instalacijskog programa nije potpisan, a ovaj obrazovni primjer nema uslugu
objavljivanja ažuriranja ni ovisnost o automatskom ažuriranju. Ovo nije
aplikacija spremna za produkciju.

Na sustavu Windows 11 x64 prošli su čista instalacija, svih 10 jediničnih/API testova, test dimnog ispitivanja Electrona,
izvorna HTTP `/v1/models` krajnja točka, nepakirana međuverzija te pakiranje NSIS i
prijenosne verzije. Nakon ažuriranja ovisnosti alata za izradu opisanog
u nastavku, ponovno su prošli čista instalacija, jedinični/API testovi, test dimnog ispitivanja, nepakirana
međuverzija te pakiranje NSIS i prijenosne verzije. Nepakirana međuverzija
sadržavala je iste datoteke kao i prije ažuriranja. Preuzimanje modela i izvođenje
chata, instalacija generirane izvršne datoteke i rad na ARM64 nisu
provjereni.

### Nadjačavanje ovisnosti alata za izradu

electron-builder 26.18.1, najnovije stabilno izdanje, ovisi o verzijama
`tar`, `glob` i `minimatch` za koje su poznate sigurnosne napomene. Ti se paketi koriste samo
u alatima za izradu, a ne u aplikaciji koja se izvodi. Polje `overrides` u
datoteci `package.json` premješta builder na novije verzije koje već koristi sljedeća glavna
verzija electron-buildera:

| Nadjačavanje | Učinak |
| --- | --- |
| `@electron/asar` `^4.3.4` | Zamjenjuje `glob` verziju 7 verzijom `glob` 14.0.6 ili novijom |
| `@electron/universal` `^3.0.6` | Koristi ASAR 4; potrebno samo za univerzalne međuverzije za macOS |
| `minimatch` `^11.0.8` za `app-builder-lib` | Zamjenjuje builderov `minimatch` 10 |
| `tar` `^8.0.2` za `app-builder-lib` | Builder izdvaja preuzete alate za izradu pomoću `tar` |

Unos `node-gyp` zadržava `node-gyp` na verziji `tar` . node-gyp 12.4.0, koju koristi
`@electron/rebuild` 4.2.1, ne može preuzeti zaglavlja Node.js-a uz `tar` 8.
node-gyp 13.2.0 dodaje podršku za `tar` . Kada ta verzija bude dostupna, dodajte nadjačavanje
`node-gyp` `^13.2.0` , uklonite unos za `tar` verziju 7 i povisite raspon
`engines.node` da odgovara node-gypu 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Ovaj primjer koristi unaprijed izgrađene izvorne biblioteke, stoga se pri pakiranju ne pokreće node-gyp.

Pokrenite `npm audit` kako biste provjerili sigurnosne napomene za ovisnosti. Potpuna provjera 13. prosinca 2026.
prijavila je **1 stavku visoke ozbiljnosti:** 1 visoku `tar` 7.5.24, koju koristi samo `node-gyp`
putem `@electron/rebuild`. `npm audit --omit=dev` prijavljeno je **nula**. Nemojte
pokretati `npm audit fix --force` naslijepo: može promijeniti testirani skup alata.

## Otklanjanje poteškoća i pohrana podataka

Ako pokretanje ne uspije, aplikacija prikazuje dijaloški okvir s pogreškom. Provjerite poruku,
raspoloživi prostor na disku, mrežni pristup potreban za početno preuzimanje i katalog
modela. Dostupne pseudonime možete pregledati pomoću naredbe `foundry model list` ako je instaliran
neobavezni CLI. Ako zadani pseudonim nije dostupan, prije prvog pokretanja promijenite
`model` zadani pseudonim u `electron.js` .

Postavke i povijest razgovora pohranjuje paket `electron-store` u korisničkom direktoriju podataka aplikacije
za Electron. Ti podaci nisu **šifrirani**. . Zatvaranjem
aplikacije rasterećuje se trenutačni model i odbacuje upravitelj SDK-a.
Nemojte unositi osjetljive podatke u ovaj obrazovni primjer.

Ako ste već pokrenuli stariju verziju, promjena zadane vrijednosti u izvornom kodu ne
zamjenjuje spremljeni odabir modela. Dok je aplikacija zatvorena, izradite sigurnosnu kopiju i uklonite
njezinu datoteku `config.json` iz direktorija `Foundry Local Chat` ili
`foundry-local-chat-windows11` iz direktorija `%APPDATA%` kako biste vratili zadane postavke i povijest. Točan naziv direktorija ovisi o načinu pokretanja Electrona.
Točan naziv direktorija ovisi o načinu pokretanja Electrona.

Prebacivanje na oblak, izvoz razgovora, efekti Mica, automatska ažuriranja i
testovi od početka do kraja nisu implementirani ni konfigurirani u ovom primjeru. Njegov
sigurnosni pravilnik sadržaja blokira mrežne veze renderera; zahtjeve za model
šalje samo glavni proces.

## Nastavite učiti

Istražite [primjer 09](../09/README.md) za orkestraciju više agenata ili
[primjer 10](../10/README.md) za integraciju alata. API-je SDK-a potražite u dokumentaciji za
[Foundry Local JavaScript SDK v2.](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->