# Poglavje 03: Uvajanje majhnih jezikovnih modelov (SLM)

To obsežno poglavje obravnava celoten življenjski cikel majhnih jezikovnih modelov (SLM) — od uvajanja, teoretičnih temeljev in praktičnih strategij izvedbe do produkcijskih rešitev v vsebnikih. Poglavje je razdeljeno na tri zaporedne sklope, ki bralce vodijo od osnovnih konceptov do naprednih scenarijev uvajanja.

## Zgradba poglavja in učna pot

### **[1. sklop: Napredno učenje o SLM – temelji in optimizacija](./01.SLMAdvancedLearning.md)**
Uvodni sklop postavlja teoretične temelje za razumevanje majhnih jezikovnih modelov in njihove strateške vloge pri uvajanju umetne inteligence na robnih napravah. Obravnava:

- **Okvir za razvrščanje parametrov**: Podroben pregled kategorij SLM, od mikro SLM (s 100M–1.4B parametri) do srednje velikih SLM (s 14B–30B parametri), s posebnim poudarkom na modelih, kot so Phi-4-mini-3.8B, serija Qwen3 in Google Gemma3, vključno z analizo zahtev glede strojne opreme in pomnilniškega odtisa za vsako raven modelov
- **Napredne tehnike optimizacije**: Celovit pregled metod kvantizacije z ogrodji Llama.cpp, Microsoft Olive in Apple MLX, vključno z najsodobnejšo 1-bitno kvantizacijo BitNET ter praktičnimi primeri kode, ki prikazujejo postopke kvantizacije in rezultate primerjalnih preizkusov
- **Strategije pridobivanja modelov**: Poglobljena analiza ekosistema Hugging Face in kataloga modelov Azure AI Foundry za uvajanje SLM v podjetjih, s primeri kode za programsko prenašanje modelov, preverjanje njihove veljavnosti in pretvorbo formatov
- **API-ji za razvijalce**: Primeri kode v Pythonu, C++ in C# prikazujejo, kako naložiti modele, izvajati sklepanje in jih povezati s priljubljenimi ogrodji, kot so PyTorch, TensorFlow in ONNX Runtime

Ta temeljni sklop poudarja ravnovesje med operativno učinkovitostjo, prilagodljivostjo uvajanja in stroškovno učinkovitostjo, zaradi katerega so SLM primerni za robno računalništvo. Vključuje tudi praktične primere kode, ki jih lahko razvijalci neposredno uporabijo v svojih projektih.

### **[2. sklop: Uvajanje v lokalnem okolju – rešitve s poudarkom na zasebnosti](./02.DeployingSLMinLocalEnv.md)**
Drugi sklop prehaja od teorije k praktični izvedbi in se osredotoča na strategije lokalnega uvajanja, ki dajejo prednost suverenosti podatkov in operativni neodvisnosti. Ključna področja vključujejo:

- **Univerzalna platforma Ollama**: Celovit pregled uvajanja na različnih platformah s poudarkom na razvijalcem prijaznih potekih dela, upravljanju življenjskega cikla modelov in prilagajanju z datotekami Modelfiles, vključno s popolnimi primeri integracije REST API in skriptami za avtomatizacijo CLI
- **Microsoft Foundry Local**: Rešitve za uvajanje v podjetjih z optimizacijo na osnovi ONNX, integracijo Windows ML in celovitimi varnostnimi funkcijami, s primeri kode v C# in Pythonu za integracijo v izvorne aplikacije
- **Primerjalna analiza**: Podrobna primerjava ogrodij, ki zajema tehnično arhitekturo, značilnosti zmogljivosti in smernice za optimizacijo glede na primere uporabe, ter kodo za primerjalno vrednotenje hitrosti sklepanja in porabe pomnilnika na različni strojni opremi
- **Integracija API-jev**: Primeri aplikacij, ki prikazujejo, kako z lokalno uvedenimi SLM zgraditi spletne storitve, klepetalne aplikacije in cevovode za obdelavo podatkov, s primeri kode v Node.js, Python Flask/FastAPI in ASP.NET Core
- **Ogrodja za testiranje**: Pristopi k avtomatiziranemu testiranju za zagotavljanje kakovosti modelov, vključno s primeri enotnih in integracijskih testov za izvedbe SLM

Ta sklop ponuja praktične smernice organizacijam, ki želijo uvesti rešitve umetne inteligence, ki varujejo zasebnost, hkrati pa ohraniti popoln nadzor nad okoljem za uvajanje. Vključuje tudi pripravljene primere kode, ki jih lahko razvijalci prilagodijo svojim potrebam.

