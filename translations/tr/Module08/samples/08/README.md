# Windows 11 Chat Örneği - Foundry Local

Bu Electron örneği, çalışan bir model için küçük bir masaüstü sohbet arayüzü sunar
bilgisayarınızda. Electron, web arayüzünü masaüstü uygulamasıyla birleştirir.
Model yüklemeyi, sohbet isteklerini ve arayüz ile ana uygulama süreci arasındaki
kısıtlı köprüyü keşfetmek için buradan başlayın.

Örnek, Foundry Local JavaScript SDK'sını kullanır **2.5.0**. SDK'nın isteğe bağlı
yerel HTTP hizmetini başlatır ve OpenAI uyumlu istekleri şu öğeyi kullanarak gönderir: **çözümlenmiş model
kimliğini**, katalog takma adını değil. Bulut modeli kullanmaz ve bulut anahtarı gerektirmez.

## Ön koşullar

x64 veya ARM64 donanımlı Windows 11 kullanın; en az 8 GB RAM ve 10 GB boş
depolama alanı gerekir. Daha büyük modeller daha fazla bellek gerektirir. Bağımlılıkları yüklemek
ve model indirmek için internet erişimi gerekir; yanıtlar yerel olarak oluşturulur.

npm ile [Node.js 26 LTS'yi](https://nodejs.org/en/download) yükleyin **11.21.3 veya üzeri**,
ve Git. Aşağıdaki kontrollerde Node.js 26.15.0 ve npm 11.21.3 kullanıldı. Paket
Node.js 22.12 veya üzerini destekler, ancak kullanım ömrü sona ermiş bir sürüm yerine
desteklenen bir LTS sürümünü kullanın. Electron proje bağımlılığıdır, dolayısıyla genel bir
Electron kurulumu yapmanız gerekmez.

İsteğe bağlı komut satırı katalog kontrolleri için Foundry Local'ı **2.5.0**
şu adresteki talimatları izleyerek yükleyin: [Foundry Local](https://foundrylocal.ai).
Uygulama kendi SDK yöneticisini kullanır; ayrı bir CLI sunucusu başlatmak
uygulamanın uç noktasını yapılandırmaz.

## Kurulum ve çalıştırma

Klonladığınız deponun içinde PowerShell'i açın ve örnek dizinine geçin.
Sonraki komutları bu dizinde çalıştırın; böylece örneğin manifest dosyası kullanılır.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` şu dosyada belirtilen tam bağımlılık sürümlerini yükler: `package-lock.json`.
Manifest ayrıca, npm'in yeni sürümlerinde incelenmiş Foundry Local yerel yükleme betiği onayını
da içerir. Bu örnek NSIS yükleyicileri ve taşınabilir
çalıştırılabilir dosyalar oluşturduğundan electron-builder'ın Squirrel yükleyici paketlerine ihtiyaç duymaz.
Örneğin `.npmrc` ayarlar `legacy-peer-deps=true`ve böylece npm'in kullanılmayan eş bağımlılıkları otomatik olarak yüklemesini
engeller. npm'in bu ayarı kullanması için komutları bu dizinde çalıştırın.
Komutları bu dizinde çalıştırın; böylece npm bu ayarı kullanır.

İlk başlatmada `qwen3-0.6b` indirilip yüklenir; ardından pencere açılır.
Bu işlem birkaç dakika sürebilir. Katalogdaki kullanılabilirlik donanımınıza bağlıdır
ve değişebilir; yerel bir modelin listelenmesi, herhangi bir bulut yaşam döngüsü
veya kullanım dışı bırakma politikasını garanti etmez.

Modelleri değiştirmek için **Yerel model'i** ve **Modeli yükle'yi** seçin. Bir soru yazın ve
Gönder **Mesaj'ı**. seçin. Yanıtlar oluşturma tamamlandığında görünür (bu arayüz
belirteçleri akış halinde göstermez). **Yeni konuşma** mevcut sohbet bağlamını temizler.
Modelleri değiştirmek de yeni bir konuşma başlatır.

### Bağımlılık sürümleri

Kilit dosyasında aşağıdaki test edilmiş sürümler kayıtlıdır (13 Aralık 2026 tarihinde kontrol edildi).
Electron ve OpenAI, manifestte şapka aralıkları kullanır; böylece kilit dosyasını
bilinçli olarak güncellediğinizde aynı ana sürüm içindeki güncellemelere izin verilir. `npm ci`
test edilmiş sürümleri kullanmaya devam eder.

| Paket | Test edilen sürüm | Kontrol edilen en son GA sürümü |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [OpenAI JavaScript SDK](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [Foundry Local SDK](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

En son GA sürümleri olan Electron 45.7.0 ve OpenAI 7.74.0, bu örnekle henüz
doğrulanmadı. Önizleme paketleri gerekmez. Uygulama, Node.js'in yerleşik
özelliğini `crypto.randomUUID()` ayrı bir UUID bağımlılığı yerine kullanır.

## Örneğin genel yapısı

Renderer, Electron içinde gösterilen web sayfasıdır. Node.js'e veya modele
doğrudan erişemez. Preload betiği, sayfanın model yükleme ve sohbet isteğinde bulunabilmesi için
süreçler arası iletişim ((IPC)) yöntemlerinden küçük bir küme sunar.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

SDK katalog takma adını çözümler, seçilen modeli indirip yükler ve
kendi web hizmetini başlatır. Ana süreç `model.id` öğesini OpenAI
istemcisine iletir. Model tanıtıcıları ana süreçte kalır; IPC köprüsünden yalnızca
serileştirilebilir model bilgileri geçer.

OpenAI SDK'sı hâlâ `chat.completions.create()`öğesini destekler; bu, Foundry
Local'ın `/v1/chat/completions` uç noktasıyla eşleşir. İstemciyi güncellemek, bu örneği
bir bulut API'sine geçirmeyi gerektirmez. `electron-store` artık bir ES modülü
varsayılan dışa aktarımı sunar; buna CommonJS ana sürecinden `.default` olarak erişilir.

## Geliştirme ve paketleme

Electron'ın geliştirici araçlarını açmak için geliştirme modunu kullanın. Birim testleri Node.js'in
yerleşik test çalıştırıcısını kullanır ve ayrı bir test çatısı gerektirmez.

```powershell
npm run dev
npm test
npm run test:smoke
```

Duman testi, geçici ayarlar profiliyle gerçek uygulamayı açar,
yerel SDK'yı yükler, kataloğu ve preload köprüsünü denetler ve çıkar. Test
model indirmez veya yanıt oluşturmaz; kayıtlı sohbetlerinizi de değiştirmez.
Birim testleri ayrıca gerçek bir OpenAI SDK isteğini yerel bir test
sunucusuna gönderir; bu kontrol model çıkarımını test etmez. Yapılandırılmış bir
JavaScript lint komutu yoktur.

Windows hedefleri için Windows üzerinde ve bağımlılıkları yüklediğiniz makineyle
aynı mimariyi kullanarak derleme yapın (x64 makinede x64, ARM64 makinede ARM64). SDK'nın
yükleme adımı o makine için yerel kitaplıkları hazırlar; SDK'nın
`node_modules` dizinini farklı bir mimari için yeniden kullanmayın. Varsayılan Electron simgesi kullanılır;
özel simge veya yükleyici varlıkları gerekmez. Bu örnekte Electron'ın uygulama arşivi
((ASAR)) devre dışıdır; böylece SDK'nın yerel kitaplık yolları
diskteki gerçek dosyaları gösterir.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Yükleyici çıktısı imzalanmamıştır ve bu eğitim amaçlı örnekte güncelleme
yayımlama hizmeti ya da otomatik güncelleyici bağımlılığı yoktur. Bu,
üretime hazır bir uygulama değildir.

Windows 11 x64'te temiz kurulum, 10 birim testinin tümü,/API testleri, Electron duman
testi, yerel HTTP `/v1/models` uç noktası, paketlenmemiş derleme ve hem NSIS
hem de taşınabilir paketleme başarılı oldu. Aşağıda açıklanan derleme aracı bağımlılık
güncellemesinin ardından temiz kurulum, birim/API testleri, duman testi, paketlenmemiş
derleme ve hem NSIS hem de taşınabilir paketleme yeniden başarılı oldu. Paketlenmemiş derleme,
güncelleme öncesindeki dosyaların aynısını içeriyordu. Model indirme ve sohbet
çıkarımı, oluşturulan yürütülebilir dosyanın kurulumu ve ARM64 üzerinde çalışma
doğrulanmadı.

### Derleme aracı bağımlılığı geçersiz kılmaları

En son kararlı sürüm olan electron-builder 26.18.1, bilinen güvenlik uyarıları bulunan
`tar`, `glob` ve `minimatch` sürümlerine bağımlıdır. Bu paketler yalnızca
çalışan uygulamada değil, derleme araçlarında kullanılır. Şu `overrides` alan
içinde `package.json` derleyiciyi, electron-builder'ın bir sonraki ana sürümünde zaten kullandığı daha yeni
sürümlere geçirir:

| Geçersiz kılma | Etkisi |
| --- | --- |
| `@electron/asar` `^4.3.4` | Şunu değiştirir: `glob` 7'yi şuna `glob` 14.0.6 veya üzeri |
| `@electron/universal` `^3.0.6` | ASAR 4'ü kullanır; yalnızca macOS evrensel derlemelerinde gerekir |
| `minimatch` `^11.0.8` için `app-builder-lib` | Derleyicinin `minimatch` 10 |
| `tar` `^8.0.2` öğesini değiştirir: `app-builder-lib` | Derleyici, indirilen derleme araçlarını `tar` |

ile çıkarır. `node-gyp` girdisi, `node-gyp` öğesini `tar` 7'de tutar. node-gyp 12.4.0,
`@electron/rebuild` 4.2.1'in kullandığı sürüm olduğundan, `tar` 8.
node-gyp 13.2.0, `tar` 8 desteği ekler. Bu sürüm kullanılabilir olduğunda bir
`node-gyp` `^13.2.0` geçersiz kılma ekleyin, `tar` 7 girdisini kaldırın ve
`engines.node` aralığını node-gyp 13 ile eşleşecek şekilde yükseltin. (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Bu örnek önceden derlenmiş yerel kitaplıkları kullanır; bu nedenle paketleme sırasında node-gyp çalıştırılmaz.

Bağımlılıklardaki güvenlik uyarılarını denetlemek için `npm audit` komutunu çalıştırın. 13 Aralık 2026'da tam
denetim şu sonucu bildirdi: **1 yüksek önem dereceli** bulgu: `tar` yalnızca `node-gyp`
aracılığıyla kullanılan 7.5.24 `@electron/rebuild`. `npm audit --omit=dev` şunu bildirdi: **sıfır**. komutunu dikkatsizce
çalıştırmayın `npm audit fix --force` : test edilmiş araç zincirini değiştirebilir.

## Sorun giderme ve veri depolama

Başlatma başarısız olursa uygulama bir hata iletişim kutusu gösterir. İletiyi,
kullanılabilir disk alanını, ilk indirme için ağ erişimini ve model
kataloğunu kontrol edin. Kullanılabilir takma adları şu komutla inceleyebilirsiniz: `foundry model list` isteğe bağlı
CLI yüklüyse. Varsayılan takma ad kullanılamıyorsa, ilk başlatmadan önce
`model` varsayılanı `electron.js` dosyasında güncelleyin.

Ayarlar ve konuşma geçmişi, `electron-store` tarafından Electron'ın
kullanıcı başına uygulama verileri dizininde saklanır. Bu depolama **şifrelenmez**. Uygulamayı kapatmak,
mevcut modelin belleğini boşaltır ve SDK yöneticisini kullanımdan kaldırır.
Bu eğitim amaçlı örneğe hassas bilgiler girmeyin.

Eski bir sürümü zaten başlattıysanız, kaynak koddaki varsayılanı değiştirmek kayıtlı
model seçimini değiştirmez. Uygulama kapalıyken yedek alın ve ayarları
sıfırlamak için `config.json` dosyasını `Foundry Local Chat` veya
`foundry-local-chat-windows11` altındaki `%APPDATA%` klasörden kaldırın; ayarlar
ve geçmiş sıfırlanır. Klasörün tam adı, Electron'ın nasıl başlatıldığına bağlıdır.

Bulut hizmetine geçiş, konuşma dışa aktarma, Mica efektleri, otomatik güncellemeler ve
uçtan uca testler bu örnekte uygulanmamış veya yapılandırılmamıştır. Örneğin
İçerik Güvenliği İlkesi, renderer'ın ağ bağlantılarını engeller; model istekleri
yalnızca ana süreç tarafından yapılır.

## Öğrenmeye devam edin

Çok etmenli düzenleme için [09 numaralı örneği](../09/README.md) inceleyin veya araç entegrasyonu için
[10 numaralı örneğe](../10/README.md) bakın. SDK API'leri için şu kaynağa göz atın:
[Foundry Local JavaScript SDK v2 belgeleri](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->