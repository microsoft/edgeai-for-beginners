# Uvod u Edge AI za početnike

![Uvod u Edge AI](../../translated_images/hr/cover.eb18d1b9605d754b.webp)

Dobro došli na putovanje u svijet **rubne umjetne inteligencije** – revolucionarnog pristupa koji snagu umjetne inteligencije donosi izravno ondje gdje se podaci stvaraju i gdje se trebaju donositi odluke. Ovaj uvod postavit će temelje za razumijevanje razloga zbog kojih rubna umjetna inteligencija predstavlja budućnost inteligentnog računalstva te načina na koji možete ovladati njezinom primjenom.

## Što je Edge AI?

Rubna umjetna inteligencija predstavlja temeljni odmak od tradicionalne obrade umjetne inteligencije u oblaku prema **lokalnoj inteligenciji na uređaju**. Umjesto slanja podataka udaljenim poslužiteljima, Edge AI obrađuje informacije izravno na rubnim uređajima – pametnim telefonima, IoT senzorima, industrijskoj opremi, autonomnim vozilima i ugrađenim sustavima.

### Paradigma rubne umjetne inteligencije

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kada aplikacija lokalno izvodi zaključivanje umjesto da poziva uslugu u oblaku, može izbjeći mrežno čekanje na odgovor:
- **Manja latencija** kada su model i potrebni podaci dostupni lokalno; stvarno vrijeme odziva ovisi o uređaju i radnom opterećenju
- **Veća kontrola nad podacima** jer ih aplikacija može obrađivati lokalno umjesto da ih šalje usluzi u oblaku
- **Rad izvan mreže** kada aplikacija, model i njegove ovisnosti ne zahtijevaju mrežnu vezu
- **Manje prijenosa podataka** i potencijalno manja upotreba računalnih resursa u oblaku, uzimajući u obzir troškove lokalnog hardvera, energije i održavanja

## Zašto je Edge AI važan upravo sada

### Savršena oluja inovacija

Tri su se tehnološka trenda spojila i učinila Edge AI ne samo mogućim nego i nužnim:

1. **Hardverska revolucija**: Moderni čipseti (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) danas uključuju ubrzavanje umjetne inteligencije u kompaktna i energetski učinkovita rješenja
2. **Optimizacija modela**: Mali jezični modeli (SLM-ovi) mogu smanjiti zahtjeve za implementaciju, no kvaliteta i potrošnja resursa ovise o modelu, zadatku, hardveru i načinu optimizacije
3. **Potrebe iz stvarnog svijeta**: Industrijama je potrebna trenutačna, privatna i pouzdana umjetna inteligencija kakvu rješenja u oblaku ne mogu pružiti

### Ključni poslovni pokretači

**Privatnost i usklađenost**
- Zdravstvo: Zaštitite podatke o pacijentima i ispunite zahtjeve koji se primjenjuju na organizaciju i implementaciju
- Financije: Primijenite zahtjeve za upravljanje podacima i njihovu pohranu na obradu transakcija
- Proizvodnja: Zaštitite operativne i vlasničke podatke od neovlaštenog pristupa

**Zahtjevi za performanse**
- Autonomna vozila: Odluke ključne za život u milisekundama
- Industrijska automatizacija: Kontrola kvalitete i nadzor sigurnosti u stvarnom vremenu
- Igre i AR/VR: Imerzivna iskustva zahtijevaju latenciju koja se ne može zamijetiti

**Ekonomska učinkovitost**
- Telekomunikacije: Lokalna obrada milijuna očitanja IoT senzora
- Maloprodaja: Analitika u trgovinama bez golemih troškova propusnosti
- Pametni gradovi: Distribuirana inteligencija na tisućama uređaja

## Industrije koje Edge AI mijenja

### 🏭 **Proizvodnja i Industrija 4.0**
- **Prediktivno održavanje**: Modeli umjetne inteligencije na industrijskoj opremi predviđaju kvarove prije nego što se dogode
- **Kontrola kvalitete**: Otkrivanje nedostataka na proizvodnim linijama u stvarnom vremenu
- **Nadzor sigurnosti**: Trenutačno otkrivanje opasnosti i reagiranje na njih
- **Lanac opskrbe**: Inteligentno upravljanje zalihama na svakoj točki lanca

**Primjer upotrebe**: Lokalni model može analizirati podatke sa senzora opreme i pomoći u prepoznavanju stanja koja bi tim za održavanje trebao istražiti.

### 🏥 **Zdravstvo i medicinski uređaji**
- **Dijagnostičko snimanje**: Analiza rendgenskih i MRI snimki uz pomoć umjetne inteligencije na mjestu pružanja skrbi
- **Praćenje pacijenata**: Kontinuirana procjena zdravlja putem nosivih uređaja
- **Pomoć pri kirurškim zahvatima**: Usmjeravanje u stvarnom vremenu tijekom zahvata
- **Otkrivanje lijekova**: Lokalna obrada molekularnih simulacija

**Primjer upotrebe**: Tijek rada za snimanje može pokretati model u blizini uređaja kako bi se snimke mogle razvrstati prema prioritetu za klinički pregled. Svaka klinička primjena zahtijeva odgovarajuću validaciju i nadzor.

