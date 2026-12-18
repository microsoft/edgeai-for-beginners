# Poglavlje 03: Implementacija malih jezičnih modela (SLM-ovi)

Ovo sveobuhvatno poglavlje istražuje cjelokupan životni ciklus malih jezičnih modela (SLM-ova) — od implementacije, preko teorijskih temelja i praktičnih strategija implementacije, do kontejneriziranih rješenja spremnih za produkciju. Poglavlje je podijeljeno u tri progresivna odjeljka koji čitatelje vode od temeljnih koncepata do naprednih scenarija implementacije.

## Struktura poglavlja i put učenja

### **[Odjeljak 1: Napredno učenje o SLM-ovima – temelji i optimizacija](./01.SLMAdvancedLearning.md)**
Uvodni odjeljak postavlja teorijske temelje za razumijevanje malih jezičnih modela i njihove strateške važnosti u implementacijama rubne umjetne inteligencije. Ovaj odjeljak obuhvaća:

- **Okvir za klasifikaciju prema broju parametara**: Detaljan pregled kategorija SLM-ova, od mikro SLM-ova (100 milijuna – 1,4 milijarde parametara) do srednjih SLM-ova (14 – 30 milijardi parametara), s posebnim naglaskom na modele kao što su Phi-4-mini-3.8B, serija Qwen3 i Google Gemma3, uključujući analizu hardverskih zahtjeva i memorijskog otiska za svaki razred modela
- **Napredne tehnike optimizacije**: Sveobuhvatan pregled metoda kvantizacije uz okvire Llama.cpp, Microsoft Olive i Apple MLX, uključujući najsuvremeniju 1-bitnu kvantizaciju BitNET uz praktične primjere koda koji prikazuju cjevovode kvantizacije i rezultate usporednog testiranja
- **Strategije nabave modela**: Detaljna analiza ekosustava Hugging Face i kataloga modela Azure AI Foundry za implementaciju SLM-ova na razini poduzeća, uz primjere koda za programsko preuzimanje modela, provjeru valjanosti i pretvorbu formata
- **API-ji za razvojne inženjere**: Primjeri koda u Pythonu, C++-u i C-u# koji prikazuju učitavanje modela, izvođenje zaključivanja i integraciju s popularnim okvirima kao što su PyTorch, TensorFlow i ONNX Runtime

Ovaj temeljni odjeljak naglašava ravnotežu između operativne učinkovitosti, fleksibilnosti implementacije i isplativosti, zbog koje su SLM-ovi idealni za scenarije rubnog računalstva, uz praktične primjere koda koje razvojni inženjeri mogu izravno primijeniti u svojim projektima.

### **[Odjeljak 2: Implementacija u lokalnom okruženju – rješenja kojima je privatnost na prvom mjestu](./02.DeployingSLMinLocalEnv.md)**
Drugi odjeljak prelazi s teorije na praktičnu implementaciju, s naglaskom na strategije lokalne implementacije kojima se prioritet daje suverenitetu nad podacima i operativnoj neovisnosti. Ključna područja obuhvaćaju:

- **Univerzalna platforma Ollama**: Sveobuhvatan pregled implementacije na više platformi, s naglaskom na razvojne tijekove rada prilagođene razvojnim inženjerima, upravljanje životnim ciklusom modela i prilagodbu putem datoteka Modelfile, uključujući cjelovite primjere integracije REST API-ja i skripte za automatizaciju CLI-ja
- **Microsoft Foundry Local**: Rješenja za implementaciju na razini poduzeća s optimizacijom temeljenom na ONNX-u, integracijom sustava Windows ML i sveobuhvatnim sigurnosnim značajkama, uz primjere koda u C-u# i Pythonu za integraciju s izvornim aplikacijama
- **Usporedna analiza**: Detaljna usporedba okvira koja obuhvaća tehničku arhitekturu, značajke performansi i smjernice za optimizaciju slučajeva upotrebe, uz kôd za usporedno testiranje brzine zaključivanja i potrošnje memorije na različitom hardveru
- **Integracija API-ja**: Primjeri aplikacija koje pokazuju kako izraditi web-usluge, aplikacije za čavrljanje i cjevovode za obradu podataka pomoću lokalnih implementacija SLM-ova, uz primjere koda u Node.js-u i Pythonu Flask/FastAPI-ju i ASP.NET Coreu
- **Okviri za testiranje**: Pristupi automatiziranom testiranju za osiguranje kvalitete modela, uključujući primjere jediničnih i integracijskih testova za implementacije SLM-ova

Ovaj odjeljak pruža praktične smjernice organizacijama koje žele implementirati rješenja umjetne inteligencije koja štite privatnost, uz zadržavanje potpune kontrole nad okruženjem implementacije, te gotove primjere koda koje razvojni inženjeri mogu prilagoditi svojim potrebama.

