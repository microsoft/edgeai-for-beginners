# İsteğe bağlı laboratuvar: NXP FRDM-i.MX95 üzerinde kuantize dil modelleri çalıştırma

Bu isteğe bağlı laboratuvarda, gömülü
Linux üzerinde yerel çıkarımı ölçmek için NXP FRDM-i.MX95 kullanılır. Her yol bağımsız çalışır; bu nedenle ikisinden birini tamamlayabilirsiniz.
Sonuçlar fiziksel karttan alınan kayıtlara dayanır. Bu kılavuzdaki kurulum ve çalıştırma örnekleri
yeniden üretme talimatlarıdır. Talimatların tamamı kart üzerinde
yeniden uygulanmamıştır.

- **A Yolu** llama.cpp'yi derler ve ARM64
  CPU'sunda bir Qwen2.5-0.5B-Instruct GGUF çalıştırır. İstem işleme, metin oluşturma ve süreç belleğini ölçeceksiniz.
- **B Yolu** aynı paketlenmiş Danube-500M-q8 ONNX modelini ve soru kümesini
  NXP eIQ GenAI Flow içinde iki kez çalıştırır. CPU ve Neutron
  yürütme sağlayıcısı ayarlarını karşılaştıracaksınız.

Topluluk katkısı olan bu laboratuvar, [kuantizasyon ve model biçimi tercihlerini](../../01.Introduce.md)
ve [llama.cpp derleme ve çalıştırma iş akışını](../../02.Llamacpp.md) gömülü Linux'a uygular.
The [Olive dersi](../../03.MicrosoftOlive.md) ONNX optimizasyonunu ve sağlayıcı
seçimini ele alır. Bu laboratuvara NXP tarafından zaten paketlenmiş bir modelle başlanır. Ölçümleri kendi gecikme, aktarım hızı ve bellek gereksinimlerinizle ilişkilendirmek için
[iş akışı sentezi dersini](../../06.workflow-synthesis.md) kullanın.
ölçümleri kendi gecikme, aktarım hızı ve bellek gereksinimlerinizle ilişkilendirin.

![Tek bir FRDM-i.MX95 üzerinde iki çıkarım iş yükü. llama.cpp bir Q4_K_M GGUF'yi ARM64 CPU'sunda çalıştırır. eIQ GenAI Flow, CPU veya Neutron yürütme sağlayıcısı seçiliyken paketlenmiş bir q8 ONNX modeli çalıştırır.](../../../../../Module04/examples/frdm-imx95/inference-paths.svg)

## Kart ön koşulları ve kaydedilmiş kurulum

