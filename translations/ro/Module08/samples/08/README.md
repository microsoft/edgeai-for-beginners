# Exemplu de chat pentru Windows 11 - Foundry Local

Acest exemplu Electron oferă o interfață desktop de chat simplă pentru un model care rulează
pe computerul tău. Electron combină o interfață web cu o aplicație desktop.
Începe de aici pentru a explora încărcarea modelelor, solicitările de chat și o punte restricționată
între interfață și procesul principal al aplicației.

Exemplul folosește Foundry Local JavaScript SDK **2.5.0**. Pornește serviciul HTTP local opțional al SDK-ului
și trimite solicitări compatibile cu OpenAI folosind **modelul rezolvat
ID**, nu aliasul din catalog. Nu folosește un model cloud și nu necesită o cheie cloud.

## Cerințe preliminare

Folosește Windows 11 pe hardware x64 sau ARM64, cu cel puțin 8 GB de RAM și 10 GB de spațiu liber
pe disc. Modelele mai mari necesită mai multă memorie. Este necesară conexiunea la internet pentru instalarea
dependențelor și descărcarea unui model; răspunsurile sunt generate local.

Instalează [Node.js 26 LTS](https://nodejs.org/en/download) cu npm **11.21.3 sau o versiune mai recentă**,
și Git. Pentru verificările de mai jos s-au folosit Node.js 26.15.0 și npm 11.21.3. Pachetul
acceptă Node.js 22.12 sau o versiune mai recentă, dar folosește o versiune LTS acceptată, nu una
care a ajuns la sfârșitul ciclului de viață. Electron este o dependență a proiectului, deci nu ai nevoie de o instalare globală
a Electron.

Pentru verificări opționale ale catalogului în linia de comandă, instalează Foundry Local **2.5.0**
urmând instrucțiunile de la [Foundry Local](https://foundrylocal.ai).
Aplicația folosește propriul manager SDK; pornirea unui server CLI separat nu
configurează endpointul aplicației.

## Configurare și rulare

Deschide PowerShell în depozitul clonat, apoi accesează directorul exemplului.
Execută comenzile următoare din acest director, pentru ca acestea să folosească manifestul exemplului.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instalează versiunile exacte ale dependențelor specificate în `package-lock.json`. Manifestul
înregistrează și aprobarea revizuită a scriptului de instalare nativă Foundry Local
pentru versiunile recente de npm. Acest exemplu creează programe de instalare NSIS și executabile
portabile, așa că nu are nevoie de pachetele de instalare Squirrel ale electron-builder.
Fișierul `.npmrc` al exemplului `legacy-peer-deps=true`setează
, ceea ce împiedică npm să instaleze automat acele pachete peer nefolosite. Execută comenzile npm din acest director
pentru ca npm să folosească acea setare.

La prima pornire, se descarcă și se încarcă `qwen3-0.6b` înainte de deschiderea ferestrei.
Acest lucru poate dura câteva minute. Disponibilitatea în catalog depinde de hardware-ul tău
și se poate schimba; prezența unui model local în listă nu garantează nicio politică privind ciclul de viață
sau deprecierea unui serviciu cloud.

Selectează **Model local** și **Încarcă modelul** pentru a schimba modelele. Introdu o întrebare și
selectează **Trimite mesajul**. Răspunsurile apar după încheierea generării (această interfață
nu transmite tokenurile în flux). **Conversație nouă** șterge contextul conversației curente.
Schimbarea modelelor începe, de asemenea, o conversație nouă.

### Versiuni ale dependențelor

Fișierul de blocare înregistrează versiunile testate de mai jos (verificate la 13 decembrie 2026).
Electron și OpenAI folosesc intervale caret în manifest, permițând actualizări în cadrul
aceleiași versiuni majore atunci când actualizezi intenționat fișierul de blocare. `npm ci`
continuă să folosească versiunile testate.

| Pachet | Versiune testată | Cea mai recentă versiune GA verificată |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Cele mai recente versiuni GA, Electron 45.7.0 și OpenAI 7.74.0, nu au fost încă
validate cu acest exemplu. Nu sunt necesare pachete de previzualizare. Aplicația folosește
modulul încorporat în Node.js `crypto.randomUUID()` în locul unei dependențe UUID separate.

## Cum funcționează exemplul

Rendererul este pagina web afișată în Electron. Nu poate accesa direct Node.js sau
modelul. Scriptul preload expune un set restrâns de metode de
comunicare (IPC) care permit paginii să solicite încărcarea modelului și să trimită mesaje de chat.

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

SDK-ul rezolvă aliasul din catalog, descarcă și încarcă modelul selectat și
pornește serviciul web încorporat. Procesul principal transmite `model.id` către clientul OpenAI.
Referințele la modele rămân în procesul principal; doar informațiile despre modele
care pot fi serializate trec prin puntea IPC.

OpenAI SDK acceptă în continuare `chat.completions.create()`, care corespunde
endpointului `/v1/chat/completions` Foundry Local. Actualizarea clientului nu necesită
schimbarea acestui exemplu pentru a folosi un API cloud. `electron-store` acum expune un export implicit
ES module, accesat ca `.default` din procesul principal CommonJS.

## Dezvoltare și creare de pachete

Folosește modul de dezvoltare pentru a deschide instrumentele pentru dezvoltatori din Electron. Testele unitare folosesc
runnerul de testare încorporat în Node.js și nu necesită un cadru de testare separat.

```powershell
npm run dev
npm test
npm run test:smoke
```

Testul smoke deschide aplicația reală cu un profil temporar de setări,
încarcă SDK-ul nativ, verifică catalogul și puntea preload, apoi se închide. Nu
descarcă un model și nu generează un răspuns, iar conversațiile salvate rămân
neschimbate. Testele unitare trimit, de asemenea, o solicitare OpenAI SDK reală către un server de testare local; acea verificare nu testează inferența unui model.
Nu există nicio comandă JavaScript de lint configurată.
Construiește pe Windows pentru țintele Windows, folosind aceeași arhitectură ca pe

mașina pe care ai instalat dependențele
x64 pe x64, ARM64 pe ARM64 (. Pasul de)instalare al SDK-ului pregătește bibliotecile native pentru acea mașină; nu reutiliza directorul
acestuia pentru o arhitectură diferită. Se folosește pictograma implicită Electron;
`node_modules` nu sunt necesare pictograme personalizate sau elemente grafice pentru instalare. Arhiva aplicației Electron
ASAR
(este dezactivată în acest exemplu, astfel încât căile bibliotecilor native ale SDK-ului să indice) fișiere reale de pe disc.
Programul de instalare nu este semnat, iar acest exemplu educațional nu are un serviciu de publicare

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

a actualizărilor sau o dependență de actualizare automată. Aceasta nu este o
aplicație pregătită pentru producție.
Pe Windows 11 x64, instalarea curată, toate cele 10 teste unitare

API, testul smoke Electron, endpointul HTTP nativ, compilarea neîmpachetată și atât/crearea pachetului NSIS, cât și cea a pachetului portabil au trecut. După actualizarea dependenței instrumentului de compilare descrisă
mai jos, instalarea curată, testele unitare `/v1/models` API, testul smoke, compilarea neîmpachetată
și crearea pachetelor NSIS și portabile au trecut din nou. Compilarea neîmpachetată
conținea aceleași fișiere ca înainte de actualizare. Descărcarea modelului și inferența chatului,/instalarea executabilului generat și funcționarea pe ARM64 nu au fost
validate.
Suprascrieri ale dependențelor instrumentelor de compilare
electron-builder 26.18.1, cea mai recentă versiune stabilă, depinde de versiuni ale
și

### cu probleme de securitate cunoscute. Aceste pachete sunt folosite doar

de instrumentele de compilare, nu de aplicația în execuție. Câmpul
`tar`, `glob` din `minimatch` mută compilatorul la versiunile mai noi pe care următoarea versiune majoră a electron-builder le folosește deja:
Suprascriere `overrides` Efect
Înlocuiește `package.json` 7 cu
14.0.6 sau o versiune ulterioară

| Folosește ASAR 4; este necesar doar pentru compilările universale macOS | pentru |
| --- | --- |
| `@electron/asar` `^4.3.4` | Înlocuiește `glob` compilatorului cu `glob` Compilatorul extrage instrumentele de compilare descărcate folosind |
| `@electron/universal` `^3.0.6` | Intrarea |
| `minimatch` `^11.0.8` păstrează `app-builder-lib` | la `minimatch` 10 |
| `tar` `^8.0.2` 7. node-gyp 12.4.0, folosit de `app-builder-lib` | 4.2.1, nu poate descărca antetele Node.js cu `tar` |

node-gyp 13.2.0 adaugă `node-gyp` compatibilitate cu 8. După ce versiunea respectivă devine disponibilă, adaugă o `node-gyp` suprascriere, elimină intrarea `tar` 7 și mărește intervalul
`@electron/rebuild` pentru a corespunde cu node-gyp 13 `tar` 8.
Acest exemplu folosește biblioteci native precompilate, așa că împachetarea nu rulează node-gyp. `tar` Rulează
`node-gyp` `^13.2.0` pentru a verifica problemele de securitate ale dependențelor. La 13 decembrie 2026, auditul complet `tar` a raportat
`engines.node` o problemă de severitate ridicată: (`^22.22.2 || ^24.15.0 || >=26.0.0`).
7.5.24, folosit doar de

prin intermediul `npm audit` a raportat
zero **Nu** rula `tar` orbește: poate modifica setul de instrumente testat. `node-gyp`
Depanare și stocarea datelor `@electron/rebuild`. `npm audit --omit=dev` Dacă pornirea eșuează, aplicația afișează o casetă de dialog cu eroarea. Verifică mesajul, **spațiul disponibil pe disc, accesul la rețea pentru descărcarea inițială și catalogul**. de modele. Poți consulta aliasurile disponibile folosind
dacă este instalat CLI-ul `npm audit fix --force` opțional. Dacă aliasul implicit nu este disponibil, actualizează valoarea implicită din

## înainte de prima pornire.

Setările și istoricul conversațiilor sunt stocate de
în directorul de date al utilizatorului Electron. Aceste date
nu sunt criptate. `foundry model list` Închiderea
aplicației descarcă modelul curent din memorie și elimină managerul SDK.
`model` Nu introduce informații sensibile în acest exemplu educațional. `electron.js` Dacă ai pornit deja o versiune mai veche, schimbarea valorii implicite din sursă nu

înlocuiește selecția unui model salvat. Cu aplicația închisă, fă o copie de siguranță și elimină `electron-store` fișierul
din **sau**. directorul din
pentru a reseta setările
și istoricul. Numele exact al directorului depinde de modul în care a fost pornit Electron.

Comutarea la cloud, exportul conversațiilor, efectele Mica, actualizările automate și
testele cap-coadă nu sunt implementate sau configurate în acest exemplu. Politica sa
de securitate a conținutului blochează conexiunile de rețea ale rendererului; solicitările către model `config.json` sunt efectuate numai de procesul principal. `Foundry Local Chat` Continuă să înveți
`foundry-local-chat-windows11` Explorează `%APPDATA%` exemplul 09
pentru orchestrarea multi-agent sau

exemplul 10
pentru integrarea instrumentelor. Pentru API-urile SDK, consultă documentația
Foundry Local JavaScript SDK v2.
Modelul

## și

Trimite mesajul [Local](../09/README.md) și
[de](../10/README.md) Aplicația
[Foundry Local JavaScript SDK v2 documentation](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->