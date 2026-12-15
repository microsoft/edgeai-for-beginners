# Poglavje 02: Osnove majhnih jezikovnih modelov 

To obsežno uvodno poglavje ponuja nujen pregled majhnih jezikovnih modelov (SLM), zajema teoretična načela, praktične strategije implementacije in rešitve za uvedbo v produkcijsko okolje. Poglavje vzpostavlja ključno temeljno znanje za razumevanje sodobnih učinkovitih arhitektur umetne inteligence in njihovo strateško uvajanje v različnih računalniških okoljih.

## Zasnova poglavja in okvir za postopno učenje

### **[Razdelek 1: Osnove družine Microsoft Phi](./01.PhiFamily.md)**
Uvodni razdelek predstavlja prelomno Microsoftovo družino modelov Phi in pokaže, kako kompaktni, učinkoviti modeli dosegajo izjemne rezultate ob bistveno manjših računalniških zahtevah. Ta temeljni razdelek obravnava:

- **Razvoj filozofije zasnove**: Celovit pregled razvoja Microsoftove družine Phi od Phi-1 do Phi-4 s poudarkom na revolucionarni metodi učenja z »učbeniško kakovostnimi« podatki in skaliranju v času sklepanja
- **Arhitektura, usmerjena v učinkovitost**: Podrobna analiza optimizacije učinkovitosti parametrov, zmožnosti večmodalne integracije in optimizacij za določeno strojno opremo, vključno s procesorji CPU, grafičnimi procesorji GPU in robnimi napravami
- **Specializirane zmožnosti**: Poglobljena obravnava različic modelov Phi ter ločena predstavitev Phi Silica in podprtega API-ja sistema Windows

Ta razdelek predstavi temeljno načelo, da lahko učinkovitost in zmogljivosti modelov sobivajo zaradi inovativnih metod učenja in optimizacije arhitekture.

### **[Razdelek 2: Osnove družine Qwen](./02.QwenFamily.md)**
Drugi razdelek predstavlja Alibabino družino modelov Qwen in nabor njenih razpoložljivih uteži. Pred uporabo ali nadaljnjo distribucijo preverite licenco za posamezno različico modela. Ključna področja obravnave vključujejo:

- **Pregled družine modelov**: Predstavitev izbranih generacij Qwen in njihovih dokumentiranih zmožnosti
- **Napredna arhitektura za sklepanje**: Podrobna obravnava inovativnih zmožnosti »načina razmišljanja« v Qwen3, implementacij mešanice strokovnjakov in specializiranih različic za programiranje (Qwen-Coder) in matematiko (Qwen-Math)
- **Prilagodljive možnosti uvajanja**: Poglobljena analiza razponov velikosti od 0,5B do 235B parametrov, ki omogočajo uvajanje od mobilnih naprav do poslovnih gruč

Ta razdelek poudarja izbiro modela, možnosti uvajanja in pomen preverjanja kartice modela ter licence za vsako različico.

### **[Razdelek 3: Osnove družine Gemma](./03.GemmaFamily.md)**
Tretji razdelek predstavlja Googlove modele Gemma z odprtimi utežmi, ki so na voljo pod Googlovimi pogoji za Gemma. Razdelek obravnava:

- **Inovacije, ki temeljijo na raziskavah**: Celovit pregled arhitektur Gemma 3 in Gemma 3n, ki vključujeta prelomno tehnologijo vdelav po posameznih plasteh (PLE) ter strategije optimizacije, zasnovane predvsem za mobilne naprave
- **Odličnost na področju večmodalnosti**: Podrobna obravnava integracije vida in jezika, zmožnosti obdelave zvoka ter funkcijskega klicanja, ki omogočajo celovite izkušnje z umetno inteligenco
- **Modeli za mobilne naprave**: Pregled različic Gemma 3n in opomnik, da je treba preveriti zahteve glede pomnilnika za določeno izvajalno okolje

