# Poglavlje 07: Primjeri EdgeAI-ja

Edge AI predstavlja spoj umjetne inteligencije i rubnog računarstva, omogućujući inteligentnu obradu izravno na uređajima bez oslanjanja na povezivost s oblakom. Ovo poglavlje istražuje pet različitih implementacija EdgeAI-ja na različitim platformama i u različitim okvirima, prikazujući svestranost i snagu pokretanja modela umjetne inteligencije na rubu mreže.

## 1. EdgeAI na NVIDIA Jetson Orin Nano

NVIDIA Jetson Orin Nano predstavlja iskorak u dostupnom rubnom računarstvu s umjetnom inteligencijom, pružajući do 67 TOPS-a performansi umjetne inteligencije u kompaktnom kućištu veličine kreditne kartice. Ova moćna platforma za rubnu umjetnu inteligenciju čini razvoj generativne umjetne inteligencije dostupnim hobistima, studentima i profesionalnim programerima.

### Ključne značajke
- Pruža do 67 TOPS-a performansi umjetne inteligencije — 1,7 puta više od prethodnika
- 1024 jezgre CUDA i do 32 jezgre Tensor za obradu umjetne inteligencije
- 64-bitni procesor Arm Cortex-A78AE v8.2 sa 6 jezgri i maksimalnom frekvencijom od 1,5 GHz
- Cijena je samo $$249, što programerima, studentima i entuzijastima pruža najpristupačniju platformu

### Primjene
Jetson Orin Nano izvrstan je za pokretanje modernih generativnih modela umjetne inteligencije, uključujući vizijske transformatore, velike jezične modele i vizijsko-jezične modele. Posebno je osmišljen za slučajeve uporabe generativne umjetne inteligencije, a sada na uređaju koji stane na dlan možete pokretati nekoliko velikih jezičnih modela. Među popularnim slučajevima uporabe su robotika pogonjena umjetnom inteligencijom, pametni dronovi, inteligentne kamere i autonomni rubni uređaji.

