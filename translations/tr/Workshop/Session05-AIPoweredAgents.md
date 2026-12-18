# Oturum 5: Foundry Local ile Yapay Zekâ Destekli Ajanları Hızla Oluşturma

## Özet

Foundry Local’ın düşük gecikmeli, gizliliği koruyan çalışma zamanından yararlanarak çok rollü yapay zekâ ajanları tasarlayın ve düzenleyin. Ajan rollerini, bellek stratejilerini, araç çağırma kalıplarını ve yürütme grafiklerini tanımlayacaksınız. Oturumda, Chainlit veya LangGraph ile genişletebileceğiniz iskelet oluşturma kalıpları tanıtılır. Başlangıç projesi, bellek kalıcılığı ve değerlendirme kancaları eklemek için mevcut ajan mimarisi örneğini genişletir.

## Öğrenme Hedefleri

- **Rolleri Tanımlama**: Sistem istemleri ve yetenek sınırları
- **Belleği Uygulama**: Kısa süreli (konuşma), uzun süreli (vektör / dosya), geçici karalama defterleri
- **İş Akışlarını İskelet Olarak Oluşturma**: Sıralı, dallanan ve paralel ajan adımları
- **Araçları Entegre Etme**: Hafif işlev aracı çağırma kalıbı
- **Değerlendirme**: Temel izleme ve ölçüt odaklı sonuç puanlama

## Ön Koşullar

- 1–4. oturumları tamamlamış olmak
- Python ile `foundry-local-sdk`, `openai`, isteğe bağlı `chainlit`
- Yerel modellerin çalışıyor olması (en az `qwen3-0.6b`)

### Platformlar Arası Ortam Parçacığı

Windows:
```powershell
py -m venv .venv
 .\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

macOS:
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install foundry-local-sdk==2.5.0 "openai>=3.68.0"
```

Ajanları macOS üzerinden uzak bir Windows ana makine hizmetine bağlanarak çalıştırıyorsanız:
```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

## Demo Akışı (30 dk)

### 1. Ajan Rollerini ve Belleği Tanımlama (7 dk)

Oluştur `samples/05-agents/agents_core.py`:

```python
#!/usr/bin/env python3
"""Minimal multi-agent scaffolding using Foundry Local (OpenAI-compatible)."""
from openai import OpenAI
from dataclasses import dataclass, field
from typing import List, Dict, Any, Callable
import time, json

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

@dataclass
class AgentMessage:
    role: str
    content: str
    meta: Dict[str, Any] = field(default_factory=dict)

@dataclass
class Agent:
    name: str
    system_prompt: str
    tools: Dict[str, Callable] = field(default_factory=dict)
    memory: List[AgentMessage] = field(default_factory=list)

    def remember(self, role: str, content: str, **meta):
        self.memory.append(AgentMessage(role=role, content=content, meta=meta))

    def context(self, window:int=8):
        recent = self.memory[-window:]
        msgs = [ {"role": "system", "content": self.system_prompt}]
        msgs += [ {"role": m.role, "content": m.content} for m in recent ]
        return msgs

    def act(self, user_input: str, model: str = "qwen3-0.6b", temperature: float=0.4):
        self.remember("user", user_input)
        resp = client.chat.completions.create(
            model=model,
            messages=self.context() + [{"role": "user", "content": user_input}],
            temperature=temperature,
            max_tokens=400
        )
        answer = resp.choices[0].message.content
        self.remember("assistant", answer, model=model)
        return answer

researcher = Agent(
    name="Researcher",
    system_prompt="You gather factual, structured insights concisely."
)
writer = Agent(
    name="Writer",
    system_prompt="You rewrite content for clarity and engagement while preserving facts."
)

def demo():
    q = "Explain why edge inference matters for privacy and latency."
    r = researcher.act(q)
    print("Researcher ->", r[:200], "...\n")
    w = writer.act(f"Rewrite more user-friendly: {r}")
    print("Writer ->", w[:200], "...")

if __name__ == "__main__":
    demo()
```

### 2. CLI İskelet Oluşturma Kalıbı (3 dk)

```powershell
python samples/05-agents/agents_core.py
```

### 3. Araç Çağırma Ekleme (7 dk)

Şununla genişletin: `samples/05-agents/tools.py`:

```python
from datetime import datetime
import math, json

def tool_time(_:str)->str:
    return f"Current UTC time: {datetime.utcnow().isoformat()}"

