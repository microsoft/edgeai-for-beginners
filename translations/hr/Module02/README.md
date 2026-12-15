# Poglavlje 02: Osnove malih jezičnih modela 

Ovo sveobuhvatno temeljno poglavlje pruža ključan pregled malih jezičnih modela (SLM-ova), obuhvaćajući teorijska načela, praktične strategije implementacije i rješenja za implementaciju spremna za produkciju. Poglavlje uspostavlja ključnu bazu znanja za razumijevanje suvremenih učinkovitih arhitektura umjetne inteligencije i njihovu stratešku primjenu u različitim računalnim okruženjima.

## Arhitektura poglavlja i okvir postupnog učenja

### **[Odjeljak 1: Osnove obitelji modela Microsoft Phi](./01.PhiFamily.md)**
Uvodni odjeljak predstavlja Microsoftovu revolucionarnu obitelj modela Phi i pokazuje kako kompaktni, učinkoviti modeli postižu izvanredne rezultate uz znatno manje računalnih resursa. Ovaj temeljni odjeljak obuhvaća:

- **Razvoj filozofije dizajna**: Sveobuhvatan pregled razvoja Microsoftove obitelji Phi, od modela Phi-1 do Phi-4, s naglaskom na revolucionarnu metodologiju treniranja koja se temelji na „udžbeničkoj kvaliteti” te skaliranje tijekom zaključivanja
- **Arhitektura kojoj je učinkovitost na prvom mjestu**: Detaljna analiza optimizacije učinkovitosti parametara, mogućnosti multimodalne integracije i optimizacija specifičnih za hardver, uključujući CPU, GPU i rubne uređaje
- **Specijalizirane mogućnosti**: Detaljan pregled varijanti modela Phi te zaseban uvod u Phi Silica i Windows API koji podržava

Ovaj odjeljak postavlja temeljno načelo da učinkovitost i sposobnosti modela mogu ići zajedno zahvaljujući inovativnim metodologijama treniranja i optimizaciji arhitekture.

### **[Odjeljak 2: Osnove obitelji Qwen](./02.QwenFamily.md)**
Drugi odjeljak predstavlja Alibabinu obitelj modela Qwen i raspon dostupnih težina. Prije upotrebe ili redistribucije provjerite licencu za konkretnu varijantu modela. Ključna područja obuhvaćaju:

- **Pregled obitelji modela**: Uvod u odabrane generacije modela Qwen i njihove dokumentirane mogućnosti
- **Napredna arhitektura za zaključivanje**: Detaljan pregled inovativnih mogućnosti „načina razmišljanja” modela Qwen3, implementacija mješavine stručnjaka i specijaliziranih varijanti za programiranje (Qwen-Coder) i matematiku (Qwen-Math)
- **Mogućnosti skalabilne implementacije**: Detaljna analiza raspona veličina od 0.5B do 235B parametara, što omogućuje scenarije implementacije od mobilnih uređaja do poslovnih klastera

Ovaj odjeljak ističe odabir modela, mogućnosti implementacije te važnost provjere kartice modela i licence za svaku varijantu.

### **[Odjeljak 3: Osnove obitelji Gemma](./03.GemmaFamily.md)**
Treći odjeljak predstavlja Googleove modele Gemma s otvorenim težinama, dostupne pod Googleovim uvjetima za Gemma. Ovaj odjeljak obuhvaća:

- **Inovacije potaknute istraživanjem**: Sveobuhvatan pregled arhitektura Gemma 3 i Gemma 3n, koje donose revolucionarne ugrađene prikaze po slojevima (PLE) tehnologiju i strategije optimizacije usmjerene na mobilne uređaje
- **Izvrsnost u multimodalnosti**: Detaljno istraživanje integracije vizije i jezika, mogućnosti obrade zvuka i značajki pozivanja funkcija koje omogućuju cjelovita iskustva umjetne inteligencije
- **Modeli usmjereni na mobilne uređaje**: Pregled varijanti Gemma 3n i podsjetnik da provjerite zahtjeve za memorijom specifične za okruženje izvođenja