Ta razdelek pokaže, kako je mogoče najnovejša raziskovalna dognanja pretvoriti v praktične in dostopne rešitve umetne inteligence, ki omogočajo nove vrste aplikacij.

### **[Razdelek 4: Osnove družine BitNET](./04.BitNETFamily.md)**
Četrti razdelek predstavlja Microsoftov revolucionarni pristop k 1-bitni kvantizaciji, ki pomeni vrhunec uvajanja izjemno učinkovitih sistemov umetne inteligence. Ta napredni razdelek obravnava:

- **Revolucionarna kvantizacija**: Celovit pregled 1,58-bitne kvantizacije s ternarnimi utežmi {-1, 0, +1}, ki omogoča 1,37- do 6,17-kratno pohitritev in 55–82-odstotno zmanjšanje porabe energije
- **Optimizirano ogrodje za sklepanje**: Podrobna obravnava implementacije bitnet.cpp v [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), specializiranih jeder in optimizacij za več platform, ki zagotavljajo doslej nevidene izboljšave učinkovitosti
- **Vodilna vloga na področju trajnostne umetne inteligence**: Poglobljena analiza okoljskih koristi, možnosti dostopnega uvajanja in novih scenarijev uporabe, ki jih omogoča izjemna učinkovitost

Ta razdelek pokaže, kako lahko revolucionarne tehnike kvantizacije močno izboljšajo učinkovitost umetne inteligence, ne da bi pri tem ogrozile konkurenčno zmogljivost.

### **[Razdelek 5: Osnove Microsoftovega modela Mu](./05.mumodel.md)**
Peti razdelek obravnava Microsoftov prelomni model Mu, zasnovan posebej za uvajanje v napravah s sistemom Windows. Ta specializirani razdelek obravnava:

- **Arhitektura, zasnovana za naprave**: Celovit pregled Microsoftovega specializiranega modela za delovanje v napravah, vgrajenega v naprave s sistemom Windows 11
- **Integracija v sistem**: Podrobna analiza globoke integracije s sistemom Windows 11, ki prikazuje, kako lahko umetna inteligenca z izvorno implementacijo izboljša delovanje sistema
- **Zasnova, ki varuje zasebnost**: Poglobljena obravnava delovanja brez povezave, lokalne obdelave in arhitekture, ki daje prednost zasebnosti ter ohranja uporabniške podatke v napravi

Ta razdelek predstavlja Phi Silica za razvoj v sistemu Windows. Razpoložljivost in pospeševanje sta odvisna od podprte različice sistema Windows in naprave; pred izbiro ciljnega okolja za uvedbo preglejte uradno dokumentacijo.

### **[Razdelek 6: Osnove Phi-Silica](./06.phisilica.md)**
Zaključni razdelek predstavlja Microsoftov Phi Silica, model za delovanje v napravi, ki je na podprtih napravah na voljo prek API-jev Windows AI. Razdelek obravnava:

- **Podpora napravam**: Kako preveriti aktualne zahteve za sistem Windows in strojno opremo
- **Zmogljivost**: Zakaj so meritve odvisne od naprave, delovne obremenitve in tega, ali se pri sklepanju uporablja NPU ali GPU
- **Integracija za razvijalce**: Povezave do podprtega API-ja Windows AI in njegovih aktualnih primerov

Ta razdelek napotuje na aktualno dokumentacijo za Windows in ne predpostavlja nespremenljivih vrednosti hitrosti, porabe energije ali nabora API-jev.

## Celoviti učni izidi

Po koncu tega uvodnega poglavja bodo bralci obvladali:

1. **Razumevanje arhitektur**: Poglobljeno razumevanje različnih filozofij zasnove SLM-jev in njihovih posledic za scenarije uvajanja
2. **Uravnoteženje zmogljivosti in učinkovitosti**: Zmožnost strateškega odločanja pri izbiri ustreznih arhitektur modelov glede na računalniške omejitve in zahteve glede zmogljivosti
3. **Prilagodljivost pri uvajanju**: Primerjavo zmožnosti modelov, zahtev glede strojne opreme in licenčnih pogojev za družine Phi, Qwen, Gemma, BitNet in μModel
4. **Pogled v prihodnost**: Vpogled v nastajajoče trende učinkovitih arhitektur umetne inteligence in njihove posledice za strategije uvajanja naslednje generacije

