# EdgeAI za početnike: putovi učenja i raspored učenja

Tečaj obuhvaća uvod i module 01–08. Upotrijebite putove u nastavku kako biste
odabrali slijed koji odgovara vašim ciljevima, a zatim odaberite povezane vježbe i
primjere.

U repozitoriju nije utvrđeno jedno provjereno ukupno trajanje. Module08 navodi
procjene trajanja odjeljaka, no neki odjeljci ponovno koriste iste primjere. Te
procjene smatrajte smjernicama za svaki odjeljak, a ne vremenom potrebnim za jedinstven
tečaj od početka do kraja.

## Uvod

Dobro došli u vodič za učenje EdgeAI-ja za početnike! Ovaj je dokument osmišljen kako bi vam pomogao učinkovito se snalaziti u materijalima tečaja i maksimalno iskoristiti iskustvo učenja. Sadrži strukturirane putove učenja, predložene rasporede, sažetke ključnih pojmova i dodatne izvore za produbljivanje razumijevanja tehnologija umjetne inteligencije na rubu mreže.

Ovaj vodič upotrijebite za planiranje učenja, a ne kao tečaj fiksnog trajanja. Potrebno
vrijeme ovisi o tome koje module, neobavezne primjere i vježbe
dovršite.

## Pregled tečaja

Tečaj započinje uvodom, nakon kojeg slijedi osam modula:

0. **Uvod u EdgeAI** - Osnove i kontekst s industrijskim primjenama i ciljevima učenja
1. **Osnove EdgeAI-ja i transformacija** - Razumijevanje temeljnih koncepata i tehnoloških promjena
2. **Osnove malih jezičnih modela** - Istraživanje različitih obitelji SLM-ova i njihovih arhitektura
3. **Implementacija malih jezičnih modela** - Primjena praktičnih strategija implementacije
4. **Pretvorba formata modela i kvantizacija** - Napredna optimizacija pomoću 6 okvira, uključujući OpenVINO
5. **SLMOps – operacije s malim jezičnim modelima** - Upravljanje životnim ciklusom u produkciji i implementacija
6. **Agentski sustavi SLM-ova** - Agenti umjetne inteligencije, pozivanje funkcija i Model Context Protocol
7. **Primjeri implementacije EdgeAI-ja** - AI Toolkit, razvoj za Windows i implementacije specifične za platformu
8. **Microsoft Foundry Local – cjelovit skup alata za razvojne inženjere** - Razvoj s prednošću lokalnog rada i hibridnom integracijom s Azureom (Modul 08)

## Kako se služiti ovim vodičem za učenje

- **Postupno učenje**: Prođite module redom za najkoherentnije iskustvo učenja
- **Provjera znanja**: Nakon svakog odjeljka odgovorite na pitanja za samoprocjenu
- **Praktični rad**: Izvršite predložene vježbe kako biste učvrstili teorijske koncepte
- **Dodatni resursi**: Istražite dodatne materijale o temama koje vas najviše zanimaju

## Preporuke za raspored učenja

### Intenzivni put učenja

Prođite uvod i module 01–08 redom. Usredotočite se na ciljeve učenja svakog
modula, a zatim odaberite vježbe koje odgovaraju vašem
iskustvu i dostupnom okruženju.

### Put učenja uz skraćeno radno vrijeme

| Blok učenja | Fokus |
|-------------|-------|
| 1 | Moduli 01–02: osnove umjetne inteligencije na rubu mreže i obitelji SLM-ova |
| 2 | Moduli 03–04: lokalna i oblačna implementacija te optimizacija modela |
| 3 | Moduli 05–07: SLMOps, agenti umjetne inteligencije i implementacija na platformama |
| 4 | Modul 08: primjeri za Foundry Local i neobavezne napredne teme |

## Modul 0: Uvod u EdgeAI

### Ključni ciljevi učenja

- Shvatiti što je umjetna inteligencija na rubu mreže i zašto je važna u današnjem tehnološkom okruženju
- Prepoznati glavne industrije koje je umjetna inteligencija na rubu mreže preobrazila i njihove konkretne slučajeve primjene
- Razumjeti prednosti malih jezičnih modela (SLM-ova) za implementaciju na rubu mreže
- Postaviti jasna očekivanja i ishode učenja za cijeli tečaj
- Prepoznati mogućnosti za razvoj karijere i potrebne vještine u području umjetne inteligencije na rubu mreže

### Područja fokusa u učenju

#### Odjeljak 1: paradigma i definicija umjetne inteligencije na rubu mreže
- **Prioritetni pojmovi**: 
  - Umjetna inteligencija na rubu mreže nasuprot tradicionalnoj obradi umjetne inteligencije u oblaku
  - Prožimanje hardvera, optimizacije modela i poslovnih zahtjeva
  - Implementacija umjetne inteligencije u stvarnom vremenu koja čuva privatnost i isplativa je

#### Odjeljak 2: primjene u industriji
- **Prioritetni pojmovi**: 
  - Proizvodnja i Industrija 4.0: prediktivno održavanje i kontrola kvalitete
  - Zdravstvo: dijagnostičko snimanje i praćenje pacijenata
  - Autonomni sustavi: samovozeća vozila i promet
  - Pametni gradovi: upravljanje prometom i javna sigurnost
  - Potrošačka tehnologija: pametni telefoni, nosivi uređaji i pametni domovi

#### Odjeljak 3: osnove malih jezičnih modela
- **Prioritetni pojmovi**: 
  - Značajke SLM-ova i usporedbe performansi
  - Kompromisi između učinkovitosti parametara i mogućnosti
  - Ograničenja implementacije na rubu mreže i strategije optimizacije