### **[Odjeljak 3: Kontejnerizirana implementacija u oblaku – rješenja za produkciju velikih razmjera](./03.DeployingSLMinCloud.md)**
Završni odjeljak zaokružuje sadržaj naprednim strategijama kontejnerizirane implementacije, pri čemu je Microsoftov Phi-4-mini-instruct glavni primjer iz prakse. Ovaj odjeljak obuhvaća:

- **Implementacija vLLM-a**: Optimizacija zaključivanja visokih performansi uz API-je kompatibilne s OpenAI-jem, napredno ubrzanje GPU-om i konfiguraciju produkcijske razine, uključujući cjelovite Dockerfileove, manifeste Kubernetes i parametre za podešavanje performansi
- **Orkestracija kontejnera Ollama**: Pojednostavljeni tijekovi rada za implementaciju uz Docker Compose, varijante optimizacije modela i integraciju web-sučelja, uz primjere cjevovoda CI-ja/CD-a za automatiziranu implementaciju i testiranje
- **Implementacija ONNX Runtimea**: Implementacija optimizirana za rubne uređaje uz sveobuhvatnu pretvorbu modela, strategije kvantizacije i kompatibilnost na više platformi, uključujući detaljne primjere koda za optimizaciju i implementaciju modela
- **Nadzor i opažljivost**: Implementacija nadzornih ploča Prometheus/i Grafana s prilagođenim metrikama za praćenje performansi SLM-ova, uključujući konfiguracije upozorenja i objedinjavanje zapisnika
- **Uravnoteženje opterećenja i skaliranje**: Praktični primjeri strategija horizontalnog i vertikalnog skaliranja s konfiguracijama automatskog skaliranja na temelju CPU-a/iskorištenosti GPU-a i obrazaca zahtjeva
- **Ojačavanje sigurnosti**: Najbolji sigurnosni postupci za kontejnere, uključujući smanjenje privilegija, mrežna pravila i upravljanje tajnama za API ključeve i vjerodajnice za pristup modelima

Svaki pristup implementaciji prikazan je uz cjelovite primjere konfiguracije, postupke testiranja, popise za provjeru spremnosti za produkciju i predloške infrastrukture kao koda koje razvojni inženjeri mogu izravno primijeniti u svojim tijekovima rada za implementaciju.

## Ključni ishodi učenja

Po završetku ovog poglavlja čitatelji će ovladati sljedećim:

1. **Strateški odabir modela**: Razumijevanje granica broja parametara i odabir odgovarajućih SLM-ova na temelju ograničenja resursa i zahtjeva za performansama
2. **Ovladavanje optimizacijom**: Primjena naprednih tehnika kvantizacije u različitim okvirima radi postizanja optimalne ravnoteže između performansi i učinkovitosti
3. **Fleksibilnost implementacije**: Odabir između lokalnih rješenja usmjerenih na privatnost i skalabilnih kontejneriziranih implementacija na temelju potreba organizacije
4. **Spremnost za produkciju**: Konfiguriranje sustava za nadzor, sigurnost i skaliranje za implementacije SLM-ova na razini poduzeća

## Praktičan pristup i primjena u stvarnom svijetu

Poglavlje je od početka do kraja izrazito usmjereno na praksu te obuhvaća:

- **Praktični primjeri**: Cjelovite konfiguracijske datoteke, postupke testiranja API-ja i skripte za implementaciju
- **Usporedno testiranje performansi**: Detaljne usporedbe brzine zaključivanja, potrošnje memorije i zahtjeva za resursima
- **Sigurnosna razmatranja**: Sigurnosni postupci na razini poduzeća, okviri usklađenosti i strategije zaštite podataka
- **Najbolji postupci**: Smjernice provjerene u produkciji za nadzor, skaliranje i održavanje

## Pogled usmjeren na budućnost

Poglavlje završava promišljanjima o budućim trendovima, uključujući:

- Napredne arhitekture modela s boljim omjerima učinkovitosti
- Dublju integraciju hardvera s namjenskim akceleratorima umjetne inteligencije
- Razvoj ekosustava prema standardizaciji i interoperabilnosti
- Obrasce usvajanja u poduzećima potaknute zahtjevima za privatnošću i usklađenošću

Ovaj sveobuhvatni pristup osigurava da čitatelji budu dobro pripremljeni za suočavanje s trenutačnim izazovima implementacije SLM-ova i budućim tehnološkim promjenama te za donošenje informiranih odluka usklađenih s konkretnim potrebama i ograničenjima njihove organizacije.

Poglavlje služi i kao praktični vodič za trenutačnu implementaciju i kao strateški resurs za dugoročno planiranje implementacije umjetne inteligencije, naglašavajući ključnu ravnotežu između mogućnosti, učinkovitosti i operativne izvrsnosti koja određuje uspješnu implementaciju SLM-ova.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->