# Neobavezna vježba: pokrenite kvantizirane jezične modele na NXP FRDM-i.MX95

U ovoj neobaveznoj vježbi pomoću NXP FRDM-i.MX95 mjerit ćete lokalno izvođenje modela na ugrađenom
Linuxu. Svaki postupak funkcionira samostalno, pa možete dovršiti bilo koji od njih.
Rezultati potječu iz mjerenja na fizičkoj ploči. Postupak postavljanja i primjeri pokretanja u
ovom su vodiču upute za ponavljanje. Cjelokupne upute nisu ponovno
izvedene na ploči.

- **Postupak A** izgrađuje llama.cpp i pokreće GGUF model Qwen2.5-0.5B-Instruct na procesoru
  ARM64. Mjerit ćete obradu upita, generiranje teksta i memoriju procesa.
- **Postupak B** dvaput pokreće isti zapakirani model Danube-500M-q8 ONNX i isti skup pitanja
  u NXP eIQ GenAI Flowu. Usporedit ćete postavke procesora i
  izvršnog pružatelja Neutron.

Ova vježba koju je pridonijela zajednica primjenjuje [kvantizaciju i odabir formata modela](../../01.Introduce.md)
te [postupak izgradnje i pokretanja llama.cpp](../../02.Llamacpp.md) na ugrađenom Linuxu.
Vježba [Olive](../../03.MicrosoftOlive.md) obrađuje optimizaciju ONNX-a i odabir pružatelja.
Ova vježba počinje s modelom koji je NXP već zapakirao. Iskoristite
[vježbu sinteze tijeka rada](../../06.workflow-synthesis.md) kako biste povezali mjerenja
sa svojim zahtjevima za latencijom, propusnošću i memorijom.

