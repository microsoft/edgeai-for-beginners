# Moodul 08 näited: Foundry Locali arendusjuhend

## Ülevaade

See põhjalik näidiskogu tutvustab nii **Foundry Local SDK** kui ka **Shelli käsud** lähenemisi tootmisvalmis tehisintellektirakenduste loomiseks. Iga näide tutvustab servtehisintellekti arenduse eri aspekte alates REST-i põhiintegratsioonist kuni täiustatud mitmeagendisüsteemideni.

Pythoni näidetes kasutatakse Foundry Local Python SDK versiooni 2.5.0. Need lähtestavad
`FoundryLocalManager`, laadivad selgesõnaliselt alla/kataloogi mudeli, käivitavad
valikulise HTTP-teenuse ja kasutavad `manager.urls[0]` OpenAI-ga ühilduvate päringute jaoks.
Välised kliendid saavad kasutada lõpp-punkti, millest annab teada `foundry server status`.

## Arendusviis: SDK vs käsureakäsud

### Kasuta Foundry Local SDK-d, kui:

- **Programmiliselt juhitav**: vajad täielikku kontrolli agentide elutsükli, hindamise või juurutamise töövoogude üle
- **Kohandatud tööriistad**: lood Foundry Locali ümber automatiseerimist (CI/CD-integratsioon, mitme agendi orkestreerimine)
- **Üksikasjalik ligipääs**: vajad agentide üksikasjalikke metaandmeid, versioonimist või hindamise käitaja juhtimist
- **Pythoni integratsioon**: töötad peamiselt Pythoni keskkondades või põimid Foundry loogika suurematesse rakendustesse
- **Ettevõtte töövood**: lood Microsofti viitearhitektuuridega kooskõlas olevaid modulaarseid töövooge ja korratavaid hindamistorustikke

### Kasuta shelli käske, kui:

- **Kiirtestimine**: teed kiireid kohalikke teste, käivitad agente käsitsi või kontrollid seadistust
- **CLI lihtsus**: vajad lihtsaid CLI-toiminguid agentide käivitamiseks/ja peatamiseks, logide kontrollimiseks või lihtsate hindamiste tegemiseks
- **Kerge automatiseerimine**: skriptid lihtsat automatiseerimist, ilma et oleks vaja täielikku SDK-integratsiooni
- **Kiire arendustsükkel**: silud ja arendad, eriti piiratud keskkondades või ressursirühma tasemel juurutustes
- **Seadistamine ja valideerimine**: keskkonna esmane seadistamine ja kiirkontrollid

## Head tavad ja soovitatav töövoog

Lähtudes agentide elutsükli haldamise, sõltuvuste jälgimise ja vähimate õigustega korratavuse põhimõtetest:

### 1. etapp: alused ja seadistamine
1. **Alusta shelli käskudega** esmaseks seadistamiseks ja kiireks valideerimiseks
2. **Kontrolli keskkonda** CLI-tööriistade ja mudeli lihtsa juurutamise abil
3. **Testi ühenduvust** lihtsate REST-päringute ja tervisekontrollidega

### 2. etapp: arendus ja integratsioon
1. **Võta kasutusele SDK** skaleeritavate ja jälgitavate töövoogude jaoks
2. **Rakenda programmilist juhtimist** keerukate agentidevaheliste interaktsioonide jaoks
3. **Loo kohandatud tööriistu** kogukonnale sobivate mallide ja Azure OpenAI integratsiooni jaoks

### 3. etapp: tootmine ja skaleerimine
1. **Hübriidne lähenemine** kasutades CLI-d toiminguteks ja SDK-d rakenduse loogika jaoks
2. **Ettevõtte integratsioon** seire, logimise ja juurutustorustikega
3. **Kogukonna panus** taaskasutatavate mallide ja heade tavade kaudu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->