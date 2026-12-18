# Laborator opțional: Rularea modelelor de limbaj cuantizate pe NXP FRDM-i.MX95

Acest laborator opțional folosește NXP FRDM-i.MX95 pentru a măsura inferența locală pe
Linux încorporat. Fiecare variantă funcționează independent, așa că puteți parcurge oricare dintre ele.
Rezultatele provin din înregistrări realizate pe placa fizică. Exemplele de configurare și rulare din
acest ghid sunt instrucțiuni de reproducere. Instrucțiunile complete nu au
fost reluate pe placă.

- **Varianta A** compilează llama.cpp și rulează un model Qwen2.5-0.5B-Instruct GGUF pe procesorul
  ARM64. Veți măsura procesarea promptului, generarea textului și memoria utilizată de proces.
- **Varianta B** rulează de două ori același model ONNX Danube-500M-q8 inclus în pachet și același set de întrebări
  în NXP eIQ GenAI Flow. Veți compara setările furnizorilor de execuție CPU și Neutron.
  pentru execuție.

Acest laborator, realizat de comunitate, aplică [alegerile privind cuantizarea și formatul modelului](../../01.Introduce.md)
și [fluxul de compilare și rulare llama.cpp](../../02.Llamacpp.md) în Linux încorporat.
Lecția despre [Olive](../../03.MicrosoftOlive.md) tratează optimizarea ONNX și alegerea
furnizorului. Acest laborator pornește de la un model deja inclus într-un pachet de NXP. Folosiți
[lecția de sinteză a fluxului de lucru](../../06.workflow-synthesis.md) pentru a corela măsurătorile
cu propriile cerințe privind latența, debitul și memoria.

