# Kabanata 06: Mga Agentic System na SLM: Komprehensibong Pangkalahatang-ideya

Ipinapakilala ng kabanatang ito ang mga AI agent at Small Language Model (SLM) sa pamamagitan ng tatlong aralin: mga konsepto ng agent at isang dokumentadong lokal na integrasyon, pagtawag ng function, at ang Model Context Protocol (MCP). Tinutukoy ng mga halimbawa kung alin ang naipapatakbong Python at alin ang mga konseptuwal na paghahambing para masuri mo ang bawat API batay sa kasalukuyang dokumentasyon nito.

## [Seksyon 1: Mga Batayan ng AI Agent at Small Language Model](./01.IntroduceAgent.md)

Ipinapakilala ng unang seksyon ang mga konsepto ng agent, maliliit na modelo, at mga kompromiso sa edge deployment. May kasama itong isang dokumentadong Python halimbawa na gumagamit ng Microsoft Agent Framework kasama ang Foundry Local. Konseptuwal ang mga paghahambing sa iba pang runtime, hindi mga tagubilin sa pag-install o beripikadong halimbawa ng API.

### Mga Pangunahing Konseptong Tatalakayin:
- **Mga konsepto ng agent**: Kung paano nagtutulungan ang mga modelo, tool, at application
- **Mga batayan ng SLM**: Kung paano naaapektuhan ng laki at kakayahan ng lokal na modelo ang mga kinakailangan ng device
- **Mga kompromiso sa edge deployment**: Mga konsiderasyon para sa mga format ng modelo, hardware, at lokal na inference
- **Dokumentadong integrasyon**: Isang Python halimbawa para ikonekta ang isang agent sa Foundry Local

Inilalarawan ng aralin ang iba pang pamamaraan ng runtime sa konseptuwal na antas. Hindi nito sinasabing sapat na ang lokal na pagproseso upang matiyak ang privacy, seguridad, o operasyon nang walang internet.

## [Seksyon 2: Pagtawag ng Function sa Small Language Model](./02.FunctionCalling.md)

Malalim na sinisiyasat ng ikalawang seksyon ang **mga kakayahan sa pagtawag ng function**, ang mekanismong nagbabago sa mga static na language model upang maging mga dynamic na AI agent na kayang makipag-ugnayan sa totoong mundo. Sinasaklaw ng teknikal na masusing pagsusuring ito ang buong daloy ng trabaho, mula sa pagtukoy ng layunin hanggang sa pagsasama ng tugon.

### Mga Pangunahing Bahagi ng Implementasyon:
- **Sistematikong daloy ng trabaho**: Detalyadong pagtalakay sa integrasyon ng tool, depinisyon ng function, pagtukoy ng layunin, pagbuo ng JSON output, at panlabas na pagpapatupad
- **Integrasyon sa Foundry Local**: Isang Python halimbawa na gumagamit ng kasalukuyang SDK at istruktura ng kahilingan sa pagtawag ng tool na compatible sa OpenAI
- **Mga konseptuwal na padron**: Mga halimbawa ng mga custom na tool, maraming-hakbang na daloy ng trabaho, at pagpapatunay sa panig ng application
- **Mga konsiderasyon sa produksyon**: Paglilimita sa rate, pag-log ng audit, mga hakbang sa seguridad, at mga estratehiya sa pag-optimize ng performance

Ipinagkakaiba sa aralin ang naipapatakbong halimbawa ng Foundry Local sa mga konseptuwal o naka-host sa labas na integrasyon, na nangangailangan ng sarili nitong napapanahong pag-setup ng package at serbisyo.

## [Seksyon 3: Model Context Protocol (MCP) na Integrasyon](./03.IntroduceMCP.md)

Ipinapakilala ng huling seksyon ang **Model Context Protocol (MCP)**, isang bukas na pamantayan para ikonekta ang mga AI application sa mga tool at datos. Ginagamit ng mga halimbawa nito ang opisyal na Python SDK `mcp` 2.3.0 at tinatalakay ang stdio at ang kasalukuyang Streamable HTTP transport.

### Mga Tampok ng Integrasyon:
- **Arkitektura ng protocol**: Mga host, client, server, at mga tool, resource, at prompt na inilalantad ng mga ito
- **Kasalukuyang daloy ng protocol**: Metadata para sa pagtuklas, mga stateless na kahilingan sa HTTP POST, at mga tugong para sa saklaw ng kahilingan
- **Mga transport**: stdio para sa mga lokal na subprocess at Streamable HTTP para sa access sa network; legacy na ang lumang GET stream
- **Seguridad**: Pagpapatunay ng Origin, lokal na binding, authentication, hindi pinagkakatiwalaang output ng tool, at sandboxing

Hindi nakadepende ang MCP sa laki o provider ng modelo. Hindi awtomatikong ginagawang ligtas ng pagkonekta sa isang server ang mga tool nito; kailangang patunayan ng host application ang mga output at kontrolin ang mga pahintulot.

## Mga Estratehikong Implikasyon

Sama-samang binubuo ng tatlong seksyong ito ang pagtalakay mula sa mga batayan ng agent, patungo sa pagtawag ng function, hanggang sa interoperability ng MCP:

- **Pagpili ng modelo** binabalanse ang kalidad ng gawain at mga limitasyon ng device
- **Mga tool na kontrolado ng application** ay maaaring magpalawak sa mga kakayahan ng modelo
- **MCP** nagbibigay ng iisang protocol para sa pagkonekta ng mga client at server
- **Mga kontrol sa seguridad** ay nananatiling responsibilidad ng application at server

Ginagamit sa mga aralin ang dokumentadong lokal na integrasyon kung mayroon nito, at malinaw na tinutukoy bilang konseptuwal ang mga padron ng code na hindi beripikado. Kumpirmahin ang mga bersyon ng package, kakayahan ng modelo, at gawi sa seguridad bago iakma ang mga halimbawa sa isang application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->