![Dva opterećenja izvođenja na jednom FRDM-i.MX95. llama.cpp pokreće Q4_K_M GGUF na procesoru ARM64. eIQ GenAI Flow pokreće zapakirani model q8 ONNX s odabranim izvršnim pružateljem CPU ili Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Preduvjeti za ploču i zabilježene postavke

Započnite s FRDM-i.MX95 na kojem radi NXP Linux i kojem možete pristupiti putem ljuske.
Upotrijebite NXP-ov vodič za FRDM-IMX95 da instalirate ili pokrenete BSP za ploču ((BSP)) na
novoj ploči. Za postupak A potreban je AArch64 C/C++ prevoditelj i CMake na ploči.
Izvornu arhivu i model možete preuzeti na Linux radnu stanicu i
prenijeti ih na ploču. [NXP FRDM-IMX95: vodič za početak](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Svojstvo | Konfiguracija iz bilješki o ploči i zapisa o usporedbi performansi koje je dostavio suradnik |
| --- | --- |
| Ploča | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribucija Linuxa | NXP i.MX Distro 6.18-wrynose |
| Jezgra | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM i swap vidljivi Linuxu | 7.5 GiB RAM-a, bez swapa |
| Alokator kontinuirane memorije (CMA) | `CmaTotal: 5177344 kB` kako ga prikazuje Linux |
| Uređaj i firmver Neutron | `/dev/neutron0` prisutni, firmver `3.2.1-0X0bcd547b` |
| NXP ONNX Runtime dobavljača | 1.24.3, commit izgradnje `2412fcb81` |

Upotrijebite ove provjere samo za čitanje da biste usporedili svoju ploču sa zabilježenom konfiguracijom:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Preduvjeti za Neutron

NXP dokumentira podršku za Neutron LLM na i.MX95 B0 uz kompatibilni BSP,
stablo uređaja s omogućenim Neutronom, BSP-ov ONNX Runtime i prošireni CMA.
Točni DTB i postavke U-Boota upotrijebljeni za zabilježena pokretanja nisu poznati.
`imx95-15x15-frdm-neutron.dtb` cilj je u odgovarajućem izvornom kodu jezgre NXP-a.
Sam naziv cilja ne otkriva što je pokrenuto na ploči. Slijedite
upute BSP-a za svoju ploču ako je potrebno omogućiti Neutron u trenutačnoj slici.
Opterećenja procesora mogu se pokretati neovisno o Neutronu.
[Rješavanje problema s NXP Neutronom](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cilj DTB-a NXP jezgre](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Postupak A: Pokrenite Qwen2.5-0.5B-Instruct pomoću llama.cpp

### Preuzmite izvorni kod i model

Za usporedbu na ploči upotrijebljena je Git arhiva llama.cpp commita
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Zabilježena binarna datoteka prikazuje
`build_commit: "unknown"` jer arhiva ne sadrži Git povijest. Zabilježena
izvorna arhiva ima SHA-256 sažetak
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Arhiva
izrađena drugom verzijom Gita ili alata za kompresiju može imati drukčiji
sažetak datoteke. [Zaključana verzija izvornog koda llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Novije [izdanje llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentira oznake `llama-cli` zastavica (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) i `llama-bench` zastavica (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) u svojim referencama za
[sučelje naredbenog retka](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
i [usporedbu performansi](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, ali nije testirano na ploči i njegovi se rezultati mogu razlikovati.

Mali model prilagođen praćenju uputa zadržava skromne zahtjeve za prostorom na disku i RAM-om za
vježbu s procesorom. Q4_K_M koristi 4-bitnu kvantizaciju za mnoge težine i veću
preciznost za odabrane tenzore. GGUF datoteka ima 491,400,032 bajta. U usporedbi performansi
prijavljuje se 630,167,424 parametara i `model_size` od 485,452,288
bajta, što obuhvaća podatke tenzora. Veličina datoteke i memorija procesa odnose se na
različite stvari, uključujući metapodatke modela na disku i dodjele memorije tijekom izvođenja
u memoriji.

Lokalno testirana GGUF datoteka identificirana je SHA-256 sažetkom
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Zaključano preuzimanje Qwena objavljuje isti SHA-256 sažetak i broj bajtova. Izvorni
distributer i način preuzimanja kopije za ploču nisu provjereni.
[Metapodaci zaključane Qwen datoteke](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Ovim naredbama za preuzimanje ponovno se izrađuje izvorna arhiva i preuzima model
koji odgovara kontrolnom zbroju. Pokrenite ih na Linux radnoj stanici, a zatim kopirajte
`llama-source.tar.gz` i GGUF datoteku u `$HOME/imx95-lab` na ploči.

```bash
mkdir -p "$HOME/imx95-lab"
cd "$HOME/imx95-lab"

llama_commit=4ed88da2ea2a51edc158efe0ee2a1e452d75644d
git clone --filter=blob:none --no-checkout https://github.com/ggml-org/llama.cpp.git llama-git
git -C llama-git archive --format=tar.gz "$llama_commit" > llama-source.tar.gz

model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_revision=872f8a96064a1242ac3a3359cad77c3042548405
gguf_repo=https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
curl --fail --location --output "$model" "$gguf_repo/resolve/$gguf_revision/$model"
```

### Provjerite model i izgradite llama.cpp

Na ploči provjerite preuzetu ili prenesenu GGUF datoteku. Nastavite kad
`sha256sum` prikaže `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Naredbe u nastavku konfiguriraju izgradnju Release za procesor te izgrađuju ciljeve
`llama-cli` i `llama-bench` . To su upute za ponavljanje temeljene na
zaključanom izvornom kodu. Izvorna naredba za izgradnju nije bila dostupna.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Pokrenite upit kao primjer

Za preostale naredbe postupka A upotrijebite istu ljusku i radni direktorij.
Ovo je ilustrativni osnovni test za zaključani CLI. Zabilježeni rezultati
potječu od `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Izmjerite propusnost

Zapisnik usporedbe performansi koji je dostavio suradnik bilježi
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, gdje
`<local GGUF>` označava putanju do modela na ploči. Izvršni primjer u nastavku
upotrebljava iste mogućnosti s putanjama iz ove vježbe. Testovi upita od 128 tokena i generiranja od 64 tokena
odvojene su faze, a svaka se izvodi pet puta na četiri dretve. [Dokumentacija za llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Faza | Prosječno tokena/s | Standardna devijacija, tokena/s |
| --- | ---: | ---: |
| Obrada upita, 128 tokena | 18.389055 | 0.004735 |
| Generiranje, 64 tokena | 11.970925 | 0.003726 |

Pokretanje je prijavilo pozadinski sustav CPU. Svaka je vrijednost prosjek pet ponavljanja
odgovarajućeg testa. Standardna devijacija opisuje koliko su se razlikovale brzine u tih pet ponavljanja.
Ove faze usporedbe performansi ne uključuju interaktivno mjerenje vremena do prvog tokena
. [JSON propusnosti](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Izmjerite memoriju procesa

U zasebnom pokretanju na ploči zabilježeno je jedno ponavljanje po fazi i `VmHWM` uzorci.
Petlja uzorkovanja i interval od 0.2 sekunde u nastavku rekonstruirani su. Izvorna
petlja i interval nisu provjereni. `VmHWM` je najveća vrijednost rezidentnog skupa
procesa dosad. Linux je označava kao `kB` i prikazuje u jedinicama od
1,024 bajta (KiB).

```bash
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 1 -o json \
  > my-results/qwen2.5-0.5b-llama-memory-run.json &
bench_pid=$!

while kill -0 "$bench_pid" 2>/dev/null; do
  awk '/^VmHWM:/ { print $2 }' "/proc/$bench_pid/status" 2>/dev/null || break
  sleep 0.2
done > my-results/qwen2.5-0.5b-llama-memory-kib.txt

wait "$bench_pid" && awk '
  { if ($1 > peak) peak = $1 }
  END {
    if (NR == 0) exit 1
    printf "Maximum observed VmHWM: %d KiB (%.2f MiB)\n", peak, peak / 1024
  }' my-results/qwen2.5-0.5b-llama-memory-kib.txt
```

Najveći zabilježeni uzorak iznosio je **758,624 KiB (740.84 MiB)**. Uzorkovanje završava
kad proces izađe, stoga prijavite najveću opaženu vrijednost. Na ovoj slici ploče
`/usr/bin/time -v` vratio je nulu za RSS, a ovaj rezultat koristi
uzorke `/proc` .
[JSON izvođenja memorijskog testa](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [uzorci VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Postupak B: Usporedite performanse NXP-ova zapakiranog modela Danube-500M-q8

### Provjerite okruženje dobavljača

Instalirajte NXP eIQ GenAI Flow i njegov zapakirani model Danube-500M-q8 prema
uputama dobavljača za svoj BSP. NXP isporučuje isti zapakirani model INT8 ONNX
za obje postavke. Povezano javno izdanje služi kao referenca za postavljanje.
Revizija paketa i kontrolni zbroj šifriranog modela iz
zabilježenih pokretanja nisu poznati. Nova instalacija nije provjerena za ovu vježbu.
[NXP-ov vodič za instalaciju](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Pokrenite provjere prije izvođenja iz direktorija instaliranog demonstracijskog programa. Ako ste
instalirali s pomoću `./install.sh --venv`, najprije pokrenite `source ./venv/bin/activate`.
Za zadanu instalaciju za cijeli sustav pokrenite provjere izravno. Ako ste
odabrali verziju Pythona s pomoću `--python`, upotrijebite taj interpreter za provjeru
ONNX Runtimea.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Suradnik je prijavio i `CPUExecutionProvider` i
`NeutronExecutionProvider` u okruženju dobavljača. Za pokretanje s Neutоном
upotrijebite ONNX Runtime koji isporučuje BSP i provjerite izlaže li pružatelja.
[Rješavanje problema s NXP Runtimeom](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Pokrenite ista pitanja s oba pružatelja

Provjerite datoteku s pitanjima koju odabire `benchmark_questions_file` u eIQ GenAI
Flowovu `config.py`. Ako se instalirana datoteka razlikuje, postavite tu vrijednost na lokalnu
kopiju zaključane datoteke za oba pokretanja. Dva zabilježena zapisnika podudarala su se sa zaključanom
datotekom po tekstu pitanja i redoslijedu. [Zaključani skup od 20 pitanja](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Pokrenite naredbe zasebno u istom okruženju. `-i keyb` odabire način
unosa s tipkovnice, `--output-mode text` odabire tekstualni izlaz, `-m` odabire model, a
`-b` automatski pokreće datoteku s pitanjima. `--use-neutron` zahtijeva pružatelja
Neutron za drugo pokretanje. Generiranje uz dohvat ((RAG),),
pretvorba govora u tekst i pretvorba teksta u govor isključeni su za oba pokretanja.

Suradnik ima prijepis mogućnosti CLI-ja za oba pokretanja, uključujući
`--use-neutron` za pokretanje s Neutоном. Arhivirana izvješća potvrđuju postavke
i odabrane pružatelje. Naredbe ljuske u nastavku primjeri su za ponavljanje,
sastavljeni na temelju tih postavki i NXP-ove dokumentirane sintakse CLI-ja. [NXP-ov način usporedbe performansi](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP-ova mogućnost Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Svako pokretanje izrađuje sažeti JSON i detaljan zapisnik. U polju zapisnika provjerite
`Actual ORT Execution Providers` polje `CPUExecutionProvider` za prvo
pokretanje i `NeutronExecutionProvider` za drugo. Zabilježena pokretanja također su se podudarala
po broju ulaznih i generiranih tokena za svako pitanje. Broj odgovora mjeri
dovršenost. Kvaliteta izlaza nije procijenjena.

### Zabilježeni rezultati za Danube

Vrijeme do prvog tokena ((TTFT)) vrijeme je od pokretanja LLM zahtjeva do primitka
prvog generiranog tokena. Dobavljačeva brzina generiranja dobiva se dijeljenjem broja izlaznih tokena
vremenom obrade nakon TTFT-a. Vrijeme obrade LLM-a obuhvaća cijeli
odgovor, uključujući TTFT. Vrijeme inicijalizacije vrijeme je potrebno za pripremu LLM-a prije
pokretanja pitanja. Prosječna memorija sustava obuhvaća cijelu ploču, uključujući
operacijski sustav i druge pokrenute procese.

| Metrička vrijednost | Postavka CPU | Postavka Neutron |
| --- | ---: | ---: |
| Dovršeni odgovori | 20/20 | 20/20 |
| Prosječni TTFT | 0.37 s | 0.19 s |
| Prosječna brzina generiranja | 10.54 tokena/s | 14.08 tokena/s |
| Prosječno vrijeme obrade LLM-a po pitanju | 9.37 s | 6.95 s |
| Vrijeme inicijalizacije LLM-a | 37.51 s | 221.14 s |
| Prosječna iskorištena memorija sustava (MB prema NXP-ovu izvješću) | 2,269.86 | 4,118.57 |

Mapa s rezultatima sadrži pet datoteka kopiranih iz izvornih zapisa i
jedan izvedeni JSON po pitanju. Datoteke [sažetak CPU-a](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
i [sažetak Neutrona](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) zadržavaju dobavljačev
JSON izlaz. Datoteka [izvedeni podaci po pitanju](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
sadrži prijepis broja ulaznih i izlaznih tokena, vremena obrade, brzine generiranja
i TTFT-a iz dva zapisnika, redoslijedom iz zaključane datoteke s pitanjima.

### Opseg zabilježenih dokaza

Dnevnici potvrđuju pružatelje koje je aplikacija odabrala za dva zabilježena pokretanja.
Arhiva mjerenja ne potvrđuje smještaj pojedinačnih operatora, neovisnu
aktivnost NPU-a ni pojedinosti o dodjeli memorije pri pokretanju. Fiksirana pitanja
i zabilježena međuverzija ONNX Runtimea identificiraju radno opterećenje i okruženje izvođenja. Za ponavljanje
točne instalacije potrebni su i revizija paketa dobavljača te kontrolni zbroj
šifriranog modela.

## Tumačenje rezultata

- U usporedivim pokretanjima Danubea, postavka Neutron imala je niže prosječno vrijeme do prvog tokena (TTFT) i veću
  prosječnu propusnost generiranja, uz dulju inicijalizaciju i veću prosječnu potrošnju sistemske
  memorije. Ova opažanja temelje se na jednom pokretanju za svaku postavku. Pri planiranju interaktivne aplikacije
  razmotrite trošak pokretanja odvojeno od latencije po pitanju.
- Usporedbe propusnosti ograničite na te dvije postavke Danubea. Faze llama.cpp
  koriste drukčiji model, format kvantizacije, okruženje izvođenja i radno opterećenje.
  Prosječna potrošnja memorije cijelog sustava za Danube i vršna vrijednost procesa llama.cpp dobivena
  uzorkovanjem također mjere različite stvari.

## Neobavezna vježba na računalu: Pretvorite Qwen u Q4_K_M

Ovaj primjer pretvorbe, temeljen na izvornom projektu, namijenjen je radnoj stanici sa sustavom Linux. Pretvorba
nije izvedena od početka do kraja za ovaj laboratorij. U zabilježenom mjerenju upotrebljava se
lokalno testirani GGUF naveden gore prema SHA-256. Pripremite fiksirane težine Qwena,
instalirajte ovisnosti za pretvorbu i izgradite `llama-quantize` iz
fiksiranog izvornog koda llama.cpp prema njegovu vodiču. Pokrenite naredbe iz
direktorija s izvornim kodom.
[Fiksirane težine Qwena](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Vodič za pretvorbu fiksirane verzije llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Ako ovo isprobate na svojoj ploči, upotrijebite kontrolni zbroj i mjerenja same nove datoteke.

[Natrag na modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->