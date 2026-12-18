# Valikuline labor: kvantiseeritud keelemudelite käitamine NXP FRDM-i.MX95-l

Selles valikulises laboris kasutatakse NXP FRDM-i.MX95-t, et mõõta lokaalset järeldamist manussüsteemis
Linuxis. Mõlemad variandid töötavad sõltumatult, seega saad läbida neist kummagi.
Tulemused pärinevad füüsilise plaadiga tehtud mõõtmistest. Selle juhendi seadistus- ja käitamisnäited on
kordusjuhised. Täielikke juhiseid ei ole
plaadil uuesti läbi mängitud.

- **Variant A** kompileerib llama.cpp ja käitab Qwen2.5-0.5B-Instruct GGUF-mudelit ARM64
  CPU-l. Mõõdad viiba töötlemist, teksti genereerimist ja protsessi mälukasutust.
- **Variant B** käitab sama pakendatud Danube-500M-q8 ONNX-mudelit ja küsimuste komplekti
  NXP eIQ GenAI Flow's kaks korda. Võrdled CPU ja Neutroni
  käituspakkuja seadeid.

See kogukonna loodud labor rakendab [kvantiseerimise ja mudeli vormingu valikuid](../../01.Introduce.md)
ning [llama.cpp kompileerimise ja käitamise töövoogu](../../02.Llamacpp.md) manussüsteemi Linuxis.
Õppematerjal [Olive](../../03.MicrosoftOlive.md) käsitleb ONNX-i optimeerimist ja käituspakkuja
valimist. Selles laboris alustatakse mudelist, mille NXP on juba pakendanud. Kasuta
[töövoo sünteesi õppematerjali](../../06.workflow-synthesis.md) mõõtmiste seostamiseks
oma latentsusaja, läbilaskevõime ja mälunõuetega.

