# Opcionális labor: Kvantált nyelvi modellek futtatása az NXP FRDM-i.MX95-ön

Ebben az opcionális laborban az NXP FRDM-i.MX95 segítségével mérjük a helyi következtetést beágyazott
Linuxon. Az egyes útvonalak önállóan is végrehajthatók, így bármelyiket elvégezheti.
Az eredmények fizikai fejlesztőpanelen végzett mérésekből származnak. Az útmutatóban szereplő beállítások és futtatási példák
a reprodukálás lépéseit írják le. A teljes útmutatót nem hajtották végre újra
a fejlesztőpanelen.

- **A útvonal** a llama.cpp lefordításával és egy Qwen2.5-0.5B-Instruct GGUF futtatásával az ARM64
  CPU-n. A prompt feldolgozását, a szöveggenerálást és a folyamat memóriahasználatát mérheti.
- **B útvonal** ugyanazt a csomagolt Danube-500M-q8 ONNX modellt és kérdéssort futtatja
  kétszer az NXP eIQ GenAI Flow környezetben. Összehasonlíthatja a CPU és a Neutron
  végrehajtásszolgáltató-beállításait.

Ez a közösség által összeállított labor a következőket alkalmazza: [kvantálási és modellformátum-választások](../../01.Introduce.md)
valamint a [llama.cpp fordítási és futtatási munkafolyamata](../../02.Llamacpp.md) beágyazott Linuxon.
Az [Olive-lecke](../../03.MicrosoftOlive.md) az ONNX-optimalizálást és a szolgáltató
kiválasztását tárgyalja. Ez a labor egy, az NXP által már csomagolt modellel indul. A mérések saját
[munkafolyamat-szintézis leckéje](../../06.workflow-synthesis.md) segítségével összevethetők
a saját késleltetési, átviteli sebességi és memóriaigényeivel.