Bir kabuk üzerinden erişilebilen ve NXP Linux çalıştıran bir FRDM-i.MX95 ile başlayın.
Yeni bir karta kart destek paketi (BSP) kurmak veya kartı başlatmak için NXP'nin FRDM-IMX95 kılavuzunu kullanın.
A Yolu için kartta bir AArch64 C/C++ derleyicisi ve CMake gerekir.
Kaynak arşivi ve model bir Linux iş istasyonuna indirilip
karta aktarılabilir. [NXP FRDM-IMX95 başlangıç kılavuzu](https://www.nxp.com/document/guide/getting-started-with-frdm-imx95:GS-FRDM-IMX95)

| Özellik | Katkıda bulunanın kart notlarından ve kıyaslama kayıtlarından alınan yapılandırma |
| --- | --- |
| Kart | NXP FRDM-IMX95 rev2.0 (AArch64) |
| Linux dağıtımı | NXP i.MX Distro 6.18-wrynose |
| Çekirdek | `6.18.37-2.1.0-g6e694eda40aa` |
| Linux'un gördüğü RAM ve takas alanı | 7,5 GiB RAM, takas alanı yok |
| Bitişik Bellek Ayırıcı (CMA) | `CmaTotal: 5177344 kB` Linux tarafından gösterildiği biçimiyle |
| Neutron aygıtı ve bellenimi | `/dev/neutron0` mevcut, bellenim `3.2.1-0X0bcd547b` |
| Satıcı ONNX Runtime | 1.24.3, derleme kaydı `2412fcb81` |

Kartınızı kaydedilmiş kurulumla karşılaştırmak için salt okunur şu kontrolleri kullanın:

```bash
tr -d '\0' < /proc/device-tree/model
printf '\n'
uname -m
uname -r
cat /etc/os-release
grep -E '^(MemTotal|SwapTotal|CmaTotal|CmaFree):' /proc/meminfo
ls -l /dev/neutron0
```

### Neutron ön koşulları

NXP, uyumlu bir BSP,
Neutron etkinleştirilmiş bir aygıt ağacı, BSP'nin ONNX Runtime'ı ve genişletilmiş CMA ile i.MX95 B0 üzerinde Neutron LLM desteği sunar.
Kaydedilen çalıştırmalarda kullanılan tam DTB ve U-Boot ayarları bilinmiyor.
`imx95-15x15-frdm-neutron.dtb` eşleşen NXP çekirdek kaynağında bir hedeftir.
Hedef adı tek başına kartın neyle başlatıldığını belirleyemez. Mevcut imajda Neutron'un etkinleştirilmesi gerekiyorsa
kartınızın BSP talimatlarını izleyin.
CPU iş yükleri Neutron'dan bağımsız çalışabilir.
[NXP Neutron sorun giderme](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#npu-issues) · [NXP çekirdek DTB hedefi](https://github.com/nxp-imx/linux-imx/blob/6e694eda40aabd6671fca82b5416dbd76beeebb9/arch/arm64/boot/dts/freescale/Makefile#L1294-L1295)

## A Yolu: llama.cpp ile Qwen2.5-0.5B-Instruct çalıştırma

### Kaynağı ve modeli indirme

Kart kıyaslamasında llama.cpp'nin şu kaydına ait bir Git arşivi kullanıldı:
`4ed88da2ea2a51edc158efe0ee2a1e452d75644d`. Kaydedilen ikili dosya şunu bildiriyor:
`build_commit: "unknown"` çünkü arşivde Git geçmişi yok. Kaydedilen
kaynak arşivinin SHA-256 özeti
`c447602080d2f1ba82655062935cbc0b3acb530363af838b10a63aabe2d757bc`. Farklı bir Git veya sıkıştırma sürümüyle
yeniden oluşturulan bir arşivin dosya özeti farklı olabilir.
dosya özeti. [Sabitlenmiş llama.cpp kaynağı](https://github.com/ggml-org/llama.cpp/tree/4ed88da2ea2a51edc158efe0ee2a1e452d75644d)

Daha yeni olan [llama.cpp v1.1.1 sürümü](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.1)
laboratuvarın `llama-cli` bayraklarını (`-m`, `-t`, `-n`, `--single-turn`,
`-p`) ve `llama-bench` bayraklarını (`-m`, `-p`, `-n`, `-t`, `-r`, `-o json`) şu kaynaklarında belgeliyor:
[CLI](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/cli/README.md)
ve [kıyaslama](https://github.com/ggml-org/llama.cpp/blob/v1.1.1/tools/llama-bench/README.md)
başvuruları; ancak kartta test edilmedi ve sonuçları farklı olabilir.

Küçük, talimatlarla ince ayar yapılmış bir model, CPU alıştırması için disk ve RAM gereksinimlerini düşük tutar.
birçok ağırlık için 4 bit kuantizasyon, seçili tensörler içinse daha yüksek Q4_K_M hassasiyet kullanır. GGUF dosyası 491.400.032 bayttır. Kıyaslama
630.167.424 parametre ve
485.452.288 baytlık bir `model_size` değeri bildiriyor; bu, tensör verilerini sayar. Dosya boyutu ve süreç belleği; diskteki model meta verileri ve bellekteki çalışma zamanı ayırmaları da dahil olmak üzere
farklı şeyleri hesaba katar.
farklı şeyleri hesaba katar; bunlara diskteki model meta verileri ve bellekteki çalışma zamanı ayırmaları da dahildir.
bellekte.

Yerel olarak test edilen GGUF, SHA-256 özetiyle tanımlanır:
`74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db`.
Sabitlenmiş Qwen indirmesinde aynı SHA-256 özeti ve bayt sayısı yayımlanır. Karttaki kopyanın
ilk dağıtıcısı ve indirme kaynağı doğrulanmamıştır.
[Sabitlenmiş Qwen dosya meta verileri](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/blob/872f8a96064a1242ac3a3359cad77c3042548405/qwen2.5-0.5b-instruct-q4_k_m.gguf)

Bu edinme komutları kaynak arşivini yeniden oluşturur ve
sağlama toplamı eşleşen modeli indirir. Bunları bir Linux iş istasyonunda çalıştırıp
`llama-source.tar.gz` ve GGUF'yi `$HOME/imx95-lab` karta kopyalayın.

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

### Modeli doğrulama ve llama.cpp'yi derleme

Kartta indirilen veya aktarılan GGUF'yi doğrulayın. Devam etmeden önce
`sha256sum` şunu bildirdiğinden emin olun: `OK`.

```bash
cd "$HOME/imx95-lab"
model=qwen2.5-0.5b-instruct-q4_k_m.gguf
gguf_sha256=74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db
printf '%s  %s\n' "$gguf_sha256" "$model" | sha256sum -c -
```

Aşağıdaki komutlar CPU için bir Release derlemesi yapılandırır ve
`llama-cli` hedeflerini `llama-bench` derler. Bunlar
sabitlenmiş kaynağa dayalı yeniden üretme adımlarıdır. İlk derleme komutu mevcut değildi.

```bash
mkdir -p llama-src
tar -xzf llama-source.tar.gz -C llama-src

cmake -S llama-src -B llama-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DGGML_CPU=ON -DGGML_CUDA=OFF -DGGML_VULKAN=OFF \
  -DLLAMA_OPENSSL=OFF
cmake --build llama-build --config Release --parallel 2 --target llama-cli llama-bench
```

### Örnek bir istem çalıştırma

A Yolu'nun geri kalan komutları için aynı kabuğu ve çalışma dizinini kullanın.
Bu, sabitlenmiş CLI için açıklayıcı bir temel testtir. Kaydedilen sonuçlar
şuradan gelir: `llama-bench`.

```bash
./llama-build/bin/llama-cli -m "$model" -t 4 -n 64 \
  --single-turn \
  -p "Explain in two sentences why smaller language models are useful on edge devices."
```

### Aktarım hızını ölçme

Katkıda bulunanın kıyaslama dökümünde
`llama-bench -m <local GGUF> -p 128 -n 64 -t 4 -r 5 -o json`kayıtlıdır; burada
`<local GGUF>` kartın model yolunu belirtir. Aşağıdaki çalıştırılabilir örnek
laboratuvarın yollarıyla aynı seçenekleri kullanır. 128 belirteçlik istem ve 64 belirteçlik üretim testleri ayrı aşamalardır; her biri dört iş parçacığında beş kez çalıştırılır.
128 belirteçlik üretim testleri ayrı aşamalardır; her biri dört iş parçacığında beş kez çalıştırılır. [llama-bench belgeleri](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/llama-bench/README.md)

```bash
mkdir -p my-results
./llama-build/bin/llama-bench -m "$model" -p 128 -n 64 -t 4 -r 5 -o json \
  > my-results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json
```

| Aşama | Ortalama belirteç/s | Belirteç cinsinden standart sapma/s |
| --- | ---: | ---: |
| İstem işleme, 128 belirteç | 18.389055 | 0.004735 |
| Üretim, 64 belirteç | 11.970925 | 0.003726 |

Çalıştırma CPU arka ucunu bildirdi. Her değer, ilgili testin beş yinelemesinin ortalamasıdır.
Standart sapma, beş hız değerinin ne ölçüde değiştiğini gösterir.
Bu kıyaslama aşamalarında etkileşimli ilk belirtece kadar geçen süre
ölçümü yoktur. [Aktarım hızı JSON'u](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-bench-t4-p128-n64.json)

### Süreç belleğini ölçme

Ayrı bir kart çalıştırmasında her aşama için tek yineleme kaydedildi ve `VmHWM` örnekler alındı.
Aşağıdaki yoklama döngüsü ve 0,2 saniyelik aralık yeniden oluşturulmuştur.
Özgün döngü ve aralık doğrulanmamıştır. `VmHWM` o ana kadarki en yüksek
yerleşik küme boyutudur. Linux bunu `kB` olarak etiketler ve
1.024 baytlık (KiB).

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

Kaydedilen en yüksek örnek **758.624 KiB (740,84 MiB)**. oldu. Örnekleme,
süreç sona erdiğinde durur; bu nedenle gözlemlediğiniz maksimum değeri bildirin. Kartın
`/usr/bin/time -v` bu imajda RSS için sıfır döndürdü ve bu sonuç
şu `/proc` örnekleri kullanır.
[Bellek çalıştırması JSON'u](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-run.json) · [VmHWM örnekleri](../../../../../Module04/examples/frdm-imx95/results/qwen2.5-0.5b-llama-memory-kib.txt)

## B Yolu: NXP'nin paketlenmiş Danube-500M-q8 modelini kıyaslama

### Satıcı ortamını kontrol etme

NXP eIQ GenAI Flow'u ve paketlenmiş Danube-500M-q8 modelini
BSP'niz için satıcı talimatlarını kullanarak yükleyin. NXP, her iki ayar için de aynı paketlenmiş INT8 ONNX
modelini sağlar. Bağlantısı verilen herkese açık sürüm, kurulum için bir başvuru kaynağıdır.
Kaydedilen çalıştırmalardaki paket sürümü ve şifrelenmiş modelin sağlama toplamı
bilinmiyor. Bu laboratuvar için yeni bir kurulum doğrulanmadı.
[NXP kurulum kılavuzu](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/README.md#installation-of-the-demonstrator-package)

Ön kontrolleri, yüklenmiş gösterim uygulamasının dizininden çalıştırın. Şu seçenekle
yüklediyseniz `./install.sh --venv`, önce şunu çalıştırın: `source ./venv/bin/activate`.
Sistem genelindeki varsayılan kurulum için kontrolleri doğrudan çalıştırın. Şu seçeneği
kullanarak bir Python sürümü seçtiyseniz `--python`, ONNX Runtime kontrolü için
bu yorumlayıcıyı kullanın.

```bash
python3 -c 'import onnxruntime as ort; print(ort.__version__, ort.__file__, ort.get_available_providers())'
eiq_genai_flow --help
```

Katkıda bulunan, satıcı ortamında hem `CPUExecutionProvider` hem de
`NeutronExecutionProvider` bulunduğunu bildirdi. Neutron çalıştırması için
BSP tarafından sağlanan ONNX Runtime'ı kullanın ve sağlayıcıyı sunduğunu kontrol edin.
[NXP çalışma zamanı sorun giderme](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#onnx-runtime-issues)

### Aynı soruları her iki sağlayıcıyla da çalıştırma

eIQ GenAI `benchmark_questions_file` Flow'un
içinde `config.py`seçtiği soru dosyasını kontrol edin. Yüklenmiş dosya farklıysa, bu ayarı her iki çalıştırmada da sabitlenmiş dosyanın yerel bir kopyasına yönlendirin. Kaydedilen iki günlük,
soru metni ve sırası bakımından sabitlenmiş dosyayla eşleşiyordu.
soru metni ve sırası bakımından sabitlenmiş dosyayla eşleşiyordu. [Sabitlenmiş 20 soruluk küme](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/4440c4a979b251742e97b27543af5b09cbab96c9/eiq_genai_flow/src/eiq_genai_flow/benchmark/data/questions.txt)

Komutları aynı ortamda ayrı ayrı çalıştırın. `-i keyb` klavye
giriş modunu, `--output-mode text` metin çıktısını, `-m` modeli seçer ve
`-b` soru dosyasını otomatik olarak çalıştırır. `--use-neutron` ikinci çalıştırma için Neutron
sağlayıcısını ister. Geri getirim destekli üretim (RAG),
konuşmayı metne ve metni konuşmaya dönüştürme her iki çalıştırmada da kapalıdır.

Katkıda bulunanın, Neutron çalıştırması için
`--use-neutron` dahil olmak üzere her iki çalıştırmanın CLI seçeneklerini içeren bir dökümü var. Arşivlenmiş raporlar ayarları
ve seçilen sağlayıcıları doğruluyor. Aşağıdaki kabuk satırları bu ayarlardan ve NXP'nin belgelenmiş CLI söz diziminden
bir araya getirilmiş yeniden üretme örnekleridir. [NXP kıyaslama modu](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#benchmark-mode) · [NXP Neutron seçeneği](https://github.com/nxp-appcodehub/dm-eiq-genai-flow-demonstrator/blob/main/eiq_genai_flow/README.md#llm-on-cpunpu-neutron)

```bash
# CPU baseline
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b

# Neutron setting
eiq_genai_flow -i keyb --output-mode text -m danube-500M-q8 -b --use-neutron
```

Her çalıştırma bir özet JSON'u ve ayrıntılı bir günlük üretir. Günlükteki
`Actual ORT Execution Providers` alanını kontrol ederek `CPUExecutionProvider` ilk çalıştırmada
ve ikinci çalıştırmada `NeutronExecutionProvider` olduğundan emin olun. Kaydedilen çalıştırmalarda her soru için girdi ve üretilen belirteç sayıları da
eşleşiyordu. Yanıt sayıları tamamlanma durumunu ölçer.
Çıktı kalitesi değerlendirilmemiştir.

### Kaydedilen Danube sonuçları

İlk belirtece kadar geçen süre (TTFT) bir LLM isteğinin başlatılmasından ilk üretilen belirtecin alınmasına kadar geçen gecikmedir.
Satıcının üretim hızı, çıktı belirteci sayısını TTFT sonrasındaki işleme süresine böler. LLM işleme süresi, TTFT dahil tüm yanıtı
kapsar. Başlatma, sorular çalıştırılmadan önce LLM'yi hazırlama süresidir. Ortalama sistem belleği,
işletim sistemi ve diğer çalışan süreçler dahil olmak üzere tüm kartı kapsar.
işletim sistemi ve diğer çalışan süreçler dahil olmak üzere tüm kartı kapsar.
işletim sistemi ve diğer çalışan süreçler dahil olmak üzere tüm kartı kapsar.

| Ölçüt | CPU ayarı | Neutron ayarı |
| --- | ---: | ---: |
| Tamamlanan yanıtlar | 20/20 | 20/20 |
| Ortalama TTFT | 0,37 s | 0,19 s |
| Ortalama üretim hızı | 10,54 belirteç/s | 14,08 belirteç/s |
| Soru başına ortalama LLM işleme süresi | 9,37 s | 6,95 s |
| LLM başlatma süresi | 37,51 s | 221,14 s |
| Kullanılan ortalama sistem belleği (NXP'nin bildirdiği MB) | 2,269.86 | 4,118.57 |

Sonuçlar klasöründe, özgün kayıtlardan kopyalanmış beş dosya ve
türetilmiş, soru başına bir JSON bulunur. [CPU özeti](../../../../../Module04/examples/frdm-imx95/results/danube-cpu.json)
ve [Neutron özeti](../../../../../Module04/examples/frdm-imx95/results/danube-neutron.json) satıcının
JSON çıktısını korur. [Soru başına türetilen veriler](../../../../../Module04/examples/frdm-imx95/results/danube-per-question.json)
iki günlükten alınan girdi ve çıktı belirteci sayılarını, işleme süresini, üretim hızını
ve TTFT'yi sabitlenmiş soru dosyasındaki sırayla aktarır.

### Kaydedilen kanıtların kapsamı

Günlükler, kaydedilen iki çalıştırmada uygulama tarafından seçilen sağlayıcıları doğruluyor.
Karşılaştırma arşivi, tek tek operatörlerin yerleşimini, bağımsız
NPU etkinliğini ve başlangıç bellek ayırma ayrıntılarını doğrulamıyor. Sabitlenmiş sorular
ve kaydedilen ONNX Runtime derlemesi, iş yükünü ve çalışma zamanını tanımlıyor. Aynı
kurulumu birebir tekrarlamak için ayrıca satıcı paketinin revizyonu ve
şifrelenmiş modelin sağlama toplamı gerekiyor.

## Sonuçları yorumlama

- Eşleştirilmiş Danube çalıştırmalarında Neutron ayarı, daha düşük ortalama TTFT ve daha yüksek
  ortalama üretim aktarım hızı sağlarken daha uzun başlatma süresi ve daha yüksek ortalama sistem
  bellek kullanımı gösterdi. Bu gözlemler, her ayar için tek bir çalıştırmaya dayanıyor. Etkileşimli bir uygulama planlarken
  başlatma maliyetini soru başına gecikmeden ayrı değerlendirin.
- Aktarım hızı karşılaştırmalarını bu iki Danube ayarıyla sınırlı tutun. llama.cpp
  aşamalarında farklı bir model, kuantizasyon biçimi, çalışma zamanı ve iş yükü kullanılıyor.
  Danube'un sistem genelindeki ortalama bellek kullanımı ile llama.cpp'nin örneklenen süreç tepe değeri de
  farklı şeyleri ölçüyor.

## İsteğe bağlı ana makine alıştırması: Qwen'i Q4_K_M

Yukarı akış projesini temel alan bu dönüştürme örneği, Linux iş istasyonları içindir. Bu
laboratuvar çalışması için dönüştürme baştan sona çalıştırılmadı. Kaydedilen karşılaştırmada
yukarıda SHA-256 ile belirtilen, yerel olarak test edilmiş GGUF kullanılıyor. Sabitlenmiş Qwen ağırlıklarını hazırlayın,
dönüştürme bağımlılıklarını yükleyin ve derleyin `llama-quantize` kaynak kodunu temel alarak
kılavuzunu kullanarak sabitlenmiş llama.cpp kaynak kodundan. Komutları kaynak kodu
çalışma ağacından çalıştırın.
[Sabitlenmiş Qwen ağırlıkları](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct/tree/7ae557604adf67be50417f59c2c2f167def9a775) · [Sabitlenmiş llama.cpp dönüştürme kılavuzu](https://github.com/ggml-org/llama.cpp/blob/4ed88da2ea2a51edc158efe0ee2a1e452d75644d/tools/quantize/README.md)

```bash
python convert_hf_to_gguf.py /path/to/qwen-source --outtype f16 --outfile qwen-f16.gguf
./build/bin/llama-quantize qwen-f16.gguf qwen-local-q4_k_m.gguf Q4_K_M
wc -c qwen-f16.gguf qwen-local-q4_k_m.gguf
sha256sum qwen-local-q4_k_m.gguf
```

Kartınızda denerseniz yeni dosyanın kendi sağlama toplamını ve ölçümlerini kullanın.

[04. Modüle dön](../../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->