![Kaks järeldamisülesannet ühel FRDM-i.MX95-l. llama.cpp käitab Q4_K_M GGUF-i ARM64 CPU-l. eIQ GenAI Flow käitab pakendatud q8 ONNX-mudelit, mille jaoks on valitud kas CPU või Neutroni käituspakkuja.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Plaadi eeldused ja salvestatud seadistus

Alustuseks peab FRDM-i.MX95-l töötama NXP Linux ning sellele peab olema võimalik käsurea kaudu juurde pääseda.
Kasuta NXP FRDM-IMX95 juhendit, et paigaldada või käivitada plaaditugi pakett ((BSP)) uuel plaadil. Variandi A jaoks on vaja plaadil AArch64 C
C++ kompilaatorit ja CMake'i./Lähtekoodi arhiivi ja mudeli saab alla laadida Linuxi tööjaama ning
sealt plaadile üle kanda.
NXP FRDM-IMX95 alustamisjuhend [NXP FRDM-IMX95 alustamisjuhend](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Omadus | Kaastöölise plaadi märkmetest ja võrdlustestide kirjetest pärinev konfiguratsioon |
| --- | --- |
| Plaat | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linuxi distributsioon | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| Linuxile nähtav RAM ja saaleala | 7,5 GiB RAM-i, saaleala puudub |
| Pidevmälu eraldaja (CMA) | `CmaTotal: 5177344 kB` Linuxi kuvatud kujul |
| Neutroni seade ja püsivara | `/dev/neutron0` olemas, püsivara `3.2.1-0X0bcd547b` |
| Tarnija ONNX Runtime | 1.24.3, järgu sissekande räsi `2412fcb81` |

Kasuta neid kirjutuskaitstud kontrolle, et võrrelda oma plaati salvestatud seadistusega:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutroni eeldused

NXP dokumentatsiooni järgi toetatakse Neutroni LLM-e i.MX95 B0-l ühilduva BSP-ga,
Neutroni toega seadme puu, BSP ONNX Runtime'i ja laiendatud CMA-ga.
Salvestatud käituste jaoks kasutatud täpne DTB ja U-Booti seadistus pole teada.
`imx95-15x15-frdm-neutron.dtb` on vastava NXP kerneli lähtekoodi sihtmärk.
Ainuüksi sihtmärgi nimi ei näita, mida plaat käivitas. Järgi
oma plaadi BSP juhiseid, kui praegusel tõmmisel tuleb Neutron lubada.
CPU töökoormusi saab käitada Neutronist sõltumatult.
[NXP Neutroni tõrkeotsing](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP kerneli DTB sihtmärk](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Variant A: Qwen2.5-0.5B-Instructi käitamine llama.cpp-ga

### Lähtekoodi ja mudeli allalaadimine

Plaadi võrdlustestis kasutati llama.cpp Giti arhiivi sissekandest
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Salvestatud binaarfaili teave näitab
`build_commit: "unknown"` kuna arhiivist puudub Giti ajalugu. Salvestatud
lähtekoodi arhiivi SHA-256 on
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Teistsuguse Giti või tihendusversiooniga
uuesti loodud arhiivil võib olla teistsugune failiräsi.
Failiräsi. [Kindla versiooniga llama.cpp lähtekood](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Uuem [llama.cpp v1.1.1 väljalase](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
kirjeldab labori `llama-cli` lippe (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ja `llama-bench` lippe (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) oma
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ja [võrdlustesti](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
viidetes, kuid seda plaadil ei katsetatud ja tulemused võivad erineda.

Väike juhiste järgi peenhäälestatud mudel hoiab protsessori harjutuse jaoks ketta- ja RAM-i
nõuded tagasihoidlikuna. Q4_K_M kasutab paljude kaalude jaoks 4-bitist kvantiseerimist ja valitud tensorite jaoks suuremat
täpsust. GGUF-faili suurus on 491,400,032 baiti. Võrdlustest
näitab 630,167,424 parameetrit ja `model_size` suurust 485,452,288 baiti,
mis arvestab tensorite andmeid. Faili suurus ja protsessi mälukasutus hõlmavad
eri asju, näiteks kettal olevaid mudeli metaandmeid ja käitusaja eraldisi
mälus.

Lokaalselt testitud GGUF on tuvastatud SHA-256 räsi järgi
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Kindla versiooniga Qweni allalaadimisel on avaldatud sama SHA-256 ja baitide arv. Plaadikoopia
algne levitaja ja allalaadimisviis on siiski kontrollimata.
[Kindla versiooniga Qweni failimetaandmed](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Nende hankimiskäskudega luuakse uuesti lähtekoodi arhiiv ja laaditakse alla
kontrollsummaga sobiv mudel. Käivita need Linuxi tööjaamas ja kopeeri seejärel
`llama-source.tar.gz` ning GGUF-fail `$HOME/imx95-lab` plaadile.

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

### Mudeli kontrollimine ja llama.cpp kompileerimine

Kontrolli plaadil allalaaditud või üle kantud GGUF-faili. Jätka, kui
`sha256sum` näitab `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Allolevad käsud seadistavad CPU jaoks Release-järgu ja kompileerivad sihtmärgid
`llama-cli` ja `llama-bench` . Need on kordusjuhised, mis põhinevad
kindla versiooniga lähtekoodil. Algne kompileerimiskäsk pole teada.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Näidisviiba käitamine

Kasuta ülejäänud variandi A käskude jaoks sama käsureaseanssi ja töökataloogi.
See on kindla versiooniga CLI illustratiivne suitsutest. Salvestatud tulemused
pärinevad `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Läbilaskevõime mõõtmine

Kaastöölise võrdlustesti transkriptsioon sisaldab
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kus
`<local GGUF>` tähistab plaadil oleva mudeli asukohta. Allolevas käivitatavas näites
kasutatakse samu suvandeid labori failiteedega. 128 märgiga viip ja 64 märgi genereerimise
testid on eraldi etapid, millest igaüks käivitati viis korda neljal lõimel. [llama-bench dokumentatsioon](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Etapp | Keskmine märkide arv/s | Märkide arvu standardhälve/s |
| --- | ---: | ---: |
| Viiba töötlemine, 128 märki | 18.389055 | 0.004735 |
| Genereerimine, 64 märki | 11.970925 | 0.003726 |

Käitus kasutas CPU taustaprogrammi. Iga väärtus on vastava testi viie korduse keskmine.
Standardhälve näitab, kui palju viie mõõdetud kiiruse väärtused erinesid.
Need võrdlustesti etapid ei hõlma interaktiivset esimese märgi saamiseni kulunud aja
mõõtmist. [Läbilaskevõime JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Protsessi mälukasutuse mõõtmine

Eraldi plaadikäivitus salvestas kummaski etapis ühe korduse ja `VmHWM` näidised.
Allolev küsitlusloop ja 0,2-sekundiline intervall on rekonstruktsioon. Algne
loop ja intervall pole kinnitatud. `VmHWM` on protsessi seni suurim
residentmälumaht. Linux tähistab seda kui `kB` ja esitab ühikutes
1024 baiti (KiB).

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

Suurim salvestatud näit oli **758,624 KiB (740,84 MiB)**. Mõõtmine lõpeb
protsessi sulgumisel, seega esita suurim täheldatud väärtus. Sellel tõmmisel tagastas plaadi
`/usr/bin/time -v` nullväärtuse RSS-i jaoks ja see tulemus kasutab
väärtusi `/proc` .
[Mälukasutuse käivituse JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM-i näidised](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Variant B: NXP pakendatud Danube-500M-q8 mudeli võrdlustest

### Tarnija keskkonna kontrollimine

Paigalda NXP eIQ GenAI Flow ja sellega pakendatud Danube-500M-q8 mudel, järgides
oma BSP jaoks tarnija juhiseid. NXP pakub mõlema seade jaoks sama pakendatud INT8 ONNX-
mudelit. Lingitud avalik väljalase on seadistuse viide.
Salvestatud käitustes kasutatud paketi versioon ja krüptitud mudeli kontrollsumma
pole teada. Labori jaoks ei kontrollitud värsket paigaldust.
[NXP paigaldusjuhend](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Käivita eelkontrollid paigaldatud näidisrakenduse kataloogist. Kui
paigaldasid, kasutades `./install.sh --venv`, käivita kõigepealt `source ./venv/bin/activate`.
Vaikimisi kogu süsteemi hõlmava paigalduse korral käivita kontrollid otse. Kui
valisid Pythoni versiooni käsuga `--python`, kasuta ONNX Runtime'i kontrollimiseks
seda interpretaatorit.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Kaastöölise teatel olid tarnija keskkonnas olemas nii `CPUExecutionProvider` kui ka
`NeutronExecutionProvider` . Neutroni käituse jaoks
kasuta BSP-ga kaasas olevat ONNX Runtime'i ja kontrolli, kas see pakkujat kuvab.
[NXP käitusaja tõrkeotsing](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Samade küsimuste käitamine mõlema käituspakkujaga

Kontrolli eIQ GenAI-s valitud küsimuste faili `benchmark_questions_file` seadistusega
Flow's `config.py`. Kui paigaldatud fail erineb, suuna see seadistus mõlema käituse jaoks kindla versiooniga faili kohalikule
koopiale. Kahe salvestatud logi küsimuste tekst ja järjestus vastasid kindla versiooniga
failile. [Kindla versiooniga 20 küsimuse komplekt](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Käivita käsud eraldi, samas keskkonnas. `-i keyb` valib klaviatuuri
sisendrežiimi, `--output-mode text` valib tekstiväljundi, `-m` valib mudeli ja
`-b` käivitab küsimuste faili automaatselt. `--use-neutron` taotleb teiseks käituseks Neutroni
pakkujat. Otsinguga täiendatud genereerimine ((RAG),),
kõnest tekstiks teisendamine ja teksti kõneks teisendamine on mõlema käituse puhul välja lülitatud.

Kaastöölisel on mõlema käituse CLI-suvandite transkriptsioon, sealhulgas Neutroni käituse
`--use-neutron` suvand. Arhiveeritud aruanded kinnitavad seadeid
ja valitud käituspakkujaid. Allolevad käsuread on nende seadete
ning NXP dokumenteeritud CLI-süntaksi põhjal koostatud kordusnäited. [NXP võrdlustesti režiim](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutroni suvand](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Kumbki käitus loob kokkuvõtliku JSON-faili ja üksikasjaliku logi. Kontrolli logi
`Actual ORT Execution Providers` välja väärtust `CPUExecutionProvider` esimeses
käituses ja `NeutronExecutionProvider` teises käituses. Salvestatud käitustes ühtis ka
iga küsimuse sisend- ja genereeritud märkide arv. Vastuste arv näitab ülesande
lõpuleviimist. Väljundi kvaliteeti ei hinnatud.

### Salvestatud Danube'i tulemused

Aeg esimese märgini ((TTFT)) on viivitus LLM-i päringu alustamisest kuni
esimese genereeritud märgi saamiseni. Tarnija genereerimiskiirus jagab väljundmärkide
arvu pärast TTFT-d kulunud töötlemisajaga. LLM-i töötlemisaeg hõlmab kogu
vastust, sealhulgas TTFT-d. Initsialiseerimine on LLM-i ettevalmistamise aeg enne
küsimuste käivitamist. Süsteemi keskmine mälukasutus hõlmab kogu plaati, sealhulgas
operatsioonisüsteemi ja muid töötavaid protsesse.

| Mõõdik | CPU seade | Neutroni seade |
| --- | ---: | ---: |
| Lõpetatud vastused | 20/20 | 20/20 |
| Keskmine TTFT | 0,37 s | 0,19 s |
| Keskmine genereerimiskiirus | 10,54 märki/s | 14,08 märki/s |
| Keskmine LLM-i töötlemisaeg küsimuse kohta | 9,37 s | 6,95 s |
| LLM-i initsialiseerimisaeg | 37,51 s | 221,14 s |
| Süsteemi keskmine mälukasutus (MB, NXP esitatud kujul) | 2,269.86 | 4,118.57 |

Tulemuste kaust sisaldab viit algsetest jäädvustustest kopeeritud faili ja
ühte tuletatud küsimusepõhist JSON-faili. Failid [CPU kokkuvõte](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ja [Neutroni kokkuvõte](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) säilitavad tarnija
JSON-väljundi. Fail [tuletatud küsimusepõhised andmed](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
kirjeldab küsimuste faili järjestuses kahe logi sisendi- ja väljundmärkide arvu, töötlemisaega, genereerimiskiirust
ja TTFT-d.

### Salvestatud tõendusmaterjali ulatus

Logid kinnitavad kahe salvestatud käivituse puhul rakenduse valitud käituskeskkonna pakkujad.
Võrdlusuuringu arhiiv ei võimalda kontrollida iga operaatori paigutust ega sõltumatut
NPU tegevust ega käivitamisel tehtud mälu eraldamise üksikasju. Kinnitatud küsimused
ja salvestatud ONNX Runtime'i järk tuvastavad töökoormuse ja käituskeskkonna. Täpse
installatsiooni kordamiseks on vaja ka tarnija paketi versiooni ja
krüpteeritud mudeli kontrollsummat.

## Tulemuste tõlgendamine

- Sobitatud Danube'i käivitustes oli Neutroni sätte korral keskmine TTFT väiksem ja keskmine
  genereerimiskiirus suurem, kuid lähtestamine kestis kauem ja süsteemi keskmine mälukasutus
  oli suurem. Need tähelepanekud pärinevad ühelt käivituselt kummagi sätte puhul. Interaktiivse rakenduse kavandamisel
  arvestage käivituskulu küsimusepõhisest latentsusest eraldi.
- Võrrelge läbilaset ainult nende kahe Danube'i sätte puhul. llama.cpp
  etapid kasutavad teistsugust mudelit, kvantimisvormingut, käituskeskkonda ja töökoormust.
  Danube'i kogu süsteemi keskmine mälukasutus ja llama.cpp mõõdetud protsessi tippmälu
  kirjeldavad samuti eri asju.

## Valikuline hosti harjutus: teisendage Qwen vormingusse Q4_K_M

See upstream-põhine teisendamisnäide on mõeldud Linuxi tööjaamale. Teisendamist
ei tehtud selle laboritöö jaoks algusest lõpuni. Salvestatud võrdlusuuringus kasutatakse
kohapeal testitud GGUF-i, mis on ülal SHA-256 abil tuvastatud. Valmistage ette kinnitatud Qweni kaalud,
installige teisendussõltuvused ja kompileerige `llama-quantize` kasutades
kinnitatud llama.cpp lähtekoodi, järgides selle juhendit. Käivitage käsud lähtekoodi väljavõttes.
Väljavõttes.
[Kinnitatud Qweni kaalud](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Kinnitatud llama.cpp teisendamisjuhend](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Kui proovite seda oma seadmel, kasutage uue faili enda kontrollsummat ja mõõtmistulemusi.

[Tagasi mooduli 04 juurde](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->