**Saznajte više**: [NVIDIA-ino superračunalo Jetson Orin Nano: sljedeća velika stvar u EdgeAI-ju](https://medium.com/data-science-in-your-pocket/nvidias-jetson-orin-nano-supercomputer-the-next-big-thing-in-edgeai-e9eff687ae62)

## 2. EdgeAI u mobilnim aplikacijama uz .NET MAUI i ONNX Runtime GenAI

Ovo rješenje pokazuje kako integrirati generativnu umjetnu inteligenciju i velike jezične modele (LLM-ove) u mobilne aplikacije za više platformi pomoću .NET MAUI-ja (sučelja za aplikacije na više platformi) i ONNX Runtime GenAI-ja. Ovaj pristup razvojnim inženjerima za .NET omogućuje izradu naprednih mobilnih aplikacija pogonjenih umjetnom inteligencijom koje se izvorno pokreću na uređajima sa sustavima Android i iOS.

### Ključne značajke
- Temelji se na okviru .NET MAUI, koji omogućuje jedinstvenu bazu koda za aplikacije za Android i iOS
- Integracija s ONNX Runtime GenAI omogućuje izravno pokretanje generativnih modela umjetne inteligencije na mobilnim uređajima
- Podržava razne hardverske akceleratore prilagođene mobilnim uređajima, uključujući CPU, GPU i specijalizirane mobilne procesore za umjetnu inteligenciju
- Optimizacije specifične za platformu, kao što su CoreML za iOS i NNAPI za Android, putem ONNX Runtimea
- Implementira cjelokupan ciklus generativne umjetne inteligencije, uključujući predobradu i naknadnu obradu, izvođenje, obradu logita, pretraživanje i uzorkovanje te upravljanje predmemorijom KV

### Prednosti razvoja
Pristup .NET MAUI omogućuje razvojnim inženjerima da iskoriste postojeće znanje jezika C# i .NET vještine pri izradi aplikacija umjetne inteligencije za više platformi. Okvir ONNX Runtime GenAI podržava više arhitektura modela, uključujući Llama, Mistral, Phi, Gemma i mnoge druge. Optimizirane jezgre ARM64 ubrzavaju množenje kvantiziranih matrica INT4, čime se osiguravaju učinkovite performanse na mobilnom hardveru uz zadržavanje poznatog razvojnog iskustva za .NET.

### Slučajevi uporabe
Ovo je rješenje idealno za razvojne inženjere koji žele izrađivati mobilne aplikacije pogonjene umjetnom inteligencijom koristeći tehnologije .NET, uključujući inteligentne chatbotove, aplikacije za prepoznavanje slika, alate za prevođenje jezika i personalizirane sustave preporuka koji se u cijelosti pokreću na uređaju radi veće privatnosti i mogućnosti rada izvan mreže.

**Saznajte više**: [Primjer .NET MAUI ONNX Runtime GenAI-ja](https://github.com/microsoft/onnxruntime-genai/tree/jialli/genny-maui/examples/csharp/GennyMaui)

## 3. EdgeAI u Azureu s mehanizmom malih jezičnih modela

Microsoftovo rješenje EdgeAI-ja temeljeno na Azureu usredotočeno je na učinkovitu implementaciju malih jezičnih modela (SLM-ova) u hibridnim okruženjima oblaka i rubnih uređaja. Ovim se pristupom premošćuje jaz između usluga umjetne inteligencije u oblaku i zahtjeva za implementaciju na rubu mreže.

### Prednosti arhitekture
- Besprijekorna integracija s uslugama Azure AI
- Pokretanje SLM-ova/LLM-ova i multimodalnih modela na uređaju i u oblaku uz ONNX Runtime
- Optimizirano za implementaciju na razini poduzeća
- Podrška za stalna ažuriranja i upravljanje modelima

### Slučajevi uporabe
Implementacija Azure EdgeAI-ja izvrsna je u scenarijima koji zahtijevaju implementaciju umjetne inteligencije na razini poduzeća s mogućnostima upravljanja iz oblaka. To uključuje inteligentnu obradu dokumenata, analitiku u stvarnom vremenu i hibridne tijekove rada umjetne inteligencije koji koriste resurse oblaka i rubnih uređaja.

**Saznajte više**: [Azure EdgeAI SLM Engine](https://github.com/microsoft/onnxruntime-genai/tree/main/examples/slm_engine)

## [4. EdgeAI uz Windows ML](./windowdeveloper.md)

Windows ML Microsoftovo je najmodernije izvršno okruženje optimizirano za učinkovito izvođenje modela na uređaju i pojednostavljenu implementaciju, a služi kao temelj sustava Windows AI Foundry. Ova platforma razvojnim inženjerima omogućuje izradu aplikacija za Windows pogonjenih umjetnom inteligencijom koje koriste čitav raspon hardvera računala.

### Mogućnosti platforme
- Radi na svim računalima sa sustavom Windows 11 i verzijom 24H2 (verzija međuverzije 26100) ili novijom
- Radi na svim računalima s hardverom x64 i ARM64, čak i na računalima bez NPU-ova ili GPU-ova
- Razvojnim inženjerima omogućuje korištenje vlastitih modela i njihovu učinkovitu implementaciju u cijelom ekosustavu silicijskih partnera, uključujući AMD, Intel, NVIDIA i Qualcomm, za CPU, GPU i NPU
- Zahvaljujući API-jima infrastrukture, razvojni inženjeri više ne moraju stvarati više međuverzija svoje aplikacije za različite silicijske platforme

### Prednosti za razvojne inženjere
Windows ML apstrahira hardver i pružatelje izvršavanja, pa se možete usredotočiti na pisanje koda. Osim toga, Windows ML automatski se ažurira kako bi podržao najnovije NPU-ove, GPU-ove i CPU-ove čim postanu dostupni. Platforma pruža jedinstveni okvir za razvoj umjetne inteligencije u raznolikom hardverskom ekosustavu sustava Windows.

**Saznajte više**: 
- [Pregled sustava Windows ML](https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/overview)
- [Vodič za razvoj EdgeAI-ja u sustavu Windows](./windowdeveloper.md) - Sveobuhvatan vodič za razvoj Edge AI-ja u sustavu Windows

## [5. EdgeAI s aplikacijama Foundry Local](./foundrylocal.md)

Foundry Local razvojnim inženjerima za Windows i Mac omogućuje izradu aplikacija za generiranje potpomognuto dohvaćanjem (RAG) koje koriste lokalne resurse u .NET-u, kombinirajući lokalne jezične modele s mogućnostima semantičkog pretraživanja. Ovaj pristup pruža rješenja umjetne inteligencije usmjerena na privatnost koja u cijelosti rade na lokalnoj infrastrukturi.

### Tehnička arhitektura
- Kombinira jezični model Phi, lokalne ugrađene prikaze i Semantic Kernel za izradu RAG scenarija
- Koristi ugrađene prikaze kao vektore (nizove) vrijednosti s pomičnim zarezom koji predstavljaju sadržaj i njegovo semantičko značenje
- Semantic Kernel služi kao glavni orkestrator koji integrira Phi i Smart Components radi stvaranja besprijekornog RAG tijeka rada
- Podrška za lokalne vektorske baze podataka, uključujući SQLite i Qdrant

### Prednosti implementacije
RAG, odnosno generiranje potpomognuto dohvaćanjem, samo je stručniji način da se kaže „potražite neke informacije i umetnite ih u upit”. Ova lokalna implementacija osigurava privatnost podataka, a istodobno pruža inteligentne odgovore utemeljene na prilagođenim bazama znanja. Ovaj je pristup osobito koristan u poslovnim scenarijima koji zahtijevaju suverenitet podataka i mogućnost rada izvan mreže.

**Saznajte više**: 
- [Foundry Local](./foundrylocal.md)
- [Primjeri RAG-a za Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/samples/dotNET/rag)

### Windows Foundry Local

Microsoft Foundry Local pruža REST poslužitelj kompatibilan s OpenAI-jem, pogonjen ONNX Runtimeom, za lokalno pokretanje modela u sustavu Windows. U nastavku je kratak, provjeren sažetak; za potpune pojedinosti pogledajte službenu dokumentaciju.

- Početak rada: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arhitektura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referenca CLI-ja: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Cjeloviti vodič za Windows u ovom repozitoriju: [foundrylocal.md](./foundrylocal.md)

Instalacija ili nadogradnja u sustavu Windows (cmd.exe):
```cmd
winget install Microsoft.FoundryLocal
winget upgrade --id Microsoft.FoundryLocal
foundry --version
```

Pregled kategorija CLI-ja:
```cmd
foundry model --help
foundry server --help
foundry cache --help
```

Pokrenite model i pronađite dinamičku krajnju točku:
```cmd
foundry run qwen3-0.6b
foundry server status
```

U primjeru za Windows Foundry Local v2.5.0, `qwen3-0.6b` je CLI pseudonim. Dostupnost modela i varijanti može ovisiti o ciljnom uređaju; pojedinosti o katalogu potražite u [vodiču za Foundry Local](./foundrylocal.md) .

Brza REST provjera za popis modela (zamijenite PORT vrijednošću iz statusa):
```cmd
curl -s http://localhost:PORT/v1/models
```

Savjeti:
- Integracija SDK-a: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Upotrijebite vlastiti model (kompiliranje): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## Resursi za razvoj EdgeAI-ja u sustavu Windows

Za razvojne inženjere koji ciljaju upravo platformu Windows izradili smo sveobuhvatan vodič koji obuhvaća cijeli ekosustav EdgeAI-ja za Windows. Taj resurs pruža detaljne informacije o sustavu Windows AI Foundry, uključujući API-je, alate i najbolje prakse za razvoj EdgeAI-ja u sustavu Windows.

### Platforma Windows AI Foundry
Platforma Windows AI Foundry pruža sveobuhvatan skup alata i API-ja posebno osmišljenih za razvoj rubne umjetne inteligencije na uređajima sa sustavom Windows. To uključuje specijaliziranu podršku za hardver s ubrzanjem NPU-om, integraciju sustava Windows ML i tehnike optimizacije specifične za platformu.

**Sveobuhvatan vodič**: [Vodič za razvoj EdgeAI-ja u sustavu Windows](./windowdeveloper.md)

Ovaj vodič obuhvaća:
- pregled platforme Windows AI Foundry i njezinih komponenti
- API Phi Silica za učinkovito izvođenje na hardveru NPU-a
- API-je računalnog vida za obradu slika i OCR
- integraciju i optimizaciju izvršnog okruženja Windows ML
- CLI Foundry Local za lokalni razvoj i testiranje
- strategije optimizacije hardvera za uređaje sa sustavom Windows
- praktične primjere implementacije i najbolje prakse

### [AI Toolkit za razvoj rubne umjetne inteligencije](./aitoolkit.md)
Za razvojne inženjere koji koriste Visual Studio Code, proširenje AI Toolkit pruža sveobuhvatno razvojno okruženje posebno namijenjeno izradi, testiranju i implementaciji aplikacija rubne umjetne inteligencije. Ovaj skup alata pojednostavnjuje cijeli tijek rada razvoja rubne umjetne inteligencije u okruženju VS Code.

**Vodič za razvoj**: [AI Toolkit za razvoj rubne umjetne inteligencije](./aitoolkit.md)

Vodič za AI Toolkit obuhvaća:
- otkrivanje i odabir modela za implementaciju na rubu mreže
- tijekove rada za lokalno testiranje i optimizaciju
- integraciju ONNX-a i Ollame za rubne modele
- tehnike pretvorbe i kvantizacije modela
- razvoj agenata za rubne scenarije
- procjenu performansi i nadzor
- pripremu implementacije i najbolje prakse

## Zaključak

Ovih pet implementacija EdgeAI-ja pokazuje zrelost i raznolikost danas dostupnih rješenja rubne umjetne inteligencije. Od rubnih uređaja s hardverskim ubrzanjem, kao što je Jetson Orin Nano, do softverskih okvira poput ONNX Runtime GenAI i Windows ML-a, razvojni inženjeri imaju dosad neviđene mogućnosti za implementaciju inteligentnih aplikacija na rubu mreže. 

Zajednička nit svih ovih platformi jest demokratizacija mogućnosti umjetne inteligencije, kojom se napredno strojno učenje čini dostupnim razvojnim inženjerima različitih razina vještina i za različite slučajeve uporabe. Bilo da izrađujete mobilne aplikacije, stolni softver ili ugrađene sustave, ova rješenja EdgeAI-ja pružaju temelj za sljedeću generaciju inteligentnih aplikacija koje učinkovito i privatno rade na rubu mreže.

Svaka platforma nudi jedinstvene prednosti: Jetson Orin Nano za rubno računarstvo s hardverskim ubrzanjem, ONNX Runtime GenAI za razvoj mobilnih aplikacija za više platformi, Azure EdgeAI za poslovnu integraciju oblaka i rubnih uređaja, Windows ML za izvorne aplikacije za Windows i Foundry Local za implementacije RAG-a usmjerene na privatnost. Zajedno čine sveobuhvatan ekosustav za razvoj EdgeAI-ja.

[Sljedeće: AI Toolkit](aitoolkit.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->