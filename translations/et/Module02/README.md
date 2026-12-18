# Peatükk 02: väikeste keelemudelite alused 

See põhjalik aluseid loov peatükk tutvustab väikeseid keelemudeleid (SLM-id), käsitledes teoreetilisi põhimõtteid, praktilisi rakendusstrateegiaid ja tootmiskeskkonnaks valmis juurutuslahendusi. Peatükk loob vajaliku teadmistebaasi tänapäevaste tõhusate tehisintellektiarhitektuuride mõistmiseks ja nende strateegiliseks juurutamiseks eri arvutuskeskkondades.

## Peatüki ülesehitus ja järkjärgulise õppimise raamistik

### **[1. jaotis: Microsofti Phi mudeliperekonna alused](./01.PhiFamily.md)**
Avajaotis tutvustab Microsofti murrangulist Phi mudeliperekonda ning näitab, kuidas kompaktsed ja tõhusad mudelid saavutavad märkimisväärseid tulemusi, kasutades samal ajal oluliselt vähem arvutusressursse. See aluseid loov jaotis käsitleb järgmist:

- **Disainifilosoofia areng**: Microsofti Phi mudeliperekonna arengu põhjalik käsitlus Phi-1-st Phi-4-ni, rõhuasetusega revolutsioonilisel „õpiku kvaliteediga“ treeningumeetodil ja järeldamise ajal skaleerimisel
- **Tõhusus esikohal arhitektuuris**: Parameetrite tõhusa kasutamise optimeerimise, multimodaalse integratsiooni võimaluste ning protsessorite, graafikaprotsessorite ja servaseadmete jaoks tehtud optimeerimiste üksikasjalik analüüs
- **Spetsialiseeritud võimekused**: Phi mudelivariantide põhjalik käsitlus ning eraldi sissejuhatus Phi Silica ja selle toetatud Windowsi API kohta

See jaotis kinnistab põhimõtte, et uuenduslike treeningumeetodite ja arhitektuuri optimeerimise abil saavad mudeli tõhusus ja võimekus üheskoos eksisteerida.

### **[2. jaotis: Qweni mudeliperekonna alused](./02.QwenFamily.md)**
Teine jaotis tutvustab Alibaba Qweni mudeliperekonda ja selle saadaolevaid kaalude komplekte. Enne mudelivariandi kasutamist või levitamist kontrollige selle litsentsi. Põhiteemad on järgmised:

- **Ülevaade mudeliperekonnast**: Valitud Qweni põlvkondade ja nende dokumenteeritud võimekuste tutvustus
- **Täiustatud arutlusvõime arhitektuur**: Qwen3 uuendusliku „mõtlemisrežiimi“ võimekuste, ekspertide segu teostuste ja kodeerimiseks mõeldud spetsialiseeritud variantide üksikasjalik käsitlus (Qwen-Coder) ja matemaatika jaoks (Qwen-Math)
- **Skaleeritavad juurutusvõimalused**: Parameetrite arvude põhjalik analüüs vahemikus 0,5B kuni 235B, mis võimaldab juurutamist nii mobiilseadmetes kui ka ettevõtete klastrites

Jaotis rõhutab mudeli valimist ja juurutusvõimalusi ning seda, kui oluline on kontrollida iga variandi mudelikaarti ja litsentsi.

### **[3. jaotis: Gemma mudeliperekonna alused](./03.GemmaFamily.md)**
Kolmas jaotis tutvustab Google'i avatud kaaludega Gemma mudeleid, mis on saadaval Google'i Gemma tingimuste alusel. Jaotis käsitleb järgmist:

- **Teaduspõhine innovatsioon**: Gemma 3 ja Gemma 3n arhitektuuride põhjalik käsitlus, sealhulgas murranguline kihtidepõhine manustamine (PLE) tehnoloogia ja mobiilseadmetele keskenduvad optimeerimisstrateegiad
- **Multimodaalsed võimalused**: Nägemise ja keele integreerimise, heli töötlemise võimekuste ning funktsioonikutsete üksikasjalik käsitlus, mis võimaldab luua terviklikke tehisintellektikogemusi
- **Mobiilseadmetele suunatud mudelid**: Ülevaade Gemma 3n variantidest ja meeldetuletus kontrollida käituskeskkonnast sõltuvaid mälunõudeid