Ovaj odjeljak pokazuje kako se najsuvremenija istraživanja mogu pretočiti u praktična i dostupna rješenja umjetne inteligencije koja omogućuju nove kategorije aplikacija.

### **[Odjeljak 4: Osnove obitelji BitNET](./04.BitNETFamily.md)**
Četvrti odjeljak predstavlja Microsoftov revolucionarni pristup kvantizaciji na 1 bit, koji predstavlja sam vrh primjene umjetne inteligencije uz iznimno visoku učinkovitost. Ovaj napredni odjeljak obuhvaća:

- **Revolucionarna kvantizacija**: Sveobuhvatan pregled kvantizacije od 1.58 bita s ternarnim težinama {-1, 0, +1}, kojom se postižu ubrzanja od 1.37x do 6.17x uz smanjenje potrošnje energije od 55–82%
- **Optimizirani okvir za zaključivanje**: Detaljan pregled implementacije bitnet.cpp, počevši od [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), specijaliziranih jezgri i optimizacija za više platformi koje donose neviđeno povećanje učinkovitosti
- **Održivo vodstvo u umjetnoj inteligenciji**: Detaljna analiza koristi za okoliš, mogućnosti demokratizirane primjene i novih scenarija upotrebe omogućenih iznimnom učinkovitošću

Ovaj odjeljak pokazuje kako revolucionarne tehnike kvantizacije mogu znatno poboljšati učinkovitost umjetne inteligencije uz zadržavanje konkurentnih performansi.

### **[Odjeljak 5: Osnove Microsoftova modela Mu](./05.mumodel.md)**
Peti odjeljak istražuje Microsoftov revolucionarni model Mu, posebno osmišljen za primjenu na uređajima sa sustavom Windows. Ovaj specijalizirani odjeljak obuhvaća:

- **Arhitektura usmjerena na uređaj**: Sveobuhvatan pregled Microsoftova specijaliziranog modela ugrađenog u uređaje sa sustavom Windows 11
- **Integracija u sustav**: Detaljna analiza duboke integracije sa sustavom Windows 11, koja pokazuje kako umjetna inteligencija može poboljšati funkcionalnost sustava izvornom implementacijom
- **Dizajn koji štiti privatnost**: Detaljan pregled rada bez povezivanja, lokalne obrade i arhitekture kojoj je privatnost na prvom mjestu te koja čuva korisničke podatke na uređaju

Ovaj odjeljak predstavlja Phi Silica za razvoj u sustavu Windows. Dostupnost i ubrzanje ovise o podržanoj verziji sustava Windows i uređaju; prije odabira cilja implementacije proučite službenu dokumentaciju.

### **[Odjeljak 6: Osnove modela Phi-Silica](./06.phisilica.md)**
Završni odjeljak predstavlja Microsoftov Phi Silica, model za rad na uređaju dostupan putem Windows AI API-ja na podržanim uređajima. Ovaj odjeljak obuhvaća:

- **Podrška za uređaje**: Kako provjeriti trenutačne zahtjeve za Windows i hardver
- **Performanse**: Zašto mjerenja ovise o uređaju, radnom opterećenju i tome koristi li se za zaključivanje NPU ili GPU
- **Integracija za razvojne inženjere**: Poveznice na podržani Windows AI API i njegove aktualne primjere

Ovaj odjeljak upućuje na aktualnu dokumentaciju za Windows, umjesto da pretpostavlja fiksnu brzinu, potrošnju energije ili skup mogućnosti API-ja.

## Sveobuhvatni ishodi učenja

Po završetku ovog temeljnog poglavlja čitatelji će steći znanje i vještine iz sljedećih područja:

1. **Razumijevanje arhitekture**: Dubinsko razumijevanje različitih filozofija dizajna SLM-ova i njihovih posljedica za scenarije implementacije
2. **Ravnoteža performansi i učinkovitosti**: Sposobnost strateškog odlučivanja pri odabiru odgovarajućih arhitektura modela na temelju računalnih ograničenja i zahtjeva za performansama
3. **Fleksibilnost implementacije**: Usporedba mogućnosti modela, hardverskih zahtjeva i uvjeta licenci za obitelji Phi, Qwen, Gemma, BitNet i μModel
4. **Spremnost za budućnost**: Uvidi u nove trendove učinkovitih arhitektura umjetne inteligencije i njihove posljedice za strategije implementacije sljedeće generacije

## Usmjerenost na praktičnu implementaciju

Poglavlje je u cijelosti izrazito usmjereno na praksu i obuhvaća:

- **Cjeloviti primjeri koda**: Primjeri implementacije spremni za produkciju za svaku obitelj modela, uključujući postupke dodatnog treniranja, strategije optimizacije i konfiguracije implementacije
- **Sveobuhvatno testiranje performansi**: Detaljne usporedbe performansi različitih arhitektura modela, uključujući metrike učinkovitosti, procjene mogućnosti i optimizaciju za pojedine slučajeve upotrebe
- **Sigurnost u poslovnom okruženju**: Sigurnosne implementacije na razini produkcije, strategije nadzora i najbolje prakse za pouzdanu implementaciju
- **Integracija s okvirima**: Praktične smjernice za integraciju s popularnim okvirima, uključujući Hugging Face Transformers, vLLM, ONNX Runtime i specijalizirane alate za optimizaciju

## Strateški tehnološki plan

Poglavlje završava analizom usmjerenom prema budućnosti, koja obuhvaća:

- **Razvoj arhitekture**: Novi trendovi u dizajnu i optimizaciji učinkovitih modela
- **Integracija hardvera**: Napredak u razvoju specijaliziranih akceleratora za umjetnu inteligenciju i njihov utjecaj na strategije implementacije
- **Razvoj ekosustava**: Napori u standardizaciji i poboljšanja interoperabilnosti među različitim obiteljima modela
- **Primjena u poslovnom okruženju**: Strateška razmatranja za organizacijsko planiranje implementacije umjetne inteligencije

## Scenariji primjene u stvarnom svijetu

Svaki odjeljak pruža sveobuhvatan pregled praktičnih primjena:

- **Mobilno i rubno računarstvo**: Optimizirane strategije implementacije za okruženja s ograničenim resursima
- **Poslovne aplikacije**: Skalabilna rješenja za poslovnu inteligenciju, automatizaciju i korisničku podršku
- **Obrazovna tehnologija**: Dostupna umjetna inteligencija za personalizirano učenje i generiranje sadržaja
- **Globalna primjena**: Višejezične i međukulturne primjene umjetne inteligencije

## Standardi tehničke izvrsnosti

Poglavlje ističe implementaciju spremnu za produkciju kroz:

- **Ovladavanje optimizacijom**: Napredne tehnike kvantizacije, optimizaciju zaključivanja i upravljanje resursima
- **Nadzor performansi**: Sveobuhvatno prikupljanje metrika, sustave upozorenja i analitiku performansi
- **Implementacija sigurnosti**: Sigurnosne mjere na poslovnoj razini, zaštitu privatnosti i okvire za usklađenost
- **Planiranje skalabilnosti**: Strategije horizontalnog i vertikalnog skaliranja za rastuće računalne potrebe

Ovo temeljno poglavlje preduvjet je za napredne strategije implementacije SLM-ova te uspostavlja teorijsko razumijevanje i praktične sposobnosti potrebne za uspješnu primjenu. Sveobuhvatan sadržaj osigurava da čitatelji budu dobro opremljeni za donošenje informiranih arhitekturnih odluka i implementaciju robusnih, učinkovitih rješenja umjetne inteligencije koja zadovoljavaju specifične organizacijske potrebe, uz istodobnu pripremu za budući tehnološki razvoj.

Poglavlje premošćuje jaz između najsuvremenijih istraživanja umjetne inteligencije i stvarnih izazova njezine primjene te ističe da suvremene arhitekture SLM-ova mogu ostvariti iznimne performanse uz očuvanje operativne učinkovitosti, isplativosti i okolišne održivosti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->