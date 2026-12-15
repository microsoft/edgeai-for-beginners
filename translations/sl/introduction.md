# Uvod v robno umetno inteligenco za začetnike

![Uvod v robno umetno inteligenco](../../translated_images/sl/cover.eb18d1b9605d754b.webp)

Dobrodošli na poti v svet **robne umetne inteligence** – revolucionarnega pristopa, ki moč umetne inteligence prinaša neposredno tja, kjer nastajajo podatki in kjer je treba sprejemati odločitve. V tem uvodu boste spoznali osnove, potrebne za razumevanje, zakaj robna umetna inteligenca predstavlja prihodnost inteligentnega računalništva in kako lahko osvojite njeno uporabo.

## Kaj je robna umetna inteligenca?

Robna umetna inteligenca pomeni temeljni odmik od tradicionalne obdelave umetne inteligence v oblaku k **lokalni inteligenci v napravi**. Namesto pošiljanja podatkov oddaljenim strežnikom robna umetna inteligenca obdeluje informacije neposredno v robnih napravah – pametnih telefonih, senzorjih interneta stvari, industrijski opremi, avtonomnih vozilih in vgrajenih sistemih.

### Paradigma robne umetne inteligence

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kadar aplikacija izvaja sklepanje lokalno, namesto da bi klicala storitev v oblaku, se lahko izogne povratnemu prenosu prek omrežja:
- **Manjša zakasnitev** če so model in potrebni podatki na voljo lokalno; dejanski odzivni čas je odvisen od naprave in delovne obremenitve
- **Večji nadzor nad podatki** saj jih lahko aplikacija obdela lokalno, namesto da bi jih poslala storitvi v oblaku
- **Delovanje brez povezave** če aplikacija, model in njegove odvisnosti ne potrebujejo omrežne povezave
- **Manj prenosa podatkov** in potencialno manjša poraba računalniških virov v oblaku, kar je treba pretehtati glede na stroške lokalne strojne opreme, energije in vzdrževanja

## Zakaj je robna umetna inteligenca pomembna prav zdaj

### Popoln splet inovacij

Združili so se trije tehnološki trendi, zaradi katerih robna umetna inteligenca ni le mogoča, temveč nujna:

1. **Revolucija strojne opreme**: Sodobni nabori čipov (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) zdaj vključujejo pospeševanje umetne inteligence v kompaktnih in energijsko učinkovitih paketih
2. **Optimizacija modelov**: Majhni jezikovni modeli (SLM-i) lahko zmanjšajo zahteve pri uvajanju, vendar sta kakovost in poraba virov odvisni od modela, naloge, strojne opreme in metode optimizacije
3. **Povpraševanje iz resničnega sveta**: Industrije potrebujejo takojšnjo, zasebno in zanesljivo umetno inteligenco, ki je rešitve v oblaku ne morejo zagotoviti

### Ključni poslovni dejavniki

**Zasebnost in skladnost**
- Zdravstvo: Zaščita podatkov o pacientih in upoštevanje zahtev, ki veljajo za organizacijo in uvedbo
- Finance: Upoštevanje zahtev glede upravljanja podatkov in njihove lokacije pri obdelavi transakcij
- Proizvodnja: Zaščita operativnih in lastniških podatkov pred nepooblaščenim dostopom

**Zahteve glede zmogljivosti**
- Avtonomna vozila: Odločitve, pomembne za življenje, v milisekundah
- Industrijska avtomatizacija: Nadzor kakovosti in spremljanje varnosti v realnem času
- Igre in AR/VR: Poglobljena doživetja ne dopuščajo zaznavne zakasnitve

**Ekonomska učinkovitost**
- Telekomunikacije: Lokalna obdelava milijonov odčitkov senzorjev interneta stvari
- Trgovina na drobno: Analitika v trgovinah brez ogromnih stroškov pasovne širine
- Pametna mesta: Porazdeljena inteligenca v tisočih napravah

