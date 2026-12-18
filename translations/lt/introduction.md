# Įvadas į Edge AI pradedantiesiems

![Įvadas į Edge AI](../../translated_images/lt/cover.eb18d1b9605d754b.webp)

Sveiki atvykę į jūsų kelionę po **kraštinį dirbtinį intelektą** – revoliucinį metodą, kuris suteikia DI galią ten, kur kuriami duomenys ir reikia priimti sprendimus. Šiame įvade padėsite pagrindus, padėsiančius suprasti, kodėl Edge AI yra išmaniosios kompiuterijos ateitis ir kaip išmokti jį įgyvendinti.

## Kas yra Edge AI?

Edge AI iš esmės keičia tradicinį debesija pagrįstą DI apdorojimą ir pereina prie **vietinio intelekto įrenginyje**. Užuot siuntęs duomenis į tolimus serverius, Edge AI apdoroja informaciją tiesiogiai kraštiniuose įrenginiuose – išmaniuosiuose telefonuose, daiktų interneto jutikliuose, pramonės įrangoje, autonominėse transporto priemonėse ir įterptosiose sistemose.

### Edge AI paradigma

```
Traditional AI:     Device → Cloud → Processing → Response → Device
Edge AI:           Device → Local Processing → Immediate Response
```

Kai programa išvadas generuoja vietoje, užuot kreipusis į debesijos paslaugą, ji gali išvengti tinklo delsos:
- **Mažesnė delsa** kai modelis ir reikiami duomenys pasiekiami vietoje; tikrasis atsako laikas priklauso nuo įrenginio ir darbo krūvio
- **Didesnė duomenų kontrolė** nes programa gali apdoroti duomenis vietoje, o ne siųsti juos į debesijos paslaugą
- **Veikimas neprisijungus** kai programai, modeliui ir jo priklausomybėms nereikia tinklo ryšio
- **Mažiau perduodamų duomenų** ir galimai mažesnis debesijos skaičiavimo išteklių naudojimas, atsižvelgiant į vietinės aparatinės įrangos, energijos ir priežiūros sąnaudas

## Kodėl Edge AI svarbus dabar

### Tobula inovacijų audra

Trys technologinės tendencijos susiliejo ir pavertė Edge AI ne tik įmanomu, bet ir būtinu:

1. **Aparatinės įrangos revoliucija**: Šiuolaikiniai mikroschemų rinkiniai (Apple Silicon, Qualcomm Snapdragon, NVIDIA Jetson) dabar turi DI spartinimo funkcijas kompaktiškuose ir energiją taupančiuose įrenginiuose
2. **Modelių optimizavimas**: Mažieji kalbos modeliai (SLM) gali sumažinti diegimo reikalavimus, tačiau kokybė ir išteklių naudojimas priklauso nuo modelio, užduoties, aparatinės įrangos ir optimizavimo metodo
3. **Realaus pasaulio poreikiai**: Pramonės šakoms reikia momentinio, privataus ir patikimo DI, kurio debesijos sprendimai negali užtikrinti

### Svarbiausi verslo veiksniai

**Privatumas ir atitiktis reikalavimams**
- Sveikatos priežiūra: apsaugoti pacientų informaciją ir laikytis organizacijai bei diegimui taikomų reikalavimų
- Finansai: taikyti duomenų valdymo ir jų saugojimo vietos reikalavimus operacijų apdorojimui
- Gamyba: apsaugoti veiklos ir nuosavybės teise saugomus duomenis nuo neteisėtos prieigos

**Našumo reikalavimai**
- Autonominės transporto priemonės: gyvybiškai svarbūs sprendimai per milisekundes
- Pramonės automatizavimas: kokybės kontrolė ir saugos stebėjimas realiuoju laiku
- Žaidimai ir AR/VR: įtraukiančiai patirčiai būtina, kad delsa būtų nepastebima

**Ekonominis efektyvumas**
- Telekomunikacijos: milijonų daiktų interneto jutiklių rodmenų apdorojimas vietoje
- Mažmeninė prekyba: parduotuvių analizė be didelių pralaidumo sąnaudų
- Išmanieji miestai: paskirstytasis intelektas tūkstančiuose įrenginių