See jaotis näitab, kuidas tipptasemel teadustööst saab luua praktilisi ja kättesaadavaid tehisintellektilahendusi, mis võimaldavad uusi rakenduskategooriaid.

### **[4. jaotis: BitNETi mudeliperekonna alused](./04.BitNETFamily.md)**
Neljas jaotis tutvustab Microsofti revolutsioonilist lähenemist 1-bitisele kvantimisele, mis tähistab ülitõhusa tehisintellekti juurutamise esirinda. See edasijõudnutele mõeldud jaotis käsitleb järgmist:

- **Revolutsiooniline kvantimine**: Ternaarseid kaale kasutava 1,58-bitise kvantimise põhjalik käsitlus {-1, 0, +1}, mis võimaldab saavutada 1,37–6,17-kordse kiirenduse ja vähendada energiakulu 55–82%
- **Optimeeritud järeldusraamistik**: bitnet.cpp teostuse üksikasjalik käsitlus, sealhulgas [https://github.com/microsoft/BitNet](https://github.com/microsoft/BitNet), spetsiaalsed tuumad ja platvormideülesed optimeerimised, mis tagavad enneolematu tõhususe kasvu
- **Säästva tehisintellekti eestvedamine**: Keskkonnakasu, juurutusvõimaluste laialdasemaks muutmise ja äärmusliku tõhususe abil võimaldatud uute rakendusstsenaariumide põhjalik analüüs

See jaotis näitab, kuidas revolutsioonilised kvantimismeetodid saavad tehisintellekti tõhusust märkimisväärselt parandada, säilitades samal ajal konkurentsivõimelise jõudluse.

### **[5. jaotis: Microsofti Mu mudeli alused](./05.mumodel.md)**
Viies jaotis käsitleb Microsofti murrangulist Mu mudelit, mis on loodud spetsiaalselt seadmesiseseks kasutamiseks Windowsis. See spetsialiseeritud jaotis käsitleb järgmist:

- **Seadmekeskne arhitektuur**: Microsofti spetsiaalse, Windows 11 seadmetesse sisseehitatud seadmesisese mudeli põhjalik käsitlus
- **Süsteemiintegratsioon**: Windows 11-ga tiheda integratsiooni üksikasjalik analüüs, mis näitab, kuidas tehisintellekt saab algupärase teostuse kaudu süsteemi funktsioone täiustada
- **Privaatsust säilitav disain**: Võrguühenduseta töötamise, kohaliku töötlemise ja privaatsuskeskse arhitektuuri põhjalik käsitlus, mis hoiab kasutajaandmed seadmes

See jaotis tutvustab Phi Silica kasutamist Windowsi arenduses. Saadavus ja kiirendus sõltuvad toetatud Windowsi versioonist ja seadmest; enne juurutuse sihtkeskkonna valimist tutvuge ametliku dokumentatsiooniga.

### **[6. jaotis: Phi Silica alused](./06.phisilica.md)**
Lõpujaotis tutvustab Microsofti Phi Silicat, seadmesisest mudelit, mis on toetatud seadmetes saadaval Windows AI API-de kaudu. Jaotis käsitleb järgmist:

- **Seadmete tugi**: Kuidas kontrollida kehtivaid Windowsi ja riistvara nõudeid
- **Jõudlus**: Miks mõõtmistulemused sõltuvad seadmest, töökoormusest ja sellest, kas järeldamiseks kasutatakse NPU-d või GPU-d
- **Arendajate integratsioon**: Lingid toetatud Windows AI API-le ja selle ajakohastele näidetele

See jaotis viitab ajakohasele Windowsi dokumentatsioonile, selle asemel et eeldada kindlat kiirust, energiakulu või API funktsionaalsust.

## Põhjalikud õpitulemused

Selle aluseid loova peatüki läbimisel omandavad lugejad põhjalikud teadmised järgmistes valdkondades:

1. **Arhitektuuri mõistmine**: Erinevate SLM-ide disainifilosoofiate ja nende juurutusstsenaariumidele avaldatava mõju põhjalik mõistmine
2. **Jõudluse ja tõhususe tasakaal**: Võime teha strateegilisi otsuseid sobivate mudeliarhitektuuride valimiseks, lähtudes arvutusressursside piirangutest ja jõudlusnõuetest
3. **Paindlik juurutamine**: Võrrelge Phi, Qweni, Gemma, BitNeti ja μModeli perekondade mudelite võimekusi, riistvaranõudeid ja litsentsitingimusi
4. **Tulevikku suunatud vaade**: Ülevaade tõhusa tehisintellektiarhitektuuri esilekerkivatest suundumustest ja nende mõjust järgmise põlvkonna juurutusstrateegiatele

## Praktilise rakendamise fookus

Peatükis keskendutakse läbivalt tugevalt praktilisele poolele ning käsitletakse järgmist:

- **Täielikud koodinäited**: Tootmiskeskkonnaks valmis rakendusnäited iga mudeliperekonna kohta, sealhulgas peenhäälestuse protseduurid, optimeerimisstrateegiad ja juurutuskonfiguratsioonid
- **Põhjalik võrdlustestimine**: Üksikasjalikud jõudlusvõrdlused eri mudeliarhitektuuride vahel, sealhulgas tõhususnäitajad, võimekuse hinnangud ja kasutusjuhtude optimeerimine
- **Ettevõttetaseme turvalisus**: Tootmiskeskkonna nõuetele vastavad turvalahendused, seirestrateegiad ja töökindla juurutamise parimad tavad
- **Raamistikega integreerimine**: Praktilised juhised integreerimiseks populaarsete raamistikega, sealhulgas Hugging Face Transformers, vLLM, ONNX Runtime ja spetsiaalsed optimeerimistööriistad

## Tehnoloogia strateegiline tegevuskava

Peatüki lõpus esitatakse tulevikku suunatud analüüs järgmiste teemade kohta:

- **Arhitektuuri areng**: Tõhusate mudelite disaini ja optimeerimise esilekerkivad suundumused
- **Riistvaraga integreerimine**: Spetsialiseeritud tehisintellektikiirendite areng ja selle mõju juurutusstrateegiatele
- **Ökosüsteemi areng**: Standardimispüüdlused ja koostalitlusvõime parandamine eri mudeliperekondade vahel
- **Ettevõtete kasutuselevõtt**: Organisatsioonide tehisintellekti juurutamise kavandamise strateegilised kaalutlused

## Tegelikud rakendusstsenaariumid

Iga jaotis käsitleb põhjalikult praktilisi rakendusi:

- **Mobiil- ja servaarvutus**: Optimeeritud juurutusstrateegiad piiratud ressurssidega keskkondade jaoks
- **Ettevõtterakendused**: Skaleeritavad lahendused ärianalüüsi, automatiseerimise ja klienditeeninduse jaoks
- **Haridustehnoloogia**: Kättesaadav tehisintellekt personaliseeritud õppeks ja sisu loomiseks
- **Üleilmne juurutamine**: Mitmekeelsed ja kultuuridevahelised tehisintellektirakendused

## Tehnilise tipptaseme standardid

Peatükis rõhutatakse tootmiskeskkonnaks valmis rakendamist järgmiste teemade kaudu:

- **Optimeerimise valdamine**: Täiustatud kvantimismeetodid, järeldamise optimeerimine ja ressursside haldamine
- **Jõudluse seire**: Mõõdikute põhjalik kogumine, häiresüsteemid ja jõudlusanalüüs
- **Turvalisuse rakendamine**: Ettevõttetaseme turvameetmed, privaatsuse kaitse ja vastavusraamistikud
- **Skaleeritavuse kavandamine**: Horisontaalse ja vertikaalse skaleerimise strateegiad kasvavate arvutusvajaduste jaoks

See aluseid loov peatükk on hädavajalik eeldus SLM-ide täiustatud juurutusstrateegiate õppimiseks ning loob nii teoreetilise arusaama kui ka edukaks rakendamiseks vajalikud praktilised oskused. Põhjalik käsitlus aitab lugejatel teha teadlikke arhitektuurilisi otsuseid ja rakendada töökindlaid ning tõhusaid tehisintellektilahendusi, mis vastavad konkreetse organisatsiooni vajadustele ja valmistavad samal ajal ette tulevasteks tehnoloogilisteks arenguteks.

Peatükk ühendab tipptasemel tehisintellektiuuringud juurutamise tegelikkusega ning rõhutab, et tänapäevased SLM-arhitektuurid suudavad pakkuda erakordset jõudlust, säilitades samal ajal töö tõhususe, kulutõhususe ja keskkonnasäästlikkuse.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->