## Industrije, ki jih spreminja robna umetna inteligenca

### 🏭 **Proizvodnja in Industrija 4.0**
- **Prediktivno vzdrževanje**: Modeli umetne inteligence v industrijski opremi napovedujejo okvare, še preden pride do njih
- **Nadzor kakovosti**: Zaznavanje napak na proizvodnih linijah v realnem času
- **Spremljanje varnosti**: Takojšnje zaznavanje nevarnosti in odzivanje nanje
- **Dobavna veriga**: Inteligentno upravljanje zalog na vsaki točki

**Primer uporabe**: Lokalni model lahko analizira podatke senzorjev opreme in pomaga zaznati pogoje, ki jih mora preučiti vzdrževalna ekipa.

### 🏥 **Zdravstvo in medicinski pripomočki**
- **Diagnostično slikanje**: Analiza rentgenskih in MRI-posnetkov s pomočjo umetne inteligence na mestu oskrbe
- **Spremljanje pacientov**: Stalno ocenjevanje zdravstvenega stanja z nosljivimi napravami
- **Pomoč pri operacijah**: Vodenje v realnem času med posegi
- **Odkrivanje zdravil**: Lokalna obdelava molekularnih simulacij

**Primer uporabe**: Potek dela pri slikanju lahko izvaja model blizu naprave in tako pomaga določiti prednostni vrstni red slik za klinični pregled. Vsaka klinična uporaba zahteva ustrezno validacijo in nadzor.

### 🚗 **Avtonomni sistemi in promet**
- **Samovozeča vozila**: Odločanje v delčkih sekunde za navigacijo in varnost
- **Upravljanje prometa**: Inteligentno upravljanje križišč in prometnega toka
- **Upravljanje voznega parka**: Optimizacija poti in spremljanje stanja vozil v realnem času
- **Logistika**: Avtonomni skladiščni roboti in dostavni sistemi

**Primer uporabe**: Vozilo lahko lokalno obdeluje podatke senzorjev za podporo navigaciji in funkcijam za pomoč vozniku. Varnostno kritični sistemi zahtevajo strogo validacijo.

### 🏙️ **Pametna mesta in infrastruktura**
- **Javna varnost**: Zaznavanje groženj in odzivanje v sili v realnem času
- **Upravljanje energije**: Optimizacija pametnega omrežja in vključevanje obnovljivih virov energije
- **Spremljanje okolja**: Spremljanje kakovosti zraka, hrupa in podnebja
- **Urbanistično načrtovanje**: Analiza prometnega toka in optimizacija infrastrukture

**Primer uporabe**: Prometni sistem lahko lokalno obdeluje podatke kamer ali senzorjev in deli le informacije, potrebne za upravljanje prometa.

### 📱 **Potrošniška tehnologija in mobilne naprave**
- **Umetna inteligenca v pametnih telefonih**: Izboljšana fotografija, glasovni pomočniki in prilagajanje uporabniku
- **Pametni domovi**: Inteligentna avtomatizacija in varnostni sistemi
- **Nosljive naprave**: Spremljanje zdravja in optimizacija telesne pripravljenosti
- **Igre**: Izboljšava grafike in optimizacija igranja v realnem času

**Primer uporabe**: Telefoni in osebni računalniki lahko lokalno izvajajo slikovne in jezikovne modele za funkcije, kot sta izboljšava slik ali prevajanje.

## Majhni jezikovni modeli: gonilo robne umetne inteligence

### Kaj so majhni jezikovni modeli (SLM-i)?

Majhni jezikovni modeli (SLM-i) so jezikovni modeli, zasnovani ali prilagojeni tako, da porabijo manj virov kot številni veliki jezikovni modeli. Njihova velikost in zmogljivosti se razlikujejo glede na model:

- **Phi-4**: Član družine modelov s 14 milijardami parametrov, zasnovan za sklepanje in jezikovne naloge
- **Gemma 3**: Googlova družina modelov z različnimi velikostmi in zmogljivostmi posameznih različic
- **Mistral**: Družina jezikovnih modelov; preverite licenco in zahteve glede uvedbe za izbrani model
- **Qwen**: Večjezična družina modelov z zmogljivostmi in licencami, ki se razlikujejo glede na različico

### Prednosti SLM-ov

| Zmogljivost | Veliki jezikovni modeli | Majhni jezikovni modeli |
|------------|----------------------|----------------------|
| **Velikost** | Pogosto veliki, vendar se razlikujejo glede na model | Pogosto manjši, vendar se razlikujejo glede na model |
| **Pomnilnik** | Odvisno od modela, konteksta in nastavitve izvajanja | Odvisno od modela, kvantizacije, konteksta in izvajalnega okolja |
| **Hitrost sklepanja** | Izmerite jo za izbrani model in delovno obremenitev | Izmerite jo na ciljni napravi in pri ciljni delovni obremenitvi |
| **Uvajanje** | Običajno gostujejo na strežnikih | Lahko se izvajajo v osebnih računalnikih, telefonih ali vgrajenih napravah, ki izpolnjujejo njihove zahteve |
| **Stroški** | Lahko vključujejo stalne stroške gostovanja in uporabe | Odpravijo nekatere stroške sklepanja v oblaku, vendar še vedno uporabljajo lokalno strojno opremo in energijo |
| **Zasebnost** | Ravnanje s podatki je odvisno od storitve in konfiguracije | Lokalna obdelava lahko ohrani podatke v napravi, če je aplikacija tako nastavljena |

### Preverimo dejansko zmogljivost

SLM-i lahko opravljajo koristno delo na omejeni strojni opremi, vendar ni ene same številke zmogljivosti, ki bi veljala za vse modele in naloge. Primerjajte kandidate z reprezentativnimi pozivi ter izmerite zakasnitev, kakovost in porabo virov na strojni opremi, na kateri jih nameravate uvesti.

Odvisno od modela in izvajalnega okolja lahko aplikacije SLM podpirajo pogovor, pomoč pri programiranju, prevajanje in povzemanje dokumentov.

## Učni cilji

Po zaključku tega tečaja EdgeAI za začetnike boste:

### 🎯 **Temeljno znanje**
- Razumeli tehnične in poslovne dejavnike, ki spodbujajo uvajanje robne umetne inteligence
- Primerjali arhitekture umetne inteligence na robu in v oblaku ter njihove ustrezne primere uporabe
- Prepoznali značilnosti in zmogljivosti različnih družin SLM-ov
- Analizirali zahteve glede strojne opreme za uvedbo robne umetne inteligence

### 🛠️ **Tehnične veščine**
- Uvajali SLM-e na različnih platformah (Windows, mobilne naprave, vgrajeni sistemi, hibridni sistemi oblak–rob)
- Optimizirali modele za omejitve robnih naprav s kvantizacijo, obrezovanjem in stiskanjem
- Izdelali produkcijsko pripravljene aplikacije robne umetne inteligence s spremljanjem in prilagajanjem obsega
- Zgradili večagentne sisteme in ogrodja za klicanje funkcij za zahtevne poteke dela

### 🏗️ **Praktična izvedba**
- Ustvarili klepetalne aplikacije z lokalnim preklapljanjem med modeli in upravljanjem pogovorov
- Razvili sisteme RAG (generiranja z obogatitvijo pridobivanja) z lokalno obdelavo dokumentov
- Zgradili usmerjevalnike modelov, ki inteligentno izbirajo med specializiranimi modeli umetne inteligence
- Zasnovali ogrodja API z odzivanjem v toku, spremljanjem stanja in obravnavo napak

