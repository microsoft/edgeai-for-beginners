# Serva-AI sissejuhatus algajatele

![Sissejuhatus serva-AI-sse](../../translated_images/et/cover.eb18d1b9605d754b.webp)

Tere tulemast teekonnale, kus tutvud **serva-tehisintellektiga** – revolutsioonilise lähenemisviisiga, mis toob tehisintellekti võimalused otse sinna, kus andmeid luuakse ja otsuseid tuleb teha. See sissejuhatus loob aluse mõistmaks, miks serva-AI on intelligentse andmetöötluse tulevik ja kuidas saad õppida seda rakendama.

## Mis on serva-AI?

Serva-AI tähendab põhjalikku üleminekut traditsiooniliselt pilvepõhiselt tehisintellekti andmetöötluselt **kohalikule seadmesisesele intelligentsusele**. Selle asemel, et saata andmeid kaugel asuvatesse serveritesse, töötleb serva-AI teavet otse servaseadmetes – nutitelefonides, asjade interneti andurites, tööstusseadmetes, autonoomsetes sõidukites ja manussüsteemides.

### Serva-AI paradigma

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kui rakendus teeb järeldusi kohapeal, selle asemel et pilveteenust välja kutsuda, saab see vältida võrgu edasi-tagasi päringut:
- **Väiksem latentsus** kui mudel ja vajalikud andmed on kohapeal saadaval; tegelik reageerimisaeg sõltub seadmest ja töökoormusest
- **Suurem kontroll andmete üle** sest rakendus saab neid töödelda kohapeal, selle asemel et saata pilveteenusesse
- **Võrguühenduseta toimimine** kui rakendus, mudel ja selle sõltuvused ei vaja võrguühendust
- **Vähem andmeedastust** ja potentsiaalselt väiksem pilvearvutuse kasutus, arvestades samas kohaliku riistvara, energiakulu ja hoolduskulusid

## Miks on serva-AI praegu oluline?

### Uuenduste täiuslik torm

Kolm tehnoloogilist suundumust on kokku langenud ja muutnud serva-AI mitte lihtsalt võimalikuks, vaid hädavajalikuks:

1. **Riistvararevolutsioon**: Tänapäevased kiibistikud (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) sisaldavad nüüd kompaktsetes ja energiatõhusates pakettides tehisintellekti kiirendust
2. **Mudelite optimeerimine**: Väikesed keelemudelid (SLM-id) võivad vähendada juurutusnõudeid, kuid kvaliteet ja ressursikasutus sõltuvad mudelist, ülesandest, riistvarast ja optimeerimismeetodist
3. **Nõudlus päriselus**: Tööstusharud vajavad kohest, privaatset ja töökindlat tehisintellekti, mida pilvelahendused ei suuda pakkuda

### Olulised ärilised ajendid

**Privaatsus ja vastavus nõuetele**
- Tervishoid: kaitse patsiendiandmeid ja järgi organisatsiooni ning juurutuse suhtes kehtivaid nõudeid
- Finantsvaldkond: rakenda tehingute töötlemisel andmehalduse ja andmete asukoha nõudeid
- Tootmine: kaitse operatiiv- ja omandiandmeid volitamata juurdepääsu eest

**Jõudlusnõuded**
- Autonoomsed sõidukid: elu päästvad otsused millisekunditega
- Tööstusautomaatika: reaalajas kvaliteedikontroll ja ohutuse jälgimine
- Mängimine ja AR/VR: kaasahaaravad kogemused nõuavad tajutava viivituseta toimimist

**Majanduslik tõhusus**
- Telekommunikatsioon: miljonite asjade interneti andurite näitude kohalik töötlemine
- Jaekaubandus: kauplusesisene analüütika ilma suurte ribalaiuskuludeta
- Nutikad linnad: hajutatud intelligentsus tuhandetes seadmetes

## Serva-AI muudab tööstusharusid

