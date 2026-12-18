# Atölye Not Defterleri - Hızlı Başlangıç Kılavuzu

## İçindekiler

- [Ön koşullar](#prerequisites)
- [İlk Kurulum](#initial-setup)
- [Oturum 04: Modelleri Karşılaştırma](#session-04-model-comparison)
- [Oturum 05: Çoklu Aracı Orkestratörü](#session-05-multi-agent-orchestrator)
- [Oturum 06: Niyete Dayalı Model Yönlendirme](#session-06-intent-based-model-routing)
- [Ortam Değişkenleri](#environment-variables)
- [Sık Kullanılan Komutlar](#common-commands)

---

## Ön koşullar

### 1. Foundry Local'ı Yükleme

**Windows:**
```bash
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Yüklemeyi Doğrulama:**
```bash
foundry --version
```

### 2. Python Bağımlılıklarını Yükleme

```bash
cd Workshop
pip install -r requirements.txt
```

Ya da tek tek yükleyin:
```bash
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0" numpy requests
```

---

## İlk Kurulum

### Foundry Local Hizmetini Başlatma

**Herhangi bir not defterini çalıştırmadan önce gereklidir:**

```bash
# Start the service
foundry server start

# Verify it's running
foundry server status
```

Beklenen çıktı:
```
✅ Service started successfully
Endpoint: http://localhost:<port>
```

### Modelleri İndirme ve Yükleme

Not defterleri varsayılan olarak şu modelleri kullanır:

```bash
# Download models (first time only - may take several minutes)
foundry model download phi-4-mini
foundry model download qwen2.5-1.5b
foundry model download phi-3.5-mini
foundry model download qwen2.5-0.5b

# Load models into memory
foundry run phi-4-mini
foundry run qwen2.5-1.5b
foundry run phi-3.5-mini
```

### Kurulumu Doğrulama

```bash
# List loaded models
foundry model list

# Check service health
curl http://localhost:<port>/v1/models
```

---

## Oturum 04: Modelleri Karşılaştırma

### Amaç
Küçük Dil Modellerinin performansını karşılaştırma (SLM) ve Büyük Dil Modellerinin (LLM).

### Hızlı Kurulum

```bash
# Start service (if not already running)
foundry server start

# Load required models
foundry run phi-4-mini
foundry run qwen2.5-1.5b
```

### Not Defterini Çalıştırma

1. **Açın** `session04_model_compare.ipynb` VS Code veya Jupyter'da
2. **Çekirdeği yeniden başlatın** (Kernel → Restart Kernel)
3. **Tüm hücreleri çalıştırın** sırayla

### Temel Yapılandırma

**Varsayılan Modeller:**
- **SLM:** `phi-4-mini` (~4 GB RAM, daha hızlı)
- **LLM:** `qwen2.5-1.5b` (~3 GB RAM, bellek için optimize edilmiş)

**Ortam Değişkenleri (isteğe bağlı):**
```python
import os
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'
```

### Beklenen Çıktı

```
================================================================================
COMPARISON SUMMARY
================================================================================
Alias                Latency(s)      Tokens     Route
--------------------------------------------------------------------------------
phi-4-mini           1.234           150        chat.completions
qwen2.5-1.5b           2.456           180        chat.completions
================================================================================

💡 SLM is 1.99x faster than LLM for this prompt
```

### Özelleştirme

**Farklı modeller kullanma:**
```python
os.environ['SLM_ALIAS'] = 'phi-3.5-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'
```

**Özel istem:**
```python
os.environ['COMPARE_PROMPT'] = 'Explain quantum computing in simple terms'
```

### Doğrulama Kontrol Listesi

- [ ] 12. hücrede doğru modeller görünüyor (phi-4-mini, qwen2.5-1.5b)
- [ ] 12. hücrede doğru uç nokta görünüyor (bağlantı noktası <port>)
- [ ] 16. hücre tanılama denetimini geçiyor (✅ Hizmet çalışıyor)
- [ ] 20. hücre uçuş öncesi denetimini geçiyor (her iki model de hazır)
- [ ] 22. hücrede karşılaştırma gecikme değerleriyle tamamlanıyor
- [ ] 24. hücre doğrulaması 🎉 TÜM DENETİMLER BAŞARILI gösteriyor!

### Tahmini Süre
- **İlk çalıştırma:** 5-10 dakika (model indirmeleri dahil)
- **Sonraki çalıştırmalar:** 1-2 dakika

---

## Oturum 05: Çoklu Aracı Orkestratörü

### Amaç
Foundry Local SDK kullanarak çoklu aracı iş birliğini gösterir; aracılar birlikte çalışarak iyileştirilmiş çıktılar üretir.

### Hızlı Kurulum

```bash
# Start service
foundry server start

# Load models
foundry run phi-4-mini  # Primary model
foundry run qwen2.5-7b  # Optional: higher quality editor
```

### Not Defterini Çalıştırma

1. **Açın** `session05_agents_orchestrator.ipynb`
2. **Çekirdeği yeniden başlatın**
3. **Tüm hücreleri çalıştırın** sırayla

### Temel Yapılandırma

**Varsayılan Kurulum (Her İki Aracı İçin Aynı Model):**
```python
PRIMARY_ALIAS = 'phi-4-mini'
EDITOR_ALIAS = 'phi-4-mini'  # Uses same model
```

**Gelişmiş Kurulum (Farklı Modeller):**
```python
import os
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'     # Fast for research
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'      # High quality for editing
```

### Mimari

```
User Question
    ↓
Researcher Agent (phi-4-mini)
  → Gathers bullet points
    ↓
Editor Agent (phi-4-mini or qwen2.5-7b)
  → Refines into executive summary
    ↓
Final Output
```

### Beklenen Çıktı

```
================================================================================
[Pipeline] Question: Explain why edge AI matters for compliance.
================================================================================

[Stage 1: Research]
Output: • Edge AI processes data locally, reducing transmission...

[Stage 2: Editorial Refinement]
Output: Executive Summary: Edge AI enhances compliance by keeping data...

[FINAL OUTPUT]
Executive Summary: Edge AI enhances compliance by keeping sensitive data
on-premises and reduces latency through local processing.

[METADATA]
Models used: {'researcher': 'phi-4-mini', 'editor': 'phi-4-mini'}
```

### Genişletmeler

**Daha fazla aracı ekleme:**
```python
critic = Agent(
    name='Critic',
    system='Review content for accuracy',
    client=client,
    model_id=model_id
)
```

**Toplu test:**
```python
test_questions = [
    "What are benefits of local AI?",
    "How does RAG improve accuracy?",
]

for q in test_questions:
    result = pipeline(q, verbose=False)
    print(result['final'])
```

### Tahmini Süre
- **İlk çalıştırma:** 3-5 dakika
- **Sonraki çalıştırmalar:** soru başına 1-2 dakika

---

## Oturum 06: Niyete Dayalı Model Yönlendirme

### Amaç
Algılanan niyete göre istemleri uzmanlaşmış modellere akıllıca yönlendirme.

### Hızlı Kurulum

```bash
# Start service
foundry server start

# Load all routing models (CPU variants recommended)
foundry run qwen3-0.6b
foundry run phi-4-mini
foundry run phi-3.5-mini
```

**Not:** Oturum 06, en yüksek uyumluluk için varsayılan olarak CPU modellerini kullanır.

### Not Defterini Çalıştırma

1. **Açın** `session06_models_router.ipynb`
2. **Çekirdeği yeniden başlatın**
3. **Tüm hücreleri çalıştırın** sırayla

### Temel Yapılandırma

**Varsayılan Katalog (CPU Modelleri):**
```python
CATALOG = {
    'qwen3-0.6b': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

**Alternatif (GPU Modelleri):**
```python
# Uncomment GPU catalog in Cell #6 if you have sufficient VRAM (8GB+)
CATALOG = {
    'phi-4-mini': {'capabilities':['general','summarize'],'priority':2},
    'qwen2.5-0.5b': {'capabilities':['classification','fast'],'priority':1},
    'phi-3.5-mini': {'capabilities':['code','refactor'],'priority':3},
}
```

### Niyet Algılama

Yönlendirici, niyeti algılamak için regex kalıpları kullanır:

| Niyet | Kalıp Örnekleri | Yönlendirilen Model |
|--------|-----------------|-----------|
| `code` | "refactor", "implement function" | phi-3.5-mini |
| `classification` | "categorize", "classify this" | qwen2.5-0.5b |
| `summarize` | "summarize", "tl;dr" | qwen3-0.6b |
| `general` | Diğer her şey | qwen3-0.6b |

### Beklenen Çıktı

```
✓ Using CPU-optimized models (default configuration)
  Models: qwen3-0.6b, qwen2.5-0.5b, phi-3.5-mini

Routing prompts to specialized models...
============================================================

Prompt: Refactor this Python function for readability
  Intent: code           | Model: phi-3.5-mini
  Output: Here's a refactored version...
  Tokens: 156

Prompt: Categorize this email as urgent or normal
  Intent: classification | Model: qwen2.5-0.5b
  Output: Category: Normal
  Tokens: 45

✓ Success! All prompts routed correctly.
```

### Özelleştirme

**Özel niyet ekleme:**
```python
import re

# Add to RULES
RULES.append((re.compile('translate|翻译', re.I), 'translation'))

# Add capability to catalog
CATALOG['qwen3-0.6b']['capabilities'].append('translation')
```

**Belirteç takibini etkinleştirme:**
```python
import os
os.environ['SHOW_USAGE'] = '1'
```

### GPU Modellerine Geçiş

8 GB veya üzeri VRAM'iniz varsa:

1. içinde **Hücre #6**, CPU kataloğunu yorum satırına alın
2. GPU kataloğunun yorumunu kaldırın
3. GPU modellerini yükleyin:
   ```bash
   foundry run phi-4-mini
   foundry run qwen2.5-0.5b
   foundry run phi-3.5-mini
   ```
4. Çekirdeği yeniden başlatın ve not defterini yeniden çalıştırın

### Tahmini Süre
- **İlk çalıştırma:** 5-10 dakika (model yükleme)
- **Sonraki çalıştırmalar:** test başına 30-60 saniye

---

## Ortam Değişkenleri

### Genel Yapılandırma

Jupyter'ı başlatmadan önce ayarlayın/VS Code:

**Windows (Komut İstemi):**
```cmd
set FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
set SHOW_USAGE=1
set RETRY_ON_FAIL=1
```

**Windows (PowerShell):**
```powershell
$env:FOUNDRY_LOCAL_ENDPOINT="http://localhost:<port>/v1"
$env:SHOW_USAGE="1"
$env:RETRY_ON_FAIL="1"
```

**macOS/Linux:**
```bash
export FOUNDRY_LOCAL_ENDPOINT=http://localhost:<port>/v1
export SHOW_USAGE=1
export RETRY_ON_FAIL=1
```

### Not Defteri İçi Yapılandırma

Herhangi bir not defterinin başlangıcında ayarlayın:

```python
import os

# Foundry Local configuration
os.environ['FOUNDRY_LOCAL_ENDPOINT'] = 'http://localhost:<port>/v1'

# Model selection
os.environ['SLM_ALIAS'] = 'phi-4-mini'
os.environ['LLM_ALIAS'] = 'qwen2.5-1.5b'

# Agent models
os.environ['AGENT_MODEL_PRIMARY'] = 'phi-4-mini'
os.environ['AGENT_MODEL_EDITOR'] = 'qwen2.5-7b'

# Debugging
os.environ['SHOW_USAGE'] = '1'       # Show token usage
os.environ['RETRY_ON_FAIL'] = '1'    # Enable retries
os.environ['RETRY_BACKOFF'] = '2.0'  # Retry delay
```

---

## Sık Kullanılan Komutlar

### Hizmet Yönetimi

```bash
# Start service
foundry server start

# Check status
foundry server status

# Stop service
foundry server stop

# View logs
foundry server logs
```

### Model Yönetimi

```bash
# List all available models in catalog
foundry model list

# List loaded models
foundry model list

# Download a model
foundry model download phi-4-mini

# Load a model
foundry run phi-4-mini

# Unload a model
foundry model unload phi-4-mini

# Remove a model
foundry cache remove phi-4-mini

# Get model info
foundry model info phi-4-mini
```

### Uç Noktaları Test Etme

```bash
# Check service health
curl http://localhost:<port>/health

# List available models via API
curl http://localhost:<port>/v1/models

# Test model completion
# Use the exact variant ID returned by /v1/models, not the catalog alias.
curl http://localhost:<port>/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "qwen3-0.6b-generic-cpu:4",
    "messages": [{"role":"user","content":"Hello"}],
    "max_tokens": 50
  }'
```

### Tanılama Komutları

```bash
# Check everything
foundry --version
foundry server status
foundry model list
foundry device info

# GPU status (NVIDIA)
nvidia-smi

# NPU status (Qualcomm)
foundry device info
```

---

## En İyi Uygulamalar

### Herhangi Bir Not Defterini Başlatmadan Önce

1. **Hizmetin çalıştığını kontrol edin:**
   ```bash
   foundry server status
   ```

2. **Modellerin yüklendiğini doğrulayın:**
   ```bash
   foundry model list
   ```

3. **Not defteri çekirdeğini yeniden başlatın** yeniden çalıştırıyorsanız

4. **Tüm çıktıları temizleyin** temiz bir çalıştırma için

### Kaynak Yönetimi

1. **Varsayılan olarak CPU modellerini kullanın** uyumluluk için
2. **GPU modellerine geçin** yalnızca 8 GB veya üzeri VRAM'iniz varsa
3. **Diğer GPU uygulamalarını kapatın** çalıştırmadan önce
4. **Hizmeti çalışır durumda tutun** not defteri oturumları arasında
5. **Kaynak kullanımını izleyin** Görev Yöneticisi ile / nvidia-smi

### Sorun Giderme

1. **Her zaman önce hizmeti kontrol edin** kod hatalarını ayıklamadan önce
2. **Çekirdeği yeniden başlatın** eski yapılandırma görürseniz
3. **Tanılama hücrelerini yeniden çalıştırın** herhangi bir değişiklikten sonra
4. **Model adlarının** yüklenen modellerle eşleştiğini kontrol edin
5. **Uç nokta bağlantı noktasının** hizmet durumuyla eşleştiğini doğrulayın

---

## Hızlı Başvuru: Model Takma Adları

### Sık Kullanılan Modeller

| Takma Ad | Boyut | En Uygun Kullanım | RAM/VRAM | Varyantlar |
|-------|------|----------|----------|----------|
| `phi-4-mini` | ~4B | Genel sohbet, özetleme | 4-6 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `phi-3.5-mini` | ~3.5B | Kod üretimi, yeniden düzenleme | 3-5 GB | `-cpu`, `-cuda-gpu`, `-npu` |
| `qwen2.5-1.5b` | ~3B | Genel görevler, verimli | 3-4 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-1.5b` | ~1.5B | Hızlı, düşük kaynak kullanımı | 2-3 GB | `-cpu`, `-cuda-gpu` |
| `qwen2.5-0.5b` | ~0.5B | Sınıflandırma, asgari kaynak kullanımı | 1-2 GB | `-cpu`, `-cuda-gpu` |

### Varyant Adlandırması

- **Temel ad** (ör. `phi-4-mini`): Donanımınız için en iyi varyantı otomatik olarak seçer
- **`-cpu`**: CPU için optimize edilmiştir, her yerde çalışır
- **`-cuda-gpu`**: NVIDIA GPU için optimize edilmiştir, 8 GB veya üzeri VRAM gerektirir
- **`-npu`**: Qualcomm NPU için optimize edilmiştir, NPU sürücüleri gerektirir

**Öneri:** Temel adları kullanın (sonek olmadan) ve en iyi varyantı Foundry Local'ın otomatik olarak seçmesine izin verin.

---

## Başarı Göstergeleri

Şunları gördüğünüzde hazırsınız:

✅ `foundry server status` "running" gösteriyor
✅ `foundry model list` gereken modellerinizi gösteriyor
✅ Hizmete doğru uç noktadan erişilebiliyor
✅ Sağlık denetimi 200 OK döndürüyor
✅ Not defteri tanılama hücreleri başarılı
✅ Çıktıda bağlantı hatası yok

---

## Yardım Alma

### Belgeler
- **Ana Depo**: https://github.com/microsoft/Foundry-Local
- **Python SDK**: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- **CLI Başvurusu**: https://github.com/microsoft/Foundry-Local/blob/main/docs/reference/reference-cli.md
- **Sorun Giderme**: Bakın `troubleshooting.md` bu dizinde

### GitHub Sorunları
- https://github.com/microsoft/Foundry-Local/issues
- https://github.com/microsoft/edgeai-for-beginners/issues

---

**Son Güncelleme:** 8 Ekim 2025
**Sürüm:** Atölye Not Defterleri 2.0

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->