![Két következtetési feladat egy FRDM-i.MX95-ön. A llama.cpp egy Q4_K_M GGUF-fájlt futtat az ARM64 CPU-n. Az eIQ GenAI Flow egy csomagolt q8 ONNX-modellt futtat, kiválasztott CPU- vagy Neutron-végrehajtásszolgáltatóval.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## A fejlesztőpanel előfeltételei és rögzített beállításai

Kezdésként használjon NXP Linuxot futtató FRDM-i.MX95-öt, amely héjon keresztül elérhető.
Az NXP FRDM-IMX95 útmutatójában leírtak szerint telepítsen vagy indítson el egy BSP-t (BSP) egy
új fejlesztőpanelen. Az A útvonalhoz AArch64 C/C++ fordító és CMake szükséges a fejlesztőpanelen.
A forrásarchívum és a modell letölthető egy Linux munkaállomásra, majd
átmásolható a fejlesztőpanelre. [NXP FRDM-IMX95 – első lépések útmutató](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Tulajdonság | A közreműködő fejlesztőpaneljének feljegyzéseiből és benchmarkadataiból származó konfiguráció |
| --- | --- |
| Fejlesztőpanel | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux-disztribúció | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux által látható RAM és swap | 7,5 GiB RAM, nincs swap |
| Folytonos memóriaallokátor (CMA) | `CmaTotal: 5177344 kB` a Linux által megjelenített érték szerint |
| Neutron-eszköz és -firmware | `/dev/neutron0` elérhető, firmware `3.2.1-0X0bcd547b` |
| Gyártói ONNX Runtime | 1.24.3, build-véglegesítés `2412fcb81` |

Az alábbi, csak olvasást végző ellenőrzésekkel összevetheti fejlesztőpaneljét a rögzített beállításokkal:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### A Neutron előfeltételei

Az NXP dokumentációja szerint az i.MX95 B0 támogatja a Neutron LLM-et kompatibilis BSP-vel,
Neutron-kompatibilis eszközfával, a BSP ONNX Runtime-jával és kiterjesztett CMA-val.
A rögzített futtatásokhoz használt pontos DTB- és U-Boot-beállítások nem ismertek.
`imx95-15x15-frdm-neutron.dtb` a megfelelő NXP-kernel forráskódjában található cél.
A cél neve önmagában nem azonosítja, hogy mi indult el a fejlesztőpanelen. Kövesse
a fejlesztőpanelhez tartozó BSP útmutatóját, ha az aktuális lemezképen engedélyezni kell a Neutront.
A CPU-feladatok a Neutrontól függetlenül futtathatók.
[NXP Neutron-hibaelhárítás](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kernel DTB-cél](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## A útvonal: A Qwen2.5-0.5B-Instruct futtatása llama.cpp-vel

### A forráskód és a modell letöltése

A fejlesztőpanelen végzett benchmark a llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`véglegesítésének Git-archívumát használta. A rögzített bináris a következőt jelzi:
`build_commit: "unknown"` mivel az archívumból hiányzik a Git-előzmény. A rögzített
forrásarchívum SHA-256 ellenőrzőösszege
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Eltérő Git- vagy tömörítési verzióval
újra létrehozott archívum fájl
ellenőrzőösszege eltérhet. [Rögzített llama.cpp-forráskód](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Az újabb [llama.cpp v1.1.1 kiadás](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
dokumentálja a labor `llama-cli` jelzőit (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) és `llama-bench` jelzőit (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) a
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
és [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
hivatkozásaiban, de nem tesztelték a fejlesztőpanelen, ezért az eredmények eltérhetnek.

Egy kis méretű, utasításkövetésre hangolt modell mérsékli a lemez- és RAM-igényt a
CPU-s feladathoz. Q4_K_M súlyainak nagy részéhez 4 bites kvantálást, egyes tenzorokhoz pedig nagyobb
pontosságot használ. A GGUF mérete 491,400,032 bájt. A benchmark
630,167,424 paraméterről és `model_size` 485,452,288 bájtos
értékről számol be, amely a tenzoradatokat számolja. A fájlméret és a folyamat memóriahasználata
különböző dolgokat vesz figyelembe: például a lemezen lévő modellmetaadatokat, illetve a memóriában történő futásidejű
foglalásokat.

A helyben tesztelt GGUF SHA-256 ellenőrzőösszege
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
A rögzített Qwen-letöltés ugyanezt a SHA-256 ellenőrzőösszeget és bájtszámot teszi közzé. A
fejlesztőpanelre másolt példány eredeti terjesztője és letöltési útvonala nem ellenőrzött.
[Rögzített Qwen-fájl metaadatai](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Ezekkel a beszerzési parancsokkal újra létrehozható a forrásarchívum és letölthető az
ellenőrzőösszeg alapján egyező modell. Futtassa őket egy Linux munkaállomáson, majd másolja át
`llama-source.tar.gz` a GGUF-fájlt a `$HOME/imx95-lab` fejlesztőpanelre.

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

### A modell ellenőrzése és a llama.cpp lefordítása

Ellenőrizze a letöltött vagy átmásolt GGUF-fájlt a fejlesztőpanelen. Folytassa, amint a
`sha256sum` a következőt jelzi: `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Az alábbi parancsok Release buildet állítanak be a CPU-hoz, és lefordítják a
`llama-cli` valamint a `llama-bench` célokat. Ezek a rögzített forráson alapuló reprodukálási lépések;
az eredeti buildparancs nem állt rendelkezésre.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Mintaprompt futtatása

A fennmaradó A útvonalbeli parancsokhoz ugyanazt a héjat és munkakönyvtárat használja.
Ez egy szemléltető próba a rögzített CLI-hez. A rögzített eredmények
a `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Átviteli sebesség mérése

A közreműködő benchmark-átirata a következőt rögzíti:
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, ahol a
`<local GGUF>` a fejlesztőpanel modellútvonalát jelöli. Az alábbi futtatható példa
ugyanazokat a beállításokat használja a labor útvonalaival. A 128 tokenes prompt és a 64 tokenes
generálási teszt külön fázis; mindkettőt ötször, négy szálon futtatják. [llama-bench dokumentáció](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fázis | Átlagos tokenek/másodpercenként | Szórás, token/másodpercenként |
| --- | ---: | ---: |
| Prompt feldolgozása, 128 token | 18.389055 | 0.004735 |
| Generálás, 64 token | 11.970925 | 0.003726 |

A futás a CPU-háttérről számolt be. Minden érték az adott teszt öt ismétlésének átlaga.
A szórás azt mutatja, mennyire tért el egymástól az öt sebességérték.
Ezek a benchmarkfázisok nem tartalmaznak interaktív, első tokenig eltelt idő
mérést. [Átviteli sebesség JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Folyamatmemória mérése

Egy külön fejlesztőpaneles futás fázisonként egy ismétlést és `VmHWM` mintákat rögzített.
Az alábbi mintavételezési ciklus és 0,2 másodperces időköz rekonstrukció. Az
eredeti ciklus és időköz nem ellenőrzött. `VmHWM` az adott folyamat eddigi csúcsértékű
rezidens halmazmérete. A Linux ezt `kB` néven jelöli, és
1 024 bájtos egységekben (KiB).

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

A legmagasabb rögzített minta értéke **758 624 KiB (740,84 MiB)**. A mintavételezés akkor ér véget,
amikor a folyamat kilép, ezért a megfigyelt maximumot adja meg. A fejlesztőpanelen a
`/usr/bin/time -v` RSS értéke ezen a lemezképen nullaként jelent meg, ezért ez az eredmény a
az `/proc` mintákat használja.
[Memóriafutás JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-minták](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## B útvonal: Az NXP csomagolt Danube-500M-q8 modelljének benchmarkolása

### A gyártói környezet ellenőrzése

Telepítse az NXP eIQ GenAI Flow-t és a hozzá csomagolt Danube-500M-q8 modellt a
gyártói, BSP-re vonatkozó útmutató alapján. Az NXP mindkét beállításhoz ugyanazt a csomagolt INT8 ONNX
modellt biztosítja. A hivatkozott nyilvános kiadás a beállítások referenciaanyaga.
A rögzített futtatások csomagverziója és titkosított modelljének ellenőrzőösszege
nem ismert. A laborhoz nem ellenőrizték az új telepítést.
[NXP telepítési útmutató](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Futtassa az előzetes ellenőrzéseket a telepített demonstrációs könyvtárból. Ha a telepítéskor a
parancsot használta, `./install.sh --venv`először futtassa a következőt: `source ./venv/bin/activate`.
Alapértelmezett, rendszerszintű telepítés esetén közvetlenül futtassa az ellenőrzéseket. Ha a
beállítással választott ki egy Python-verziót, `--python`azt az értelmezőt használja az
ONNX Runtime ellenőrzéséhez.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

A közreműködő arról számolt be, hogy a gyártói környezetben mind a `CPUExecutionProvider` érték
`NeutronExecutionProvider` rendelkezésre állt. A Neutron-futtatáshoz
használja a BSP által biztosított ONNX Runtime-ot, és ellenőrizze, hogy elérhetővé teszi-e a szolgáltatót.
[NXP futtatókörnyezet-hibaelhárítás](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Ugyanazoknak a kérdéseknek a futtatása mindkét szolgáltatóval

Ellenőrizze az `benchmark_questions_file` által kiválasztott kérdésfájlt az eIQ GenAI
Flow `config.py`rendszerében. Ha a telepített fájl eltér, mindkét futtatásnál állítsa be a rögzített fájl helyi
másolatát. A két rögzített napló a kérdések szövegét és sorrendjét tekintve megegyezett a rögzített
fájllal. [Rögzített 20 kérdéses készlet](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

A parancsokat külön-külön, ugyanabban a környezetben futtassa. `-i keyb` a billentyűzetes
beviteli módot választja ki, `--output-mode text` a szöveges kimenetet választja ki, `-m` a modellt választja ki, az
`-b` pedig automatikusan futtatja a kérdésfájlt. `--use-neutron` a második futtatáshoz a Neutron
szolgáltatót kéri. A visszakereséssel bővített generálás ((RAG),),
a beszédfelismerés és a szövegfelolvasás mindkét futtatásnál ki van kapcsolva.

A közreműködő rendelkezik mindkét futtatás CLI-beállításainak átiratával, beleértve a
`--use-neutron` Neutron-futtatáshoz tartozót is. Az archivált jelentések igazolják a beállításokat
és a kiválasztott szolgáltatókat. Az alábbi héjparancsok olyan reprodukálási példák,
amelyeket ezekből a beállításokból és az NXP dokumentált CLI-szintaxisából állítottak össze. [NXP benchmarkmód](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron-beállítás](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Mindkét futtatás összefoglaló JSON-fájlt és részletes naplót állít elő. Ellenőrizze a napló
`Actual ORT Execution Providers` mezőjében a `CPUExecutionProvider` értéket az első
futtatásnál, a `NeutronExecutionProvider` értéket pedig a másodiknál. A rögzített futtatásoknál az egyes kérdések bemeneti és generált tokenszáma is
megegyezett. A válaszok számossága a befejezést méri.
A kimenet minőségét nem értékelték.

### Rögzített Danube-eredmények

Első tokenig eltelt idő ((TTFT)) az LLM-kérés indításától
az első generált token megérkezéséig eltelt idő. A gyártó generálási sebessége a kimeneti tokenek
számát osztja a TTFT utáni feldolgozási idővel. Az LLM feldolgozási ideje a teljes
válaszra kiterjed, beleértve a TTFT-t is. Az inicializálási idő az LLM kérdések futtatása előtti előkészítéséhez szükséges idő.
Az átlagos rendszermemória a teljes fejlesztőpanelt veszi figyelembe, beleértve az operációs rendszert és a többi futó folyamatot.
folyamatot.

| Mérőszám | CPU-beállítás | Neutron-beállítás |
| --- | ---: | ---: |
| Befejezett válaszok | 20/20 | 20/20 |
| Átlagos TTFT | 0,37 s | 0,19 s |
| Átlagos generálási sebesség | 10,54 token/másodpercenként | 14,08 token/másodpercenként |
| Átlagos LLM-feldolgozási idő kérdésenként | 9,37 s | 6,95 s |
| LLM-inicializálási idő | 37,51 s | 221,14 s |
| Átlagos rendszermemória-használat (MB, az NXP jelentése szerint) | 2,269.86 | 4,118.57 |

Az eredmények mappája az eredeti mérésekből átmásolt öt fájlt és
egy, kérdésenként előállított JSON-fájlt tartalmaz. A [CPU-összefoglaló](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
és a [Neutron-összefoglaló](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) megőrzi a gyártó
JSON-kimenetét. A [kérdésenként származtatott adatok](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
a rögzített kérdésfájl sorrendjében átírják a két naplóból a bemeneti és kimeneti tokenek számát, a feldolgozási időt, a generálási sebességet
és a TTFT-t.

### A rögzített bizonyítékok hatóköre

A naplók megerősítik, hogy a két rögzített futtatás során mely szolgáltatókat választotta az alkalmazás.
A benchmarkarchívum nem igazolja az egyes operátorok elhelyezését, az önálló
NPU-tevékenységet és az indításkori memóriafoglalás részleteit. Az előre rögzített kérdések
és a feljegyzett ONNX Runtime-build azonosítják a munkaterhelést és a futtatókörnyezetet. A pontos
telepítés megismétléséhez a gyártói csomag verziója, valamint a
titkosított modell ellenőrzőösszege is szükséges.

## Az eredmények értelmezése

- Az egyező Danube-futtatásokban a Neutron beállítás alacsonyabb átlagos TTFT-t és nagyobb
  átlagos generálási átviteli sebességet mutatott, hosszabb inicializálással és magasabb átlagos rendszermemória-használattal. Ezek a megfigyelések beállításonként
  egyetlen futtatásból származnak. Interaktív alkalmazás tervezésekor az indítási
  költséget a kérdésenkénti késleltetéstől elkülönítve vegye figyelembe.
- Az átviteli sebességet csak e két Danube-beállítás között hasonlítsa össze. A llama.cpp
  szakaszai eltérő modellt, kvantálási formátumot, futtatókörnyezetet és munkaterhelést használnak.
  A Danube rendszerszintű átlagos memóriahasználata és a llama.cpp mintavételezett folyamatcsúcsa szintén
  különböző dolgokat mér.

## Opcionális, gazdagépen végzett gyakorlat: Qwen átalakítása Q4_K_M

Ez a upstream-alapú átalakítási példa Linux munkaállomásra készült. Ebben a laborban az átalakítást nem futtatták végig.
A rögzített benchmark a fent megadott SHA-256-tal azonosított, helyben tesztelt
GGUF-et használja. Készítse elő az előre rögzített Qwen-súlyokat,
telepítse az átalakítási függőségeket, és futtassa a `llama-quantize` parancsot a
rögzített llama.cpp forráskódjához tartozó útmutató szerint. A parancsokat a forrás
munkapéldányából futtassa.
[Előre rögzített Qwen-súlyok](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Az előre rögzített llama.cpp átalakítási útmutató](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Ha kipróbálja a saját eszközén, használja az új fájl saját ellenőrzőösszegét és mérési eredményeit.

[Vissza a 04. modulhoz](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->