### 🏭 **Tootmine ja Industry 4.0**
- **Ennustav hooldus**: Tööstusseadmetes töötavad tehisintellektimudelid ennustavad rikkeid enne nende tekkimist
- **Kvaliteedikontroll**: Tootmisliinidel reaalajas toimuv defektide tuvastamine
- **Ohutuse jälgimine**: Ohtude viivitamatu tuvastamine ja neile reageerimine
- **Tarneahel**: Arukas laohaldus igas tarneahela punktis

**Kasutusnäide**: Kohalik mudel saab analüüsida seadmeandurite andmeid ja aidata märgistada tingimusi, mida hooldusmeeskond peaks uurima.

### 🏥 **Tervishoid ja meditsiiniseadmed**
- **Diagnostiline kuvamine**: Tehisintellektil põhinev röntgeni- ja MRT-piltide analüüs ravikohas
- **Patsientide jälgimine**: Tervise pidev hindamine kantavate seadmete abil
- **Kirurgiline abi**: Protseduuride ajal reaalajas antavad juhised
- **Ravimite avastamine**: Molekulaarsete simulatsioonide kohalik töötlemine

**Kasutusnäide**: Pildivoo töötlus võib käivitada mudeli seadme lähedal, et aidata pilte kliiniliseks ülevaatuseks tähtsuse järjekorda seada. Kliiniline kasutus eeldab nõuetekohast valideerimist ja järelevalvet.

### 🚗 **Autonoomsed süsteemid ja transport**
- **Isejuhtivad sõidukid**: Navigeerimist ja ohutust puudutavate otsuste tegemine sekundi murdosaga
- **Liikluse korraldamine**: Arukas ristmike juhtimine ja liiklusvoo optimeerimine
- **Sõidukipargi haldus**: Marsruutide reaalajas optimeerimine ja sõidukite seisukorra jälgimine
- **Logistika**: Autonoomsed laorobotid ja kohaletoimetamissüsteemid

**Kasutusnäide**: Sõiduk saab navigeerimise ja juhiabisüsteemide toetamiseks anduriandmeid kohapeal töödelda. Ohutuskriitilised süsteemid vajavad põhjalikku valideerimist.

### 🏙️ **Nutikad linnad ja taristu**
- **Avalik ohutus**: Ohtude reaalajas tuvastamine ja hädaolukordadele reageerimine
- **Energiahaldus**: Nutikate elektrivõrkude optimeerimine ja taastuvenergia lõimimine
- **Keskkonnaseire**: Õhukvaliteedi, mürasaaste ja kliima jälgimine
- **Linnaplaneerimine**: Liiklusvoo analüüs ja taristu optimeerimine

**Kasutusnäide**: Liiklussüsteem saab kaamera- või anduriandmeid kohapeal töödelda ja jagada ainult liikluse korraldamiseks vajalikku teavet.

### 📱 **Tarbijatehnoloogia ja mobiilseadmed**
- **Nutitelefoni tehisintellekt**: Täiustatud fotograafia, hääleassistendid ja isikupärastamine
- **Nutikad kodud**: Arukas automaatika ja turvasüsteemid
- **Kantavad seadmed**: Tervise jälgimine ja füüsilise vormi optimeerimine
- **Mängimine**: Graafika täiustamine ja mängimise optimeerimine reaalajas

**Kasutusnäide**: Telefonid ja arvutid saavad piltide täiustamise või tõlkimise taoliste funktsioonide jaoks pilti- ja keelemudeleid kohapeal käitada.

## Väikesed keelemudelid: serva-AI mootor

### Mis on väikesed keelemudelid (SLM-id)?

Väikesed keelemudelid (SLM-id) on keelemudelid, mis on loodud või kohandatud kasutama vähem ressursse kui paljud suured keelemudelid. Nende suurus ja võimekus on mudeliti erinev:

- **Phi-4**: 14B parameetriga mudeliperekonna liige, mis on loodud arutlus- ja keeletöötlusülesannete jaoks
- **Gemma 3**: Google'i mudeliperekond, mille eri variantidel on erinev suurus ja võimekus
- **Mistral**: Keelemudelite perekond; kontrolli valitud mudeli litsentsi ja juurutusnõudeid
- **Qwen**: Mitmekeelne mudeliperekond, mille võimekus ja litsentsid sõltuvad versioonist

### SLM-ide eelised

| Võimekus | Suured keelemudelid | Väikesed keelemudelid |
|------------|----------------------|----------------------|
| **Suurus** | Sageli suur, kuid sõltub mudelist | Sageli väiksem, kuid sõltub mudelist |
| **Mälu** | Sõltub mudelist, kontekstist ja teeninduskeskkonna seadistusest | Sõltub mudelist, kvantimisest, kontekstist ja käituskeskkonnast |
| **Järelduste kiirus** | Mõõda seda valitud mudeli ja töökoormuse puhul | Mõõda seda sihtseadmes ja töökoormuse puhul |
| **Juurutus** | Tavaliselt majutatakse serverites | Saab käitada nõuetele vastavates arvutites, telefonides või manusseadmetes |
| **Kulu** | Võib hõlmata jooksvaid majutus- ja kasutuskulusid | Vähendab osa pilves järelduste tegemise kuludest, kuid kasutab endiselt kohalikku riistvara ja energiat |
| **Privaatsus** | Andmete käitlemine sõltub teenusest ja konfiguratsioonist | Kui rakendus on vastavalt seadistatud, võib kohalik töötlus hoida andmeid seadmes |

### Jõudluse tegelikkuse kontroll

SLM-id saavad piiratud võimekusega riistvaral kasulikku tööd teha, kuid pole ühtainsat jõudlusnäitajat, mis kehtiks kõigi mudelite ja ülesannete puhul. Võrdle kandidaate tüüpiliste viipadega ning mõõda latentsust, kvaliteeti ja ressursikasutust riistvaral, millele kavatsed lahenduse juurutada.

Olenevalt mudelist ja käituskeskkonnast saavad SLM-rakendused toetada vestlust, koodiabi, tõlkimist ja dokumentide kokkuvõtete tegemist.

## Õpieesmärgid

Pärast selle algajatele mõeldud EdgeAI kursuse läbimist oskad:

### 🎯 **Põhiteadmised**
- Mõista serva-AI kasutuselevõtu tehnilisi ja ärilisi ajendeid
- Võrrelda serva- ja pilvepõhise tehisintellekti arhitektuure ning nende sobivaid kasutusjuhtumeid
- Teha kindlaks eri SLM-perekondade omadused ja võimekuse
- Analüüsida serva-AI juurutuse riistvaranõudeid

### 🛠️ **Tehnilised oskused**
- Juurutada SLM-e eri platvormidel (Windows, mobiilseadmed, manusseadmed, pilve ja serva hübriidlahendused)
- Optimeerida mudeleid servaseadmete piirangute jaoks kvantimise, kärpimise ja tihendamise abil
- Rakendada tootmiskõlblikke serva-AI rakendusi koos seire ja skaleerimisega
- Luua keerukate töövoogude jaoks mitmeagendilisi süsteeme ja funktsioonikutse raamistikke

### 🏗️ **Praktiline rakendamine**
- Luua vestlusrakendusi, milles saab kohalikke mudeleid vahetada ja vestlusi hallata
- Arendada RAG-i (otsingupõhine genereerimine) süsteeme koos kohaliku dokumenditöötlusega
- Luua mudelisuunajaid, mis valivad arukalt spetsialiseeritud tehisintellektimudelite vahel
- Kavandada API-raamistikke, mis toetavad voogedastust, seisundi jälgimist ja veakäsitlust

