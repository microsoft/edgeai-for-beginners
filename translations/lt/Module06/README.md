# 06 skyrius: SLM agentinės sistemos: išsami apžvalga

Šiame skyriuje pristatomi DI agentai ir maži kalbos modeliai (SLMs) per tris pamokas: agentų sąvokos ir dokumentuota vietinė integracija, funkcijų iškvietimas ir Model Context Protocol (MCP). Pavyzdžiuose atskiriamas vykdomas Python kodas nuo konceptualių palyginimų, kad galėtumėte patikrinti kiekvieną API pagal naujausią dokumentaciją.

## [1 skyrius: DI agentai ir mažų kalbos modelių pagrindai](./01.IntroduceAgent.md)

Pirmajame skyriuje pristatomos agentų sąvokos, maži modeliai ir diegimo kraštiniuose įrenginiuose kompromisai. Jame pateiktas vienas dokumentuotas Python pavyzdys, kuriame naudojama Microsoft Agent Framework su Foundry Local. Palyginimai su kitomis vykdymo aplinkomis yra konceptualūs, tai nėra diegimo instrukcijos ar patikrinti API pavyzdžiai.

### Pagrindinės aptariamos sąvokos:
- **Agentų sąvokos**: Kaip modeliai, įrankiai ir programos veikia kartu
- **SLM pagrindai**: Kaip vietinio modelio dydis ir galimybės veikia įrenginio reikalavimus
- **Diegimo kraštiniuose įrenginiuose kompromisai**: Modelių formatų, aparatinės įrangos ir vietinio išvadų vykdymo aspektai
- **Dokumentuota integracija**: Python pavyzdys, kaip prijungti agentą prie Foundry Local

Pamokoje kiti vykdymo aplinkų metodai aprašomi konceptualiu lygmeniu. Netvirtinama, kad vien vietinis apdorojimas užtikrina privatumą, saugumą ar veikimą neprisijungus.

## [2 skyrius: funkcijų iškvietimas mažuose kalbos modeliuose](./02.FunctionCalling.md)

Antrajame skyriuje išsamiai nagrinėjamos **funkcijų iškvietimo galimybės**, – mechanizmas, paverčiantis statinius kalbos modelius dinaminiais DI agentais, galinčiais sąveikauti su realiuoju pasauliu. Šioje techninėje apžvalgoje aptariama visa eiga – nuo ketinimo aptikimo iki atsakymo integravimo.

### Pagrindinės įgyvendinimo sritys:
- **Nuosekli darbo eiga**: Išsamiai nagrinėjama įrankių integracija, funkcijų apibrėžimas, ketinimo aptikimas, JSON išvesties generavimas ir išorinis vykdymas
- **Foundry Local integracija**: Python pavyzdys, kuriame naudojamas dabartinis SDK ir su OpenAI suderinama įrankių iškvietimo užklausos forma
- **Konceptualūs šablonai**: Pasirinktinių įrankių, kelių etapų darbo eigų ir programos pusėje atliekamo tikrinimo pavyzdžiai
- **Apsvarstymai diegiant gamybinėje aplinkoje**: Užklausų dažnio ribojimas, audito žurnalų registravimas, saugumo priemonės ir našumo optimizavimo strategijos

Pamokoje atskiriamas vykdomas Foundry Local pavyzdys nuo konceptualių arba išoriškai talpinamų integracijų, kurioms reikia atskiros naujausios paketų ir paslaugų sąrankos.

## [3 skyrius: Model Context Protocol (MCP) integracija](./03.IntroduceMCP.md)

Paskutiniame skyriuje pristatomas **Model Context Protocol (MCP)**, – atviras standartas, skirtas DI programoms sujungti su įrankiais ir duomenimis. Pavyzdžiuose naudojamas oficialus Python SDK `mcp` 2.3.0 ir aptariamos stdio bei dabartinė Streamable HTTP transporto priemonė.

### Svarbiausi integracijos aspektai:
- **Protokolo architektūra**: Prieglobos programos, klientai, serveriai ir jų teikiami įrankiai, ištekliai bei užklausų šablonai
- **Dabartinė protokolo eiga**: Aptikimo metaduomenys, būsenos neišsaugančios HTTP POST užklausos ir su konkrečia užklausa susieti atsakymai
- **Transporto priemonės**: stdio vietiniams antriniams procesams ir Streamable HTTP tinklo prieigai; senasis GET srautas yra pasenęs
- **Saugumas**: Origin patvirtinimas, susiejimas su vietiniu adresu, autentifikavimas, nepatikima įrankių išvestis ir smėliadėžės naudojimas

MCP nepriklauso nuo modelio dydžio ar teikėjo. Prisijungus prie serverio, jo įrankiai automatiškai netampa saugūs; prieglobos programa turi tikrinti išvestis ir kontroliuoti leidimus.

## Strateginės pasekmės

Šie trys skyriai nuosekliai nagrinėja agentų pagrindus, funkcijų iškvietimą ir MCP sąveikumą:

- **Modelio pasirinkimas** derina užduočių kokybę su įrenginio apribojimais
- **Programos valdomi įrankiai** gali išplėsti modelio galimybes
- **MCP** suteikia bendrą protokolą klientams ir serveriams sujungti
- **Saugumo kontrolės priemonės** lieka programos ir serverio atsakomybe

Pamokose, kai įmanoma, naudojama dokumentuota vietinė integracija, o nepatikrinti kodo šablonai aiškiai įvardijami kaip konceptualūs. Prieš pritaikydami pavyzdžius programoje, patikrinkite paketų versijas, modelio galimybes ir saugumo veikimą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->