![Două sarcini de inferență pe o singură placă FRDM-i.MX95. llama.cpp rulează un model Q4_K_M GGUF pe procesorul ARM64. eIQ GenAI Flow rulează un model ONNX q8 inclus în pachet, cu furnizorul de execuție CPU sau Neutron selectat.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Cerințe preliminare pentru placă și configurația înregistrată

Porniți de la o placă FRDM-i.MX95 care rulează NXP Linux și este accesibilă printr-un shell.
Folosiți ghidul NXP FRDM-IMX95 pentru a instala sau porni un pachet de suport pentru placă (BSP) pe
o placă nouă. Varianta A necesită un compilator AArch64 C/C++ și CMake pe placă.
Arhiva cu sursa și modelul pot fi descărcate pe o stație de lucru Linux și
transferate pe placă. [Ghid NXP de inițiere pentru FRDM-IMX95](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Proprietate | Configurație din notele contributorului despre placă și înregistrările testelor de performanță |
| --- | --- |
| Placă | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Distribuție Linux | NXP i.MX Distro 6.18-wrynose |
| Kernel | `6.18.37-2.1.0-g6e694eda40aa` |
| RAM și swap vizibile în Linux | 7,5 GiB RAM, fără swap |
| Alocator de memorie contiguă (CMA) | `CmaTotal: 5177344 kB` așa cum este afișat de Linux |
| Dispozitiv și firmware Neutron | `/dev/neutron0` prezent, firmware `3.2.1-0X0bcd547b` |
| ONNX Runtime al furnizorului | 1.24.3, commit de compilare `2412fcb81` |

Folosiți aceste verificări în modul doar citire pentru a compara placa dumneavoastră cu configurația înregistrată:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Cerințe preliminare pentru Neutron

NXP documentează suportul Neutron pentru LLM pe i.MX95 B0 cu un BSP compatibil,
un arbore de dispozitive cu Neutron activat, ONNX Runtime din BSP și CMA extins.
Setările exacte DTB și U-Boot folosite pentru rulările înregistrate nu sunt cunoscute.
`imx95-15x15-frdm-neutron.dtb` este o țintă în sursa kernelului NXP corespunzătoare.
Numele țintei nu poate identifica singur cu ce configurație a pornit placa. Urmați
instrucțiunile BSP pentru placa dumneavoastră dacă imaginea curentă necesită activarea Neutron.
Sarcinile CPU pot rula independent de Neutron.
[Depanare NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [Ținta DTB din kernelul NXP](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## Varianta A: Rularea Qwen2.5-0.5B-Instruct cu llama.cpp

### Descărcarea sursei și a modelului

Testul de performanță pe placă a folosit o arhivă Git a commitului llama.cpp
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Binarul înregistrat raportează
`build_commit: "unknown"` deoarece arhiva omite istoricul Git. Arhiva sursei înregistrate
are SHA-256
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. O arhivă
recreată cu o altă versiune Git sau de compresie poate avea un hash
de fișier diferit. [Sursa llama.cpp fixată](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Versiunea mai nouă [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
documentează opțiunile `llama-cli` din laborator (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) și opțiunile `llama-bench` din laborator (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) în documentația sa pentru
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
și [benchmark](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
dar nu a fost testată pe placă, iar rezultatele sale pot fi diferite.

Un model mic, ajustat pentru urmarea instrucțiunilor, menține cerințele de disc și RAM la un nivel modest pentru
exercițiul pe CPU. Q4_K_M folosește cuantizare pe 4 biți pentru multe ponderi și o
precizie mai mare pentru anumiți tensori. Fișierul GGUF are 491.400.032 de octeți. Testul de performanță
raportează 630.167.424 de parametri și o valoare `model_size` de 485.452.288
de octeți, care reprezintă datele tensorilor. Dimensiunea fișierului și memoria procesului reflectă
lucruri diferite, inclusiv metadatele modelului de pe disc și alocările din timpul execuției în
memorie.

Fișierul GGUF testat local este identificat prin SHA-256
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Descărcarea Qwen fixată publică aceeași valoare SHA-256 și același număr de octeți. Distribuitorul
original și calea de descărcare pentru copia de pe placă rămân neverificate.
[Metadatele fișierului Qwen fixat](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Aceste comenzi de obținere recreează arhiva sursei și descarcă
modelul cu suma de control corespunzătoare. Rulați-le pe o stație de lucru Linux, apoi copiați
`llama-source.tar.gz` și fișierul GGUF în `$HOME/imx95-lab` pe placă.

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

### Verificarea modelului și compilarea llama.cpp

Pe placă, verificați fișierul GGUF descărcat sau transferat. Continuați după ce
`sha256sum` raportează `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Comenzile de mai jos configurează o compilare Release pentru CPU și compilează țintele
`llama-cli` și `llama-bench` . Sunt pași de reproducere bazați pe
sursa fixată. Comanda de compilare originală nu a fost disponibilă.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Rularea unui prompt de exemplu

Folosiți același shell și același director de lucru pentru comenzile rămase din varianta A.
Acesta este un test de bază ilustrativ pentru CLI-ul fixat. Rezultatele înregistrate
provin din `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Măsurarea debitului

Transcrierea testului de performanță al contributorului înregistrează
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`, unde
`<local GGUF>` reprezintă calea către model pe placă. Exemplul executabil de mai jos
folosește aceleași opțiuni cu căile din laborator. Testele de procesare a promptului de 128 de tokenuri și de generare a
64 de tokenuri sunt faze separate, fiecare rulată de cinci ori pe patru fire de execuție. [Documentația llama-bench](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Fază | Media tokenurilor/s | Abatere standard, tokenuri/s |
| --- | ---: | ---: |
| Procesarea promptului, 128 de tokenuri | 18.389055 | 0.004735 |
| Generare, 64 de tokenuri | 11.970925 | 0.003726 |

Rularea a raportat backendul CPU. Fiecare valoare este o medie a cinci repetări
ale propriului test. Abaterea standard descrie cât au variat cele cinci rate.
Aceste faze ale testului de performanță nu includ o măsurare interactivă a timpului
până la primul token. [JSON pentru debit](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Măsurarea memoriei procesului

O rulare separată pe placă a înregistrat o repetare pentru fiecare fază și `VmHWM` eșantioane.
Bucla de interogare și intervalul de 0,2 secunde de mai jos sunt o reconstrucție.
Bucla și intervalul originale nu au fost verificate. `VmHWM` este valoarea maximă de până atunci a dimensiunii setului rezident
al procesului. Linux o etichetează `kB` și o raportează în unități de
1.024 de octeți (KiB).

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

Cel mai mare eșantion înregistrat a fost **758.624 KiB (740,84 MiB)**. Eșantionarea se încheie
când procesul se termină, deci raportați valoarea maximă observată. Pe această imagine,
`/usr/bin/time -v` de pe placă a returnat zero pentru RSS, iar acest rezultat folosește
eșantioanele `/proc` .
[JSON pentru rularea de măsurare a memoriei](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [Eșantioane VmHWM](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## Varianta B: Testarea performanței modelului Danube-500M-q8 inclus în pachetul NXP

### Verificarea mediului furnizorului

Instalați NXP eIQ GenAI Flow și modelul Danube-500M-q8 inclus în pachet, folosind
instrucțiunile furnizorului pentru BSP-ul dumneavoastră. NXP furnizează același model ONNX INT8
inclus în pachet pentru ambele setări. Versiunea publică indicată prin link este o referință pentru configurare.
Revizia pachetului și suma de control a modelului criptat din
rulările înregistrate nu sunt cunoscute. O instalare nouă nu a fost verificată pentru acest laborator.
[Ghid de instalare NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Rulați verificările preliminare din directorul demonstratorului instalat. Dacă ați
instalat cu `./install.sh --venv`, rulați mai întâi `source ./venv/bin/activate`.
Pentru instalarea implicită la nivel de sistem, rulați verificările direct. Dacă ați
selectat o versiune Python cu `--python`, folosiți acel interpretor pentru
verificarea ONNX Runtime.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Contributorul a raportat atât `CPUExecutionProvider` cât și
`NeutronExecutionProvider` în mediul furnizorului. Pentru rularea Neutron,
folosiți ONNX Runtime furnizat de BSP și verificați dacă acesta expune furnizorul.
[Depanarea mediului de execuție NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Rularea acelorași întrebări cu ambii furnizori

Verificați fișierul de întrebări selectat de `benchmark_questions_file` în
din eIQ GenAI Flow `config.py`. Dacă fișierul instalat diferă, configurați acea setare să indice o
copie locală a fișierului fixat pentru ambele rulări. Cele două jurnale înregistrate au corespuns
fișierului fixat în privința textului și ordinii întrebărilor. [Setul fixat de 20 de întrebări](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Rulați comenzile separat, în același mediu. `-i keyb` selectează modul de introducere
de la tastatură, `--output-mode text` selectează ieșirea text, `-m` selectează modelul, iar
`-b` rulează automat fișierul de întrebări. `--use-neutron` solicită furnizorul Neutron
pentru a doua rulare. Generarea augmentată prin regăsire (RAG),
conversia vorbirii în text și conversia textului în vorbire sunt dezactivate pentru ambele rulări.

Contributorul are o transcriere a opțiunilor CLI pentru ambele rulări, inclusiv
`--use-neutron` pentru rularea Neutron. Rapoartele arhivate confirmă setările
și furnizorii selectați. Liniile de comandă de mai jos sunt exemple de reproducere
alcătuite pe baza acelor setări și a sintaxei CLI documentate de NXP. [Modul de testare a performanței NXP](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [Opțiunea NXP Neutron](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Fiecare rulare produce un JSON rezumat și un jurnal detaliat. Verificați câmpul
`Actual ORT Execution Providers` din jurnal pentru `CPUExecutionProvider` la prima
rulare și `NeutronExecutionProvider` la a doua. Rulările înregistrate au coincis și
în privința numărului de tokenuri de intrare și generate pentru fiecare întrebare. Numărul de răspunsuri măsoară
finalizarea. Calitatea răspunsurilor rămâne neevaluată.

### Rezultatele Danube înregistrate

Timpul până la primul token (TTFT) este intervalul de la inițierea unei cereri LLM până la primirea
primului token generat. Rata de generare a furnizorului împarte numărul de tokenuri de ieșire
la timpul de procesare de după TTFT. Timpul de procesare LLM acoperă întregul
răspuns, inclusiv TTFT. Inițializarea este timpul necesar pregătirii LLM înainte de
rularea întrebărilor. Memoria medie a sistemului acoperă întreaga placă, inclusiv
sistemul de operare și celelalte procese în execuție.

| Metrică | Setare CPU | Setare Neutron |
| --- | ---: | ---: |
| Răspunsuri finalizate | 20/20 | 20/20 |
| TTFT mediu | 0,37 s | 0,19 s |
| Rata medie de generare | 10,54 tokenuri/s | 14,08 tokenuri/s |
| Timpul mediu de procesare LLM per întrebare | 9,37 s | 6,95 s |
| Timpul de inițializare LLM | 37,51 s | 221,14 s |
| Memoria medie de sistem utilizată (MB conform raportării NXP) | 2,269.86 | 4,118.57 |

Dosarul cu rezultate conține cinci fișiere copiate din înregistrările originale și
un JSON derivat pentru fiecare întrebare. Rezumatele [CPU](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
și [Neutron](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) păstrează ieșirea
JSON a furnizorului. Datele [derivate pentru fiecare întrebare](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
transcriu numărul de tokenuri de intrare și de ieșire, timpul de procesare, rata de generare
și TTFT din cele două jurnale, în ordinea din fișierul de întrebări fixat.

### Domeniul dovezilor colectate

Jurnalele confirmă furnizorii selectați de aplicație pentru cele două rulări înregistrate.
Arhiva de benchmark nu permite verificarea amplasării fiecărui operator, a activității independente
a NPU-ului și a detaliilor privind alocarea la pornire. Întrebările fixate
și versiunea înregistrată a buildului ONNX Runtime identifică sarcina de lucru și runtime-ul. Repetarea
exactă a instalării necesită, de asemenea, revizia pachetului furnizorului și
suma de control a modelului criptat.

## Interpretarea rezultatelor

- În rulările Danube comparabile, setarea Neutron a avut un TTFT mediu mai mic și un debit mediu de generare mai mare,
  cu un timp de inițializare mai lung și o utilizare medie mai mare a memoriei sistemului. Aceste observații provin
  dintr-o singură rulare pentru fiecare setare. Luați în considerare separat costul pornirii
  față de latența per întrebare atunci când planificați o aplicație interactivă.
- Comparați debitul doar între cele două setări Danube. Fazele llama.cpp
  folosesc un model, un format de cuantizare, un runtime și o sarcină de lucru diferite.
  Memoria medie la nivelul întregului sistem pentru Danube și vârful de memorie măsurat pentru procesul llama.cpp
  măsoară, de asemenea, lucruri diferite.

## Exercițiu opțional pe gazdă: convertiți Qwen în Q4_K_M

Acest exemplu de conversie bazat pe versiunea upstream este destinat unei stații de lucru Linux. Conversia
nu a fost rulată cap-coadă pentru acest laborator. Benchmarkul colectat folosește
fișierul GGUF testat local, identificat mai sus prin SHA-256. Pregătiți ponderile Qwen fixate,
instalați dependențele de conversie și compilați `llama-quantize` din
codul sursă fixat al llama.cpp, folosind ghidul acestuia. Rulați comenzile din
directorul de lucru al sursei.
[Ponderile Qwen fixate](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Ghidul fixat de conversie llama.cpp](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Dacă încercați acest lucru pe placa dvs., folosiți suma de control și măsurătorile proprii ale noului fișier.

[Înapoi la Modulul 04](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->