### 🚀 **Tootmiskeskkonda juurutamine**
- Luua SLMOps-töövooge mudelite versioonihalduse, testimise ja juurutamise jaoks
- Rakendada serva-AI rakenduste turbe parimaid tavasid
- Kavandada skaleeritavaid arhitektuure, mis tasakaalustavad servas ja pilves toimuvat töötlust
- Luua tootmiskeskkonna serva-AI süsteemide seire- ja hooldusstrateegiaid

## Õpitulemused

Kursuse läbimisel oled valmis:

### **Tehniline meisterlikkus**
✅ **Juurutama tootmiskõlblikke serva-AI lahendusi** Windowsi, mobiil- ja manustatud platvormidel  
✅ **Hindama mudelite optimeerimist servaseadmete piirangute jaoks**, sealhulgas selle mõju suurusele, latentsusele ja ülesande kvaliteedile
✅ **Ehitama intelligentseid agendisüsteeme** funktsioonikutsete ja mitme mudeli orkestreerimisega  
✅ **Looma skaleeritavaid serva ja pilve hübriidarhitektuure** ettevõtterakenduste jaoks

### **Valdkondlikud rakendused**
✅ **Kavandama tootmislahendusi** ennustava hoolduse ja kvaliteedikontrolli jaoks  
✅ **Arendama tervishoiurakendusi** patsiendiandmete privaatsusnõuetele vastavaks töötlemiseks  
✅ **Ehitama autotööstuse süsteeme** reaalajas otsuste tegemiseks ja ohutuse tagamiseks  
✅ **Looma nutika linna taristut** liikluse, ohutuse ja keskkonna jälgimiseks

### **Karjääri edendamine**
✅ **Serva-AI lahenduste arhitekt**: Kavanda terviklikke serva-AI strateegiaid  
✅ **Masinõppeinsener (serva-arvutuse spetsialiseerumisega)**: Optimeeri ja juuruta mudeleid servakeskkondadesse  
✅ **Asjade interneti tehisintellekti arendaja**: Loo arukaid kohaliku töötlusega asjade interneti süsteeme  
✅ **Mobiilse tehisintellekti arendaja**: Loo kohaliku järelduste tegemisega tehisintellektil põhinevaid mobiilirakendusi

## Kursuse ülesehitus

See kursus järgib **järk-järgulise meisterlikkuse saavutamise lähenemisviisi**:

### **1. etapp: alused** (Moodulid 01–02)
Loo kontseptuaalne arusaam ja tutvu mudeliperekondadega

### **2. etapp: rakendamine** (Moodulid 03–04) 
Õpi põhjalikult juurutus- ja optimeerimistehnikaid

### **3. etapp: tootmiskeskkond** (Moodulid 05–06)
Õpi SLMOps-i ja täiustatud agendiraamistikke

### **4. etapp: spetsialiseerumine** (Moodulid 07–08)
Platvormipõhine rakendamine ja põhjalikud näited

## Edu mõõdikud

Jälgi oma edusamme järgmiste konkreetsete tulemuste abil:

- **Portfelliprojektid**: Loo ja dokumenteeri üks või mitu näidisrakendust
- **Jõudluse võrdlusnäitajad**: Mõõda mudeli latentsust ja ressursikasutust valitud servaseadmes
- **Juurutuse sihtplatvormid**: Windowsis, mobiil- ja manustatud platvormidel töötavad rakendused
- **Ettevõttevalmidus**: Seire, skaleerimise ja turberaamistikega lahendused

## Alustamine

Kas oled valmis muutma oma arusaama tehisintellekti juurutamisest? Sinu teekond algab moodulist **[Moodul 01: serva-AI alused](./Module01/README.md)**, kus tutvud serva-AI võimalikuks tegevate tehniliste alustega ning uurid valdkonna liidrite tegelikke juhtumiuuringuid.

**Järgmine samm**: [📚 Moodul 01 – serva-AI alused →](./Module01/README.md)

---

**Tehisintellekti tulevik on kohalik, kohene ja privaatne. Õpi serva-AI-d valdama, et luua järgmise põlvkonna intelligentseid rakendusi.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->