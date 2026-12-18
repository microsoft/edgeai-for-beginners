# 08 modulis. „Foundry Local“ pavyzdžiai: kūrimo vadovas

## Apžvalga

Šiame išsamiame rinkinyje pateikiami ir **„Foundry Local“ SDK** ir **komandinės eilutės** metodai, skirti kurti gamybai paruoštas DI programas. Kiekviename pavyzdyje parodomi skirtingi DI kūrimo kraštiniuose įrenginiuose aspektai – nuo bazinės REST integracijos iki pažangių kelių agentų sistemų.

„Python“ pavyzdžiuose naudojamas „Foundry Local“ „Python“ SDK 2.5.0. Jie inicijuoja
`FoundryLocalManager`, aiškiai atsisiunčia/katalogo modelį, jį įkelia ir paleidžia
pasirenkamą HTTP paslaugą bei naudoja `manager.urls[0]` su „OpenAI“ suderinamoms užklausoms.
Išoriniai klientai gali naudoti galinį punktą, kurį nurodo `foundry server status`.

## Kūrimo metodas: SDK ar komandinės eilutės komandos

### Naudokite „Foundry Local“ SDK, kai:

- **Programinis valdymas**: reikia visiškai valdyti agento gyvavimo ciklą, vertinimą ar diegimo darbo eigas
- **Individualūs įrankiai**: kuriate automatizavimą aplink „Foundry Local“ (CI//CD integraciją, kelių agentų orkestravimą)
- **Išsami prieigos kontrolė**: reikia išsamios agento metaduomenų, versijų ar vertinimo vykdiklio valdymo kontrolės
- **„Python“ integracija**: dirbate aplinkose, kuriose daug naudojama „Python“, arba įtraukiate „Foundry“ logiką į platesnes programas
- **Įmonės darbo eigos**: kuriate modulines darbo eigas ir atkuriamus vertinimo procesus, suderintus su „Microsoft“ etaloninėmis architektūromis

### Naudokite komandinės eilutės komandas, kai:

- **Greitas testavimas**: atliekate greitus vietinius bandymus, rankiniu būdu paleidžiate agentus arba tikrinate sąranką
- **Paprastas CLI naudojimas**: reikia paprastų CLI operacijų agentams paleisti/ir sustabdyti, žurnalams tikrinti ar baziniams vertinimams atlikti
- **Paprastas automatizavimas**: kuriate paprastus automatizavimo scenarijus, kuriems nereikia visavertės SDK integracijos
- **Greita iteracija**: derinate ir kuriate, ypač ribotų išteklių aplinkose arba diegdami išteklių grupės lygmeniu
- **Sąranka ir tikrinimas**: pradinis aplinkos konfigūravimas ir greitos patikros

## Geriausia praktika ir rekomenduojama darbo eiga

Remiantis agentų gyvavimo ciklo valdymo, priklausomybių sekimo ir mažiausių privilegijų principu pagrįsto atkuriamumo principais:

### 1 etapas: pagrindai ir sąranka
1. **Pradėkite nuo komandų eilutės komandų** pradinei sąrankai ir greitam patikrinimui
2. **Patikrinkite aplinką** naudodami CLI įrankius ir atlikdami bazinį modelio diegimą
3. **Patikrinkite ryšį** atlikdami paprastas REST užklausas ir būklės patikras

### 2 etapas: kūrimas ir integravimas
1. **Pereikite prie SDK** kad darbo eigos būtų plečiamos ir atsekamos
2. **Įgyvendinkite programinį valdymą** sudėtingoms agentų sąveikoms
3. **Kurkite individualius įrankius** bendruomenės šablonams ir „Azure OpenAI“ integracijai

### 3 etapas: gamyba ir mastelio didinimas
1. **Hibridinis metodas** derinant CLI operacijoms ir SDK programos logikai
2. **Įmonės integracija** su stebėsena, registravimu ir diegimo procesais
3. **Bendruomenės indėlis** dalijantis pakartotinai naudojamais šablonais ir geriausia praktika

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->