## Poudarek na praktični implementaciji

Poglavje je ves čas izrazito praktično usmerjeno in vključuje:

- **Celoviti primeri kode**: Primeri implementacij za posamezne družine modelov, pripravljeni za produkcijsko uporabo, vključno s postopki dodatnega učenja, strategijami optimizacije in konfiguracijami za uvajanje
- **Celovita primerjalna analiza**: Podrobne primerjave zmogljivosti različnih arhitektur modelov, vključno z metrikami učinkovitosti, ocenami zmožnosti in optimizacijo primerov uporabe
- **Varnost za podjetja**: Varnostne implementacije za produkcijsko uporabo, strategije spremljanja in najboljše prakse za zanesljivo uvajanje
- **Integracija z ogrodji**: Praktična navodila za integracijo s priljubljenimi ogrodji, vključno s Hugging Face Transformers, vLLM, ONNX Runtime in specializiranimi orodji za optimizacijo

## Strateški tehnološki načrt

Poglavje se zaključi s pogledom v prihodnost in analizo:

- **Razvoj arhitektur**: Nastajajoči trendi pri zasnovi in optimizaciji učinkovitih modelov
- **Integracija strojne opreme**: Napredek na področju specializiranih pospeševalnikov umetne inteligence in njihov vpliv na strategije uvajanja
- **Razvoj ekosistema**: Prizadevanja za standardizacijo in izboljšave interoperabilnosti med različnimi družinami modelov
- **Uvajanje v podjetjih**: Strateški vidiki načrtovanja uvedbe umetne inteligence v organizacijah

## Scenariji uporabe v praksi

Vsak razdelek celovito obravnava praktične aplikacije:

- **Mobilno in robno računalništvo**: Optimizirane strategije uvajanja za okolja z omejenimi viri
- **Uporaba v podjetjih**: Prilagodljive rešitve za poslovno obveščanje, avtomatizacijo in podporo strankam
- **Izobraževalna tehnologija**: Dostopna umetna inteligenca za prilagojeno učenje in ustvarjanje vsebin
- **Globalno uvajanje**: Večjezične in medkulturne aplikacije umetne inteligence

## Standardi tehnične odličnosti

Poglavje poudarja implementacijo, pripravljeno za produkcijsko uporabo, z naslednjimi vidiki:

- **Obvladovanje optimizacije**: Napredne tehnike kvantizacije, optimizacija sklepanja in upravljanje virov
- **Spremljanje zmogljivosti**: Celovito zbiranje metrik, sistemi opozarjanja in analitika zmogljivosti
- **Implementacija varnosti**: Varnostni ukrepi za podjetja, varovanje zasebnosti in ogrodja za zagotavljanje skladnosti
- **Načrtovanje razširljivosti**: Strategije horizontalnega in vertikalnega skaliranja za naraščajoče računalniške potrebe

To uvodno poglavje je nujen predpogoj za napredne strategije uvajanja SLM-jev ter vzpostavlja teoretično razumevanje in praktične zmožnosti, potrebne za uspešno implementacijo. Celovita obravnava bralcem zagotavlja dobro podlago za sprejemanje premišljenih arhitekturnih odločitev in implementacijo zanesljivih, učinkovitih rešitev umetne inteligence, ki ustrezajo posebnim zahtevam njihovih organizacij ter jih pripravljajo na prihodnji tehnološki razvoj.

Poglavje premosti vrzel med najnovejšimi raziskavami na področju umetne inteligence in stvarnostjo praktičnega uvajanja ter poudarja, da lahko sodobne arhitekture SLM zagotavljajo izjemno zmogljivost ob hkratni operativni učinkovitosti, stroškovni ugodnosti in okoljski trajnosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->