## Edge AI keičiamos pramonės šakos

### 🏭 **Gamyba ir Pramonė 4.0**
- **Nuspėjamoji priežiūra**: Pramonės įrangos DI modeliai numato gedimus dar prieš jiems įvykstant
- **Kokybės kontrolė**: Defektų aptikimas gamybos linijose realiuoju laiku
- **Saugos stebėjimas**: Momentinis pavojų aptikimas ir reagavimas į juos
- **Tiekimo grandinė**: Išmanus atsargų valdymas kiekviename grandinės taške

**Pavyzdinis naudojimo atvejis**: Vietinis modelis gali analizuoti įrangos jutiklių duomenis ir padėti aptikti sąlygas, kurias turėtų ištirti priežiūros komanda.

### 🏥 **Sveikatos priežiūra ir medicinos prietaisai**
- **Diagnostinis vaizdinimas**: DI paremta rentgeno ir MRT vaizdų analizė priežiūros vietoje
- **Pacientų stebėjimas**: Nuolatinis sveikatos būklės vertinimas naudojant nešiojamuosius įrenginius
- **Pagalba atliekant operacijas**: Realaus laiko rekomendacijos procedūrų metu
- **Vaistų kūrimas**: Molekulinių simuliacijų apdorojimas vietoje

**Pavyzdinis naudojimo atvejis**: Vaizdinimo darbo eiga gali vykdyti modelį netoli įrenginio, kad padėtų teikti vaizdus pirmenybine tvarka klinikinei peržiūrai. Bet kokiam klinikiniam naudojimui būtinas tinkamas patvirtinimas ir priežiūra.

### 🚗 **Autonominės sistemos ir transportas**
- **Savaeigės transporto priemonės**: Per sekundės dalis priimami navigacijos ir saugos sprendimai
- **Eismo valdymas**: Išmanus sankryžų valdymas ir eismo srautų optimizavimas
- **Transporto parkų veikla**: Maršrutų optimizavimas ir transporto priemonių būklės stebėjimas realiuoju laiku
- **Logistika**: Autonominiai sandėlių robotai ir pristatymo sistemos

**Pavyzdinis naudojimo atvejis**: Transporto priemonė gali vietoje apdoroti jutiklių duomenis, kad palaikytų navigacijos ir vairuotojo pagalbos funkcijas. Svarbioms saugai sistemoms būtinas griežtas patvirtinimas.

### 🏙️ **Išmanieji miestai ir infrastruktūra**
- **Visuomenės saugumas**: Grėsmių aptikimas ir reagavimas į ekstremalias situacijas realiuoju laiku
- **Energijos valdymas**: Išmaniojo elektros tinklo optimizavimas ir atsinaujinančiosios energijos integravimas
- **Aplinkos stebėjimas**: Oro kokybės, triukšmo taršos ir klimato stebėjimas
- **Miesto planavimas**: Eismo srautų analizė ir infrastruktūros optimizavimas

**Pavyzdinis naudojimo atvejis**: Eismo sistema gali vietoje apdoroti kamerų arba jutiklių duomenis ir bendrinti tik eismo valdymui reikalingą informaciją.

### 📱 **Vartotojų technologijos ir mobilieji įrenginiai**
- **Išmaniųjų telefonų DI**: Geresnė fotografija, balso asistentai ir personalizavimas
- **Išmanieji namai**: Išmaniosios automatizavimo ir apsaugos sistemos
- **Nešiojamieji įrenginiai**: Sveikatos stebėjimas ir fizinio pasirengimo optimizavimas
- **Žaidimai**: Grafikos tobulinimas ir žaidimo eigos optimizavimas realiuoju laiku

**Pavyzdinis naudojimo atvejis**: Telefonuose ir kompiuteriuose vaizdų bei kalbos modeliai gali veikti vietoje, pavyzdžiui, vaizdams pagerinti ar tekstui versti.

## Mažieji kalbos modeliai: Edge AI varomoji jėga

### Kas yra mažieji kalbos modeliai (SLM)?

Mažieji kalbos modeliai (SLM) yra kalbos modeliai, sukurti arba pritaikyti naudoti mažiau išteklių nei daugelis didžiųjų kalbos modelių. Jų dydis ir galimybės skiriasi priklausomai nuo modelio:

- **Phi-4**: 14B parametrų modelių šeimos narys, skirtas samprotavimo ir kalbos užduotims
- **Gemma 3**: Google modelių šeima; jos variantai skiriasi dydžiu ir galimybėmis
- **Mistral**: Kalbos modelių šeima; patikrinkite pasirinkto modelio licenciją ir diegimo reikalavimus
- **Qwen**: Daugiakalbių modelių šeima; galimybės ir licencijos skiriasi priklausomai nuo versijos

### SLM pranašumas

| Savybė | Didieji kalbos modeliai | Mažieji kalbos modeliai |
|------------|----------------------|----------------------|
| **Dydis** | Dažnai dideli, tačiau priklauso nuo modelio | Dažnai mažesni, tačiau priklauso nuo modelio |
| **Atmintis** | Priklauso nuo modelio, konteksto ir aptarnavimo sąrankos | Priklauso nuo modelio, kvantavimo, konteksto ir vykdymo aplinkos |
| **Išvadų generavimo sparta** | Išmatuokite ją pasirinktam modeliui ir darbo krūviui | Išmatuokite ją tiksliniame įrenginyje ir darbo krūviui |
| **Diegimas** | Dažniausiai talpinami serveriuose | Gali veikti kompiuteriuose, telefonuose ar įterptuosiuose įrenginiuose, atitinkančiuose jų reikalavimus |
| **Kaina** | Gali būti nuolatinių talpinimo ir naudojimo išlaidų | Padeda išvengti dalies debesijos išvadų generavimo išlaidų, bet vis tiek naudojama vietinė aparatinė įranga ir energija |
| **Privatumas** | Duomenų tvarkymas priklauso nuo paslaugos ir jos konfigūracijos | Tinkamai sukonfigūravus programą, apdorojant duomenis vietoje jie gali likti įrenginyje |

### Realaus našumo įvertinimas

SLM gali atlikti naudingas užduotis ribotų išteklių aparatinėje įrangoje, tačiau nėra vieno našumo rodiklio, tinkančio visiems modeliams ir užduotims. Palyginkite kandidatus naudodami reprezentatyvias užklausas ir išmatuokite delsą, kokybę bei išteklių naudojimą aparatinėje įrangoje, kurioje planuojate juos diegti.

Priklausomai nuo modelio ir vykdymo aplinkos, SLM pagrįstos programos gali palaikyti pokalbius, programavimo pagalbą, vertimą ir dokumentų santraukų rengimą.

## Mokymosi tikslai

Baigę šį pradedantiesiems skirtą EdgeAI kursą, galėsite:

### 🎯 **Pagrindinės žinios**
- Suprasti techninius ir verslo veiksnius, skatinančius Edge AI diegimą
- Palyginti kraštinio ir debesijos DI architektūras bei tinkamus jų naudojimo atvejus
- Nustatyti skirtingų SLM šeimų ypatybes ir galimybes
- Išanalizuoti Edge AI diegimo aparatinės įrangos reikalavimus

### 🛠️ **Techniniai įgūdžiai**
- Diegti SLM įvairiose platformose (Windows, mobiliosios, įterptosios ir mišrios debesijos bei kraštinės platformos)
- Optimizuoti modelius kraštinės aplinkos apribojimams taikant kvantavimą, genėjimą ir glaudinimą
- Kurti paruoštas naudoti Edge AI programas su stebėjimo ir mastelio keitimo funkcijomis
- Kurti kelių agentų sistemas ir funkcijų iškvietimo sistemas sudėtingoms darbo eigoms

### 🏗️ **Praktinis įgyvendinimas**
- Kurti pokalbių programas su vietinių modelių perjungimu ir pokalbių valdymu
- Kurti RAG (paieška papildyto generavimo) sistemas su vietiniu dokumentų apdorojimu
- Kurti modelių parinkiklius, kurie sumaniai pasirenka tinkamiausius specializuotus DI modelius
- Kurti API sistemas su duomenų srautu, veikimo būklės stebėjimu ir klaidų apdorojimu

