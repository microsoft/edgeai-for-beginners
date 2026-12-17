# Open WebUI + Foundry Local Entegrasyon Kılavuzu

Bu kılavuz, yerel yapay zekâ modellerinizle çalışan profesyonel, ChatGPT benzeri bir arayüz için Open WebUI'yi Microsoft Foundry Local'a nasıl bağlayacağınızı gösterir.

## Genel Bakış

Open WebUI, OpenAI uyumlu herhangi bir API'ye bağlanabilen modern ve kullanıcı dostu bir sohbet arayüzü sunar. Foundry Local'a bağladığınızda şunları elde edersiniz:

- **Profesyonel Arayüz**: Modern tasarıma sahip, ChatGPT benzeri arayüz
- **Yerel Gizlilik**: Tüm işlemler cihazınızda gerçekleşir
- **Model Değiştirme**: Farklı yerel modeller arasında kolayca geçiş yapın
- **Konuşma Geçmişi**: Kalıcı sohbet geçmişi ve bağlam
- **Dosya Yüklemeleri**: Belge analizi ve dosya işleme özellikleri
- **Özel Kişilikler**: Sistem istemleri ve rol özelleştirmesi

## Ön Koşullar

### Gerekli Yazılımlar

```cmd
# Verify Foundry Local installation
foundry --version

# Verify Docker installation
docker --version

# Start Foundry Local service
foundry server start
```

### Bir Model Yükleyin

```cmd
# List available models
foundry model ls

# Load your preferred model
foundry run qwen3-0.6b

# Verify model is running
foundry model ls
```

## Hızlı Kurulum (Önerilen)

### 1. Adım: Open WebUI'yi Docker ile çalıştırın

```cmd
# Pull the latest Open WebUI image
docker pull ghcr.io/open-webui/open-webui:main

# Run Open WebUI connected to Foundry Local
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  -v open-webui-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

**Windows PowerShell:**
```powershell
docker run -d `
  --name open-webui `
  -p 3000:8080 `
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 `
  -e OPENAI_API_KEY=foundry-local-key `
  -v open-webui-data:/app/backend/data `
  ghcr.io/open-webui/open-webui:main
```

### 2. Adım: İlk Kurulum

1. **Tarayıcıyı Açın**: Şu adrese gidin: `http://localhost:3000`
2. **Hesap Oluşturun**: Yönetici kullanıcısını oluşturun (ilk kullanıcı yönetici olur)
3. **Bağlantıyı Doğrulayın**: Modeller açılır listesinde otomatik olarak görünmelidir

### 3. Adım: Bağlantıyı Test Edin

1. Açılır listeden modelinizi seçin (ör. "qwen3-0.6b")
2. Bir deneme mesajı yazın: "Merhaba! Kendini tanıtabilir misin?"
3. Yerel modelinizden akış hâlinde bir yanıt görmelisiniz

## Gelişmiş Yapılandırma

### Ortam Değişkenleri

| Değişken | Amaç | Varsayılan | Örnek |
|----------|---------|---------|----------|
| `OPENAI_API_BASE_URL` | Foundry Local uç noktası | - | `http://host.docker.internal:<port>/v1` |
| `OPENAI_API_KEY` | API anahtarı (gerekli ancak yerel olarak kullanılmıyor) | - | `foundry-local-key` |
| `WEBUI_SECRET_KEY` | Oturum şifreleme anahtarı | otomatik oluşturulur | `your-secret-key` |
| `ENABLE_SIGNUP` | Yeni kullanıcı kaydına izin ver | `True` | `False` |

### Elle Yapılandırma (Alternatif)

Ortam değişkenleri çalışmıyorsa elle yapılandırın:

1. **Ayarları Açın**: Ayarlar'a tıklayın (dişli simgesi)
2. **Bağlantılar'a gidin**: Ayarlar → Bağlantılar → OpenAI
3. **API Ayrıntılarını Ayarlayın**:
   - API Temel URL'si: `http://host.docker.internal:<port>/v1`
   - API Anahtarı: `foundry-local-key` (herhangi bir değer kullanılabilir)
4. **Kaydedin ve Test Edin**: "Kaydet"e tıklayın, ardından bir modelle test edin

### Kalıcı Veri Depolama

Konuşmaları ve ayarları kalıcı hâle getirmek için:

```cmd
# Windows - Create data directory
mkdir %USERPROFILE%\openwebui-data

# Run with persistent storage
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  -v "%USERPROFILE%\openwebui-data:/app/backend/data" \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

## Sorun Giderme

### Bağlantı Sorunları

**Sorun**: "Bağlantı reddedildi

**Çözümler**:
```cmd
# 1. Verify Foundry Local is running
foundry server status
foundry model ls

# 2. Test API endpoint directly
curl http://localhost:<port>/v1/models

# 3. Check Docker container logs
docker logs open-webui

# 4. Restart Open WebUI container
docker restart open-webui
```

### Model Görünmüyor

**Sorun**: Open WebUI, açılır listede model göstermiyor

**Hata Ayıklama Adımları**:
```cmd
# Check if model is loaded in Foundry Local
foundry model ls

# Test API response
curl -X GET http://localhost:<port>/v1/models \
  -H "Content-Type: application/json"

# Use the endpoint and port shown by `foundry server status`.
```

**Düzeltme**: Modelin doğru şekilde yüklendiğinden emin olun:
```cmd
# Restart the local server and load the model again
foundry server stop
foundry server start
foundry run qwen3-0.6b

