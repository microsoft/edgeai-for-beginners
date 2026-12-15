# ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ EdgeAI - ਵਰਕਸ਼ਾਪ

> **ਉਤਪਾਦਨ-ਤਿਆਰ Edge AI ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਲਈ ਵਿਹਾਰਕ ਸਿੱਖਣ ਮਾਰਗ**
>
> 6 ਕ੍ਰਮਵਾਰ ਸੈਸ਼ਨਾਂ ਵਿੱਚ ਪਹਿਲੀ ਚੈਟ ਕੰਪਲੀਸ਼ਨ ਤੋਂ ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਤੱਕ, Microsoft Foundry Local ਨਾਲ ਸਥਾਨਕ AI ਡਿਪਲੌਇਮੈਂਟ ਵਿੱਚ ਮਾਹਰ ਬਣੋ।

---

## 🎯 ਜਾਣ-ਪਛਾਣ

ਜੀ ਆਇਆਂ ਨੂੰ **ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ EdgeAI ਵਰਕਸ਼ਾਪ** ਵਿੱਚ—ਇਹ ਪੂਰੀ ਤਰ੍ਹਾਂ ਸਥਾਨਕ ਹਾਰਡਵੇਅਰ ਉੱਤੇ ਚੱਲਣ ਵਾਲੀਆਂ ਬੁੱਧੀਮਾਨ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਉਣ ਲਈ ਤੁਹਾਡੀ ਵਿਹਾਰਕ, ਹੱਥੀਂ-ਕਰਕੇ ਸਿੱਖਣ ਵਾਲੀ ਗਾਈਡ ਹੈ। ਇਹ ਵਰਕਸ਼ਾਪ Microsoft Foundry Local ਅਤੇ ਛੋਟੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ (SLMs).

### ਇਹ ਵਰਕਸ਼ਾਪ ਕਿਉਂ?

**Edge AI ਕ੍ਰਾਂਤੀ ਇੱਥੇ ਹੈ**

ਦੁਨੀਆ ਭਰ ਦੀਆਂ ਸੰਸਥਾਵਾਂ ਤਿੰਨ ਅਹਿਮ ਕਾਰਨਾਂ ਕਰਕੇ ਕਲਾਉਡ-ਨਿਰਭਰ AI ਤੋਂ ਐਜ ਕੰਪਿਊਟਿੰਗ ਵੱਲ ਵਧ ਰਹੀਆਂ ਹਨ:

1. **ਗੋਪਨੀਯਤਾ ਅਤੇ ਪਾਲਣਾ** - ਸੰਵੇਦਨਸ਼ੀਲ ਡੇਟਾ ਨੂੰ ਕਲਾਉਡ ਵਿੱਚ ਭੇਜੇ ਬਿਨਾਂ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਪ੍ਰੋਸੈਸ ਕਰੋ (HIPAA, GDPR, ਵਿੱਤੀ ਨਿਯਮ)
2. **ਕਾਰਗੁਜ਼ਾਰੀ** - ਨੈੱਟਵਰਕ ਲੇਟੈਂਸੀ ਖਤਮ ਕਰੋ (ਸਥਾਨਕ ਤੌਰ 'ਤੇ 50-500ms ਬਨਾਮ ਕਲਾਉਡ ਵਿੱਚ ਆਉਣ-ਜਾਣ ਲਈ 500-2000ms)
3. **ਲਾਗਤ ਉੱਤੇ ਕਾਬੂ** - ਪ੍ਰਤੀ-ਟੋਕਨ API ਲਾਗਤਾਂ ਹਟਾਓ ਅਤੇ ਕਲਾਉਡ ਖਰਚਿਆਂ ਤੋਂ ਬਿਨਾਂ ਵਧਾਓ

**ਪਰ Edge AI ਵੱਖਰਾ ਹੈ**

AI ਨੂੰ ਆਪਣੇ ਥਾਂ 'ਤੇ ਚਲਾਉਣ ਲਈ ਨਵੇਂ ਹੁਨਰਾਂ ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ:
- ਸਰੋਤਾਂ ਦੀਆਂ ਸੀਮਾਵਾਂ ਅਨੁਸਾਰ ਮਾਡਲ ਚੁਣਨਾ ਅਤੇ ਅਨੁਕੂਲ ਬਣਾਉਣਾ
- ਸਥਾਨਕ ਸੇਵਾ ਪ੍ਰਬੰਧਨ ਅਤੇ ਹਾਰਡਵੇਅਰ ਐਕਸਲਰੇਸ਼ਨ
- ਛੋਟੇ ਮਾਡਲਾਂ ਲਈ ਪ੍ਰੌਮਪਟ ਇੰਜੀਨੀਅਰਿੰਗ
- ਐਜ ਡਿਵਾਈਸਾਂ ਲਈ ਉਤਪਾਦਨ ਡਿਪਲੌਇਮੈਂਟ ਦੇ ਤਰੀਕੇ

**ਇਹ ਵਰਕਸ਼ਾਪ ਇਹ ਹੁਨਰ ਸਿਖਾਉਂਦੀ ਹੈ**

ਛੇ ਕੇਂਦ੍ਰਿਤ ਸੈਸ਼ਨਾਂ ਵਿੱਚ, ਤੁਸੀਂ ਸਥਾਨਕ ਚੈਟ ਦੇ ਇੱਕ ਬੁਨਿਆਦੀ ਨਮੂਨੇ ਤੋਂ ਮਾਡਲ ਤੁਲਨਾ, ਰੀਟਰੀਵਲ ਅਤੇ ਬਹੁ-ਏਜੰਟ ਤਰੀਕਿਆਂ ਤੱਕ ਪਹੁੰਚੋਗੇ। ਆਪਣੇ ਸੈੱਟਅੱਪ ਅਤੇ ਉਪਲਬਧ ਸਮੇਂ ਅਨੁਸਾਰ ਵਿਕਲਪਿਕ ਅਭਿਆਸ ਚੁਣੋ।

---

## 📚 ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਹ ਵਰਕਸ਼ਾਪ ਪੂਰੀ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

### ਮੁੱਖ ਯੋਗਤਾਵਾਂ
1. **ਸਥਾਨਕ AI ਸੇਵਾਵਾਂ ਡਿਪਲੌਇ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰੋ**
   - Microsoft Foundry Local ਇੰਸਟਾਲ ਅਤੇ ਕੌਂਫਿਗਰ ਕਰੋ
   - ਐਜ ਡਿਪਲੌਇਮੈਂਟ ਲਈ ਢੁਕਵੇਂ ਮਾਡਲ ਚੁਣੋ
   - ਮਾਡਲ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦਾ ਪ੍ਰਬੰਧ ਕਰੋ (ਡਾਊਨਲੋਡ, ਲੋਡ, ਕੈਸ਼)
   - ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ ਅਤੇ ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲ ਬਣਾਓ

2. **AI-ਸੰਚਾਲਿਤ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ**
   - ਸਥਾਨਕ ਤੌਰ 'ਤੇ OpenAI-ਅਨੁਕੂਲ ਚੈਟ ਕੰਪਲੀਸ਼ਨ ਲਾਗੂ ਕਰੋ
   - ਛੋਟੇ ਭਾਸ਼ਾ ਮਾਡਲਾਂ ਲਈ ਪ੍ਰਭਾਵਸ਼ਾਲੀ ਪ੍ਰੌਮਪਟ ਤਿਆਰ ਕਰੋ
   - ਬਿਹਤਰ UX ਲਈ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ ਸੰਭਾਲੋ
   - ਸਥਾਨਕ ਮਾਡਲਾਂ ਨੂੰ ਮੌਜੂਦਾ ਐਪਲੀਕੇਸ਼ਨਾਂ ਨਾਲ ਜੋੜੋ

3. **RAG (ਰੀਟਰੀਵਲ ਔਗਮੈਂਟਡ ਜਨਰੇਸ਼ਨ) ਸਿਸਟਮ ਬਣਾਓ**
   - ਐਂਬੈਡਿੰਗਾਂ ਨਾਲ ਅਰਥ-ਆਧਾਰਿਤ ਖੋਜ ਬਣਾਓ
   - LLM ਜਵਾਬਾਂ ਨੂੰ ਖੇਤਰ-ਵਿਸ਼ੇਸ਼ ਗਿਆਨ ਨਾਲ ਆਧਾਰਿਤ ਕਰੋ
   - ਉਦਯੋਗ-ਮਿਆਰੀ ਮਾਪਦੰਡਾਂ ਨਾਲ RAG ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ
   - ਪ੍ਰੋਟੋਟਾਈਪ ਤੋਂ ਉਤਪਾਦਨ ਤੱਕ ਵਧਾਓ

4. **ਮਾਡਲ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਅਨੁਕੂਲ ਬਣਾਓ**
   - ਆਪਣੇ ਉਪਯੋਗ ਲਈ ਕਈ ਮਾਡਲਾਂ ਦੀ ਬੈਂਚਮਾਰਕਿੰਗ ਕਰੋ
   - ਲੇਟੈਂਸੀ, ਥਰੂਪੁੱਟ ਅਤੇ ਪਹਿਲੇ ਟੋਕਨ ਦਾ ਸਮਾਂ ਮਾਪੋ
   - ਗਤੀ ਦੇ ਆਧਾਰ 'ਤੇ ਸਭ ਤੋਂ ਢੁਕਵੇਂ ਮਾਡਲ ਚੁਣੋ/ਗੁਣਵੱਤਾ ਦੇ ਸਮਝੌਤੇ
   - ਅਸਲ ਹਾਲਾਤਾਂ ਵਿੱਚ SLM ਅਤੇ LLM ਦੇ ਸਮਝੌਤਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋ

5. **ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮਾਂ ਦਾ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ ਕਰੋ**
   - ਵੱਖ-ਵੱਖ ਕੰਮਾਂ ਲਈ ਵਿਸ਼ੇਸ਼ ਏਜੰਟ ਤਿਆਰ ਕਰੋ
   - ਏਜੰਟ ਮੈਮੋਰੀ ਅਤੇ ਸੰਦਰਭ ਪ੍ਰਬੰਧਨ ਲਾਗੂ ਕਰੋ
   - ਗੁੰਝਲਦਾਰ ਵਰਕਫ਼ਲੋਜ਼ ਵਿੱਚ ਏਜੰਟਾਂ ਦਾ ਤਾਲਮੇਲ ਕਰੋ
   - ਕਈ ਮਾਡਲਾਂ ਵਿਚਕਾਰ ਬੇਨਤੀਆਂ ਨੂੰ ਸਮਝਦਾਰੀ ਨਾਲ ਰੂਟ ਕਰੋ

6. **ਉਤਪਾਦਨ-ਤਿਆਰ ਹੱਲ ਡਿਪਲੌਇ ਕਰੋ**
   - ਗਲਤੀ ਸੰਭਾਲ ਅਤੇ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਲਾਜਿਕ ਲਾਗੂ ਕਰੋ
   - ਟੋਕਨ ਵਰਤੋਂ ਅਤੇ ਸਿਸਟਮ ਸਰੋਤਾਂ ਦੀ ਨਿਗਰਾਨੀ ਕਰੋ
   - ਮਾਡਲ-ਐਜ਼-ਟੂਲਜ਼ ਤਰੀਕਿਆਂ ਨਾਲ ਸਕੇਲੇਬਲ ਆਰਕੀਟੈਕਚਰ ਬਣਾਓ
   - ਐਜ ਤੋਂ ਹਾਈਬ੍ਰਿਡ ਵੱਲ ਮਾਈਗ੍ਰੇਸ਼ਨ ਦੇ ਰਾਹ ਦੀ ਯੋਜਨਾ ਬਣਾਓ (ਐਜ + ਕਲਾਉਡ)

---

## 🎓 ਸਿੱਖਣ ਦੇ ਨਤੀਜੇ

### ਤੁਸੀਂ ਕੀ ਬਣਾਓਗੇ

ਇਸ ਵਰਕਸ਼ਾਪ ਦੇ ਅੰਤ ਤੱਕ, ਤੁਸੀਂ ਇਹ ਬਣਾਇਆ ਹੋਵੇਗਾ:

| ਸੈਸ਼ਨ | ਪ੍ਰਦਾਨਯੋਗ | ਪ੍ਰਦਰਸ਼ਿਤ ਹੁਨਰ |
|---------|-------------|---------------------|
| **1** | ਸਟ੍ਰੀਮਿੰਗ ਵਾਲੀ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨ | ਸੇਵਾ ਸੈੱਟਅੱਪ, ਬੁਨਿਆਦੀ ਕੰਪਲੀਸ਼ਨ, ਸਟ੍ਰੀਮਿੰਗ UX |
| **2** | ਮੁਲਾਂਕਣ ਸਮੇਤ RAG ਸਿਸਟਮ | ਐਂਬੈਡਿੰਗਾਂ, ਅਰਥ-ਆਧਾਰਿਤ ਖੋਜ, ਗੁਣਵੱਤਾ ਮਾਪਦੰਡ |
| **3** | ਬਹੁ-ਮਾਡਲ ਬੈਂਚਮਾਰਕ ਸੂਟ | ਕਾਰਗੁਜ਼ਾਰੀ ਮਾਪ, ਮਾਡਲ ਤੁਲਨਾ |
| **4** | SLM ਬਨਾਮ LLM ਤੁਲਨਾਕਾਰ | ਸਮਝੌਤਿਆਂ ਦਾ ਵਿਸ਼ਲੇਸ਼ਣ, ਅਨੁਕੂਲਤਾ ਰਣਨੀਤੀਆਂ |
| **5** | ਬਹੁ-ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਟਰ | ਏਜੰਟ ਡਿਜ਼ਾਈਨ, ਮੈਮੋਰੀ ਪ੍ਰਬੰਧਨ, ਤਾਲਮੇਲ |
| **6** | ਬੁੱਧੀਮਾਨ ਰੂਟਿੰਗ ਸਿਸਟਮ | ਇਰਾਦਾ ਪਛਾਣ, ਮਾਡਲ ਚੋਣ, ਸਕੇਲੇਬਿਲਟੀ |

### ਯੋਗਤਾ ਮੈਟ੍ਰਿਕਸ

| ਹੁਨਰ ਪੱਧਰ | ਸੈਸ਼ਨ 1-2 | ਸੈਸ਼ਨ 3-4 | ਸੈਸ਼ਨ 5-6 |
|-------------|-------------|-------------|-------------|
| **ਸ਼ੁਰੂਆਤੀ** | ✅ ਸੈੱਟਅੱਪ ਅਤੇ ਬੁਨਿਆਦਾਂ | ⚠️ ਚੁਣੌਤੀਪੂਰਨ | ❌ ਬਹੁਤ ਉੱਨਤ |
| **ਦਰਮਿਆਨਾ** | ✅ ਤੁਰੰਤ ਦੁਹਰਾਈ | ✅ ਮੁੱਖ ਸਿੱਖਿਆ | ⚠️ ਵਾਧੂ ਚੁਣੌਤੀਆਂ |
| **ਉੱਨਤ** | ✅ ਆਸਾਨੀ ਨਾਲ ਪੂਰਾ ਕਰੋ | ✅ ਨਿਖਾਰ | ✅ ਉਤਪਾਦਨ ਦੇ ਤਰੀਕੇ |

### ਕਰੀਅਰ ਲਈ ਤਿਆਰ ਹੁਨਰ

**ਇਸ ਵਰਕਸ਼ਾਪ ਤੋਂ ਬਾਅਦ, ਤੁਸੀਂ ਇਹ ਕਰਨ ਲਈ ਤਿਆਰ ਹੋਵੋਗੇ:**

✅ **ਗੋਪਨੀਯਤਾ-ਪਹਿਲਾਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬਣਾਓ**
- PHI ਸੰਭਾਲਣ ਵਾਲੀਆਂ ਸਿਹਤ-ਸੇਵਾ ਐਪਾਂ/PII ਸਥਾਨਕ ਤੌਰ 'ਤੇ
- ਪਾਲਣਾ ਦੀਆਂ ਲੋੜਾਂ ਵਾਲੀਆਂ ਵਿੱਤੀ ਸੇਵਾਵਾਂ
- ਡੇਟਾ ਸਰਵਭੌਮਤਾ ਦੀਆਂ ਲੋੜਾਂ ਵਾਲੇ ਸਰਕਾਰੀ ਸਿਸਟਮ

✅ **ਐਜ ਵਾਤਾਵਰਣਾਂ ਲਈ ਅਨੁਕੂਲ ਬਣਾਓ**
- ਸੀਮਤ ਸਰੋਤਾਂ ਵਾਲੇ IoT ਡਿਵਾਈਸ
- ਆਫ਼ਲਾਈਨ-ਪਹਿਲਾਂ ਮੋਬਾਈਲ ਐਪਲੀਕੇਸ਼ਨਾਂ
- ਘੱਟ-ਲੇਟੈਂਸੀ ਵਾਲੇ ਰੀਅਲ-ਟਾਈਮ ਸਿਸਟਮ

✅ **ਬੁੱਧੀਮਾਨ ਆਰਕੀਟੈਕਚਰ ਤਿਆਰ ਕਰੋ**
- ਗੁੰਝਲਦਾਰ ਵਰਕਫ਼ਲੋਜ਼ ਲਈ ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ
- ਹਾਈਬ੍ਰਿਡ ਐਜ-ਕਲਾਉਡ ਡਿਪਲੌਇਮੈਂਟ
- ਲਾਗਤ-ਅਨੁਕੂਲ AI ਬੁਨਿਆਦੀ ਢਾਂਚਾ

✅ **Edge AI ਪਹਿਲਕਦਮੀਆਂ ਦੀ ਅਗਵਾਈ ਕਰੋ**
- ਪ੍ਰੋਜੈਕਟਾਂ ਲਈ Edge AI ਦੀ ਸੰਭਾਵਨਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ
- ਢੁਕਵੇਂ ਮਾਡਲ ਅਤੇ ਫਰੇਮਵਰਕ ਚੁਣੋ
- ਸਕੇਲੇਬਲ ਸਥਾਨਕ AI ਹੱਲਾਂ ਦਾ ਆਰਕੀਟੈਕਚਰ ਤਿਆਰ ਕਰੋ

---

## 🗺️ ਵਰਕਸ਼ਾਪ ਦੀ ਬਣਤਰ

### ਸੈਸ਼ਨ ਦੀ ਝਲਕ (6 ਸੈਸ਼ਨ × 30 ਮਿੰਟ = 3 ਘੰਟੇ)

| ਸੈਸ਼ਨ | ਵਿਸ਼ਾ | ਕੇਂਦਰ-ਬਿੰਦੂ | ਮਿਆਦ |
|---------|-------|-------|----------|
| **1** | Foundry Local ਨਾਲ ਸ਼ੁਰੂਆਤ | ਇੰਸਟਾਲ, ਜਾਂਚ, ਪਹਿਲੀਆਂ ਕੰਪਲੀਸ਼ਨਾਂ | 30 ਮਿੰਟ |
| **2** | RAG ਨਾਲ AI ਹੱਲ ਬਣਾਉਣਾ | ਪ੍ਰੌਮਪਟ ਇੰਜੀਨੀਅਰਿੰਗ, ਐਂਬੈਡਿੰਗਾਂ, ਮੁਲਾਂਕਣ | 30 ਮਿੰਟ |
| **3** | ਓਪਨ ਸੋਰਸ ਮਾਡਲ | ਮਾਡਲ ਖੋਜ, ਬੈਂਚਮਾਰਕਿੰਗ, ਚੋਣ | 30 ਮਿੰਟ |
| **4** | ਅਤਿ-ਆਧੁਨਿਕ ਮਾਡਲ | SLM ਬਨਾਮ LLM, ਅਨੁਕੂਲਤਾ, ਫਰੇਮਵਰਕ | 30 ਮਿੰਟ |
| **5** | AI-ਸੰਚਾਲਿਤ ਏਜੰਟ | ਏਜੰਟ ਡਿਜ਼ਾਈਨ, ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ, ਮੈਮੋਰੀ | 30 ਮਿੰਟ |
| **6** | ਟੂਲ ਵਜੋਂ ਮਾਡਲ | ਰੂਟਿੰਗ, ਚੇਨਿੰਗ, ਸਕੇਲਿੰਗ ਰਣਨੀਤੀਆਂ | 30 ਮਿੰਟ |

---

## 🚀 ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

### ਪੂਰਵ-ਲੋੜਾਂ

**ਸਿਸਟਮ ਲੋੜਾਂ:**
- **ਓਪਰੇਟਿੰਗ ਸਿਸਟਮ**: Windows 10/11, macOS 11+, ਜਾਂ Linux (Ubuntu 20.04+)
- **RAM**: ਘੱਟੋ-ਘੱਟ 8GB, 16GB+ ਦੀ ਸਿਫ਼ਾਰਸ਼
- **ਸਟੋਰੇਜ**: ਮਾਡਲਾਂ ਲਈ 10GB+ ਖਾਲੀ ਥਾਂ
- **CPU**: AVX2 ਸਮਰਥਨ ਵਾਲਾ ਆਧੁਨਿਕ ਪ੍ਰੋਸੈਸਰ
- **GPU** (ਵਿਕਲਪਿਕ): ਐਕਸਲਰੇਸ਼ਨ ਲਈ CUDA-ਅਨੁਕੂਲ ਜਾਂ Qualcomm NPU

**ਸੌਫਟਵੇਅਰ ਲੋੜਾਂ:**
- **Python 3.11+** ([ਡਾਊਨਲੋਡ](https://www.python.org/downloads/))
- **Microsoft Foundry Local** ([ਇੰਸਟਾਲੇਸ਼ਨ ਗਾਈਡ](#1-install-foundry-local))
- **Git** ([ਡਾਊਨਲੋਡ](https://git-scm.com/downloads))
- **Visual Studio Code** (ਸਿਫ਼ਾਰਸ਼ੀ) ([ਡਾਊਨਲੋਡ](https://code.visualstudio.com/))

### 3 ਕਦਮਾਂ ਵਿੱਚ ਸੈੱਟਅੱਪ

#### 1. Foundry Local ਇੰਸਟਾਲ ਕਰੋ

**Windows:**
```powershell
winget install Microsoft.FoundryLocal
```

**macOS:**
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**ਇੰਸਟਾਲੇਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰੋ:**
```bash
foundry --version
foundry server status
```

**ਇਸ ਉਦਾਹਰਨ ਲਈ ਸਪਸ਼ਟ ਪੋਰਟ ਨਾਲ Foundry Local ਸ਼ੁਰੂ ਕਰੋ**

```bash
# Choose a port for this example; Foundry Local may otherwise use a dynamic port.
foundry server start --port 58123

# Or use a different port
foundry server start --port 58000
```

**ਜਾਂਚੋ ਕਿ ਇਹ ਕੰਮ ਕਰ ਰਿਹਾ ਹੈ:**
```bash
# Check service status
foundry server status

# Test the endpoint
curl http://127.0.0.1:58123/v1/models
```
**ਉਪਲਬਧ ਮਾਡਲ ਲੱਭਣਾ**
ਤੁਹਾਡੇ Foundry Local ਇੰਸਟੈਂਸ ਵਿੱਚ ਕਿਹੜੇ ਮਾਡਲ ਉਪਲਬਧ ਹਨ, ਇਹ ਵੇਖਣ ਲਈ ਤੁਸੀਂ models ਐਂਡਪੌਇੰਟ ਨੂੰ ਪੁੱਛ ਸਕਦੇ ਹੋ:

```bash
# cmd/bash/powershell
foundry model list
```

ਵੈੱਬ ਐਂਡਪੌਇੰਟ ਦੀ ਵਰਤੋਂ 

```bash
# Windows PowerShell
powershell -Command "Invoke-RestMethod -Uri 'http://127.0.0.1:58123/v1/models' -Method Get"

# Or using curl (if available)
curl http://127.0.0.1:58123/v1/models
```

#### 2. ਰਿਪੋਜ਼ਟਰੀ ਕਲੋਨ ਕਰੋ ਅਤੇ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ

```bash
# Clone repository
git clone https://github.com/microsoft/edgeai-for-beginners.git
cd edgeai-for-beginners/Workshop

# Create virtual environment
python -m venv .venv

# Activate virtual environment
# Windows:
.\.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

#### 3. ਆਪਣਾ ਪਹਿਲਾ ਨਮੂਨਾ ਚਲਾਓ

```bash
# Start Foundry Local and load a model
foundry run phi-4-mini

# Run the chat bootstrap sample
cd samples
python -m session01.chat_bootstrap "What is edge AI?"
```

**✅ ਸਫ਼ਲਤਾ!** ਤੁਹਾਨੂੰ Edge AI ਬਾਰੇ ਇੱਕ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ ਦਿਖਾਈ ਦੇਣਾ ਚਾਹੀਦਾ ਹੈ।

---

## 📦 ਵਰਕਸ਼ਾਪ ਸਰੋਤ

### Python ਨਮੂਨੇ

ਹਰ ਸੰਕਲਪ ਦਾ ਪ੍ਰਦਰਸ਼ਨ ਕਰਨ ਵਾਲੀਆਂ ਕ੍ਰਮਵਾਰ, ਵਿਹਾਰਕ ਉਦਾਹਰਨਾਂ:

| ਸੈਸ਼ਨ | ਨਮੂਨਾ | ਵੇਰਵਾ | ਚੱਲਣ ਦਾ ਸਮਾਂ |
|---------|--------|-------------|----------|
| 1 | [`chat_bootstrap.py`](../../../Workshop/samples/session01/chat_bootstrap.py) | ਬੁਨਿਆਦੀ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਚੈਟ | ~30 ਸਕਿੰਟ |
| 2 | [`rag_pipeline.py`](../../../Workshop/samples/session02/rag_pipeline.py) | ਐਂਬੈਡਿੰਗਾਂ ਨਾਲ RAG | ~45 ਸਕਿੰਟ |
| 2 | [`rag_eval_ragas.py`](../../../Workshop/samples/session02/rag_eval_ragas.py) | RAG ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ | ~60 ਸਕਿੰਟ |
| 3 | [`benchmark_oss_models.py`](../../../Workshop/samples/session03/benchmark_oss_models.py) | ਬਹੁ-ਮਾਡਲ ਬੈਂਚਮਾਰਕਿੰਗ | ~2-3 ਮਿੰਟ |
| 4 | [`model_compare.py`](../../../Workshop/samples/session04/model_compare.py) | SLM ਬਨਾਮ LLM ਤੁਲਨਾ | ~45 ਸਕਿੰਟ |
| 5 | [`agents_orchestrator.py`](../../../Workshop/samples/session05/agents_orchestrator.py) | ਬਹੁ-ਏਜੰਟ ਸਿਸਟਮ | ~60 ਸਕਿੰਟ |
| 6 | [`models_router.py`](../../../Workshop/samples/session06/models_router.py) | ਇਰਾਦਾ-ਆਧਾਰਿਤ ਰੂਟਿੰਗ | ~45 ਸਕਿੰਟ |
| 6 | [`models_pipeline.py`](../../../Workshop/samples/session06/models_pipeline.py) | ਬਹੁ-ਪੜਾਅ ਪਾਈਪਲਾਈਨ | ~60 ਸਕਿੰਟ |

### Jupyter ਨੋਟਬੁੱਕਾਂ

ਵਿਆਖਿਆਵਾਂ ਅਤੇ ਦ੍ਰਿਸ਼ੀਕਰਨਾਂ ਨਾਲ ਇੰਟਰਐਕਟਿਵ ਖੋਜ:

| ਸੈਸ਼ਨ | ਨੋਟਬੁੱਕ | ਵੇਰਵਾ | ਮੁਸ਼ਕਲ ਪੱਧਰ |
|---------|----------|-------------|------------|
| 1 | [`session01_chat_bootstrap.ipynb`](./notebooks/session01_chat_bootstrap.ipynb) | ਚੈਟ ਦੀਆਂ ਬੁਨਿਆਦਾਂ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ | ⭐ ਸ਼ੁਰੂਆਤੀ |
| 2 | [`session02_rag_pipeline.ipynb`](./notebooks/session02_rag_pipeline.ipynb) | RAG ਸਿਸਟਮ ਬਣਾਓ | ⭐⭐ ਦਰਮਿਆਨਾ |
| 2 | [`session02_rag_eval_ragas.ipynb`](./notebooks/session02_rag_eval_ragas.ipynb) | RAG ਗੁਣਵੱਤਾ ਦਾ ਮੁਲਾਂਕਣ ਕਰੋ | ⭐⭐ ਦਰਮਿਆਨਾ |
| 3 | [`session03_benchmark_oss_models.ipynb`](./notebooks/session03_benchmark_oss_models.ipynb) | ਮਾਡਲ ਬੈਂਚਮਾਰਕਿੰਗ | ⭐⭐ ਦਰਮਿਆਨਾ |
| 4 | [`session04_model_compare.ipynb`](./notebooks/session04_model_compare.ipynb) | ਮਾਡਲ ਤੁਲਨਾ | ⭐⭐ ਦਰਮਿਆਨਾ |
| 5 | [`session05_agents_orchestrator.ipynb`](./notebooks/session05_agents_orchestrator.ipynb) | ਏਜੰਟ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ | ⭐⭐⭐ ਉੱਨਤ |
| 6 | [`session06_models_router.ipynb`](./notebooks/session06_models_router.ipynb) | ਇਰਾਦਾ ਰੂਟਿੰਗ | ⭐⭐⭐ ਉੱਨਤ |
| 6 | [`session06_models_pipeline.ipynb`](./notebooks/session06_models_pipeline.ipynb) | ਪਾਈਪਲਾਈਨ ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ | ⭐⭐⭐ ਉੱਨਤ |

### ਦਸਤਾਵੇਜ਼

ਵਿਆਪਕ ਗਾਈਡਾਂ ਅਤੇ ਹਵਾਲੇ:

| ਦਸਤਾਵੇਜ਼ | ਵੇਰਵਾ | ਕਦੋਂ ਵਰਤਣਾ ਹੈ |
|----------|-------------|----------|
| [QUICK_START.md](./QUICK_START.md) | ਤੇਜ਼ ਸੈੱਟਅੱਪ ਗਾਈਡ | ਬਿਲਕੁਲ ਸ਼ੁਰੂ ਤੋਂ ਸ਼ੁਰੂ ਕਰਦੇ ਸਮੇਂ |
| [QUICK_REFERENCE.md](./QUICK_REFERENCE.md) | ਕਮਾਂਡ ਅਤੇ API ਦੀ ਤੁਰੰਤ ਹਵਾਲਾ-ਸੂਚੀ | ਤੁਰੰਤ ਜਵਾਬ ਚਾਹੀਦੇ ਹੋਣ |
| [FOUNDRY_SDK_QUICKREF.md](./FOUNDRY_SDK_QUICKREF.md) | SDK ਦੇ ਤਰੀਕੇ ਅਤੇ ਉਦਾਹਰਨਾਂ | ਕੋਡ ਲਿਖਦੇ ਸਮੇਂ |
| [ENV_CONFIGURATION.md](./ENV_CONFIGURATION.md) | ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਗਾਈਡ | ਨਮੂਨਿਆਂ ਦੀ ਸੰਰਚਨਾ ਕਰਦੇ ਸਮੇਂ |
| [ਨੋਟਬੁੱਕਾਂ/TROUBLESHOOTING.md](./notebooks/TROUBLESHOOTING.md) | ਆਮ ਸਮੱਸਿਆਵਾਂ ਅਤੇ ਹੱਲ | ਸਮੱਸਿਆਵਾਂ ਡੀਬੱਗ ਕਰਦੇ ਸਮੇਂ |

---

## 🎓 ਸਿੱਖਣ ਦੇ ਮਾਰਗ ਲਈ ਸਿਫ਼ਾਰਸ਼ਾਂ

### ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ (3-4 ਘੰਟੇ)
1. ✅ ਸੈਸ਼ਨ 1: ਸ਼ੁਰੂਆਤ (ਸੈੱਟਅੱਪ ਅਤੇ ਬੁਨਿਆਦੀ ਚੈਟ 'ਤੇ ਧਿਆਨ ਦਿਓ)
2. ✅ ਸੈਸ਼ਨ 2: RAG ਦੀਆਂ ਬੁਨਿਆਦਾਂ (ਸ਼ੁਰੂ ਵਿੱਚ ਮੁਲਾਂਕਣ ਛੱਡ ਦਿਓ)
3. ✅ ਸੈਸ਼ਨ 3: ਸਧਾਰਨ ਬੈਂਚਮਾਰਕਿੰਗ (ਸਿਰਫ਼ 2 ਮਾਡਲ)
4. ⏭️ ਫਿਲਹਾਲ ਸੈਸ਼ਨ 4-6 ਛੱਡੋ
5. 🔄 ਪਹਿਲੀ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ ਸੈਸ਼ਨ 4-6 'ਤੇ ਵਾਪਸ ਆਓ

### ਦਰਮਿਆਨੇ ਤਜਰਬੇ ਵਾਲੇ ਡਿਵੈਲਪਰਾਂ ਲਈ (3 ਘੰਟੇ)
1. ⚡ ਸੈਸ਼ਨ 1: ਸੈੱਟਅੱਪ ਦੀ ਤੁਰੰਤ ਜਾਂਚ
2. ✅ ਸੈਸ਼ਨ 2: ਮੁਲਾਂਕਣ ਸਮੇਤ ਪੂਰੀ RAG ਪਾਈਪਲਾਈਨ
3. ✅ ਸੈਸ਼ਨ 3: ਪੂਰਾ ਬੈਂਚਮਾਰਕਿੰਗ ਸੂਟ
4. ✅ ਸੈਸ਼ਨ 4: ਮਾਡਲ ਅਨੁਕੂਲਤਾ
5. ✅ ਸੈਸ਼ਨ 5-6: ਆਰਕੀਟੈਕਚਰ ਦੇ ਤਰੀਕਿਆਂ 'ਤੇ ਧਿਆਨ ਦਿਓ

### ਉੱਨਤ ਅਭਿਆਸੀਆਂ ਲਈ (2-3 ਘੰਟੇ)
1. ⚡ ਸੈਸ਼ਨ 1-3: ਤੁਰੰਤ ਦੁਹਰਾਈ ਅਤੇ ਜਾਂਚ
2. ✅ ਸੈਸ਼ਨ 4: ਅਨੁਕੂਲਤਾ ਦੀ ਡੂੰਘੀ ਪੜਚੋਲ
3. ✅ ਸੈਸ਼ਨ 5: ਬਹੁ-ਏਜੰਟ ਆਰਕੀਟੈਕਚਰ
4. ✅ ਸੈਸ਼ਨ 6: ਉਤਪਾਦਨ ਦੇ ਤਰੀਕੇ ਅਤੇ ਸਕੇਲਿੰਗ
5. 🚀 ਹੋਰ ਅੱਗੇ ਵਧੋ: ਆਪਣਾ ਰੂਟਿੰਗ ਲਾਜਿਕ ਅਤੇ ਹਾਈਬ੍ਰਿਡ ਡਿਪਲੌਇਮੈਂਟ ਬਣਾਓ

---

## ਵਰਕਸ਼ਾਪ ਸੈਸ਼ਨ ਪੈਕ (ਕੇਂਦ੍ਰਿਤ 30-ਮਿੰਟ ਦੀਆਂ ਲੈਬਾਂ)

ਜੇ ਤੁਸੀਂ ਸੰਖੇਪ 6-ਸੈਸ਼ਨ ਵਰਕਸ਼ਾਪ ਫਾਰਮੈਟ ਅਨੁਸਾਰ ਚੱਲ ਰਹੇ ਹੋ, ਤਾਂ ਇਹ ਸਮਰਪਿਤ ਗਾਈਡਾਂ ਵਰਤੋ (ਹਰ ਗਾਈਡ ਉੱਪਰ ਦਿੱਤੇ ਵਿਸਤ੍ਰਿਤ ਮੋਡੀਊਲ ਦਸਤਾਵੇਜ਼ਾਂ ਨਾਲ ਜੁੜਦੀ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਪੂਰਕ ਹੈ):

| ਵਰਕਸ਼ਾਪ ਸੈਸ਼ਨ | ਗਾਈਡ | ਮੁੱਖ ਕੇਂਦਰ-ਬਿੰਦੂ |
|------------------|-------|------------|
| 1 | [Session01-GettingStartedFoundryLocal](./Session01-GettingStartedFoundryLocal.md) | ਇੰਸਟਾਲ ਕਰੋ, ਜਾਂਚੋ, phi ਅਤੇ GPT-OSS-20B ਚਲਾਓ, ਐਕਸਲਰੇਸ਼ਨ |
| 2 | [Session02-BuildAISolutionsRAG](./Session02-BuildAISolutionsRAG.md) | ਪ੍ਰੌਮਪਟ ਇੰਜੀਨੀਅਰਿੰਗ, RAG ਦੇ ਤਰੀਕੇ, CSV ਅਤੇ ਦਸਤਾਵੇਜ਼ ਆਧਾਰਿਤ ਜਾਣਕਾਰੀ, ਮਾਈਗ੍ਰੇਸ਼ਨ |
| 3 | [Session03-OpenSourceModels](./Session03-OpenSourceModels.md) | Hugging Face ਇੰਟੀਗ੍ਰੇਸ਼ਨ, ਬੈਂਚਮਾਰਕਿੰਗ, ਮਾਡਲ ਚੋਣ |
| 4 | [Session04-CuttingEdgeModels](./Session04-CuttingEdgeModels.md) | SLM ਬਨਾਮ LLM, WebGPU, Chainlit RAG, ONNX ਐਕਸਲਰੇਸ਼ਨ |
| 5 | [Session05-AIPoweredAgents](./Session05-AIPoweredAgents.md) | ਏਜੰਟ ਦੀਆਂ ਭੂਮਿਕਾਵਾਂ, ਮੈਮੋਰੀ, ਟੂਲ, ਆਰਕੈਸਟ੍ਰੇਸ਼ਨ |
| 6 | [Session06-ModelsAsTools](./Session06-ModelsAsTools.md) | ਰੂਟਿੰਗ, ਚੇਨਿੰਗ, Azure ਤੱਕ ਸਕੇਲਿੰਗ ਦਾ ਰਾਹ |

ਹਰੇਕ ਸੈਸ਼ਨ ਫ਼ਾਈਲ ਵਿੱਚ ਸ਼ਾਮਲ ਹਨ: ਸੰਖੇਪ, ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼, 30 ਮਿੰਟਾਂ ਦਾ ਡੈਮੋ ਪ੍ਰਵਾਹ, ਸ਼ੁਰੂਆਤੀ ਪ੍ਰੋਜੈਕਟ, ਪ੍ਰਮਾਣਿਕਤਾ ਜਾਂਚ-ਸੂਚੀ, ਸਮੱਸਿਆ-ਨਿਵਾਰਣ ਅਤੇ ਅਧਿਕਾਰਤ Foundry Local Python SDK ਦੇ ਹਵਾਲੇ।

### ਨਮੂਨਾ ਸਕ੍ਰਿਪਟਾਂ

ਵਰਕਸ਼ਾਪ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰੋ (Windows):

```powershell
cd Workshop
py -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

macOS / Linux:

```bash
cd Workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

ਜੇ Foundry Local ਸੇਵਾ ਕਿਸੇ ਹੋਰ (Windows) ਮਸ਼ੀਨ ਜਾਂ macOS ਤੋਂ VM ਉੱਤੇ ਚਲਾਈ ਜਾ ਰਹੀ ਹੋਵੇ, ਤਾਂ endpoint ਐਕਸਪੋਰਟ ਕਰੋ:

```bash
export FOUNDRY_LOCAL_ENDPOINT=https://<windows-host>:<port>/v1
```

| ਸੈਸ਼ਨ | ਸਕ੍ਰਿਪਟ(ਾਂ) | ਵੇਰਵਾ |
|---------|-----------|-------------|
| 1 | `samples/session01/chat_bootstrap.py` | ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਨਾ ਅਤੇ streaming chat |
| 2 | `samples/session02/rag_pipeline.py` | ਨਿਊਨਤਮ RAG (ਮੈਮੋਰੀ-ਅੰਦਰ embeddings) |
|   | `samples/session02/rag_eval_ragas.py` | ragas ਮੈਟ੍ਰਿਕਸ ਨਾਲ RAG ਦਾ ਮੁਲਾਂਕਣ |
| 3 | `samples/session03/benchmark_oss_models.py` | ਕਈ ਮਾਡਲਾਂ ਦੀ ਲੇਟੈਂਸੀ ਅਤੇ ਥਰੂਪੁੱਟ ਦਾ ਬੈਂਚਮਾਰਕ |
| 4 | `samples/session04/model_compare.py` | SLM ਬਨਾਮ LLM ਦੀ ਤੁਲਨਾ (ਲੇਟੈਂਸੀ ਅਤੇ ਨਮੂਨਾ ਆਉਟਪੁੱਟ) |
| 5 | `samples/session05/agents_orchestrator.py` | ਦੋ ਏਜੰਟਾਂ ਦੀ ਖੋਜ → ਸੰਪਾਦਕੀ ਪਾਈਪਲਾਈਨ |
| 6 | `samples/session06/models_router.py` | ਇਰਾਦੇ-ਆਧਾਰਿਤ ਰੂਟਿੰਗ ਦਾ ਡੈਮੋ |
|   | `samples/session06/models_pipeline.py` | ਬਹੁ-ਪੜਾਅ ਯੋਜਨਾ/ਚਲਾਓ/ਸੁਧਾਰੋ ਚੇਨ |

### ਵਾਤਾਵਰਨ ਵੇਰੀਏਬਲ (ਨਮੂਨਿਆਂ ਵਿੱਚ ਸਾਂਝੇ)

| ਵੇਰੀਏਬਲ | ਉਦੇਸ਼ | ਉਦਾਹਰਨ |
|----------|---------|---------|
| `FOUNDRY_LOCAL_ALIAS` | ਬੁਨਿਆਦੀ ਨਮੂਨਿਆਂ ਲਈ ਮੂਲ ਇਕੱਲਾ ਮਾਡਲ ਉਪਨਾਮ | `qwen3-0.6b` |
| `SLM_ALIAS` / `LLM_ALIAS` | ਤੁਲਨਾ ਲਈ ਸਪਸ਼ਟ SLM ਬਨਾਮ ਵੱਡਾ ਮਾਡਲ | `qwen3-0.6b` / `qwen2.5-7b` |
| `BENCH_MODELS` | ਬੈਂਚਮਾਰਕ ਲਈ ਉਪਨਾਮਾਂ ਦੀ ਕੌਮਾ ਨਾਲ ਵੱਖ ਕੀਤੀ ਸੂਚੀ | `qwen2.5-0.5b,mistral-7b-v0.2` |
| `BENCH_ROUNDS` | ਹਰੇਕ ਮਾਡਲ ਲਈ ਬੈਂਚਮਾਰਕ ਦੁਹਰਾਵਾਂ ਦੀ ਗਿਣਤੀ | `3` |
| `BENCH_PROMPT` | ਬੈਂਚਮਾਰਕ ਵਿੱਚ ਵਰਤਿਆ ਪ੍ਰੋਂਪਟ | `Explain retrieval augmented generation briefly.` |
| `EMBED_MODEL` | Sentence-transformers ਦਾ embedding ਮਾਡਲ | `sentence-transformers/all-MiniLM-L6-v2` |
| `RAG_QUESTION` | RAG ਪਾਈਪਲਾਈਨ ਲਈ ਟੈਸਟ ਸਵਾਲ ਬਦਲੋ | `Why use RAG with local inference?` |
| `AGENT_QUESTION` | ਏਜੰਟ ਪਾਈਪਲਾਈਨ ਦਾ ਸਵਾਲ ਬਦਲੋ | `Explain why edge AI matters for compliance.` |
| `AGENT_MODEL_PRIMARY` | ਖੋਜ ਏਜੰਟ ਲਈ ਮਾਡਲ ਉਪਨਾਮ | `qwen3-0.6b` |
| `AGENT_MODEL_EDITOR` | ਸੰਪਾਦਕ ਏਜੰਟ ਲਈ ਮਾਡਲ ਉਪਨਾਮ (ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ) | `gpt-oss-20b` |
| `SHOW_USAGE` | ਜਦੋਂ `1`, ਹਰ completion ਲਈ ਟੋਕਨ ਵਰਤੋਂ ਦਿਖਾਉਂਦਾ ਹੈ | `1` |
| `RETRY_ON_FAIL` | ਜਦੋਂ `1`, ਅਸਥਾਈ chat ਗਲਤੀਆਂ ਉੱਤੇ ਇੱਕ ਵਾਰ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰਦਾ ਹੈ | `1` |
| `RETRY_BACKOFF` | ਮੁੜ ਕੋਸ਼ਿਸ਼ ਤੋਂ ਪਹਿਲਾਂ ਉਡੀਕਣ ਦੇ ਸਕਿੰਟ | `1.0` |

ਜੇ ਕੋਈ ਵੇਰੀਏਬਲ ਸੈੱਟ ਨਾ ਹੋਵੇ, ਤਾਂ ਸਕ੍ਰਿਪਟਾਂ ਢੁੱਕਵੇਂ ਮੂਲ ਮੁੱਲ ਵਰਤਦੀਆਂ ਹਨ। ਇਕੱਲੇ ਮਾਡਲ ਦੇ ਡੈਮੋ ਲਈ ਆਮ ਤੌਰ 'ਤੇ ਤੁਹਾਨੂੰ ਸਿਰਫ਼ ਇਹ ਚਾਹੀਦਾ ਹੈ `FOUNDRY_LOCAL_ALIAS`.

### ਉਪਯੋਗਤਾ ਮੋਡੀਊਲ

ਹੁਣ ਸਾਰੇ ਨਮੂਨੇ ਇੱਕ ਸਹਾਇਕ ਫੰਕਸ਼ਨ ਸਾਂਝਾ ਕਰਦੇ ਹਨ `samples/workshop_utils.py` ਜੋ ਇਹ ਸਹੂਲਤਾਂ ਦਿੰਦਾ ਹੈ:

* ਕੈਸ਼ ਕੀਤਾ `FoundryLocalManager` + OpenAI ਕਲਾਇੰਟ ਬਣਾਉਣਾ
* `chat_once()` ਵਿਕਲਪਿਕ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਅਤੇ ਵਰਤੋਂ ਦੀ ਛਪਾਈ ਵਾਲਾ ਸਹਾਇਕ ਫੰਕਸ਼ਨ
* ਟੋਕਨ ਵਰਤੋਂ ਦੀ ਸਧਾਰਨ ਰਿਪੋਰਟਿੰਗ (ਇਸਨੂੰ ਚਾਲੂ ਕਰੋ `SHOW_USAGE=1`)

ਇਸ ਨਾਲ ਦੁਹਰਾਵ ਘਟਦਾ ਹੈ ਅਤੇ ਸਥਾਨਕ ਮਾਡਲਾਂ ਦੇ ਕੁਸ਼ਲ ਪ੍ਰਬੰਧਨ ਲਈ ਵਧੀਆ ਤਰੀਕੇ ਉਜਾਗਰ ਹੁੰਦੇ ਹਨ।

## ਵਿਕਲਪਿਕ ਸੁਧਾਰ (ਸੈਸ਼ਨਾਂ ਵਿੱਚ ਸਾਂਝੇ)

| ਥੀਮ | ਸੁਧਾਰ | ਸੈਸ਼ਨ | ਵਾਤਾਵਰਨ / ਟੌਗਲ |
|-------|-------------|----------|--------------|
| ਨਿਰਧਾਰਿਤਤਾ | ਨਿਸ਼ਚਿਤ ਤਾਪਮਾਨ ਅਤੇ ਸਥਿਰ ਪ੍ਰੋਂਪਟ ਸੈੱਟ | 1–6 | ਸੈੱਟ ਕਰੋ `temperature=0`, `top_p=1` |
| ਟੋਕਨ ਵਰਤੋਂ ਦੀ ਦਿੱਖ | ਇਕਸਾਰ ਲਾਗਤ/ਕੁਸ਼ਲਤਾ ਸਿਖਾਉਣਾ | 1–6 | `SHOW_USAGE=1` |
| ਪਹਿਲਾਂ ਸਟ੍ਰੀਮਿੰਗ ਟੋਕਨ | ਮਹਿਸੂਸ ਕੀਤੀ ਲੇਟੈਂਸੀ ਦਾ ਮਾਪ | 1,3,4,6 | `BENCH_STREAM=1` (ਬੈਂਚਮਾਰਕ) |
| ਮੁੜ ਕੋਸ਼ਿਸ਼ ਦੀ ਮਜ਼ਬੂਤੀ | ਅਸਥਾਈ cold-start ਨੂੰ ਸੰਭਾਲਦਾ ਹੈ | ਸਾਰੇ | `RETRY_ON_FAIL=1` + `RETRY_BACKOFF` |
| ਬਹੁ-ਮਾਡਲ ਏਜੰਟ | ਭੂਮਿਕਾ ਅਨੁਸਾਰ ਵੱਖਰੀ ਵਿਸ਼ੇਸ਼ਤਾ | 5 | `AGENT_MODEL_PRIMARY`, `AGENT_MODEL_EDITOR` |
| ਅਨੁਕੂਲ ਰੂਟਿੰਗ | ਇਰਾਦਾ ਅਤੇ ਲਾਗਤ ਦੇ ਅਨੁਮਾਨ | 6 | ਉੱਚ ਪੱਧਰ ਵੱਲ ਭੇਜਣ ਦੇ ਤਰਕ ਨਾਲ ਰਾਊਟਰ ਨੂੰ ਵਧਾਓ |
| ਵੈਕਟਰ ਮੈਮੋਰੀ | ਲੰਬੇ ਸਮੇਂ ਦੀ ਅਰਥ-ਆਧਾਰਿਤ ਯਾਦ | 2,5,6 | FAISS ਜੋੜੋ/Chroma embedding ਇੰਡੈਕਸ |
| ਟ੍ਰੇਸ ਐਕਸਪੋਰਟ | ਆਡਿਟਿੰਗ ਅਤੇ ਮੁਲਾਂਕਣ | 2,5,6 | ਹਰ ਪੜਾਅ ਲਈ JSON ਲਾਈਨਾਂ ਜੋੜੋ |
| ਗੁਣਵੱਤਾ ਮਾਪਦੰਡ | ਗੁਣਾਤਮਕ ਟ੍ਰੈਕਿੰਗ | 3–6 | ਸੈਕੰਡਰੀ ਸਕੋਰਿੰਗ ਪ੍ਰੋਂਪਟ |
| ਧੂੰਆ-ਜਾਂਚਾਂ | ਵਰਕਸ਼ਾਪ ਤੋਂ ਪਹਿਲਾਂ ਤੁਰੰਤ ਪ੍ਰਮਾਣਿਕਤਾ | ਸਾਰੇ | `python Workshop/tests/smoke.py` |

### ਨਿਰਧਾਰਿਤ ਤੁਰੰਤ ਸ਼ੁਰੂਆਤ

```powershell
set FOUNDRY_LOCAL_ALIAS=qwen3-0.6b
set SHOW_USAGE=1
python Workshop\tests\smoke.py
```

ਇੱਕੋ ਜਿਹੇ ਇਨਪੁੱਟ ਦੁਹਰਾਉਣ 'ਤੇ ਟੋਕਨਾਂ ਦੀ ਗਿਣਤੀ ਸਥਿਰ ਰਹਿਣ ਦੀ ਉਮੀਦ ਕਰੋ।

### RAG ਮੁਲਾਂਕਣ (ਸੈਸ਼ਨ 2)

ਵਰਤੋ `rag_eval_ragas.py` ਇੱਕ ਛੋਟੇ ਕ੍ਰਿਤ੍ਰਿਮ ਡੇਟਾਸੈੱਟ ਉੱਤੇ ਜਵਾਬ ਦੀ ਪ੍ਰਸੰਗਿਕਤਾ, ਵਫ਼ਾਦਾਰੀ ਅਤੇ ਸੰਦਰਭ ਦੀ ਸ਼ੁੱਧਤਾ ਗਿਣਨ ਲਈ:

```powershell
cd Workshop/samples
python -m session02.rag_eval_ragas
```

ਸਵਾਲਾਂ, ਸੰਦਰਭਾਂ ਅਤੇ ਅਸਲ ਜਵਾਬਾਂ ਵਾਲੀ ਵੱਡੀ JSONL ਦੇ ਕੇ ਇਸਨੂੰ ਵਧਾਓ, ਫਿਰ ਇਸਨੂੰ Hugging Face ਵਿੱਚ ਬਦਲੋ `Dataset`.

## CLI ਕਮਾਂਡਾਂ ਦੀ ਸ਼ੁੱਧਤਾ ਬਾਰੇ ਪਰਿਸ਼ਿਸ਼ਟ

ਵਰਕਸ਼ਾਪ ਜਾਣ-ਬੁੱਝ ਕੇ ਸਿਰਫ਼ ਇਸ ਵੇਲੇ ਦਸਤਾਵੇਜ਼ਬੱਧ / ਸਥਿਰ Foundry Local CLI ਕਮਾਂਡਾਂ ਵਰਤਦੀ ਹੈ।

### ਹਵਾਲਾ ਦਿੱਤੀਆਂ ਸਥਿਰ ਕਮਾਂਡਾਂ

| ਸ਼੍ਰੇਣੀ | ਕਮਾਂਡ | ਉਦੇਸ਼ |
|----------|---------|---------|
| ਮੁੱਖ | `foundry --version` | ਇੰਸਟਾਲ ਕੀਤੇ ਸੰਸਕਰਣ ਨੂੰ ਦਿਖਾਓ |
| ਸੇਵਾ | `foundry server start` | ਸਥਾਨਕ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ (ਜੇ ਆਪਣੇ ਆਪ ਸ਼ੁਰੂ ਨਾ ਹੋਵੇ) |
| ਸੇਵਾ | `foundry server status` | ਸੇਵਾ ਦੀ ਸਥਿਤੀ ਦਿਖਾਓ |
| ਮਾਡਲ | `foundry model list` | ਕੈਟਾਲੌਗ ਦੀ ਸੂਚੀ ਦਿਖਾਓ / ਉਪਲਬਧ ਮਾਡਲ |
| ਮਾਡਲ | `foundry model download <alias>` | ਮਾਡਲ ਦੇ ਭਾਰ ਕੈਸ਼ ਵਿੱਚ ਡਾਊਨਲੋਡ ਕਰੋ |
| ਮਾਡਲ | `foundry run <alias>` | ਮਾਡਲ ਚਲਾਓ; ਲੋੜ ਪੈਣ 'ਤੇ CLI ਇਸਨੂੰ ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ |
| ਮਾਡਲ | `foundry model unload <alias>` | ਮੈਮੋਰੀ ਵਿੱਚੋਂ ਮਾਡਲ ਹਟਾਓ |
| ਮਾਡਲ | `foundry complete <model> "<prompt>"` | ਇੱਕ ਵਾਰ ਦਾ ਪ੍ਰੋਂਪਟ ਭੇਜੋ |
| ਸੇਵਾ | `foundry server stop` | Foundry Local ਸਰਵਰ ਰੋਕੋ |
| ਕੈਸ਼ | `foundry cache remove <alias>` | ਕੈਸ਼ ਕੀਤਾ ਮਾਡਲ ਹਟਾਓ |
| ਕੈਸ਼ | `foundry cache list` | ਕੈਸ਼ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਓ (ਡਾਊਨਲੋਡ ਕੀਤੇ) ਮਾਡਲ |

### ਇੱਕ-ਵਾਰੀ ਪ੍ਰੋਂਪਟ ਦਾ ਤਰੀਕਾ

ਪੁਰਾਣੇ ਹੋ ਚੁੱਕੇ `model chat` ਸਬਕਮਾਂਡ ਦੀ ਥਾਂ ਇਹ ਵਰਤੋ:

```powershell
foundry complete <alias> "Your question here"
```

ਇਹ ਇੱਕੋ ਪ੍ਰੋਂਪਟ/ਜਵਾਬ ਚੱਕਰ ਚਲਾਉਂਦਾ ਹੈ, ਫਿਰ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ।

### ਹਟਾਏ ਗਏ / ਤੋਂ ਬਚਣ ਵਾਲੇ ਤਰੀਕੇ

| ਪੁਰਾਣੇ / ਗੈਰ-ਦਸਤਾਵੇਜ਼ਬੱਧ | ਬਦਲ / ਹਦਾਇਤ |
|---------------------------|------------------------|
| `foundry model chat <model> "..."` | `foundry complete <model> "..."` |
| `foundry model list --running` | ਸਾਦਾ ਵਰਤੋ `foundry model list` |
| `foundry model list --cached` | ਵਰਤੋ `foundry cache list` |
| `foundry model stats <model>` | ਬੈਂਚਮਾਰਕ Python ਸਕ੍ਰਿਪਟ ਅਤੇ OS ਟੂਲ ਵਰਤੋ (Task Manager / `nvidia-smi`) |
| `foundry model benchmark ...` | `samples/session03/benchmark_oss_models.py` |

### ਬੈਂਚਮਾਰਕਿੰਗ ਅਤੇ ਟੈਲੀਮੈਟਰੀ

- ਲੇਟੈਂਸੀ, p95, ਟੋਕਨ/ਸਕਿੰਟ: `samples/session03/benchmark_oss_models.py`
- ਪਹਿਲੇ ਟੋਕਨ ਦੀ ਲੇਟੈਂਸੀ (ਸਟ੍ਰੀਮਿੰਗ): ਸੈੱਟ ਕਰੋ `BENCH_STREAM=1`
- ਸਰੋਤਾਂ ਦੀ ਵਰਤੋਂ: OS ਮਾਨੀਟਰ (Task Manager, Activity Monitor, `nvidia-smi`).

ਜਿਵੇਂ ਹੀ ਨਵੀਆਂ CLI ਟੈਲੀਮੈਟਰੀ ਕਮਾਂਡਾਂ ਅੱਪਸਟ੍ਰੀਮ ਵਿੱਚ ਸਥਿਰ ਹੁੰਦੀਆਂ ਹਨ, ਉਨ੍ਹਾਂ ਨੂੰ ਸੈਸ਼ਨ ਮਾਰਕਡਾਊਨ ਵਿੱਚ ਥੋੜ੍ਹੀਆਂ ਸੋਧਾਂ ਨਾਲ ਸ਼ਾਮਲ ਕੀਤਾ ਜਾ ਸਕਦਾ ਹੈ।

### ਆਟੋਮੈਟਿਕ ਲਿੰਟ ਰੋਕਥਾਮ

ਇੱਕ ਆਟੋਮੈਟਿਕ ਲਿੰਟਰ ਮਾਰਕਡਾਊਨ ਫ਼ਾਈਲਾਂ ਦੇ ਫੈਂਸ ਕੀਤੇ ਕੋਡ ਬਲਾਕਾਂ ਵਿੱਚ ਪੁਰਾਣੇ CLI ਤਰੀਕਿਆਂ ਨੂੰ ਮੁੜ ਸ਼ਾਮਲ ਹੋਣ ਤੋਂ ਰੋਕਦਾ ਹੈ:

ਸਕ੍ਰਿਪਟ: `Workshop/scripts/lint_markdown_cli.py`

ਕੋਡ ਫੈਂਸਾਂ ਦੇ ਅੰਦਰ ਪੁਰਾਣੇ ਤਰੀਕੇ ਰੋਕੇ ਜਾਂਦੇ ਹਨ।

ਸਿਫ਼ਾਰਸ਼ ਕੀਤੇ ਬਦਲ:
| ਪੁਰਾਣਾ | ਬਦਲ |
|------------|-------------|
| `foundry model chat <a> "..."` | `foundry complete <a> "..."` |
| `model list --running` | `model list` |
| `model list --cached` | `cache list` |
| `model stats` | ਬੈਂਚਮਾਰਕ ਸਕ੍ਰਿਪਟ ਅਤੇ ਸਿਸਟਮ ਟੂਲ |
| `model benchmark` | `samples/session03/benchmark_oss_models.py` |
| `model list --available` | `model list` |

ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ:
```powershell
python Workshop\scripts\lint_markdown_cli.py --verbose
```

GitHub Action: `.github/workflows/markdown-cli-lint.yml` ਹਰ push ਅਤੇ PR 'ਤੇ ਚੱਲਦਾ ਹੈ।

ਵਿਕਲਪਿਕ pre-commit hook:
```bash
echo "python Workshop/scripts/lint_markdown_cli.py" > .git/hooks/pre-commit
chmod +x .git/hooks/pre-commit
```

## CLI ਤੋਂ SDK ਵੱਲ ਤੁਰੰਤ ਮਾਈਗ੍ਰੇਸ਼ਨ ਸਾਰਣੀ

| ਕੰਮ | CLI ਦੀ ਇੱਕ-ਲਾਈਨ ਕਮਾਂਡ | SDK (Python) ਦੇ ਬਰਾਬਰ | ਨੋਟਸ |
|------|---------------|-------------------------|-------|
| ਇੱਕ ਵਾਰ ਮਾਡਲ ਚਲਾਓ (ਪ੍ਰੋਂਪਟ) | `foundry complete qwen3-0.6b "Hello"` | ਸ਼ੁਰੂ ਕਰੋ `FoundryLocalManager` ਨਾਲ `Configuration`, ਵਰਤੋ `manager.catalog.get_model("qwen3-0.6b")`, ਡਾਊਨਲੋਡ ਕਰੋ/ਇਸਨੂੰ ਲੋਡ ਕਰੋ, ਕਾਲ ਕਰੋ `manager.start_web_service()`, ਫਿਰ ਵਰਤੋ `manager.urls[0] + "/v1"` | SDK 2.5.0 ਦਾ singleton ਅਤੇ ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਤਰੀਕਾ |
| ਡਾਊਨਲੋਡ ਕਰੋ (ਕੈਸ਼) ਮਾਡਲ | `foundry model download qwen2.5-0.5b` | `model = manager.catalog.get_model("qwen2.5-0.5b"); model.download()` | SDK ਕੈਟਾਲੌਗ ਤੋਂ ਮਾਡਲ ਲੱਭੋ |
| ਕੈਟਾਲੌਗ ਦੀ ਸੂਚੀ ਦਿਖਾਓ | `foundry model list` | `# use manager for each alias or maintain known list` | CLI ਇਕੱਠੇ ਕਰਦਾ ਹੈ; SDK ਇਸ ਵੇਲੇ ਹਰ ਉਪਨਾਮ ਨੂੰ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਸਥਾਪਤ ਕਰਦਾ ਹੈ |
| ਕੈਸ਼ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਦਿਖਾਓ | `foundry cache list` | ਡਾਊਨਲੋਡ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀ ਜਾਂਚ ਲਈ Foundry Local CLI ਵਰਤੋ | SDK 2.5.0 ਕੈਟਾਲੌਗ ਰਾਹੀਂ ਮਾਡਲਾਂ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ |
| endpoint URL ਪ੍ਰਾਪਤ ਕਰੋ | (ਅਨੁਮਾਨਿਤ) | `manager.urls[0] + "/v1"` | ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਕੌਂਫ਼ਿਗਰ ਕਰਨੀ ਲਾਜ਼ਮੀ ਹੈ |
| ਮਾਡਲ ਨੂੰ ਗਰਮ ਕਰੋ | `foundry run <alias>` ਫਿਰ ਪਹਿਲਾ ਪ੍ਰੋਂਪਟ | `chat_once(alias, messages=[...])` (ਉਪਯੋਗਤਾ) | ਉਪਯੋਗਤਾ ਸ਼ੁਰੂਆਤੀ cold ਲੇਟੈਂਸੀ ਨੂੰ ਗਰਮ ਕਰਕੇ ਸੰਭਾਲਦੀ ਹੈ |
| ਲੇਟੈਂਸੀ ਮਾਪੋ | `python -m session03.benchmark_oss_models` | `import benchmark_oss_models` (ਜਾਂ ਨਵੀਂ exporter ਸਕ੍ਰਿਪਟ) | ਇਕਸਾਰ ਮਾਪਾਂ ਲਈ ਸਕ੍ਰਿਪਟ ਨੂੰ ਤਰਜੀਹ ਦਿਓ |
| ਰੋਕੋ / ਮਾਡਲ ਅਨਲੋਡ ਕਰੋ | `foundry model unload <alias>` | (ਉਪਲਬਧ ਨਹੀਂ – ਸੇਵਾ ਪ੍ਰਕਿਰਿਆ ਮੁੜ ਸ਼ੁਰੂ ਕਰੋ / ਪ੍ਰਕਿਰਿਆ) | ਆਮ ਤੌਰ 'ਤੇ ਵਰਕਸ਼ਾਪ ਦੇ ਪ੍ਰਵਾਹ ਲਈ ਲੋੜੀਂਦਾ ਨਹੀਂ |
| ਟੋਕਨ ਵਰਤੋਂ ਪ੍ਰਾਪਤ ਕਰੋ | (ਆਉਟਪੁੱਟ ਵੇਖੋ) | `resp.usage.total_tokens` | ਜੇ ਬੈਕਐਂਡ ਵਰਤੋਂ ਵਾਲਾ object ਵਾਪਸ ਕਰੇ ਤਾਂ ਮਿਲਦਾ ਹੈ |

## ਬੈਂਚਮਾਰਕ ਮਾਰਕਡਾਊਨ ਐਕਸਪੋਰਟ

ਸਕ੍ਰਿਪਟ ਵਰਤੋ `Workshop/scripts/export_benchmark_markdown.py` ਨਵਾਂ ਬੈਂਚਮਾਰਕ ਚਲਾਉਣ ਲਈ (ਉਹੀ ਤਰਕ ਜੋ `samples/session03/benchmark_oss_models.py`) ਵਰਤਦਾ ਹੈ ਅਤੇ GitHub-ਅਨੁਕੂਲ ਮਾਰਕਡਾਊਨ ਸਾਰਣੀ ਨਾਲ ਕੱਚਾ JSON ਵੀ ਬਣਾਉਂਦਾ ਹੈ।

### ਉਦਾਹਰਨ

```powershell
python Workshop\scripts\export_benchmark_markdown.py --models "qwen2.5-0.5b,mistral-7b-v0.2" --prompt "Explain retrieval augmented generation briefly." --rounds 3 --output benchmark_report.md
```

ਤਿਆਰ ਕੀਤੀਆਂ ਫ਼ਾਈਲਾਂ:
| ਫ਼ਾਈਲ | ਸਮੱਗਰੀ |
|------|----------|
| `benchmark_report.md` | ਮਾਰਕਡਾਊਨ ਸਾਰਣੀ ਅਤੇ ਵਿਆਖਿਆ ਲਈ ਸੰਕੇਤ |
| `benchmark_report.json` | ਕੱਚੇ ਮੈਟ੍ਰਿਕਸ ਦੀ ਐਰੇ (ਤੁਲਨਾ ਲਈ / ਰੁਝਾਨ ਟ੍ਰੈਕ ਕਰਨ ਲਈ) |

ਸੈੱਟ ਕਰੋ `BENCH_STREAM=1` ਜੇ ਸਮਰਥਿਤ ਹੋਵੇ ਤਾਂ ਪਹਿਲੇ ਟੋਕਨ ਦੀ ਲੇਟੈਂਸੀ ਸ਼ਾਮਲ ਕਰਨ ਲਈ ਵਾਤਾਵਰਨ ਵਿੱਚ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->