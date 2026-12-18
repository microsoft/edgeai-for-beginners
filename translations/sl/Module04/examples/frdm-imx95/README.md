# Izbirni laboratorij: Zaženite kvantizirane jezikovne modele na NXP FRDM-i.MX95

V tem izbirnem laboratoriju z napravo NXP FRDM-i.MX95 merite lokalno izvajanje sklepanja v vgrajenem
Linuxu. Vsaka pot deluje samostojno, zato lahko izvedete katero koli od njiju.
Rezultati temeljijo na meritvah, opravljenih na fizični plošči. Nastavitev in primeri izvajanja v
tem vodiču so navodila za ponovitev. Celotna navodila niso bila
znova preizkušena na plošči.

- **Pot A** zgradi llama.cpp in zažene GGUF Qwen2.5-0.5B-Instruct na procesorju
  ARM64. Izmerili boste obdelavo pozivov, generiranje besedila in pomnilnik procesa.
- **Pot B** dvakrat zažene isti zapakirani model ONNX Danube-500M-q8 in isti nabor vprašanj
  v NXP eIQ GenAI Flow. Primerjali boste nastavitve izvajalnega ponudnika
  CPU in Neutron.

Ta laboratorij, ki ga je prispevala skupnost, uporablja [izbire kvantizacije in oblike modela](../../01.Introduce.md)
ter [potek gradnje in zagona llama.cpp](../../02.Llamacpp.md) v vgrajenem Linuxu.
Lekcija [Olive](../../03.MicrosoftOlive.md) obravnava optimizacijo ONNX in izbiro ponudnika
izvajanja. Ta laboratorij se začne z modelom, ki ga je NXP že zapakiral. Uporabite lekcijo o
[sintezi poteka dela](../../06.workflow-synthesis.md) za povezavo meritev
z lastnimi zahtevami glede zakasnitve, prepustnosti in pomnilnika.