### **[3. sklop: Uvajanje v vsebnikih v oblaku – rešitve za produkcijo velikega obsega](./03.DeployingSLMinCloud.md)**
Zadnji sklop sklene poglavje z naprednimi strategijami uvajanja v vsebnikih, pri čemer je glavni primer študije Microsoftov Phi-4-mini-instruct. Obravnava:

- **Uvajanje z vLLM**: Optimizacija visokozmogljivega sklepanja z API-ji, združljivimi z OpenAI, naprednim pospeševanjem GPU in konfiguracijo za produkcijska okolja, vključno s celovitimi datotekami Dockerfiles, manifesti Kubernetes in parametri za prilagajanje zmogljivosti
- **Orkestracija vsebnikov Ollama**: Poenostavljeni poteki dela za uvajanje z Docker Compose, različicami za optimizacijo modelov in integracijo spletnega uporabniškega vmesnika, s primeri cevovodov CI/CD za avtomatizirano uvajanje in testiranje
- **Izvedba ONNX Runtime**: Uvajanje, optimizirano za robne naprave, s celovito pretvorbo modelov, strategijami kvantizacije in združljivostjo med platformami, vključno s podrobnimi primeri kode za optimizacijo in uvajanje modelov
- **Spremljanje in opazljivost**: Izvedba Prometheus/nadzorne plošče Grafana s prilagojenimi metrikami za spremljanje zmogljivosti SLM, vključno z nastavitvami opozoril in združevanjem dnevnikov
- **Izravnavanje obremenitve in prilagajanje obsega**: Praktični primeri strategij vodoravnega in navpičnega prilagajanja obsega s konfiguracijami samodejnega prilagajanja glede na CPE/obremenitev GPU in vzorce zahtevkov
- **Krepitev varnosti**: Najboljše prakse za varnost vsebnikov, vključno z zmanjševanjem privilegijev, omrežnimi pravilniki in upravljanjem skrivnosti za ključe API ter poverilnice za dostop do modelov

Vsak pristop k uvajanju je predstavljen s celovitimi primeri konfiguracije, postopki testiranja, kontrolnimi seznami za pripravljenost na produkcijo in predlogami infrastrukture kot kode, ki jih lahko razvijalci neposredno uporabijo v svojih potekih dela za uvajanje.

## Ključni učni izidi

Po zaključku tega poglavja bodo bralci obvladali:

1. **Strateško izbiro modelov**: Razumevanje razponov števila parametrov in izbiro ustreznih SLM glede na omejitve virov in zahteve glede zmogljivosti
2. **Obvladovanje optimizacije**: Izvajanje naprednih tehnik kvantizacije v različnih ogrodjih za doseganje optimalnega ravnovesja med zmogljivostjo in učinkovitostjo
3. **Prilagodljivost uvajanja**: Izbiro med lokalnimi rešitvami, osredotočenimi na zasebnost, in razširljivimi uvedbami v vsebnikih glede na potrebe organizacije
4. **Pripravljenost na produkcijo**: Konfiguriranje sistemov za spremljanje, varnost in prilagajanje obsega za uvajanje SLM v podjetjih

## Praktična usmerjenost in uporaba v resničnem svetu

Poglavje ves čas ohranja izrazito praktično usmeritev in vključuje:

- **Praktični primeri**: Celovite konfiguracijske datoteke, postopke testiranja API-jev in skripte za uvajanje
- **Primerjalno vrednotenje zmogljivosti**: Podrobne primerjave hitrosti sklepanja, porabe pomnilnika in zahtev glede virov
- **Varnostni vidiki**: Varnostne prakse na ravni podjetij, ogrodja za zagotavljanje skladnosti in strategije za varstvo podatkov
- **Najboljše prakse**: Smernice, preizkušene v produkciji, za spremljanje, prilagajanje obsega in vzdrževanje

## Pogled v prihodnost

Poglavje se zaključi s pogledom v prihodnost in vpogledom v nastajajoče trende, med drugim:

- Napredne arhitekture modelov z boljšimi razmerji učinkovitosti
- Tesnejša integracija strojne opreme s specializiranimi pospeševalniki umetne inteligence
- Razvoj ekosistema v smeri standardizacije in interoperabilnosti
- Vzorci uvajanja v podjetjih, ki jih spodbujajo zahteve glede zasebnosti in skladnosti

Ta celovit pristop bralcem zagotavlja dobro podlago za obvladovanje trenutnih izzivov pri uvajanju SLM in prihodnjega tehnološkega razvoja ter za sprejemanje premišljenih odločitev, prilagojenih posebnim potrebam in omejitvam njihovih organizacij.

Poglavje je hkrati praktični vodnik za takojšnjo izvedbo in strateški vir za dolgoročno načrtovanje uvajanja umetne inteligence. Poudarja ključno ravnovesje med zmogljivostmi, učinkovitostjo in operativno odličnostjo, ki je značilno za uspešno uvajanje SLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->