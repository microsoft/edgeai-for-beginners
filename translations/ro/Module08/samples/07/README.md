# Foundry Local ca exemplu de API

Acest exemplu utilizează SDK-ul Python Foundry Local v2 pentru a încărca modele din catalog și a porni serviciul HTTP opțional, apoi demonstrează modele de integrare HTTP directă.

## Prezentare generală

Pe baza modelelor oficiale Foundry Local de la Microsoft, acest exemplu oferă:
- Integrare directă cu API-ul REST prin FoundryLocalManager
- Implementarea unui client HTTP personalizat
- Gestionarea modelelor și monitorizarea stării de funcționare
- Gestionarea răspunsurilor în flux și fără flux
- Gestionarea erorilor și logica de reîncercare, gata pentru producție

## Cerințe preliminare

1. **Instalarea Foundry Local**
   ```powershell
   # Install from GitHub releases
   winget install Microsoft.FoundryLocal
   ```

2. **Dependențe Python**
   ```bash
   pip install foundry-local-sdk==2.5.0 requests aiohttp
   ```
   Utilizați Python 3.11–3.13 împreună cu cerințele partajate din Module08.

## Arhitectură

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Your App      │───▶│  REST API Client │───▶│  Foundry Local  │
│                 │    │                  │    │   Service       │
│ - Custom Logic  │    │ - HTTP Requests  │    │ - Model Loading │
│ - Business Rules│    │ - Authentication │    │ - Inference     │
│ - Data Pipeline │    │ - Error Handling │    │ - Health Check  │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Caracteristici principale

### 1. **Integrare HTTP directă**
- Apeluri REST simple, fără dependențe de SDK
- Autentificare și antete personalizate
- Control deplin asupra gestionării/cererilor și răspunsurilor

### 2. **Gestionarea modelelor**
- Încărcarea și descărcarea dinamică a modelelor
- Monitorizarea stării de funcționare și verificări de stare
- Colectarea indicatorilor de performanță

### 3. **Modele pentru producție**
- Mecanisme de reîncercare cu interval de așteptare exponențial
- Întrerupător de circuit pentru toleranță la erori
- Jurnalizare și monitorizare cuprinzătoare

### 4. **Gestionarea flexibilă a răspunsurilor**
- Răspunsuri în flux pentru aplicații în timp real
- Procesare în loturi pentru scenarii cu debit ridicat
- Analizarea și validarea personalizată a răspunsurilor

## Exemple de utilizare

### Integrare API de bază
```python
from api_client import CompletionRequest, FoundryAPIClient, ResponseStatus

async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    response = await client.complete(
        CompletionRequest(prompt="Explain quantum computing", max_tokens=500)
    )
    if response.status != ResponseStatus.SUCCESS:
        raise RuntimeError(response.error_message)
    print(response.content)
```

### Integrare cu transmitere în flux
```python
# Stream responses for real-time applications
async with FoundryAPIClient(model_alias="qwen3-0.6b") as client:
    async for chunk in client.stream_complete(
        CompletionRequest(prompt="Write a story about AI", stream=True)
    ):
        if chunk.status != ResponseStatus.SUCCESS:
            raise RuntimeError(chunk.error_message)
        print(chunk.content, end="", flush=True)
```

### Monitorizarea stării de funcționare
```python
# Check service health
health = await client.health_check()
print(f"Service Status: {health.status}")
print(f"Active Models: {health.loaded_models}")
print(f"Memory Usage: {health.memory_usage}")
```

## Structura fișierelor

```
07/
├── README.md              # This documentation
├── requirements.txt       # Python dependencies
├── api_client.py         # Core API client implementation
├── health_monitor.py     # Health checking and monitoring
├── examples/
│   ├── basic_usage.py    # Simple API integration example
│   ├── streaming.py      # Streaming response example
│   ├── batch_processing.py # Batch processing example
│   └── production.py     # Production-ready implementation
└── tests/
    ├── test_api_client.py    # Unit tests for API client
    └── test_integration.py   # Integration tests
```

## Integrarea cu Microsoft Foundry Local

Acest exemplu urmează modelul SDK-ului Python Foundry Local v2.5.0:

1. **Integrarea SDK-ului**: Inițializează `Configuration` și utilizează `FoundryLocalManager` singleton-ul
2. **Puncte finale REST**: Apeluri directe către `/v1/chat/completions` și către alte puncte finale
3. **Autentificare**: Utilizează valoarea cheii API a serviciului local `none`
4. **Gestionarea modelelor**: Căutarea în catalog, descărcarea, încărcarea și descărcarea modelelor prin intermediul handle-urilor acestora
5. **Gestionarea erorilor**: Coduri și răspunsuri de eroare recomandate de Microsoft

## Primii pași

1. **Instalați dependențele**
   ```bash
   pip install -r requirements.txt
   ```

2. **Rulați exemplul de bază**
   ```bash
   python examples/basic_usage.py
   ```

3. **Încercați transmiterea în flux**
   ```bash
   python examples/streaming.py
   ```

4. **Configurarea pentru producție**
   ```bash
   python examples/production.py
   ```

## Configurare

Variabile de mediu pentru personalizare:
- `FOUNDRY_MODEL`: Modelul implicit de utilizat (implicit: "qwen3-0.6b")
- `FOUNDRY_TIMEOUT`: Expirarea solicitării în secunde (implicit: 30)
- `FOUNDRY_RETRIES`: Numărul de încercări de reîncercare (implicit: 3)
- `FOUNDRY_LOG_LEVEL`: Nivelul de jurnalizare (implicit: "INFO")

## Cele mai bune practici

1. **Gestionarea conexiunilor**: Reutilizați conexiunile HTTP pentru performanțe mai bune
2. **Gestionarea erorilor**: Implementați o logică adecvată de reîncercare cu interval de așteptare exponențial
3. **Monitorizarea resurselor**: Urmăriți utilizarea memoriei de către modele și performanța acestora
4. **Securitate**: Utilizați autentificarea adecvată chiar și pentru serviciile locale
5. **Testare**: Includeți atât teste unitare, cât și teste de integrare

## Depanare

### Probleme frecvente

**Serviciul nu răspunde**
```bash
# The sample starts the optional service and reads its URL from manager.urls.
```

**Probleme la încărcarea modelului**
```bash
# Inspect aliases with manager.catalog.list_models(); the sample downloads the selected alias.
```

**Erori de conexiune**
- Verificați dacă aliasul modelului selectat există în catalogul SDK-ului
- Verificați setările paravanului de protecție
- Asigurați-vă că antetele de autentificare sunt configurate corect

## Optimizarea performanței

1. **Gruparea conexiunilor**: Utilizați obiecte de sesiune pentru mai multe solicitări
2. **Operații asincrone**: Utilizați asyncio pentru solicitări concurente
3. **Memorarea în cache**: Memorați în cache răspunsurile modelelor, acolo unde este cazul
4. **Monitorizare**: Urmăriți timpii de răspuns și ajustați expirările

## Rezultatele învățării

După parcurgerea acestui exemplu, veți înțelege:
- Integrarea directă cu API-ul REST Foundry Local
- Modele de implementare a unui client HTTP personalizat
- Gestionarea erorilor și monitorizarea, gata pentru producție
- Arhitectura serviciului Microsoft Foundry Local
- Tehnici de optimizare a performanței pentru serviciile AI locale

## Pașii următori

- Explorați exemplul 08: Aplicație de chat pentru Windows 11
- Încercați exemplul 09: Orchestrarea mai multor agenți
- Aflați despre exemplul 10: Foundry Local ca integrare de instrumente

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->