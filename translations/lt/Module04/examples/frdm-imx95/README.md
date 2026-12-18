# Pasirenkamasis praktinis darbas: paleiskite kvantuotus kalbos modelius NXP FRDM-i.MX95

Šiame pasirenkamajame praktiniame darbe naudojama NXP FRDM-i.MX95, kad būtų įvertinta vietinė išvada įterptinėje
Linux sistemoje. Kiekvienas būdas veikia savarankiškai, todėl galite atlikti bet kurį iš jų.
Rezultatai gauti fiziškai išbandžius plokštę. Šiame vadove pateiktos sąrankos ir paleidimo pavyzdžių
instrukcijos, kaip bandymą atkartoti. Visos instrukcijos plokštėje iš naujo
nebuvo išbandytos.

- **A būdas** sukompiliuoja llama.cpp ir paleidžia Qwen2.5-0.5B-Instruct GGUF ARM64
  procesoriuje. Išmatuosite įvesties apdorojimą, teksto generavimą ir proceso atminties naudojimą.
- **B būdas** du kartus paleidžia tą patį supakuotą Danube-500M-q8 ONNX modelį ir klausimų rinkinį
  NXP eIQ GenAI Flow aplinkoje. Palyginsite CPU ir Neutron
  vykdymo teikėjo nustatymus.

Šį bendruomenės parengtą praktinį darbą papildo [kvantavimo ir modelio formato pasirinkimų](../../01.Introduce.md)
bei [llama.cpp kompiliavimo ir paleidimo darbo eiga](../../02.Llamacpp.md) įterptinėje Linux sistemoje.
Pamokoje apie [Olive](../../03.MicrosoftOlive.md) aptariamas ONNX optimizavimas ir vykdymo teikėjo
pasirinkimas. Šiame praktiniame darbe naudojamas jau NXP supakuotas modelis. Pasinaudokite
[darbo eigos sintezės pamoka](../../06.workflow-synthesis.md) kad susietumėte matavimus
su savo delsos, pralaidumo ir atminties reikalavimais.