def tool_estimate_tokens(text:str)->str:
    approx = len(text.split()) * 1.35
    return f"Estimated tokens ~ {int(approx)}"

TOOLS = {
    "get_time": tool_time,
    "estimate_tokens": tool_estimate_tokens
}
```

Şunu değiştirin: `agents_core.py` basit araç sözdizimine izin vermek için: kullanıcı şunu yazar `#tool:get_time` ve ajan, oluşturmadan önce araç çıktısını bağlama ekler.

### 4. Düzenlenmiş İş Akışı (6 dk)

Oluştur `samples/05-agents/orchestrator.py`:

```python
from agents_core import researcher, writer, Agent
from tools import TOOLS
from openai import OpenAI

client = OpenAI(base_url="http://localhost:<port>/v1", api_key="not-needed")

def inject_tools(agent: Agent, user_input: str) -> str:
    if user_input.startswith('#tool:'):
        name = user_input.split(':',1)[1].strip()
        if name in TOOLS:
            out = TOOLS[name](../../../Workshop/"")
            agent.remember("tool", out, tool=name)
            return f"Tool[{name}] => {out}"
    return None

def pipeline(question: str):
    tool_note = inject_tools(researcher, '#tool:get_time')
    r = researcher.act(question)
    w = writer.act(f"Improve readability:\n{r}\nAdd a friendly summary line.")
    return {"raw": r, "refined": w, "tool": tool_note}

if __name__ == '__main__':
    result = pipeline("List three concrete benefits of local SLM inference for regulated industries.")
    for k,v in result.items():
        print(f"== {k.upper()} ==\n{v}\n")
```

### 5. Başlangıç Projesini Genişletme `05-agent-architecture` (7 dk)

Ekle:
1. Kalıcı bellek katmanı (ör. konuşmaları JSON satırları olarak ekleme)
2. Basit değerlendirme ölçütleri: olgusal doğruluk / netlik / üslup yer tutucuları
3. İsteğe bağlı Chainlit ön yüzü (iki sekme: konuşma ve izler)
4. İsteğe bağlı LangGraph tarzı durum makinesi (bağımlılık eklenirse) dallanma kararları için

## Doğrulama Kontrol Listesi

```powershell
foundry run qwen3-0.6b
python samples/05-agents/orchestrator.py
```

Araç ekleme notunu içeren yapılandırılmış işlem hattı çıktısı bekleyin.

## Bellek Stratejilerine Genel Bakış

| Katman | Amaç | Örnek |
|-------|---------|---------|
| Kısa süreli | Diyalog sürekliliği | Son N mesaj |
| Epizodik | Oturum hatırlama | Oturum başına JSON |
| Anlamsal | Uzun süreli bilgi erişimi | Özetlerin vektör deposu |
| Karalama defteri | Akıl yürütme adımları | Satır içi düşünce zinciri (özel) |

## Değerlendirme Kancaları (Kavramsal)

```python
evaluation = {
  "factuality": None,  # manual or heuristic
  "clarity": None,
  "style": None,
  "latency_sec": generation_time,
  "model": model_used
}
```

## Sorun Giderme

| Sorun | Neden | Çözüm |
|-------|------|------------|
| Tekrarlayan yanıtlar | Bağlam penceresi çok büyük/küçük | Bellek penceresi parametresini ayarlayın |
| Araç çağrılmıyor | Yanlış sözdizimi | Şunu kullanın: `#tool:tool_name` biçimi |
| Yavaş düzenleme | Birden fazla soğuk model | Önceden ısıtma istemlerini önceden çalıştırın |

## Kaynaklar

- Foundry Local SDK: https://github.com/microsoft/Foundry-Local/tree/main/sdk/python
- LangGraph (isteğe bağlı kavram): https://github.com/langchain-ai/langgraph
- Chainlit: https://docs.chainlit.io

---

**Oturum Süresi**: 30 dk  
**Zorluk**: İleri

## Örnek Senaryo ve Atölye Eşlemesi

| Atölye Metni | Senaryo | Amaç | Örnek İstem |
|-----------------|----------|-----------|----------------|
| `samples/session05/agents_orchestrator.py` / `notebooks/session05_agents_orchestrator.ipynb` | Yönetici dostu özetler hazırlayan bilgi araştırma botu | İki ajanlı işlem hattı (araştırma → editoryal iyileştirme) isteğe bağlı olarak farklı modellerle | Uyumluluk açısından uçta çıkarımın neden önemli olduğunu açıklayın. |
| (Genişletilmiş) `tools.py` kavram | Zaman ve belirteç tahmini araçları ekleyin | Hafif araç çağırma kalıbını gösterin | #araç:get_time |