![Dve obremenitvi sklepanja na eni plošči FRDM-i.MX95. llama.cpp zažene Q4_K_M GGUF na procesorju ARM64. eIQ GenAI Flow zažene zapakirani model ONNX q8 z izbranim izvajalnim ponudnikom CPU ali Neutron.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Predpogoji za ploščo in zabeležena nastavitev

Začnite s ploščo FRDM-i.MX95, na kateri deluje NXP Linux in do katere lahko dostopate prek lupine.
V NXP-jevem vodiču za FRDM-IMX95 preberite, kako namestiti ali zagnati paket za podporo plošči (BSP) na
novi plošči. Pot A zahteva prevajalnik C za AArch64/in CMake na plošči.
Izvorni arhiv in model lahko prenesete na delovno postajo Linux in ju
prenesete na ploščo. [Uvodni vodič NXP FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Lastnost | Konfiguracija iz zapiskov o plošči in zapisov meritev, ki jih je prispeval sodelavec |
| --- | --- |
| Plošča | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribucija Linuxa | NXP i.MX Distro 6.18-wrynose |
| Jedro | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM in izmenjalni prostor, vidna Linuxu | 7.5 GiB RAM, brez izmenjalnega prostora |
| Upravljalnik neprekinjenega pomnilnika (CMA) | `CmaTotal: 5177344 kB` kot ga prikazuje Linux |
| Naprava in vdelana programska oprema Neutron | `/dev/neutron0` prisotna, vdelana programska oprema `3.2.1-0X0bcd547b` |
| NXP-jev ONNX Runtime | 1.24.3, revizija gradnje `2412fcb81` |

S temi ukazi za preverjanje samo za branje primerjajte svojo ploščo z zabeleženo nastavitvijo:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Predpogoji za Neutron

NXP dokumentira podporo za LLM Neutron na i.MX95 B0 z združljivim BSP-jem,
drevesom naprav z omogočeno podporo Neutron, ONNX Runtime iz BSP-ja in razširjenim CMA.
Natančna DTB in nastavitve U-Boot, uporabljene pri zabeleženih zagonih, niso znane.
`imx95-15x15-frdm-neutron.dtb` je cilj v ustreznem izvornem drevesu jedra NXP.
Samo ime cilja ne pove, kaj je zagnala plošča. Upoštevajte navodila
za BSP svoje plošče, če je treba v trenutni sliki omogočiti Neutron.
Obremenitve CPU lahko delujejo neodvisno od Neutrona.
[Odpravljanje težav z NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Cilj DTB v jedru NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Pot A: Zaženite Qwen2.5-0.5B-Instruct z llama.cpp

### Prenesite izvorno kodo in model

Pri meritvah na plošči je bil uporabljen arhiv Git za revizijo llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Zabeležena dvojiška datoteka izpiše
`build_commit: "unknown"` ker arhiv ne vsebuje zgodovine Git. Zabeleženi
izvorni arhiv ima kontrolno vsoto SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Arhiv
ustvarjen z drugo različico orodja Git ali stiskanja, ima lahko drugačno
kontrolno vsoto. [Pripeta izvorna koda llama.cpp](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Novejša izdaja [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentira zastavice `llama-cli` laboratorija (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) in `llama-bench` zastavice (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) v svojih referencah za
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
in [merila](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
, vendar na plošči ni bila preizkušena, zato se lahko rezultati razlikujejo.

Majhen model, prilagojen za sledenje navodilom, ohranja skromne zahteve glede diska in RAM-a za
vajo na CPU. Q4_K_M uporablja 4-bitno kvantizacijo za večino uteži in višjo
natančnost za izbrane tenzorje. GGUF je velik 491,400,032 bajtov. Merilo
navaja 630,167,424 parametrov in `model_size` velikost 485,452,288 bajtov
, ki šteje podatke tenzorjev. Velikost datoteke in pomnilnik procesa zajemata
različne stvari, vključno z metapodatki modela na disku in dodelitvami med izvajanjem v
pomnilniku.

Lokalno preizkušeni GGUF je določen s kontrolno vsoto SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Prenos pripetega modela Qwen navaja isto kontrolno vsoto SHA-256 in število bajtov. Izvirni
distributer in način prenosa kopije na plošči nista preverjena.
[Pripeti metapodatki datoteke Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

S temi ukazi pridobite izvorni arhiv in prenesete model, katerega
kontrolna vsota se ujema. Zaženite jih na delovni postaji Linux, nato kopirajte
`llama-source.tar.gz` in GGUF v `$HOME/imx95-lab` na plošči.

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

### Preverite model in zgradite llama.cpp

Na plošči preverite preneseni GGUF. Nadaljujte, ko
`sha256sum` izpiše `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Spodnji ukazi nastavijo gradnjo Release za CPU in zgradijo cilja
`llama-cli` in `llama-bench` . To so navodila za ponovitev, ki temeljijo na
pripeti izvorni kodi. Izvirni ukaz za gradnjo ni bil na voljo.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Zaženite vzorčni poziv

Za preostale ukaze poti A uporabite isto lupino in delovni imenik.
To je ponazoritveni preizkus delovanja za pripeti CLI. Zabeleženi rezultati
izhajajo iz `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Izmerite prepustnost

Prepis meritev, ki ga je prispeval sodelavec, beleži
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kjer
`<local GGUF>` označuje pot do modela na plošči. Spodnji primer, ki ga je mogoče zagnati,
uporablja enake možnosti z laboratorijskimi potmi. Preizkusa poziva z 128 žetoni in generiranja s 64 žetoni
sta ločeni fazi; vsaka se izvede petkrat s štirimi nitmi. [Dokumentacija za llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Faza | Povprečno število žetonov/s | Standardni odklon, žetoni/s |
| --- | ---: | ---: |
| Obdelava poziva, 128 žetonov | 18.389055 | 0.004735 |
| Generiranje, 64 žetonov | 11.970925 | 0.003726 |

Zagon je poročal o zaledju CPU. Vsaka vrednost je povprečje petih ponovitev
posameznega preizkusa. Standardni odklon opisuje nihanje hitrosti med petimi meritvami.
Ti fazi merjenja ne vključujeta
meritve časa do prvega žetona pri interaktivni uporabi. [JSON s prepustnostjo](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Izmerite pomnilnik procesa

Ločen zagon na plošči je zabeležil eno ponovitev na fazo in `VmHWM` vzorce.
Spodnja zanka za vzorčenje in interval 0.2 sekunde sta rekonstrukcija. Izvirna
zanka in interval nista preverjena. `VmHWM` je najvišja dosedanja vrednost rezidenčnega nabora procesa.
Linux jo označuje kot `kB` in jo poroča v enotah
1,024 bajtov (KiB).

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

Najvišji zabeleženi vzorec je bil **758,624 KiB (740.84 MiB)**. Vzorčenje se konča
ob izhodu procesa, zato navedite največjo opaženo vrednost. Na tej sliki je plošča za
`/usr/bin/time -v` vrnila nič za RSS, zato ta rezultat uporablja
vrednosti `/proc` vzorcev.
[JSON z meritvami pomnilnika](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [vzorci VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Pot B: Izmerite NXP-jev zapakirani model Danube-500M-q8

### Preverite proizvajalčevo okolje

Namestite NXP eIQ GenAI Flow in njegov zapakirani model Danube-500M-q8 po
navodilih proizvajalca za svoj BSP. NXP za obe nastavitvi zagotavlja isti zapakirani model ONNX INT8.
Povezana javna izdaja je referenca za nastavitev.
Različica paketa in kontrolna vsota šifriranega modela iz
zabeleženih zagonov nista znani. Sveža namestitev za ta laboratorij ni bila preverjena.
[Navodila za namestitev NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Zaženite predhodne preverbe iz imenika nameščenega demonstracijskega programa. Če ste
namestili z možnostjo `./install.sh --venv`, najprej zaženite `source ./venv/bin/activate`.
Pri privzeti namestitvi za celoten sistem preverbe zaženite neposredno. Če ste
izbrali različico Pythona z možnostjo `--python`, za preverjanje uporabite ta tolmač
ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Sodelavec je v proizvajalčevem okolju navedel tako `CPUExecutionProvider` kot
`NeutronExecutionProvider` . Za zagon Neutron
uporabite ONNX Runtime, ki ga zagotavlja BSP, in preverite, ali ponuja tega ponudnika.
[Odpravljanje težav z izvajalnim okoljem NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Zaženite ista vprašanja z obema ponudnikoma

Preverite datoteko z vprašanji, ki jo izbere `benchmark_questions_file` v eIQ GenAI
Flow `config.py`. Če se nameščena datoteka razlikuje, za oba zagona to nastavitev usmerite na lokalno
kopijo pripete datoteke. Besedilo vprašanj in njihov vrstni red v obeh zabeleženih dnevnikih
sta se ujemala s pripeto datoteko. [Pripeti nabor 20 vprašanj](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Ukaze zaženite ločeno v istem okolju. `-i keyb` izbere način
vnosa s tipkovnico, `--output-mode text` izbere besedilni izhod, `-m` izbere model,
`-b` pa samodejno zažene datoteko z vprašanji. `--use-neutron` zahteva ponudnika Neutron
za drugi zagon. Generiranje z iskanjem dodatnih podatkov ((RAG),),
pretvorba govora v besedilo in pretvorba besedila v govor so pri obeh zagonih izklopljeni.

Sodelavec ima prepis možnosti CLI za oba zagona, vključno z možnostjo
`--use-neutron` za zagon Neutron. Arhivirana poročila potrjujejo nastavitve
in izbrane ponudnike. Spodnje vrstice lupine so primeri za ponovitev,
sestavljeni na podlagi teh nastavitev in dokumentirane sintakse CLI NXP. [Način merjenja NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Možnost NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Vsak zagon ustvari povzetek JSON in podroben dnevnik. V dnevniku preverite polje
`Actual ORT Execution Providers` za `CPUExecutionProvider` pri prvem
zagonu in `NeutronExecutionProvider` pri drugem. Zabeleženi zagoni so se ujemali tudi glede
števila vhodnih in ustvarjenih žetonov za vsako vprašanje. Število odgovorov meri
dokončanje. Kakovost izhoda ni bila ocenjena.

### Zabeleženi rezultati Danube

Čas do prvega žetona ((TTFT)) je zakasnitev od začetka zahteve LLM do prejema
prvega ustvarjenega žetona. Proizvajalčeva hitrost generiranja deli število izhodnih žetonov
s časom obdelave po TTFT. Čas obdelave LLM zajema celoten
odgovor, vključno s TTFT. Inicializacija je čas priprave LLM pred
zagonom vprašanj. Povprečna poraba sistemskega pomnilnika zajema celotno ploščo, vključno z
operacijskim sistemom in drugimi delujočimi procesi.

| Meritev | Nastavitev CPU | Nastavitev Neutron |
| --- | ---: | ---: |
| Dokončani odgovori | 20/20 | 20/20 |
| Povprečni TTFT | 0.37 s | 0.19 s |
| Povprečna hitrost generiranja | 10.54 žetonov/s | 14.08 žetonov/s |
| Povprečni čas obdelave LLM na vprašanje | 9.37 s | 6.95 s |
| Čas inicializacije LLM | 37.51 s | 221.14 s |
| Povprečna poraba sistemskega pomnilnika (MB, kot poroča NXP) | 2,269.86 | 4,118.57 |

Mapa z rezultati vsebuje pet datotek, kopiranih iz izvirnih meritev, in
eno datoteko JSON, izpeljano za posamezno vprašanje. Datoteki [s povzetkom CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
in [s povzetkom Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) ohranjata proizvajalčev
izhod JSON. Datoteka [z izpeljanimi podatki za posamezno vprašanje](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
prepisuje število vhodnih in izhodnih žetonov, čas obdelave, hitrost generiranja
in TTFT iz obeh dnevnikov po vrstnem redu pripete datoteke z vprašanji.

### Obseg zajetih dokazov

Dnevniki potrjujejo ponudnike, ki jih je izbrala aplikacija, za oba zabeležena zagona.
Arhiv primerjalnega preizkusa ne potrjuje umestitve posameznih operatorjev, samostojnega delovanja
NPU in podrobnosti o dodeljevanju pomnilnika ob zagonu. Vnaprej določena vprašanja
in zabeležena gradnja ONNX Runtime določajo delovno obremenitev in izvajalno okolje. Za ponovitev
povsem enake namestitve sta potrebni tudi revizija paketa ponudnika in
kontrolna vsota šifriranega modela.

## Interpretacija rezultatov

- V primerjanih zagonih Danube je imela nastavitev Neutron nižjo povprečno vrednost TTFT in višjo
  povprečno hitrost generiranja, vendar daljšo inicializacijo in večjo povprečno porabo sistemskega
  pomnilnika. Te ugotovitve temeljijo na enem zagonu za vsako nastavitev. Pri načrtovanju interaktivne aplikacije
  upoštevajte stroške zagona ločeno od zakasnitve pri posameznem vprašanju.
- Primerjave hitrosti obdelave omejite na ti dve nastavitvi Danube. Faze llama.cpp
  uporabljajo drugačen model, format kvantizacije, izvajalno okolje in delovno obremenitev.
  Tudi sistemsko povprečje porabe pomnilnika pri Danube in vzorčeni največji pomnilniški odtis procesa llama.cpp
  merita različni stvari.

## Izbirna vaja na gostiteljskem računalniku: pretvorite Qwen v Q4_K_M

Ta primer pretvorbe, ki temelji na izvorni različici projekta, je namenjen delovni postaji z Linuxom. Pretvorba
za to vajo ni bila izvedena od začetka do konca. Zajeti primerjalni preizkus uporablja
lokalno preizkušeni GGUF, določen z zgornjo kontrolno vsoto SHA-256. Pripravite določene uteži Qwen,
namestite odvisnosti za pretvorbo in zgradite `llama-quantize` iz
določene izvorne kode llama.cpp po navodilih. Ukaze zaženite iz delovnega drevesa
izvorne kode.
[Določene uteži Qwen](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Vodnik za pretvorbo llama.cpp z določeno različico](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Če boste novo datoteko preizkusili na svoji plošči, uporabite njeno lastno kontrolno vsoto in meritve.

[Nazaj na modul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->