![Dvi išvados apkrovos vienoje FRDM-i.MX95 plokštėje. llama.cpp paleidžia Q4_K_M GGUF ARM64 CPU procesoriuje. eIQ GenAI Flow paleidžia supakuotą q8 ONNX modelį, pasirinkus CPU arba Neutron vykdymo teikėją.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Plokštės reikalavimai ir užfiksuota sąranka

Pradėkite nuo FRDM-i.MX95, kurioje veikia NXP Linux ir kurią galima pasiekti per apvalkalą.
Vadovaudamiesi NXP FRDM-IMX95 instrukcija įdiekite arba paleiskite plokštės palaikymo paketą ((BSP)) švarioje
plokštėje. A būdui plokštėje reikia AArch64 C/C++ kompiliatoriaus ir CMake.
Šaltinio archyvą ir modelį galima atsisiųsti į Linux darbo stotį ir
perkelti į plokštę. [NXP FRDM-IMX95 darbo pradžios vadovas](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Savybė | Konfigūracija pagal bendradarbio plokštės pastabas ir našumo bandymų įrašus |
| --- | --- |
| Plokštė | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux distribucija | NXP i.MX Distro 6.18-wrynose |
| Branduolys | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux matoma RAM ir apsikeitimo sritis | 7.5 GiB RAM, apsikeitimo srities nėra |
| Gretimos atminties paskirstytuvas (CMA) | `CmaTotal: 5177344 kB` kaip rodo Linux |
| Neutron įrenginys ir programinė aparatinė įranga | `/dev/neutron0` yra; programinė aparatinė įranga `3.2.1-0X0bcd547b` |
| Tiekėjo ONNX Runtime | 1.24.3, komponavimo įrašo `2412fcb81` |

Naudodamiesi šiomis tik skaitymui skirtomis patikromis palyginkite savo plokštę su užfiksuota sąranka:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron reikalavimai

NXP dokumentacijoje nurodoma, kad Neutron LLM palaikymui i.MX95 B0 reikia suderinamo BSP,
Neutron palaikančio įrenginių medžio, BSP ONNX Runtime ir išplėstinės CMA.
Tiksli užfiksuotų paleidimų DTB ir U-Boot konfigūracija nežinoma.
`imx95-15x15-frdm-neutron.dtb` yra atitinkamo NXP branduolio šaltinio taikinys.
Vien iš taikinio pavadinimo neįmanoma nustatyti, ką paleido plokštė. Jei dabartiniame atvaizde reikia įjungti Neutron,
vadovaukitės savo plokštės BSP instrukcijomis.
CPU apkrovas galima vykdyti nepriklausomai nuo Neutron.
[NXP Neutron trikčių šalinimas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP branduolio DTB taikinys](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## A būdas: paleiskite Qwen2.5-0.5B-Instruct su llama.cpp

### Atsisiųskite šaltinį ir modelį

Plokštės našumo bandyme naudotas llama.cpp Git archyvas, sukurtas pagal įrašą
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Užfiksuotoje dvejetainėje programoje nurodyta
`build_commit: "unknown"` nes archyve nėra Git istorijos. Užfiksuoto
šaltinio archyvo SHA-256 kontrolinė suma yra
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Archyvas,
sukurtas naudojant kitą Git arba glaudinimo versiją, gali turėti kitokią failo
maišos reikšmę. [Fiksuota llama.cpp šaltinio versija](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Naujesnėje [llama.cpp v1.1.1 laidoje](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
aprašytos praktiniame darbe naudojamos `llama-cli` vėliavėlės (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ir `llama-bench` vėliavėlės (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) – žr.
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ir [našumo bandymų](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
nuorodas, tačiau ši versija plokštėje nebuvo išbandyta, todėl rezultatai gali skirtis.

Nedidelis instrukcijomis išmokytas modelis CPU pratyboms leidžia sumažinti disko ir RAM poreikį.
Šiame modelyje Q4_K_M daugeliui svorių naudojamas 4 bitų kvantavimas, o pasirinktiems tenzoriams – didesnis
tikslumas. GGUF dydis – 491,400,032 baitų. Našumo bandyme
nurodoma 630,167,424 parametrų ir `model_size` 485,452,288 baitų
dydžio reikšmė, kuri apima tenzorių duomenis. Failo dydis ir proceso atmintis apima
skirtingus dalykus, įskaitant modelio metaduomenis diske ir vykdymo metu skiriamą
atmintį.

Vietoje išbandytas GGUF identifikuojamas pagal SHA-256 kontrolinę sumą
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Fiksuoto Qwen atsisiuntinio puslapyje nurodyta tokia pati SHA-256 kontrolinė suma ir baitų skaičius. Pradinio
platintojo ir plokštėje naudotos kopijos atsisiuntimo būdo patvirtinti nepavyko.
[Fiksuoto Qwen failo metaduomenys](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Šios gavimo komandos atkuria šaltinio archyvą ir atsisiunčia
kontrolinę sumą atitinkantį modelį. Vykdykite jas Linux darbo stotyje, tada nukopijuokite
`llama-source.tar.gz` ir GGUF į `$HOME/imx95-lab` plokštę.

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

### Patikrinkite modelį ir sukompiliuokite llama.cpp

Plokštėje patikrinkite atsisiųstą arba perkeltą GGUF. Tęskite, kai
`sha256sum` rodo `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Toliau pateiktomis komandomis CPU skirtas Release komponavimas sukonfigūruojamas ir sukuriami
`llama-cli` bei `llama-bench` taikiniai. Tai atkūrimo veiksmai, pagrįsti
fiksuotu šaltiniu. Pradinė komponavimo komanda nebuvo pasiekiama.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Paleiskite bandomąją užklausą

Likusias A būdo komandas vykdykite tame pačiame apvalkale ir darbiniame kataloge.
Tai iliustracinis fiksuotos CLI versijos veikimo patikrinimas. Užfiksuoti rezultatai gauti iš
naudojant `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Išmatuokite pralaidumą

Bendradarbio našumo bandymo išraše užfiksuota
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, kur
`<local GGUF>` reiškia plokštėje esantį modelio kelią. Toliau pateiktame vykdomame pavyzdyje
naudojamos tos pačios parinktys su praktinio darbo keliais. 128 žetonų įvesties ir 64 žetonų
generavimo bandymai yra atskiri etapai; kiekvienas vykdomas penkis kartus keturiomis gijomis. [llama-bench dokumentacija](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Etapas | Vidutinis žetonų skaičius/per sekundę | Standartinis nuokrypis, žetonų/per sekundę |
| --- | ---: | ---: |
| Įvesties apdorojimas, 128 žetonų | 18.389055 | 0.004735 |
| Generavimas, 64 žetonai | 11.970925 | 0.003726 |

Paleidimo metu naudota CPU posistemė. Kiekviena reikšmė yra penkių atitinkamo bandymo pakartojimų vidurkis.
Standartinis nuokrypis parodo, kiek skyrėsi penki greičio rodikliai.
Šie našumo bandymo etapai neapima interaktyvaus laiko iki pirmojo žetono
matavimo. [Pralaidumo JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Išmatuokite proceso atmintį

Atskirame plokštės paleidime užfiksuotas vienas kiekvieno etapo pakartojimas ir `VmHWM` mėginiai.
Toliau pateikta apklausos ciklo ir 0.2 sekundės intervalo realizacija yra rekonstrukcija. Pradinis
ciklas ir intervalas nepatvirtinti. `VmHWM` yra iki šiol pasiekta proceso didžiausia
rezidentinės atminties apimtis. Linux ją žymi `kB` ir pateikia vienetais po
1 024 baitus (KiB).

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

Didžiausia užfiksuota reikšmė buvo **758,624 KiB ((740.84 MiB).)**. Mėginių ėmimas baigiamas
procesui pasibaigus, todėl nurodykite didžiausią pastebėtą reikšmę. Šios plokštės atvaizde
`/usr/bin/time -v` grąžino nulinę RSS reikšmę, todėl šiam rezultatui naudojami
šie `/proc` mėginiai.
[Atminties matavimo JSON](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM mėginiai](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## B būdas: išbandykite NXP supakuotą Danube-500M-q8 modelį

### Patikrinkite tiekėjo aplinką

Įdiekite NXP eIQ GenAI Flow ir supakuotą Danube-500M-q8 modelį, vadovaudamiesi
tiekėjo savo BSP skirtomis instrukcijomis. NXP abiem nustatymams pateikia tą patį supakuotą INT8 ONNX
modelį. Susieta vieša laida pateikiama kaip sąrankos nuoroda.
Užfiksuotų paleidimų paketo versija ir užšifruoto modelio kontrolinė suma
nežinomos. Naujas įdiegimas šiam praktiniam darbui nebuvo patikrintas.
[NXP diegimo vadovas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Prieš paleidimą atliekamas patikras vykdykite iš įdiegto demonstracinės programos katalogo. Jei
įdiegėte naudodami `./install.sh --venv`, pirmiausia paleiskite `source ./venv/bin/activate`.
Jei įdiegta numatytoji visos sistemos versija, patikras vykdykite tiesiogiai. Jei
pasirinkote Python versiją naudodami `--python`, ONNX Runtime patikrai
naudokite tą interpretatorių.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Bendradarbis pranešė, kad tiekėjo aplinkoje buvo ir `CPUExecutionProvider` ir
`NeutronExecutionProvider` . Neutron paleidimui
naudokite BSP pateikiamą ONNX Runtime ir patikrinkite, ar joje yra šis vykdymo teikėjas.
[NXP vykdymo aplinkos trikčių šalinimas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Paleiskite tuos pačius klausimus su abiem vykdymo teikėjais

Patikrinkite eIQ GenAI Flow nustatymuose pasirinkto klausimų failo, kurį nurodo `benchmark_questions_file` parametras, turinį.
Flow aplinkoje `config.py`. Jei įdiegtas failas skiriasi, abiem paleidimams nurodykite vietinę
fiksuoto failo kopiją. Abiejuose užfiksuotuose žurnaluose klausimų tekstas ir tvarka sutapo su fiksuotu
failu. [Fiksuotas 20 klausimų rinkinys](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Komandas vykdykite atskirai toje pačioje aplinkoje. `-i keyb` nustato klaviatūros
įvesties režimą, `--output-mode text` nustato teksto išvestį, `-m` pasirenka modelį, o
`-b` automatiškai paleidžia klausimų failą. `--use-neutron` antrajam paleidimui prašo Neutron
vykdymo teikėjo. Papildyta paieška paremta generacija ((RAG),),
kalbos vertimas tekstu ir teksto vertimas kalba abiejuose paleidimuose išjungti.

Bendradarbis turi abiejų paleidimų CLI parinkčių išrašą, įskaitant
`--use-neutron` Neutron paleidimui. Archyvuotos ataskaitos patvirtina nustatymus
ir pasirinktus vykdymo teikėjus. Toliau pateiktos apvalkalo komandos yra atkūrimo pavyzdžiai,
sudaryti pagal šiuos nustatymus ir NXP dokumentuotą CLI sintaksę. [NXP našumo bandymo režimas](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron parinktis](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Kiekvienas paleidimas sukuria suvestinę JSON ir išsamų žurnalą. Žurnale patikrinkite lauką
`Actual ORT Execution Providers` , kuriame turi būti nurodyta `CPUExecutionProvider` pirmajam
paleidimui, o `NeutronExecutionProvider` antrajam. Užfiksuotų paleidimų metu taip pat sutapo
kiekvieno klausimo įvesties ir sugeneruotų žetonų skaičius. Atsakymų skaičiai rodo užbaigimą.
Išvesties kokybė nebuvo vertinta.

### Užfiksuoti Danube rezultatai

Laikas iki pirmojo žetono ((TTFT)) – tai laikas nuo LLM užklausos pradžios iki
pirmojo sugeneruoto žetono gavimo. Tiekėjo generavimo sparta apskaičiuojama išvesties žetonų
skaičių dalijant iš apdorojimo laiko po TTFT. LLM apdorojimo laikas apima visą
atsakymą, įskaitant TTFT. Inicializavimo laikas – tai LLM paruošimo prieš
vykdant klausimus trukmė. Vidutinė sistemos atmintis apima visą plokštę, įskaitant
operacinę sistemą ir kitus veikiančius procesus.

| Rodiklis | CPU nustatymas | Neutron nustatymas |
| --- | ---: | ---: |
| Užbaigti atsakymai | 20/20 | 20/20 |
| Vidutinis TTFT | 0.37 s | 0.19 s |
| Vidutinė generavimo sparta | 10.54 žetono/per sekundę | 14.08 žetono/per sekundę |
| Vidutinis LLM apdorojimo laikas vienam klausimui | 9.37 s | 6.95 s |
| LLM inicializavimo laikas | 37.51 s | 221.14 s |
| Vidutinis naudojamos sistemos atminties kiekis (MB, kaip nurodo NXP) | 2,269.86 | 4,118.57 |

Rezultatų aplanke yra penki failai, nukopijuoti iš pradinių užfiksuotų duomenų, ir
vienas išvestinis kiekvieno klausimo JSON failas. Failai [CPU suvestinė](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ir [Neutron suvestinė](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) išsaugo tiekėjo pateiktą
JSON išvestį. Faile [išvestiniai kiekvieno klausimo duomenys](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
perrašomi įvesties ir išvesties žetonų skaičiai, apdorojimo laikas, generavimo sparta
ir TTFT pagal dviejų žurnalų duomenis, laikantis fiksuoto klausimų failo tvarkos.

### Užfiksuotų įrodymų apimtis

Žurnalai patvirtina, kad abiejuose užfiksuotuose paleidimuose buvo pasirinkti programos teikėjai.
Lyginamojo testo archyvas neleidžia patikrinti atskirų operatorių priskyrimo, nepriklausomo
NPU aktyvumo ir išsamios informacijos apie paleidimo metu skirtą atmintį. Užfiksuoti klausimai
ir nurodyta ONNX Runtime versija leidžia nustatyti darbo krūvį ir vykdymo aplinką. Norint pakartoti
tiksliai tą patį diegimą, taip pat reikia žinoti tiekėjo paketo versiją ir
užšifruoto modelio kontrolinę sumą.

## Rezultatų interpretavimas

- Palyginamuose „Danube“ paleidimuose „Neutron“ nustatymas pasižymėjo mažesniu vidutiniu TTFT ir didesniu
  vidutiniu generavimo našumu, tačiau ilgesniu inicijavimu ir didesniu vidutiniu sistemos
  atminties naudojimu. Šie stebėjimai paremti po vieną kiekvieno nustatymo paleidimą. Planuodami interaktyviąją programą,
  paleidimo sąnaudas vertinkite atskirai nuo vieno klausimo delsos.
- Našumą lyginkite tik tarp šių dviejų „Danube“ nustatymų. „llama.cpp“
  etapuose naudojamas kitas modelis, kvantavimo formatas, vykdymo aplinka ir darbo krūvis.
  Be to, „Danube“ vidutinis visos sistemos atminties naudojimas ir „llama.cpp“ užfiksuotas didžiausias proceso atminties naudojimas
  matuoja skirtingus dalykus.

## Pasirenkama užduotis pagrindiniame kompiuteryje: konvertuokite „Qwen“ į Q4_K_M

Šis konvertavimo pavyzdys, paremtas pradiniu kodu iš pirminio šaltinio, skirtas „Linux“ darbo stočiai. Šiame laboratoriniame darbe
konvertavimas nuo pradžios iki galo nebuvo atliktas. Užfiksuotame lyginamajame teste naudojamas
vietoje išbandytas GGUF, kurio SHA-256 nurodytas aukščiau. Paruoškite prisegtus „Qwen“ svorius,
įdiekite konvertavimo priklausomybes ir sukurkite `llama-quantize` iš
prisegto „llama.cpp“ šaltinio kodo, vadovaudamiesi jo instrukcijomis. Komandas vykdykite iš šaltinio kodo
darbinės kopijos.
[Prisegti „Qwen“ svoriai](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Prisegimo „llama.cpp“ konvertavimo instrukcijos](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Jei išbandysite tai savo įrenginyje, naudokite naujo failo kontrolinę sumą ir jo paties matavimus.

[Grįžti į 04 modulį](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->