### 🚀 **Diegimas gamybinėje aplinkoje**
- Kurti SLMOps procesus modelių versijoms valdyti, testuoti ir diegti
- Taikyti geriausią saugos praktiką Edge AI programose
- Kurti keičiamo mastelio architektūras, kuriose subalansuotas kraštinis ir debesijos apdorojimas
- Kurti gamybinėje aplinkoje veikiančių Edge AI sistemų stebėjimo ir priežiūros strategijas

## Mokymosi rezultatai

Baigę kursą, galėsite:

### **Techninis meistriškumas**
✅ **Diegti gamybinei aplinkai paruoštus Edge AI sprendimus** Windows, mobiliųjų ir įterptųjų įrenginių platformose  
✅ **Įvertinti modelių optimizavimą pagal kraštinės aplinkos apribojimus**, įskaitant poveikį dydžiui, delsai ir užduoties kokybei
✅ **Kurti išmaniąsias agentų sistemas** su funkcijų iškvietimu ir kelių modelių orkestravimu  
✅ **Kurti keičiamo mastelio hibridines kraštines ir debesijos architektūras** įmonių programoms

### **Taikymas pramonės šakose**
✅ **Projektuoti gamybos sprendimus** nuspėjamajai priežiūrai ir kokybės kontrolei  
✅ **Kurti sveikatos priežiūros programas** su privatumo reikalavimus atitinkančiu pacientų duomenų apdorojimu  
✅ **Kurti automobilių sistemas** sprendimams realiuoju laiku priimti ir saugai užtikrinti  
✅ **Kurti išmaniųjų miestų infrastruktūrą** eismui, saugumui ir aplinkai stebėti

### **Karjeros galimybės**
✅ **EdgeAI sprendimų architektas**: Kurti išsamias Edge AI strategijas  
✅ **ML inžinierius (specializacija – Edge)**: Optimizuoti ir diegti modelius kraštinėje aplinkoje  
✅ **Daiktų interneto DI kūrėjas**: Kurti išmaniąsias daiktų interneto sistemas su vietiniu apdorojimu  
✅ **Mobiliųjų DI programų kūrėjas**: Kurti DI pagrįstas mobiliąsias programas su vietiniu išvadų generavimu

## Kurso struktūra

Šiame kurse taikomas **nuoseklaus meistriškumo ugdymo metodas**:

### **1 etapas: pagrindai** (01–02 moduliai)
Įgykite koncepcinių žinių ir susipažinkite su modelių šeimomis

### **2 etapas: įgyvendinimas** (03–04 moduliai) 
Išmokite diegimo ir optimizavimo metodų

### **3 etapas: gamybinė aplinka** (05–06 moduliai)
Sužinokite apie SLMOps ir pažangias agentų sistemas

### **4 etapas: specializacija** (07–08 moduliai)
Konkrečioms platformoms pritaikytas įgyvendinimas ir išsamūs pavyzdžiai

## Sėkmės rodikliai

Stebėkite pažangą pagal šiuos konkrečius rezultatus:

- **Projektai aplankui**: Užbaikite ir dokumentuokite vieną ar kelias pavyzdines programas
- **Našumo palyginimai**: Išmatuokite modelio delsą ir išteklių naudojimą pasirinktame kraštiniame įrenginyje
- **Diegimo tikslai**: Programos, veikiančios Windows, mobiliųjų ir įterptųjų įrenginių platformose
- **Parengtis įmonės poreikiams**: Sprendimai su stebėjimo, mastelio keitimo ir saugos sistemomis

## Pradėkite

Pasiruošę pagilinti supratimą apie DI diegimą? Jūsų kelionė prasideda nuo **[01 modulio: EdgeAI pagrindai](./Module01/README.md)**, kuriame susipažinsite su techniniais pagrindais, leidžiančiais naudoti Edge AI, ir nagrinėsite pirmaujančių pramonės įmonių realius atvejus.

**Kitas žingsnis**: [📚 01 modulis – EdgeAI pagrindai →](./Module01/README.md)

---

**DI ateitis yra vietinė, momentinė ir privati. Įvaldykite Edge AI, kad kurtumėte naujos kartos išmaniąsias programas.**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->