#### Odjeljak 4: okvir učenja i put karijere
- **Prioritetni pojmovi**: 
  - Arhitektura tečaja i pristup postupnom svladavanju gradiva
  - Tehničke vještine i ciljevi praktične implementacije
  - Mogućnosti napredovanja u karijeri i primjene u industriji

### Pitanja za samoprocjenu

1. Koja su tri glavna tehnološka trenda omogućila umjetnu inteligenciju na rubu mreže?
2. Usporedite prednosti i izazove umjetne inteligencije na rubu mreže s umjetnom inteligencijom u oblaku.
3. Navedite tri industrije u kojima umjetna inteligencija na rubu mreže donosi ključnu poslovnu vrijednost i objasnite zašto.
4. Kako mali jezični modeli omogućuju praktičnu primjenu umjetne inteligencije na rubu mreže u stvarnom svijetu?
5. Koje ćete ključne tehničke vještine razviti tijekom ovog tečaja?
6. Opišite četverofazni pristup učenju koji se primjenjuje u ovom tečaju.

### Praktične vježbe

1. **Istraživanje industrije**: Odaberite primjenu u jednoj industriji i istražite implementaciju umjetne inteligencije na rubu mreže u stvarnom svijetu (30 minuta)
2. **Istraživanje modela**: Pregledajte dostupne male jezične modele na Hugging Faceu i usporedite njihov broj parametara i mogućnosti (30 minuta)
3. **Planiranje učenja**: Pregledajte cjelokupnu strukturu tečaja i izradite osobni raspored učenja (15 minuta)

### Dodatni materijali