### 🚀 **Uvedba v produkcijo**
- Vzpostavili cevovode SLMOps za različice modelov, testiranje in uvajanje
- Uvedli najboljše varnostne prakse za aplikacije robne umetne inteligence
- Zasnovali razširljive arhitekture, ki uravnotežijo obdelavo na robu in v oblaku
- Ustvarili strategije spremljanja in vzdrževanja za produkcijske sisteme robne umetne inteligence

## Učni izidi

Po zaključku tečaja boste usposobljeni za:

### **Tehnično mojstrstvo**
✅ **Uvajanje produkcijsko pripravljenih rešitev robne umetne inteligence** na platformah Windows, mobilnih in vgrajenih platformah  
✅ **Ocenjevanje optimizacije modelov za omejitve robnih naprav**, vključno z njenim vplivom na velikost, zakasnitev in kakovost izvajanja nalog
✅ **Izdelavo inteligentnih agentskih sistemov** s klicanjem funkcij in orkestracijo več modelov  
✅ **Ustvarjanje razširljivih hibridnih arhitektur roba in oblaka** za poslovne aplikacije

### **Uporaba v industriji**
✅ **Zasnovo proizvodnih rešitev** za prediktivno vzdrževanje in nadzor kakovosti  
✅ **Razvoj aplikacij za zdravstvo** z obdelavo podatkov o pacientih, skladno z zahtevami glede zasebnosti  
✅ **Izdelavo avtomobilskih sistemov** za odločanje v realnem času in varnost  
✅ **Ustvarjanje infrastrukture pametnih mest** za promet, varnost in spremljanje okolja

### **Napredovanje v karieri**
✅ **Arhitekt rešitev robne umetne inteligence**: Zasnova celovitih strategij robne umetne inteligence  
✅ **Inženir strojnega učenja (specializacija za robne naprave)**: Optimizacija in uvajanje modelov v robnih okoljih  
✅ **Razvijalec umetne inteligence interneta stvari**: Ustvarjanje inteligentnih sistemov interneta stvari z lokalno obdelavo  
✅ **Razvijalec mobilne umetne inteligence**: Izdelava mobilnih aplikacij z umetno inteligenco in lokalnim sklepanjem

## Zasnova tečaja

Ta tečaj sledi **postopnemu pristopu k mojstrstvu**:

### **1. faza: Osnove** (Moduli 01–02)
Zgradite konceptualno razumevanje in spoznajte družine modelov

### **2. faza: Izvedba** (Moduli 03–04) 
Osvojite tehnike uvajanja in optimizacije

### **3. faza: Produkcija** (Moduli 05–06)
Spoznajte SLMOps in napredna agentska ogrodja

### **4. faza: Specializacija** (Moduli 07–08)
Izvedba za posamezne platforme in obsežni primeri

## Merila uspeha

Spremljajte svoj napredek s temi konkretnimi rezultati:

- **Projekti za portfelj**: Dokončajte in dokumentirajte eno ali več vzorčnih aplikacij
- **Primerjalni preizkusi zmogljivosti**: Izmerite zakasnitev modela in porabo virov na izbrani robni napravi
- **Ciljne platforme za uvajanje**: Aplikacije, ki delujejo na platformah Windows, mobilnih in vgrajenih platformah
- **Pripravljenost za podjetja**: Rešitve z ogrodji za spremljanje, prilagajanje obsega in varnost

## Začetek

Ste pripravljeni spremeniti svoje razumevanje uvajanja umetne inteligence? Vaša pot se začne z modulom **[Modul 01: Osnove EdgeAI](./Module01/README.md)**, kjer boste spoznali tehnične temelje, ki omogočajo robno umetno inteligenco, in preučili primere uporabe iz resničnega sveta, ki jih predstavljajo vodilna podjetja v industriji.

**Naslednji korak**: [📚 Modul 01 – Osnove EdgeAI →](./Module01/README.md)

---

**Prihodnost umetne inteligence je lokalna, takojšnja in zasebna. Osvojite robno umetno inteligenco in ustvarite naslednjo generacijo inteligentnih aplikacij.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->