### Senaryo Anlatısı
Uyumluluk belgeleri ekibinin, taslakları bulut hizmetlerine göndermeden yerel bilgiden yararlanarak hızlı iç bilgilendirme notları hazırlaması gerekiyor. Bir araştırmacı ajan kısa ve olgusal maddeler toplar; bir editör ajan bunları yöneticiler için açık bir dille yeniden yazar. Gecikmeyi iyileştirmek için farklı model takma adları atanabilir (hızlı SLM) üslup iyileştirmesine kıyasla (yalnızca gerektiğinde daha büyük model).

### Çok Modelli Ortam Örneği
```powershell
cd Workshop/samples
set AGENT_MODEL_PRIMARY=qwen3-0.6b
set AGENT_MODEL_EDITOR=gpt-oss-20b
python -m session05.agents_orchestrator
```

### İz Yapısı (İsteğe bağlı)
```json
{
    "step": 1,
    "agent": "Researcher",
    "latency_ms": 412.3,
    "tokens_in": 22,
    "tokens_out": 168,
    "model": "qwen3-0.6b"
}
```

Ölçütlerle daha sonra puanlama yapmak için her adımı bir JSONL dosyasına kaydedin.

### İsteğe Bağlı İyileştirmeler

| Tema | İyileştirme | Avantaj | Uygulama Taslağı |
|-------|------------|---------|-----------------------|
| Çok Modelli Roller | Her ajan için farklı modeller (`AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR`) | Uzmanlaşma ve hız | Ortam değişkenlerinden takma ad seçin, çağırın `chat_once` role özel takma adla |
| Yapılandırılmış İzler | Her eylemin JSON izi(araç, girdi, gecikme, belirteçler) | Hata ayıklama ve değerlendirme | Bir listeye sözlük ekleyin; yazın `.jsonl` sonunda |
| Bellek Kalıcılığı | Yeniden yüklenebilir diyalog bağlamı | Oturum sürekliliği | Dökümünü alın `Agent.memory` şuraya `sessions/<ts>.json` |
| Araç Kaydı | Dinamik araç keşfi | Genişletilebilirlik | Şunu tutun: `TOOLS` sözlüğü kullanın ve adları iç gözlemle inceleyin/açıklama |
| Yeniden Deneme ve Geri Çekilme | Sağlam, uzun zincirler | Geçici hataları azaltın | Şunu sarmalayın: `act` şununla try/except ve üstel geri çekilme |
| Ölçüt Puanlama | Otomatik nitel etiketler | İyileşmeleri izleyin | İkincil geçişte modele şu istemi gönderin: "Netliği 1-5 arasında puanla" |
| Vektör Bellek | Anlamsal hatırlama | Zengin, uzun süreli bağlam | Özetleri gömün, en iyi k öğesini alıp sistem mesajına ekleyin |
| Akışlı Yanıtlar | Yanıtın daha hızlı algılanması | Kullanıcı deneyimi iyileştirmesi | Kullanıma sunulduğunda akışı kullanın ve kısmi belirteçleri aktarın |
| Deterministik Testler | Regresyon denetimi | Kararlı CI | Şununla çalıştırın: `temperature=0`, sabit istem tohumlarıyla |
| Paralel Dallanma | Daha hızlı keşif | İş hacmi | Şunu kullanın: `concurrent.futures` bağımsız ajan adımları için |

#### İz Kaydı Örneği

```python
trace.append({
    "agent": agent.name,
    "input": prompt,
    "output_tokens": getattr(usage,'completion_tokens',None),
    "latency_ms": round((end-start)*1000,2),
    "tools_used": list(tool_calls)
})
```

#### Basit Değerlendirme İstemi

```python
score_prompt = f"Rate clarity (1-5) ONLY as a number for this answer:\n{answer}"
rating, _ = chat_once(PRIMARY_ALIAS, messages=[{"role":"user","content":score_prompt}], max_tokens=4, temperature=0)
```

Kalıcı olarak saklayın (`answer`, `rating`) geçmiş kalite grafiği oluşturmak için çiftleri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->