- [Pregled tržišta umjetne inteligencije na rubu mreže – McKinsey](https://www.mckinsey.com/capabilities/mckinsey-digital/our-insights/the-age-of-ai)
- [Pregled malih jezičnih modela – Hugging Face](https://huggingface.co/blog/small-language-models)
- [Zaklada za rubno računalstvo](https://www.edgecomputing.org/)

## Modul 1: osnove EdgeAI-ja i transformacija

### Ključni ciljevi učenja

- Razumjeti razlike između umjetne inteligencije u oblaku i umjetne inteligencije na rubu mreže
- Usvojiti temeljne tehnike optimizacije za okruženja s ograničenim resursima
- Analizirati primjene tehnologija EdgeAI-ja u stvarnom svijetu
- Postaviti razvojno okruženje za projekte EdgeAI-ja

### Područja fokusa u učenju

#### Odjeljak 1: osnove EdgeAI-ja
- **Prioritetni pojmovi**: 
  - Paradigme rubnog računalstva i računalstva u oblaku
  - Tehnike kvantizacije modela
  - Mogućnosti hardverskog ubrzavanja (NPU-ovi, GPU-ovi, CPU-ovi)
  - Prednosti za privatnost i sigurnost

- **Dodatni materijali**:
  - [Dokumentacija za TensorFlow Lite](https://www.tensorflow.org/lite)
  - [GitHub za ONNX Runtime](https://github.com/microsoft/onnxruntime)
  - [Dokumentacija za Edge Impulse](https://docs.edgeimpulse.com)

#### Odjeljak 2: studije slučaja iz stvarnog svijeta
- **Prioritetni pojmovi**: 
  - Ekosustav modela Microsoft Phi i Mu
  - Praktične implementacije u različitim industrijama
  - Razmatranja pri implementaciji

#### Odjeljak 3: praktični vodič za implementaciju
- **Prioritetni pojmovi**: 
  - Postavljanje razvojnog okruženja
  - Alati za kvantizaciju i optimizaciju
  - Metode procjene implementacija EdgeAI-ja

#### Odjeljak 4: hardver za implementaciju na rubu mreže
- **Prioritetni pojmovi**: 
  - Usporedbe hardverskih platformi
  - Strategije optimizacije za određeni hardver
  - Razmatranja pri implementaciji

### Pitanja za samoprocjenu

1. Usporedite i suprotstavite implementacije umjetne inteligencije u oblaku i na rubu mreže.
2. Objasnite tri ključne tehnike optimizacije modela za implementaciju na rubu mreže.
3. Koje su glavne prednosti pokretanja modela umjetne inteligencije na rubu mreže?
4. Opišite postupak kvantizacije modela i njezin utjecaj na performanse.
5. Objasnite kako različiti hardverski akceleratori (NPU-ovi, GPU-ovi, CPU-ovi) utječu na implementaciju EdgeAI-ja.

### Praktične vježbe

1. **Brzo postavljanje okruženja**: Konfigurirajte minimalno razvojno okruženje s osnovnim paketima (30 minuta)
2. **Istraživanje modela**: Preuzmite i proučite unaprijed trenirani mali jezični model (1 sat)
3. **Osnovna kvantizacija**: Isprobajte jednostavnu kvantizaciju na malom modelu (1 sat)

## Modul 2: osnove malih jezičnih modela

### Ključni ciljevi učenja

- Razumjeti arhitektonska načela različitih obitelji SLM-ova
- Usporediti mogućnosti modela s različitim brojem parametara
- Procijeniti modele prema učinkovitosti, mogućnostima i zahtjevima implementacije
- Prepoznati prikladne slučajeve primjene za različite obitelji modela

### Područja fokusa u učenju

#### Odjeljak 1: obitelj modela Microsoft Phi
- **Prioritetni pojmovi**: 
  - Razvoj filozofije dizajna
  - Arhitektura kojoj je učinkovitost na prvom mjestu
  - Specijalizirane mogućnosti

#### Odjeljak 2: obitelj Qwen
- **Prioritetni pojmovi**: 
  - Doprinosi otvorenog koda
  - Prilagodljive mogućnosti implementacije
  - Napredna arhitektura zaključivanja

#### Odjeljak 3: obitelj Gemma
- **Prioritetni pojmovi**: 
  - Inovacije utemeljene na istraživanju
  - Multimodalne mogućnosti
  - Optimizacija za mobilne uređaje

#### Odjeljak 4: obitelj BitNET
- **Prioritetni pojmovi**: 
  - Tehnologija kvantizacije od 1 bita
  - Okvir za optimizaciju izvođenja zaključivanja
  - Razmatranja održivosti

#### Odjeljak 5: model Microsoft Mu
- **Prioritetni pojmovi**: 
  - Arhitektura kojoj je uređaj na prvom mjestu
  - Integracija sustava sa sustavom Windows
  - Rad uz očuvanje privatnosti

#### Odjeljak 6: Phi-Silica
- **Prioritetni pojmovi**: 
  - Arhitektura optimizirana za NPU
  - Pokazatelji performansi
  - Integracija za razvojne inženjere

### Pitanja za samoprocjenu

1. Usporedite arhitektonske pristupe obitelji modela Phi i Qwen.
2. Objasnite po čemu se tehnologija kvantizacije BitNET-a razlikuje od tradicionalne kvantizacije.
3. Koje su jedinstvene prednosti modela Mu za integraciju sa sustavom Windows?
4. Opišite kako Phi-Silica koristi hardver NPU-a za optimizaciju performansi.
5. Koja bi obitelj modela bila najprikladnija za mobilnu aplikaciju s ograničenom povezivošću i zašto?

### Praktične vježbe

1. **Usporedba modela**: Brzo usporedno testiranje dvaju različitih SLM-ova (1 sat)
2. **Jednostavno generiranje teksta**: Osnovna implementacija generiranja teksta malim modelom (1 sat)
3. **Brza optimizacija**: Primijenite jednu tehniku optimizacije kako biste ubrzali izvođenje zaključivanja (1 sat)

## Modul 3: implementacija malih jezičnih modela

### Ključni ciljevi učenja

- Odabrati prikladne modele na temelju ograničenja implementacije
- Usvojiti tehnike optimizacije za različite scenarije implementacije
- Implementirati SLM-ove u lokalnim okruženjima i u oblaku
- Osmisliti konfiguracije spremne za produkciju za aplikacije EdgeAI-ja

### Područja fokusa u učenju

#### Odjeljak 1: napredno učenje o SLM-ovima
- **Prioritetni pojmovi**: 
  - Okvir za klasifikaciju parametara
  - Napredne tehnike optimizacije
  - Strategije nabave modela

#### Odjeljak 2: implementacija u lokalnom okruženju
- **Prioritetni pojmovi**: 
  - Implementacija platforme Ollama
  - Lokalna rješenja Microsoft Foundry
  - Usporedna analiza okvira

#### Odjeljak 3: implementacija u oblaku s kontejnerima
- **Prioritetni pojmovi**: 
  - Visokoučinkovito izvođenje zaključivanja s vLLM-om
  - Orkestracija kontejnera
  - Implementacija ONNX Runtimea

### Pitanja za samoprocjenu

1. Koje čimbenike treba uzeti u obzir pri odabiru između lokalne implementacije i implementacije u oblaku?
2. Usporedite Ollamu i Microsoft Foundry Local kao mogućnosti implementacije.
3. Objasnite prednosti kontejnerizacije za implementaciju SLM-ova.
4. Koje su ključne metrike performansi koje treba pratiti za SLM implementiran na rubu mreže?
5. Opišite cjelovit tijek rada implementacije, od odabira modela do produkcijske primjene.

### Praktične vježbe

1. **Osnovna lokalna implementacija**: Implementirajte jednostavan SLM pomoću Ollame (1 sat)
2. **Provjera performansi**: Brzo usporedno testirajte implementirani model (30 minuta)
3. **Jednostavna integracija**: Izradite minimalnu aplikaciju koja upotrebljava implementirani model (1 sat)

## Modul 4: pretvorba formata modela i kvantizacija

### Ključni ciljevi učenja

- Usvojiti napredne tehnike kvantizacije s preciznošću od 1 do 8 bita
- Razumjeti strategije pretvorbe formata (GGUF, ONNX)
- Primijeniti optimizaciju u šest okvira (Llama.cpp, Olive, OpenVINO, MLX, sinteza tijeka rada)
- Implementirati optimizirane modele u produkcijskim okruženjima na rubu mreže na hardveru Intel, Apple i više platformi

### Područja fokusa u učenju

#### Odjeljak 1: osnove kvantizacije
- **Prioritetni pojmovi**: 
  - Okvir za klasifikaciju preciznosti
  - Kompromisi između performansi i točnosti
  - Optimizacija memorijskog otiska

#### Odjeljak 2: implementacija Llama.cpp
- **Prioritetni pojmovi**: 
  - Implementacija na više platformi
  - Optimizacija formata GGUF
  - Tehnike hardverskog ubrzavanja

#### Skup alata Microsoft Olive
- **Prioritetni pojmovi**: 
  - Optimizacija prilagođena hardveru
  - Implementacija na razini poduzeća
  - Automatizirani tijekovi rada za optimizaciju

#### Odjeljak 4: skup alata OpenVINO
- **Prioritetni pojmovi**: 
  - Optimizacija za hardver Intel
  - Okvir za kompresiju neuronskih mreža (NNCF)
  - Implementacija zaključivanja na više platformi
  - OpenVINO GenAI za implementaciju LLM-ova

#### Odjeljak 5: okvir Apple MLX
- **Prioritetni pojmovi**: 
  - Optimizacija za Apple Silicon
  - Arhitektura objedinjene memorije
  - Mogućnosti finog podešavanja LoRA-om

#### Odjeljak 6: sinteza tijeka rada razvoja umjetne inteligencije na rubu mreže
- **Prioritetni pojmovi**: 
  - Objedinjena arhitektura tijeka rada
  - Stabla odlučivanja za odabir okvira
  - Provjera spremnosti za produkciju
  - Strategije za buduću prilagodljivost

### Pitanja za samoprocjenu

1. Usporedite strategije kvantizacije na različitim razinama preciznosti (od 1 do 8 bita).
2. Objasnite prednosti formata GGUF za implementaciju na rubu mreže.
3. Kako optimizacija prilagođena hardveru u Microsoft Oliveu poboljšava učinkovitost implementacije?
4. Koje su ključne prednosti NNCF-a u OpenVINO-u za kompresiju modela?
5. Opišite kako Apple MLX koristi arhitekturu objedinjene memorije za optimizaciju.
6. Kako sinteza tijeka rada pomaže pri odabiru optimalnih okvira za optimizaciju?

### Praktične vježbe

1. **Kvantizacija modela**: Primijenite različite razine kvantizacije na model i usporedite rezultate (1 sat)
2. **Optimizacija OpenVINO-a**: Upotrijebite NNCF za kompresiju modela za hardver Intel (1 sat)
3. **Usporedba okvira**: Testirajte isti model u tri različita okvira za optimizaciju (1 sat)
4. **Testiranje performansi**: Izmjerite utjecaj optimizacije na brzinu zaključivanja i potrošnju memorije (1 sat)

## Modul 5&#58; SLMOps – operacije s malim jezičnim modelima

### Ključni ishodi učenja

- Razumjeti načela upravljanja životnim ciklusom SLMOps&#45;a
- Ovladati tehnikama destilacije i finog podešavanja za implementaciju na rubu mreže
- Implementirati strategije produkcijske implementacije uz nadzor
- Izgraditi tijekove rada za operacije i održavanje SLM&#45;ova na razini poduzeća

### Područja za proučavanje

#### Odjeljak 1&#58; Uvod u SLMOps
- **Prioritetni pojmovi**: 
  - Promjena paradigme SLMOps&#45;a u operacijama umjetne inteligencije
  - Isplativost i arhitektura usmjerena na privatnost
  - Strateški poslovni učinak i konkurentske prednosti

#### Odjeljak 2&#58; Destilacija modela
- **Prioritetni pojmovi**: 
  - Tehnike prijenosa znanja
  - Implementacija dvostupanjskog postupka destilacije
  - Tijekovi rada za destilaciju u Azure ML&#45;u

#### Odjeljak 3&#58; Strategije finog podešavanja
- **Prioritetni pojmovi**: 
  - Učinkovito fino podešavanje parametara (PEFT)
  - Napredne metode LoRA i QLoRA
  - Treniranje s više adaptera i optimizacija hiperparametara

#### Odjeljak 4&#58; Produkcijska implementacija
- **Prioritetni pojmovi**: 
  - Pretvorba i kvantizacija modela za produkciju
  - Konfiguracija implementacije Foundry Local
  - Testiranje performansi i provjera kvalitete

### Pitanja za samoprocjenu

1. Po čemu se SLMOps razlikuje od tradicionalnog MLOps&#45;a?
2. Objasnite prednosti destilacije modela za implementaciju na rubu mreže&#46;
3. Koja su ključna razmatranja pri finom podešavanju SLM&#45;ova u okruženjima s ograničenim resursima?
4. Opišite cjelovit tijek produkcijske implementacije za aplikacije umjetne inteligencije na rubu mreže&#46;

### Praktične vježbe

1. **Osnovna destilacija**: Izradite manji model na temelju većeg učiteljskog modela (1 sat)
2. **Eksperiment s finim podešavanjem**: Fino podesite model za određenu domenu (1 sat)
3. **Tijek implementacije**: Postavite osnovni CI/CD tijek za implementaciju modela (1 sat)

## Modul 6&#58; Agentski sustavi SLM&#45;a – agenti umjetne inteligencije i pozivanje funkcija

### Ključni ishodi učenja

- Izgraditi inteligentne agente umjetne inteligencije za rubna okruženja pomoću malih jezičnih modela
- Implementirati mogućnosti pozivanja funkcija pomoću sustavnih tijekova rada
- Ovladati protokolom konteksta modela (MCP) integracijom za standardiziranu interakciju s alatima
- Izraditi sofisticirane agentske sustave uz minimalnu ljudsku intervenciju

### Područja za proučavanje

#### Odjeljak 1&#58; Temelji agenata umjetne inteligencije i SLM&#45;ova
- **Prioritetni pojmovi**: 
  - Okvir klasifikacije agenata (refleksni agenti, agenti temeljeni na modelu, cilju i učenju)
  - Analiza kompromisa između SLM&#45;ova i LLM&#45;ova
  - Obrasci dizajna agenata specifični za rubna okruženja
  - Optimizacija resursa za agente

#### Odjeljak 2&#58; Pozivanje funkcija u malim jezičnim modelima
- **Prioritetni pojmovi**: 
  - Implementacija sustavnog tijeka rada (otkrivanje namjere, JSON izlaz, vanjsko izvršavanje)
  - Implementacije specifične za platformu (Phi&#45;4&#45;mini, odabrani modeli Qwen, Microsoft Foundry Local)
  - Napredni primjeri (suradnja više agenata, dinamički odabir alata)
  - Razmatranja za produkciju (ograničavanje broja zahtjeva, zapisivanje revizijskih podataka, sigurnosne mjere)

#### Odjeljak 3&#58; Protokol konteksta modela (MCP) integracija
- **Prioritetni pojmovi**: 
  - Arhitektura protokola i slojeviti dizajn sustava
  - Podrška za više pozadinskih sustava (Ollama za razvoj, vLLM za produkciju)
  - Protokoli povezivanja (Načini rada STDIO i SSE)
  - Primjene u stvarnom svijetu (automatizacija weba, obrada podataka, integracija API&#45;ja)

### Pitanja za samoprocjenu

1. Koja su ključna arhitektonska razmatranja za agente umjetne inteligencije na rubu mreže?
2. Kako pozivanje funkcija unapređuje mogućnosti agenata?
3. Objasnite ulogu protokola konteksta modela u komunikaciji agenata&#46;

### Praktične vježbe

1. **Jednostavan agent**: Izradite osnovnog agenta umjetne inteligencije s pozivanjem funkcija (1 sat)
2. **Integracija MCP&#45;a**: Implementirajte MCP u aplikaciju agenta (30 minuta)

## Radionica&#58; praktični put učenja

### Ključni ishodi učenja

- Izgraditi produkcijski spremne aplikacije umjetne inteligencije pomoću Foundry Local SDK&#45;a i najboljih praksi
- Implementirati sveobuhvatno rukovanje pogreškama i obrasce povratnih informacija za korisnike
- Izraditi RAG tijekove rada s procjenom kvalitete i nadzorom performansi
- Razviti sustave s više agenata pomoću obrazaca koordinatora
- Ovladati inteligentnim usmjeravanjem modela za odabir modela prema zadatku
- Implementirati lokalna AI rješenja s arhitekturama koje štite privatnost

### Područja za proučavanje

#### Sesija 01&#58; Početak rada s Foundry Local
- **Prioritetni pojmovi**:
  - Integracija SDK&#45;a FoundryLocalManager i automatsko otkrivanje servisa
  - Osnovne implementacije čavrljanja i strujanja
  - Obrasci rukovanja pogreškama i povratne informacije za korisnike
  - Konfiguracija na temelju okruženja

#### Sesija 02&#58; Izrada AI rješenja s pomoću RAG&#45;a
- **Prioritetni pojmovi**:
  - Vektorska ugrađivanja u memoriji pomoću sentence&#45;transformers
  - Implementacija RAG tijeka rada (dohvati → generiraj)
  - Procjena kvalitete s pomoću metrika RAGAS
  - Siguran uvoz neobaveznih ovisnosti

#### Sesija 03&#58; Modeli otvorenog koda
- **Prioritetni pojmovi**:
  - Strategije usporednog testiranja više modela
  - Mjerenja latencije i propusnosti
  - Postupno smanjenje funkcionalnosti i oporavak od pogrešaka
  - Usporedba performansi među obiteljima modela

#### Sesija 04&#58; Najnoviji modeli
- **Prioritetni pojmovi**:
  - Metodologija usporedbe SLM&#45;ova i LLM&#45;ova
  - Savjeti za tipove i sveobuhvatno oblikovanje izlaza
  - Rukovanje pogreškama za svaki model
  - Strukturirani rezultati za analizu

#### Sesija 05&#58; Agenti pokretani umjetnom inteligencijom
- **Prioritetni pojmovi**:
  - Orkestracija više agenata pomoću obrasca koordinatora
  - Upravljanje memorijom agenata i praćenje stanja
  - Rukovanje pogreškama u tijeku rada i zapisivanje faza
  - Nadzor performansi i statistika

#### Sesija 06&#58; Modeli kao alati
- **Prioritetni pojmovi**:
  - Otkrivanje namjere i podudaranje obrazaca
  - Algoritmi usmjeravanja modela na temelju ključnih riječi
  - Višestupanjski tijekovi rada (planiraj → izvrši → doradi)
  - Sveobuhvatna dokumentacija funkcija

### Pitanja za samoprocjenu

1. Kako FoundryLocalManager pojednostavljuje upravljanje servisima u usporedbi s ručnim pozivima REST&#45;a?
2. Objasnite važnost zaštitnih provjera pri uvozu za neobavezne ovisnosti poput sentence&#45;transformers&#46;
3. Koje strategije osiguravaju postupno smanjenje funkcionalnosti pri usporednom testiranju više modela?
4. Kako obrazac koordinatora orkestrira više specijaliziranih agenata?
5. Opišite komponente inteligentnog usmjerivača modela&#46;
6. Koji su ključni elementi rukovanja pogreškama spremnog za produkciju?

### Praktične vježbe

1. **Aplikacija za čavrljanje**: Implementirajte strujanje razgovora uz rukovanje pogreškama (45 minuta)
2. **RAG tijek rada**: Izradite minimalni RAG s procjenom kvalitete (1 sat)
3. **Usporedno testiranje modela**: Usporedite performanse najmanje 3 modela (1 sat)
4. **Sustav s više agenata**: Izradite koordinatora s 2 specijalizirana agenta (1,5 sat)
5. **Inteligentni usmjerivač**: Izradite odabir modela na temelju zadatka (1 sat)
6. **Produkcijska implementacija**: Dodajte nadzor i sveobuhvatno rukovanje pogreškama (45 minuta)

### Raspored vremena

**Intenzivno učenje (1 tjedan)**:
- Dan 1&#58; sesije 01–02 (Čavrljanje &#43; RAG) &#45; 3 sata
- Dan 2&#58; sesije 03–04 (Usporedno testiranje &#43; usporedba) &#45; 3 sata
- Dan 3&#58; sesije 05–06 (Agenti &#43; usmjeravanje) &#45; 3 sata
- Dan 4&#58; praktične vježbe i provjera &#45; 2 sata

**Učenje uz skraćeno radno vrijeme (2 tjedna)**:
- 1&#46; tjedan&#58; sesije 01–03
- 2&#46; tjedan&#58; sesije 04–06 i odabrane vježbe

## Modul 7&#58; Primjeri implementacije EdgeAI&#45;ja

### Ključni ishodi učenja

- Ovladati AI Toolkitom za Visual Studio Code radi sveobuhvatnih tijekova rada za razvoj EdgeAI&#45;ja
- Steći stručnost u platformi Windows AI Foundry i strategijama optimizacije NPU&#45;a
- Implementirati EdgeAI na više hardverskih platformi i u različitim scenarijima implementacije
- Izraditi produkcijski spremne aplikacije EdgeAI s optimizacijama specifičnima za platformu

### Područja za proučavanje

#### Odjeljak 1&#58; AI Toolkit za Visual Studio Code
- **Prioritetni pojmovi**: 
  - Sveobuhvatno razvojno okruženje za Edge AI unutar VS Codea
  - Katalog i otkrivanje modela za implementaciju na rubu mreže
  - Tijekovi rada za lokalno testiranje, optimizaciju i razvoj agenata
  - Nadzor i procjena performansi za rubne scenarije

#### Odjeljak 2&#58; Vodič za razvoj Windows EdgeAI&#45;ja
- **Prioritetni pojmovi**: 
  - Sveobuhvatan pregled platforme Windows AI Foundry
  - API Phi Silica za učinkovito zaključivanje na NPU&#45;u
  - API&#45;ji računalnog vida za obradu slika i OCR
  - Foundry Local CLI za lokalni razvoj i testiranje

#### Odjeljak 3&#58; Implementacije specifične za platformu
- **Prioritetni pojmovi**: 
  - Implementacija na uređaju NVIDIA Jetson Orin Nano (67 TOPS AI performansi)
  - Mobilne aplikacije s &#46;NET MAUI i ONNX Runtime GenAI
  - Azure EdgeAI rješenja s hibridnom arhitekturom oblaka i rubne mreže
  - Optimizacija Windows ML&#45;a uz univerzalnu podršku za hardver
  - Aplikacije Foundry Local s implementacijom RAG&#45;a usmjerenom na privatnost

### Pitanja za samoprocjenu

1. Kako AI Toolkit pojednostavljuje tijek rada za razvoj EdgeAI&#45;ja?
2. Usporedite strategije implementacije na različitim hardverskim platformama&#46;
3. Koje su prednosti platforme Windows AI Foundry za razvoj na rubu mreže?
4. Objasnite ulogu optimizacije NPU&#45;a u modernim aplikacijama umjetne inteligencije na rubu mreže&#46;
5. Kako API Phi Silica koristi hardver NPU&#45;a za optimizaciju performansi?
6. Usporedite prednosti lokalne implementacije i implementacije u oblaku za aplikacije osjetljive na privatnost&#46;

### Praktične vježbe

1. **Postavljanje AI Toolkita**: Konfigurirajte AI Toolkit i optimizirajte model (1 sat)
2. **Windows AI Foundry**: Izradite jednostavnu Windows aplikaciju umjetne inteligencije pomoću API&#45;ja Phi Silica (1 sat)
3. **Implementacija na više platformi**: Implementirajte isti model na dvije različite platforme (1 sat)
4. **Optimizacija NPU&#45;a**: Testirajte performanse NPU&#45;a pomoću alata Windows AI Foundry (30 minuta)

## Modul 8&#58; Microsoft Foundry Local – sveobuhvatan razvojni alatni komplet (Modernizirano)

### Ključni ishodi učenja

- Instalirati i konfigurirati Foundry Local uz modernu integraciju SDK&#45;a
- Implementirati napredne sustave s više agenata pomoću obrazaca koordinatora
- Izraditi inteligentne usmjerivače modela s automatskim odabirom na temelju zadatka
- Implementirati produkcijski spremna AI rješenja uz sveobuhvatan nadzor
- Integrirati s Azure AI Foundryjem za hibridne scenarije implementacije
- Ovladati modernim obrascima SDK&#45;a uz FoundryLocalManager i klijent OpenAI

### Područja za proučavanje

#### Odjeljak 1&#58; Moderna instalacija i konfiguracija
- **Prioritetni pojmovi**: 
  - Integracija SDK&#45;a FoundryLocalManager
  - Automatsko otkrivanje servisa i nadzor stanja
  - Obrasci konfiguracije na temelju okruženja
  - Razmatranja za produkcijsku implementaciju

#### Odjeljak 2&#58; Napredni sustavi s više agenata
- **Prioritetni pojmovi**: 
  - Obrazac koordinatora sa specijaliziranim agentima
  - Specijalizacija agenata za dohvaćanje, zaključivanje i izvršavanje
  - Mehanizmi povratne sprege za doradu
  - Nadzor performansi i praćenje statistike

#### Odjeljak 3&#58; Inteligentno usmjeravanje modela
- **Prioritetni pojmovi**: 
  - Algoritmi odabira modela na temelju ključnih riječi
  - Podrška za više modela (općeniti, zaključivanje, kod, kreativni)
  - Konfiguracija varijabli okruženja radi fleksibilnosti
  - Provjera stanja servisa i rukovanje pogreškama

#### Odjeljak 4&#58; Implementacija spremna za produkciju
- **Prioritetni pojmovi**: 
  - Sveobuhvatno rukovanje pogreškama i mehanizmi za zamjenski rad
  - Nadzor zahtjeva i praćenje performansi
  - Interaktivni primjeri bilježnica Jupyter s usporednim testovima
  - Obrasci integracije s postojećim aplikacijama

### Pitanja za samoprocjenu

1. Po čemu se moderni pristup FoundryLocalManager razlikuje od ručnih poziva REST&#45;a?
2. Objasnite obrazac koordinatora i način na koji orkestrira specijalizirane agente&#46;
3. Kako inteligentni usmjerivač odabire odgovarajuće modele na temelju sadržaja upita?
4. Koje su ključne komponente produkcijski spremnog sustava AI agenata?
5. Kako implementirati sveobuhvatan nadzor stanja servisa Foundry Local?
6. Usporedite prednosti moderniziranog pristupa s tradicionalnim obrascima implementacije&#46;

### Praktične vježbe

1. **Postavljanje modernog SDK&#45;a**: Konfigurirajte FoundryLocalManager s automatskim otkrivanjem servisa (30 minuta)
2. **Sustav s više agenata**: Pokrenite napredni koordinator sa specijaliziranim agentima (30 minuta)
3. **Inteligentno usmjeravanje**: Testirajte usmjerivač modela s različitim vrstama upita (30 minuta)
4. **Interaktivno istraživanje**: Istražite napredne značajke pomoću bilježnica Jupyter (45 minuta)
5. **Produkcijska implementacija**: Implementirajte obrasce nadzora i rukovanja pogreškama (30 minuta)
6. **Hibridna integracija**: Konfigurirajte scenarije zamjenskog rada za Azure AI Foundry (30 minuta)


## Vodič za raspored vremena

Planirajte vrijeme za odabrane teme i praktični rad&#46; Spremište ne
navodi provjereno ukupno trajanje tečaja i radionice zajedno&#46;

| Aktivnost | Preporučeni fokus |
|----------|-----------------|
| Osnovni materijali | Pročitajte module koji odgovaraju vašim ciljevima učenja&#46; |
| Praktične vježbe | Odaberite vježbe za dostupna vam okruženja izvođenja i hardver&#46; |
| Samoprocjena | Provjerite razumijevanje pomoću pitanja nakon svakog odjeljka&#46; |
| Mini&#45;projekt | Primijenite jedan ili više koncepata tečaja u malom praktičnom projektu&#46; |

### Odaberite opseg učenja

**Za kratak uvod:**
- Pročitajte uvod i odaberite ključne koncepte iz modula 01–03&#46;
- Dovršite jednu vježbu koja se može izvoditi u vašem dostupnom okruženju&#46;

**Za pregled tečaja:**
- Prođite kroz ishode učenja modula 01–08&#46;
- Odaberite praktične vježbe i mini&#45;projekt prema svojim interesima&#46;

**Za detaljniju praksu:**
- Uz lekcije modula dovršite i neobavezne primjere i bilježnice&#46;
- Prema potrebi uključite materijale Workshop ili WorkshopForAgentic&#46;

## Ključni resursi

Ovi pažljivo odabrani resursi najviše će vam koristiti uz ograničeno vrijeme za učenje&#58;

### Dokumentacija koju morate pročitati
- [Početak rada s ONNX Runtimeom](https://onnxruntime.ai/docs/get-started/with-python.html) &#45; Najučinkovitiji alat za optimizaciju modela
- [Brzi početak rada s Ollamom](https://github.com/ollama/ollama#get-started) &#45; Najbrži način lokalne implementacije SLM&#45;ova
- [Microsoftovi modeli Phi](https://ai.azure.com/explore/models?q=phi) - Pregledajte aktualni katalog modela Phi
- [Dokumentacija za OpenVINO](https://docs.openvino.ai/2025/index.html) - Intelov sveobuhvatni alat za optimizaciju
- [AI Toolkit for VS Code](https://code.visualstudio.com/docs/intelligentapps/overview) - Integrirano razvojno okruženje za EdgeAI
- [Windows AI Foundry](https://docs.microsoft.com/en-us/windows/ai/) - Razvojna platforma za EdgeAI namijenjena sustavu Windows

### Alati za uštedu vremena
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/index) - Brz pristup modelima i njihova implementacija
- [Gradio](https://www.gradio.app/docs/interface) - Brz razvoj korisničkih sučelja za demonstracije umjetne inteligencije
- [Microsoft Olive](https://github.com/microsoft/Olive) - Pojednostavljena optimizacija modela
- [Llama.cpp](https://github.com/ggml-ai/llama.cpp) - Učinkovito izvođenje na CPU-u
- [OpenVINO NNCF](https://github.com/openvinotoolkit/nncf) - Okvir za kompresiju neuronskih mreža
- [OpenVINO GenAI](https://github.com/openvinotoolkit/openvino.genai) - Alat za implementaciju velikih jezičnih modela

## Predložak za praćenje napretka

Upotrijebite ovaj predložak za praćenje svojeg napretka u učenju:

| Modul | Datum dovršetka | Utrošeni sati | Ključne spoznaje |
|--------|----------------|-------------|---------------|
| Modul 0: Uvod u EdgeAI | | | |
| Modul 1: Osnove EdgeAI-ja | | | |
| Modul 2: Osnove SLM-ova | | | |
| Modul 3: Implementacija SLM-ova | | | |
| Modul 4: Optimizacija modela | | | |
| Modul 5: SLMOps | | | |
| Modul 6: Agenti umjetne inteligencije | | | |
| Modul 7: Razvojni alati | | | |
| Radionica: praktično učenje | | | |
| Modul 8: Foundry Local Toolkit | | | |
| Praktične vježbe | | | |
| Mini-projekt | | | |

## Ideje za mini-projekte

Razmislite o dovršetku jednog od ovih projekata kako biste uvježbali koncepte EdgeAI-ja (za svaki je predviđeno 2–4 sata):

### Projekti za početnike (2–3 sata po projektu)
1. **Tekstualni pomoćnik na rubu mreže**: Izradite jednostavan izvanmrežni alat za nadopunjavanje teksta koristeći mali jezični model
2. **Nadzorna ploča za usporedbu modela**: Izradite osnovni prikaz mjernih podataka o performansama različitih SLM-ova
3. **Eksperiment s optimizacijom**: Izmjerite utjecaj različitih razina kvantizacije na isti osnovni model

### Projekti srednje razine (3–4 sata po projektu)
4. **Tijek rada AI Toolkit**: Upotrijebite AI Toolkit za VS Code za optimizaciju i implementaciju modela od početka do kraja
5. **Aplikacija Windows AI Foundry**: Izradite aplikaciju za Windows koristeći API Phi Silica i optimizaciju NPU-a
6. **Implementacija na više platformi**: Implementirajte isti optimizirani model u sustavu Windows (OpenVINO) i na mobilnim uređajima (.NET MAUI)
7. **Agent za pozivanje funkcija**: Izradite agenta umjetne inteligencije s mogućnošću pozivanja funkcija za rubne scenarije

### Projekti napredne integracije (4–5 sati po projektu)
8. **Cjevovod za optimizaciju OpenVINO-a**: Provedite potpunu optimizaciju modela koristeći NNCF i komplet alata GenAI
9. **Cjevovod SLMOps**: Provedite cjelokupan životni ciklus modela, od treniranja do implementacije na rubu mreže
10. **Rubni sustav s više modela**: Implementirajte više specijaliziranih modela koji zajednički rade na rubnom hardveru
11. **Sustav integracije MCP-a**: Izradite agentski sustav koji koristi Model Context Protocol za interakciju s alatima

## Reference

- Microsoft Learn (Foundry Local)
  - Pregled: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/
  - Početak rada: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/get-started
  - Referenca za CLI: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/reference/reference-cli
  - Integracija sa SDK-ovima za izvođenje: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
  - Upute za Open WebUI: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-chat-application-with-open-web-ui
  - Kompilacija modela Hugging Face: https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- Azure AI Foundry
  - Pregled: https://learn.microsoft.com/en-us/azure/ai-foundry/
  - Agenti (pregled): https://learn.microsoft.com/en-us/azure/ai-services/agents/overview
- Alati za optimizaciju i izvođenje
  - Microsoft Olive (dokumentacija): https://microsoft.github.io/Olive/
  - Microsoft Olive (GitHub): https://github.com/microsoft/Olive
  - ONNX Runtime (početak rada): https://onnxruntime.ai/docs/get-started/with-python.html
  - Integracija ONNX Runtime Olive: https://onnxruntime.ai/docs/performance/olive.html
  - OpenVINO (dokumentacija): https://docs.openvino.ai/2025/index.html
  - Apple MLX (dokumentacija): https://ml-explore.github.io/mlx/build/html/index.html
- Okviri i modeli za implementaciju
  - Llama.cpp: https://github.com/ggml-ai/llama.cpp
  - Hugging Face Transformers: https://huggingface.co/docs/transformers/index
  - vLLM (dokumentacija): https://docs.vllm.ai/
  - Ollama (brzi početak): https://github.com/ollama/ollama#get-started
- Alati za razvojne inženjere (Windows i VS Code)
  - AI Toolkit za VS Code: https://learn.microsoft.com/en-us/azure/ai-toolkit/overview
  - Windows ML (pregled): https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview

## Zajednica za učenje

Pridružite se raspravi i povežite se s drugim polaznicima:
- Rasprave na GitHubu o repozitoriju [EdgeAI for Beginners](https://github.com/microsoft/edgeai-for-beginners/discussions)
- [Microsoft Tech Community](https://techcommunity.microsoft.com/)
- [Stack Overflow](https://stackoverflow.com/questions/tagged/edge-ai)

## Zaključak

EdgeAI približava mogućnosti umjetne inteligencije uređajima i uslugama koji ih koriste. Ovaj vam vodič pomaže izgraditi temelje, uvježbati znanje na odabranim primjerima i istražiti napredne teme vlastitim tempom.

Tečaj je namjerno sažet i usredotočen na najvažnije koncepte, što vam omogućuje da brzo steknete vrijedno znanje bez prevelikog vremenskog opterećenja. Imajte na umu da je praktična vježba, čak i na jednostavnim primjerima, ključna za učvršćivanje naučenog.

Uživajte u učenju!

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->