### 🚗 **Autonomni sustavi i prijevoz**
- **Samovozeća vozila**: Odluke u djeliću sekunde za navigaciju i sigurnost
- **Upravljanje prometom**: Inteligentno upravljanje raskrižjima i prometnim tokom
- **Upravljanje voznim parkom**: Optimizacija ruta i praćenje stanja vozila u stvarnom vremenu
- **Logistika**: Autonomni skladišni roboti i sustavi za dostavu

**Primjer upotrebe**: Vozilo može lokalno obrađivati podatke senzora radi podrške navigaciji i značajkama pomoći vozaču. Sigurnosno kritični sustavi zahtijevaju strogu validaciju.

### 🏙️ **Pametni gradovi i infrastruktura**
- **Javna sigurnost**: Otkrivanje prijetnji i hitno reagiranje u stvarnom vremenu
- **Upravljanje energijom**: Optimizacija pametne mreže i integracija obnovljivih izvora energije
- **Praćenje okoliša**: Praćenje kvalitete zraka, onečišćenja bukom i klime
- **Urbanističko planiranje**: Analiza prometnog toka i optimizacija infrastrukture

**Primjer upotrebe**: Prometni sustav može lokalno obrađivati podatke s kamera ili senzora te dijeliti samo informacije potrebne za upravljanje prometom.

### 📱 **Potrošačka tehnologija i mobilni uređaji**
- **Umjetna inteligencija na pametnim telefonima**: Napredna fotografija, glasovni asistenti i personalizacija
- **Pametni domovi**: Inteligentni sustavi automatizacije i sigurnosti
- **Nosivi uređaji**: Praćenje zdravlja i optimizacija tjelesne forme
- **Igre**: Poboljšanje grafike i optimizacija igranja u stvarnom vremenu

**Primjer upotrebe**: Telefoni i računala mogu lokalno pokretati modele za slike i jezik radi značajki kao što su poboljšanje slike ili prijevod.

## Mali jezični modeli: pokretač Edge AI-ja

### Što su mali jezični modeli (SLM-ovi)?

Mali jezični modeli (SLM-ovi) jezični su modeli osmišljeni ili prilagođeni tako da troše manje resursa od mnogih velikih jezičnih modela. Njihova veličina i mogućnosti razlikuju se ovisno o modelu:

- **Phi-4**: Član obitelji modela s 14 milijardi parametara, namijenjen zadacima zaključivanja i obrade jezika
- **Gemma 3**: Googleova obitelj modela, s različitim veličinama i mogućnostima među inačicama
- **Mistral**: Obitelj jezičnih modela; provjerite licencu i zahtjeve za implementaciju odabranog modela
- **Qwen**: Višejezična obitelj modela čije se mogućnosti i licence razlikuju ovisno o inačici

### Prednosti SLM-ova

| Svojstvo | Veliki jezični modeli | Mali jezični modeli |
|------------|----------------------|----------------------|
| **Veličina** | Često veliki, ali razlikuju se ovisno o modelu | Često manji, ali razlikuju se ovisno o modelu |
| **Memorija** | Ovisi o modelu, kontekstu i postavkama posluživanja | Ovisi o modelu, kvantizaciji, kontekstu i okruženju za izvođenje |
| **Brzina zaključivanja** | Izmjerite je za konkretan model i radno opterećenje | Izmjerite je na ciljnom uređaju i za konkretno radno opterećenje |
| **Implementacija** | Obično se hostiraju na poslužiteljima | Mogu se pokretati na računalima, telefonima ili ugrađenim uređajima koji zadovoljavaju njihove zahtjeve |
| **Trošak** | Može uključivati trajne troškove hostinga i korištenja | Izbjegavaju se neki troškovi zaključivanja u oblaku, ali se i dalje koriste lokalni hardver i energija |
| **Privatnost** | Rukovanje podacima ovisi o usluzi i konfiguraciji | Lokalna obrada može zadržati podatke na uređaju ako je aplikacija tako konfigurirana |

### Provjera stvarnih performansi

SLM-ovi mogu obavljati korisne zadatke na hardveru s ograničenim resursima, no ne postoji jedna vrijednost performansi koja vrijedi za sve modele i zadatke. Usporedite kandidate na reprezentativnim upitima te izmjerite latenciju, kvalitetu i potrošnju resursa na hardveru na kojem ih namjeravate implementirati.

Ovisno o modelu i okruženju za izvođenje, aplikacije sa SLM-ovima mogu podržavati razgovor, pomoć pri programiranju, prevođenje i sažimanje dokumenata.

## Ciljevi učenja

Po završetku ovog tečaja EdgeAI za početnike moći ćete:

### 🎯 **Temeljna znanja**
- Razumjeti tehničke i poslovne čimbenike koji potiču prihvaćanje Edge AI-ja
- Usporediti arhitekture umjetne inteligencije na rubu mreže i u oblaku te njihove odgovarajuće slučajeve upotrebe
- Prepoznati značajke i mogućnosti različitih obitelji SLM-ova
- Analizirati hardverske zahtjeve za implementaciju rubne umjetne inteligencije

