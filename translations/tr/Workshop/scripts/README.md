# Atölye Betikleri

Bu dizin, Atölye materyallerinde kaliteyi ve tutarlılığı korumak için kullanılan otomasyon ve destek betiklerini içerir.

## İçindekiler

| Dosya | Amaç |
|------|---------|
| `lint_markdown_cli.py` | Kullanımdan kaldırılmış Foundry Local CLI komut kalıplarını engellemek için Markdown kod çitlerini tarar. |
| `export_benchmark_markdown.py` | Çok modelli gecikme karşılaştırmasını çalıştırır ve Markdown + JSON raporları oluşturur. |

## 1. Markdown CLI Kalıp Denetleyicisi

`lint_markdown_cli.py` çeviri dışındaki tüm `.md` dosyaları, izin verilmeyen Foundry Local CLI kalıpları açısından tarar **çit içine alınmış kod bloklarında** (``` ... ```). Bilgilendirici düzyazıda, geçmiş bağlamı açıklamak için kullanımdan kaldırılmış komutlardan yine de söz edilebilir.

### Kullanımdan Kaldırılmış Kalıplar (Kod Çitlerinin İçinde Engellenir)

Denetleyici, kullanımdan kaldırılmış CLI kalıplarını engeller. Bunun yerine modern alternatifleri kullanın.

### Gerekli Değişiklikler
| Kullanımdan Kaldırılmış | Yerine Kullanılacak |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `foundry model list` | `foundry model list` |
| `foundry cache list` | `foundry cache list` |
| `foundry model stats` | Karşılaştırma betiği + sistem araçları (`Task Manager`, `nvidia-smi`) |
| `foundry model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `foundry model list` | `foundry model list` |

### Çıkış Kodları
| Kod | Anlamı |
|------|---------|
| 0 | İhlal saptanmadı |
| 1 | Bir veya daha fazla kullanımdan kaldırılmış kalıp bulundu |

### Yerel Olarak Çalıştırma
Depo kök dizininden (önerilir):

Windows (PowerShell):
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

macOS / Linux:
```bash
python Workshop/scripts/lint_markdown_cli.py --verbose
```

### Ön İşleme Kancası (İsteğe bağlı)
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```
Bu, kullanımdan kaldırılmış kalıplar ekleyen commit'leri engeller.

### CI Entegrasyonu
Bir GitHub Actions iş akışı (`.github/workflows/markdown-cli-lint.yml`) her push ve pull request'te denetleyiciyi çalıştırır `main` ve `Reactor` dallarına. Birleştirme öncesinde başarısız işler düzeltilmelidir.

### Yeni Kullanımdan Kaldırılmış Kalıplar Ekleme
1. Açın `lint_markdown_cli.py`.
2. Bir demet ekleyin `(regex, suggestion)` ... listesine. Ham bir dize kullanın ve uygun yerlerde `DEPRECATED` kelime sınırlarını ekleyin. `\b` Algılandığını doğrulamak için denetleyiciyi yerel olarak çalıştırın.
3. Commit edip push edin; CI yeni kuralı uygular.
4. Örnek ekleme:

Örnek ekleme:
```python
DEPRECATED.append((r"\\bfoundry\\s+experimental\\s+foo\\b", "Remove experimental foo usage"))
```

### Açıklayıcı Sözlerin Kullanılmasına İzin Verme
Yalnızca çit içine alınmış kod blokları denetlendiğinden, anlatı metninde kullanımdan kaldırılmış komutları güvenle açıklayabilirsiniz. Eğer *mutlaka* karşılaştırma amacıyla bunları bir çit içinde göstermeniz gerekiyorsa, üçlü ters tırnak içermeyen **bir kod bloğu ekleyin** ör. girintili veya alıntı biçiminde (ya da sözde kod biçiminde yeniden yazın.) ya da sözde kod biçiminde yeniden yazın.

### Belirli Dosyaları Atlamak (İleri Düzey)
Gerekirse eski örnekleri depo dışındaki ayrı bir dosyaya koyun veya taslak hazırlarken farklı bir uzantıyla yeniden adlandırın. Çevrilmiş kopyaların kasıtlı olarak atlanması otomatik yapılır (şu dizeleri içeren yollar: `translations`).

### Sorun Giderme
| Sorun | Neden | Çözüm |
|-------|-------|-----------|
| Denetleyici, güncellediğiniz bir satırı işaretliyor | Düzenli ifade çok geniş kapsamlı | Ek bir kelime sınırı (`\b`) veya sabitleyiciyle kalıbı daraltın |
| CI başarısız oluyor, ancak yerel çalıştırma başarılı | Farklı Python sürümü veya commit edilmemiş değişiklikler | Yerel olarak yeniden çalıştırın, çalışma ağacının temiz olduğundan emin olun ve iş akışındaki Python sürümünü kontrol edin (3.11) |
| Geçici olarak atlamak gerekiyor | Acil düzeltme | Düzeltmeyi hemen uygulayın; geçici bir dal kullanmayı ve ardından bir PR açmayı değerlendirin (atlama anahtarları eklemekten kaçının) |

