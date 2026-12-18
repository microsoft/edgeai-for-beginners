# 08. modul mintái: Foundry Local fejlesztési útmutató

## Áttekintés

Ez az átfogó gyűjtemény bemutatja mind a **Foundry Local SDK** mind a **Shell-parancs** megközelítést az éles használatra kész MI-alkalmazások létrehozásához. Minden minta az edge MI-fejlesztés különböző aspektusait szemlélteti, az alapvető REST-integrációtól a fejlett többügynökös rendszerekig.

A Python-példák a Foundry Local Python SDK 2.5.0-s verzióját használják. Inicializálják a
`FoundryLocalManager`, kifejezetten letöltik a/katalógusmodell betöltését, elindítják az
opcionális HTTP-szolgáltatást, és használják a `manager.urls[0]` OpenAI-kompatibilis kérésekhez.
A külső kliensek az alábbi által jelentett végpontot használhatják: `foundry server status`.

## Fejlesztési megközelítés: SDK vagy shell-parancsok

### A Foundry Local SDK-t akkor használja, ha:

- **Programozott vezérlés**: Teljes körű irányításra van szüksége az ügynökök életciklusa, az értékelés vagy a telepítési munkafolyamatok felett
- **Egyéni eszközök**: Automatizálást épít a Foundry Local köré (CI/CD-integráció, többügynökös összehangolás)
- **Részletes hozzáférés**: Részletes ügynök-metaadatokra, verziókezelésre vagy az értékelést futtató eszköz vezérlésére van szüksége
- **Python-integráció**: Python-központú környezetben dolgozik, vagy a Foundry logikáját szélesebb alkalmazásokba ágyazza be
- **Vállalati munkafolyamatok**: Moduláris munkafolyamatokat és megismételhető értékelési folyamatokat valósít meg, amelyek igazodnak a Microsoft referenciarchitektúráihoz

### Akkor használjon shell-parancsokat, ha:

- **Gyors tesztelés**: Gyors helyi tesztelést, kézi ügynökindítást vagy a beállítás ellenőrzését végzi
- **Egyszerű CLI**: Egyszerű CLI-műveletekre van szüksége az ügynökök elindításához/és leállításához, a naplók ellenőrzéséhez vagy alapvető értékelésekhez
- **Könnyű automatizálás**: Egyszerű automatizálást szkriptel teljes SDK-integráció nélkül
- **Gyors iteráció**: Hibakeresési és fejlesztési ciklusokhoz, különösen korlátozott erőforrású környezetekben vagy erőforráscsoport-szintű telepítéseknél
- **Beállítás és ellenőrzés**: A kezdeti környezet konfigurálása és gyors ellenőrzési feladatok

## Ajánlott eljárások és javasolt munkafolyamat

Az ügynökök életciklus-kezelésén, a függőségek nyomon követésén és a legkisebb jogosultság elvén alapuló, megismételhető folyamatokon alapulva:

### 1. fázis: Alapok és beállítás
1. **Kezdje shell-parancsokkal** a kezdeti beállításhoz és a gyors ellenőrzéshez
2. **Ellenőrizze a környezetet** CLI-eszközökkel és alapvető modelltelepítéssel
3. **Tesztelje a kapcsolatot** egyszerű REST-hívásokkal és állapotellenőrzésekkel

### 2. fázis: Fejlesztés és integráció
1. **Térjen át az SDK használatára** skálázható, nyomon követhető munkafolyamatokhoz
2. **Valósítson meg programozott vezérlést** összetett ügynök-interakciókhoz
3. **Készítsen egyéni eszközöket** közösségi használatra kész sablonokhoz és az Azure OpenAI-integrációhoz

### 3. fázis: Éles használat és skálázás
1. **Hibrid megközelítés** amely az üzemeltetéshez CLI-t, az alkalmazáslogikához pedig SDK-t használ
2. **Vállalati integráció** monitorozással, naplózással és telepítési folyamatokkal
3. **Közösségi hozzájárulás** újrafelhasználható sablonok és ajánlott eljárások révén

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->