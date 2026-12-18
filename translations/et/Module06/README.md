# Peatükk 06: SLM-i agendisüsteemid: põhjalik ülevaade

See peatükk tutvustab tehisintellekti agente ja väikeseid keelemudeleid (SLM-e) kolme õppetunni kaudu: agendi mõisted ja dokumenteeritud kohalik integratsioon, funktsioonide kutsumine ning Model Context Protocol (MCP). Näidetes eristatakse käivitatavat Pythoni koodi kontseptuaalsetest võrdlustest, et saaksite kontrollida iga API vastavust selle kehtivale dokumentatsioonile.

## [Jaotis 1: tehisintellekti agentide ja väikeste keelemudelite alused](./01.IntroduceAgent.md)

Esimeses jaotises tutvustatakse agentide mõisteid, väikeseid mudeleid ja servaarvutuse juurutamisega seotud kompromisse. See sisaldab üht dokumenteeritud Pythoni näidet Microsoft Agent Frameworki ühendamiseks Foundry Localiga. Võrdlused teiste käituskeskkondadega on kontseptuaalsed, mitte paigaldusjuhised ega kontrollitud API näited.

### Käsitletavad põhimõisted:
- **Agentide mõisted**: Kuidas mudelid, tööriistad ja rakendused koos toimivad
- **SLM-i alused**: Kuidas kohaliku mudeli suurus ja võimekus mõjutavad seadme nõudeid
- **Servaarvutuse juurutamise kompromissid**: Mudelivormingute, riistvara ja kohaliku inferentsiga seotud kaalutlused
- **Dokumenteeritud integratsioon**: Pythoni näide agendi ühendamiseks Foundry Localiga

Õppetunnis kirjeldatakse teisi käituskeskkondade lahendusi kontseptuaalsel tasemel. Selles ei väideta, et üksnes kohalik töötlemine tagab privaatsuse, turvalisuse või võrguühenduseta toimimise.

## [Jaotis 2: funktsioonide kutsumine väikestes keelemudelites](./02.FunctionCalling.md)

Teises jaotises uuritakse põhjalikult **funktsioonide kutsumise võimalusi**, mehhanismi, mis muudab staatilised keelemudelid dünaamilisteks tehisintellekti agentideks, mis suudavad pärismaailmaga suhelda. See tehniline süvavaatlus käsitleb kogu töövoogu alates kavatsuse tuvastamisest kuni vastuse integreerimiseni.

### Rakendamise põhivaldkonnad:
- **Süstemaatiline töövoog**: Tööriistade integreerimise, funktsioonide määratlemise, kavatsuse tuvastamise, JSON-väljundi genereerimise ja välise käivitamise üksikasjalik käsitlus
- **Foundry Locali integratsioon**: Pythoni näide, mis kasutab praegust SDK-d ja OpenAI-ga ühilduvat tööriistakutse päringu vormingut
- **Kontseptuaalsed mustrid**: Kohandatud tööriistade, mitmeetapiliste töövoogude ja rakendusepoolse valideerimise näited
- **Tootmiskeskkonna kaalutlused**: Päringupiirangud, auditilogimine, turvameetmed ja jõudluse optimeerimise strateegiad

Õppetunnis eristatakse käivitatavat Foundry Locali näidet kontseptuaalsetest või väliselt majutatud integratsioonidest, mille jaoks on vaja eraldi ajakohast paketi- ja teenusekonfiguratsiooni.

## [Jaotis 3: Model Context Protocol (MCP) integratsioon](./03.IntroduceMCP.md)

Viimases jaotises tutvustatakse **Model Context Protocoli (MCP-d)**, avatud standardit tehisintellektirakenduste ühendamiseks tööriistade ja andmetega. Näidetes kasutatakse ametlikku Pythoni SDK-d `mcp` versiooniga 2.3.0 ning käsitletakse stdio't ja praegust Streamable HTTP transporti.

### Integratsiooni põhipunktid:
- **Protokolli arhitektuur**: Hostid, kliendid, serverid ning nende pakutavad tööriistad, ressursid ja viibad
- **Protokolli praegune voog**: Avastamise metaandmed, olekuta HTTP POST-päringud ja päringupõhised vastused
- **Transpordiviisid**: stdio kohalike alamprotsesside jaoks ja Streamable HTTP võrgupääsuks; vana GET-voog on pärandlahendus
- **Turvalisus**: Päritolu valideerimine, kohaliku liidese külge sidumine, autentimine, ebausaldusväärne tööriistaväljund ja liivakastimine

MCP ei sõltu mudeli suurusest ega pakkujast. Serveriga ühendamine ei muuda selle tööriistu automaatselt ohutuks; hostrakendus peab väljundeid valideerima ja õigusi kontrollima.

## Strateegilised järeldused

Need kolm jaotist moodustavad terviku, mis liigub agentide alusteadmistest funktsioonide kutsumise kaudu MCP koostalitlusvõimeni:

- **Mudeli valik** tasakaalustab ülesande kvaliteedi ja seadme piiranguid
- **Rakenduse juhitavad tööriistad** võivad mudeli võimekust laiendada
- **MCP** pakub klientide ja serverite ühendamiseks ühist protokolli
- **Turvakontrollid** jäävad rakenduse ja serveri vastutusalasse

Õppetundides kasutatakse võimaluse korral dokumenteeritud kohalikku integratsiooni ning kontrollimata koodimustrid märgitakse selgelt kontseptuaalseteks. Enne näidete rakendusega kohandamist kontrollige pakettide versioone, mudeli võimekust ja turvakäitumist.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->