### Gerekçe
Belgeleri şu sürümle uyumlu tutmak *güncel* kararlı CLI arayüzü, atölyedeki aksaklıkları ve öğrenenlerin kafasının karışmasını önler; ayrıca performans ölçümünü değişken CLI alt komutları yerine bakımı yapılan Python betiklerinde merkezileştirir.

---
Atölye kalite araç zincirinin bir parçası olarak bakımı yapılır. İyileştirmeler için (ör. otomatik düzeltme önerileri veya HTML raporu oluşturma), bir sorun bildirin veya PR gönderin.

## 2. Örnek Doğrulama Betiği

`validate_samples.py` Tüm Python örnek dosyalarını sözdizimi, içe aktarmalar ve en iyi uygulamalara uygunluk açısından doğrular.

### Kullanım
```bash
# Validate all samples
python scripts/validate_samples.py

# Validate specific session
python scripts/validate_samples.py --session 01

# Verbose mode (includes best practice warnings)
python scripts/validate_samples.py --verbose

# Summary only
python scripts/validate_samples.py --summary
```

### Denetlenenler
- ✅ Python sözdizimi geçerliliği
- ✅ Gerekli içe aktarmaların bulunması
- ✅ Hata işleme uygulaması (ayrıntılı mod)
- ✅ Tür ipuçlarının kullanımı (ayrıntılı mod)
- ✅ İşlev dokümantasyon dizeleri (ayrıntılı mod)
- ✅ SDK referans bağlantıları (ayrıntılı mod)

### Ortam Değişkenleri
- `SKIP_IMPORT_CHECK=1` - İçe aktarma doğrulamasını atla
- `SKIP_SYNTAX_CHECK=1` - Sözdizimi doğrulamasını atla

### Çıkış Kodları
- `0` - Tüm örnekler doğrulamadan geçti
- `1` - Bir veya daha fazla örnek başarısız oldu

## 3. Örnek Test Çalıştırıcısı

`test_samples.py` Hatasız çalıştıklarını doğrulamak için tüm örneklerde duman testleri çalıştırır.

### Kullanım
```bash
# Test all samples
python scripts/test_samples.py

# Test specific session
python scripts/test_samples.py --session 01

# Quick mode (shorter timeouts)
python scripts/test_samples.py --quick

# Verbose mode (show output)
python scripts/test_samples.py --verbose
```

### Ön Koşullar
- Foundry Local hizmeti çalışıyor: `foundry server start`
- Modeller yüklü: `foundry run phi-4-mini`
- Bağımlılıklar yüklü: `pip install -r requirements.txt`

### Test Edilenler
- ✅ Örnek, çalışma zamanı hataları olmadan çalıştırılabilir
- ✅ Gerekli çıktı oluşturulur
- ✅ Başarısızlık durumunda uygun hata işleme
- ✅ Performans (çalıştırma süresi)

### Ortam Değişkenleri
- `FOUNDRY_LOCAL_ALIAS=phi-4-mini` - Test için kullanılacak model
- `TEST_TIMEOUT=30` - Örnek başına saniye cinsinden zaman aşımı

### Beklenen Başarısızlıklar
İsteğe bağlı bağımlılıklar yüklü değilse bazı testler başarısız olabilir (ör. `ragas`, `sentence-transformers`). Şu komutla yükleyin:
```bash
pip install sentence-transformers ragas==0.4.4 datasets
```

### Çıkış Kodları
- `0` - Tüm testler başarılı
- `1` - Bir veya daha fazla test başarısız oldu

## 4. Karşılaştırma Markdown Dışa Aktarıcısı

Betik: `export_benchmark_markdown.py`

Bir dizi model için yeniden üretilebilir bir performans tablosu oluşturur.

### Kullanım
```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

### Çıktılar
| Dosya | Açıklama |
|------|-------------|
| `benchmark_report.md` | Markdown tablosu (ort., p95, belirteçler/sn., isteğe bağlı ilk belirteç) |
| `benchmark_report.json` | Karşılaştırma ve geçmiş için ham ölçüm dizisi |

### Seçenekler
| Seçenek | Açıklama | Varsayılan |
|------|-------------|---------|
| `--models` | Virgülle ayrılmış model takma adları | (gerekli) |
| `--prompt` | Her turda kullanılan istem | (gerekli) |
| `--rounds` | Model başına tur sayısı | 3 |
| `--output` | Markdown çıktı dosyası | `benchmark_report.md` |
| `--json` | JSON çıktı dosyası | `benchmark_report.json` |
| `--fail-on-empty` | Tüm karşılaştırmalar başarısız olursa sıfır olmayan çıkış kodu | kapalı |

Ortam değişkeni `BENCH_STREAM=1` ilk belirteç gecikmesi ölçümünü ekler.

### Notlar
- Tutarlı model başlatma ve önbelleğe alma için şunu yeniden kullanır: `workshop_utils` tutarlı model başlatma ve önbelleğe alma için.
- Farklı bir çalışma dizininden çalıştırılırsa betik, dosyanın konumunu bulmak için yedek yolları dener `workshop_utils`.
- GPU karşılaştırması için: bir kez çalıştırın, CLI yapılandırmasıyla hızlandırmayı etkinleştirin, yeniden çalıştırın ve JSON dosyalarını karşılaştırın.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->