### 🛠️ **Tehničke vještine**
- Implementirati SLM-ove na različitim platformama (Windows, mobilni uređaji, ugrađeni sustavi, hibridna rješenja oblaka i ruba mreže)
- Optimizirati modele za ograničenja rubnih uređaja pomoću kvantizacije, obrezivanja i kompresije
- Implementirati produkcijski spremne aplikacije Edge AI-ja s nadzorom i skaliranjem
- Izraditi višagentske sustave i okvire za pozivanje funkcija za složene tijekove rada

### 🏗️ **Praktična primjena**
- Izraditi aplikacije za razgovor s lokalnim odabirom modela i upravljanjem razgovorima
- Razvijati RAG (generiranje potpomognuto dohvatom) sustave s lokalnom obradom dokumenata
- Izraditi usmjerivače modela koji inteligentno biraju između specijaliziranih modela umjetne inteligencije
- Osmisliti okvire API-ja s prijenosom podataka u stvarnom vremenu, nadzorom ispravnosti i obradom pogrešaka

### 🚀 **Implementacija u produkciji**
- Uspostaviti SLMOps cjevovode za upravljanje verzijama modela, testiranje i implementaciju
- Primijeniti najbolje sigurnosne prakse za aplikacije rubne umjetne inteligencije
- Osmisliti skalabilne arhitekture koje uravnotežuju obradu na rubu mreže i u oblaku
- Izraditi strategije nadzora i održavanja produkcijskih sustava rubne umjetne inteligencije

## Ishodi učenja

Po završetku tečaja moći ćete:

### **Tehnička stručnost**
✅ **Implementirati produkcijski spremna rješenja Edge AI-ja** na platformama Windows, mobilnim i ugrađenim platformama  
✅ **Procijeniti optimizaciju modela za ograničenja rubnih uređaja**, uključujući njezin učinak na veličinu, latenciju i kvalitetu zadatka
✅ **Izraditi inteligentne agentske sustave** s pozivanjem funkcija i orkestracijom više modela  
✅ **Izraditi skalabilne hibridne arhitekture ruba mreže i oblaka** za poslovne aplikacije

### **Primjene u industriji**
✅ **Osmisliti proizvodna rješenja** za prediktivno održavanje i kontrolu kvalitete  
✅ **Razviti zdravstvene aplikacije** s obradom podataka o pacijentima usklađenom sa zahtjevima privatnosti  
✅ **Izraditi automobilske sustave** za odlučivanje u stvarnom vremenu i sigurnost  
✅ **Izraditi infrastrukturu pametnih gradova** za praćenje prometa, sigurnosti i okoliša

### **Napredovanje u karijeri**
✅ **Arhitekt rješenja Edge AI-ja**: Osmisliti cjelovite strategije za rubnu umjetnu inteligenciju  
✅ **Inženjer strojnog učenja (specijalizacija za rubne uređaje)**: Optimizirati i implementirati modele za rubna okruženja  
✅ **Razvojni inženjer IoT umjetne inteligencije**: Izraditi inteligentne IoT sustave s lokalnom obradom  
✅ **Razvojni inženjer mobilne umjetne inteligencije**: Izraditi mobilne aplikacije s umjetnom inteligencijom i lokalnim zaključivanjem

## Struktura tečaja

Ovaj tečaj slijedi **postupni pristup ovladavanju gradivom**:

### **Faza 1: Temelji** (Moduli 01-02)
Izgradite konceptualno razumijevanje i istražite obitelji modela

### **Faza 2: Implementacija** (Moduli 03-04) 
Ovladate tehnikama implementacije i optimizacije

### **Faza 3: Produkcija** (Moduli 05-06)
Upoznajte SLMOps i napredne agentske okvire

### **Faza 4: Specijalizacija** (Moduli 07-08)
Implementacija specifična za platformu i sveobuhvatni primjeri

## Pokazatelji uspjeha

Pratite svoj napredak pomoću ovih konkretnih rezultata:

- **Projekti za portfolio**: Dovršite i dokumentirajte jednu ili više oglednih aplikacija
- **Referentna mjerenja performansi**: Izmjerite latenciju modela i potrošnju resursa na odabranom rubnom uređaju
- **Ciljne platforme**: Aplikacije koje rade na platformama Windows, mobilnim i ugrađenim platformama
- **Spremnost za poduzeća**: Rješenja s okvirima za nadzor, skaliranje i sigurnost

## Početak rada

Jeste li spremni preobraziti svoje razumijevanje implementacije umjetne inteligencije? Vaše putovanje počinje s modulom **[Modul 01: Osnove EdgeAI-ja](./Module01/README.md)**, u kojem ćete istražiti tehnička temeljna znanja koja omogućuju Edge AI te proučiti stvarne primjere iz prakse vodećih poduzeća.

**Sljedeći korak**: [📚 Modul 01 - Osnove EdgeAI-ja →](./Module01/README.md)

---

**Budućnost umjetne inteligencije lokalna je, trenutačna i privatna. Ovladate li Edge AI-jem, moći ćete izrađivati novu generaciju inteligentnih aplikacija.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->