# Wait for model to fully load, then refresh Open WebUI
```

### Docker Ağ Sorunları

**Sorun**: `host.docker.internal` çözümlenmiyor

**Windows Çözümü**:
```cmd
# Use localhost alternative (may need admin privileges)
docker run -d \
  --name open-webui \
  -p 3000:8080 \
  --add-host=host.docker.internal:host-gateway \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-key \
  ghcr.io/open-webui/open-webui:main
```

**Alternatif**: Makinenizin IP adresini bulun:
```cmd
ipconfig | findstr IPv4
# Use your actual IP instead of host.docker.internal
# Example: http://<host>:<port>/v1; use the endpoint shown by `foundry server status`.
```

### Performans Sorunları

**Yavaş Yanıtlar**:
1. Modelin GPU hızlandırmasını kullandığını kontrol edin: `foundry model ls`
2. Yeterli sistem kaynağı bulunduğunu doğrulayın (RAM/GPU belleği)
3. Test için daha küçük bir model kullanmayı düşünün

**Bellek Sorunları**:
```cmd
# Check Docker container memory usage
docker stats open-webui

# Restart Docker if needed
docker restart open-webui
```

## Kullanım Kılavuzu

### Temel Sohbet

1. **Model Seçin**: Açılır listeden seçin (Foundry Local modellerini gösterir)
2. **Mesaj Yazın**: Alttaki metin giriş alanını kullanın
3. **Gönderin**: Enter tuşuna basın veya Gönder düğmesine tıklayın
4. **Yanıtı Görüntüleyin**: Akış hâlindeki yanıtı gerçek zamanlı görün

### Gelişmiş Özellikler

**Dosya Yükleme**:
1. Ataş simgesine tıklayın
2. Belge yükleyin (PDF, TXT vb.)
3. İçerikle ilgili sorular sorun
4. Model belgeyi analiz edip buna göre yanıt verir

**Özel Sistem İstemleri**:
1. Ayarlar → Kişiselleştirme
2. Özel sistem istemi ayarlayın
3. Tutarlı bir yapay zekâ kişiliği/davranışı oluşturur

**Konuşma Yönetimi**:
- **Yeni Sohbet**: Yeni bir konuşma başlatmak için "+" simgesine tıklayın
- **Sohbet Geçmişi**: Kenar çubuğundan önceki konuşmalara erişin
- **Dışa Aktar**: Sohbet geçmişini metin olarak indirin/JSON

**Model Karşılaştırması**:
1. Aynı Open WebUI'yi birden fazla tarayıcı sekmesinde açın
2. Her sekmede farklı modeller seçin
3. Aynı istemlere verilen yanıtları karşılaştırın

### Entegrasyon Modelleri

**Geliştirme İş Akışı**:
```cmd
# Terminal 1: Start Foundry Local with development model
foundry run qwen3-0.6b

# Terminal 2: Start Open WebUI for testing
docker run --rm -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=dev-key \
  ghcr.io/open-webui/open-webui:main

# Terminal 3: Test API directly for debugging
curl -X POST http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model":"qwen3-0.6b","messages":[{"role":"user","content":"test"}]}'
```

## Üretim Ortamına Dağıtım

### Güvenli Kurulum

```cmd
# Generate secure secret key
openssl rand -base64 32

# Production deployment with security
docker run -d \
  --name open-webui-prod \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-local-prod \
  -e WEBUI_SECRET_KEY=your-secure-key-here \
  -e ENABLE_SIGNUP=False \
  -v /path/to/secure/storage:/app/backend/data \
  --restart unless-stopped \
  ghcr.io/open-webui/open-webui:main
```

### Çok Kullanıcılı Kurulum

```cmd
# Allow controlled user registration
docker run -d \
  --name open-webui-team \
  -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:<port>/v1 \
  -e OPENAI_API_KEY=foundry-team \
  -e ENABLE_SIGNUP=True \
  -e WEBUI_SECRET_KEY=team-secret-key \
  -v team-data:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

### İzleme ve Günlük Kaydı

```cmd
# View real-time logs
docker logs -f open-webui

# Monitor container resources
docker stats open-webui

# Check container health
docker inspect open-webui | grep -i health
```

## Temizleme

```cmd
# Stop Open WebUI
docker stop open-webui

# Remove container
docker rm open-webui

# Remove data volume (WARNING: deletes all chats)
docker volume rm open-webui-data

# Remove image
docker rmi ghcr.io/open-webui/open-webui:main
```

## Sonraki Adımlar

### Geliştirme Fikirleri

1. **Özel Modeller**: Kendi ince ayar yapılmış modellerinizi Foundry Local'a ekleyin
2. **API Entegrasyonu**: Open WebUI işlevleri aracılığıyla harici API'lere bağlanın
3. **Belge İşleme**: Gelişmiş RAG işlem hatları kurun
4. **Çok Modlu**: Görüntü analizi için görme modellerini yapılandırın

### Ölçeklendirme Konuları

- **Yük Dengeleme**: Ters proxy arkasında birden fazla Foundry Local örneği
- **Model Yönlendirme**: Farklı kullanım senaryoları için farklı modeller
- **Kaynak Yönetimi**: Eşzamanlı kullanıcılar için GPU belleği optimizasyonu
- **Yedekleme Stratejisi**: Konuşma verilerinin ve yapılandırmaların düzenli yedeklenmesi

## Kaynaklar

- [Open WebUI Belgeleri](https://docs.openwebui.com/)
- [Open WebUI GitHub Deposu](https://github.com/open-webui/open-webui)
- [Foundry Local Belgeleri](https://learn.microsoft.com/azure/ai-foundry/foundry-local/)
- [Docker Kurulum Kılavuzu](https://docs.docker.com/get-docker/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->