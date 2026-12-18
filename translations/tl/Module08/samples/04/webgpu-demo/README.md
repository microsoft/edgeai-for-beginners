# Demo ng WebGPU + ONNX Runtime

Ipinapakita ng demo na ito kung paano direktang magpatakbo ng mga AI model sa browser gamit ang WebGPU para sa hardware acceleration at ONNX Runtime Web.

## Mga Ipinapakita ng Demo

- **AI na Tumatakbo sa Browser**: Patakbuhin ang mga modelo nang buo sa browser
- **Acceleration gamit ang WebGPU**: Inference na pinabilis ng hardware kapag available
- **Pagkapribado ang Prayoridad**: Walang data na umaalis sa iyong device
- **Walang Kailangang I-install**: Gumagana sa anumang katugmang browser
- **Maayos na Paglipat sa Fallback**: Gumagamit ng CPU bilang fallback kung hindi available ang WebGPU

## Mga Kinakailangan

**Pagkakatugma ng Browser:**
- Chrome/Edge 113+ na naka-enable ang WebGPU
- Suriin ang status ng WebGPU: `chrome://gpu`
- I-enable ang WebGPU sa: `chrome://flags/#enable-unsafe-webgpu`

## Pagpapatakbo ng Demo

### Opsyon 1: Lokal na Server (Inirerekomenda)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opsyon 2: VS Code Live Server

1. I-install ang extension na "Live Server" sa VS Code
2. Mag-right-click `index.html` → "Buksan gamit ang Live Server"
3. Awtomatikong bubukas ang demo sa browser

## Ano ang Makikita Mo

1. **Pagtukoy sa WebGPU**: Sinusuri ang pagkakatugma ng browser
2. **Pag-load ng Modelo**: Nagda-download at nag-i-initialize ng MNIST classifier
3. **Pagpapatakbo ng Inference**: Nagpapatakbo ng prediksyon sa sample na data
4. **Mga Sukatan ng Performance**: Ipinapakita ang oras ng pag-load at bilis ng inference
5. **Pagpapakita ng mga Resulta**: Kumpiyansa sa prediksyon at mga raw output

## Inaasahang Performance

| Execution Provider | Pag-load ng Modelo | Inference | Mga Tala |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5s | ~10-50ms | Pinabilis ng hardware |
| **CPU (WASM)** | ~2-5s | ~50-200ms | Fallback na software |

## Pag-troubleshoot

**Hindi Available ang WebGPU:**
- Mag-update sa Chrome/Edge 113+
- I-enable ang WebGPU sa `chrome://flags`
- Tiyaking napapanahon ang mga GPU driver
- Awtomatikong gagamit ng CPU bilang fallback ang demo

**Mga Error sa Pag-load:**
- Tiyaking naghahatid ka ng content gamit ang HTTP (hindi file://)
- Suriin ang koneksyon sa network para ma-download ang modelo
- Tiyaking hindi hinaharangan ng CORS ang ONNX model

**Mga Problema sa Performance:**
- Malaki ang ipinapabilis ng WebGPU kumpara sa CPU
- Maaaring mas mabagal ang unang pagpapatakbo dahil sa pag-download ng modelo
- Gagamitin sa mga susunod na pagpapatakbo ang cache ng browser

## Pagsasama sa Foundry Local

Karagdagang pagpapakita ang WebGPU demo na ito sa Foundry Local ng mga sumusunod:

- **Inference sa client side** para sa lubos na pagkapribado
- **Mga kakayahang gumana offline** kapag walang internet  
- **Pag-deploy sa edge** para sa mga kapaligirang limitado ang mga resource
- **Mga hybrid na arkitektura** na pinagsasama ang lokal at server-side na inference

Para sa mga production application, isaalang-alang ang mga sumusunod:
- Gamitin ang Foundry Local para sa server-side na inference
- Gamitin ang WebGPU para sa preprocessing sa client side/postprocessing
- Magpatupad ng matalinong pag-route sa pagitan ng lokal na/remote na inference

## Mga Teknikal na Detalye

**Ginamit na Modelo:**
- MNIST digit classifier (ONNX format)
- Input: 28x28 grayscale na mga larawan
- Output: probability distribution na may 10 klase
- Laki: ~500KB (mabilis i-download)

**ONNX Runtime Web:**
- WebGPU execution provider para sa GPU acceleration
- WASM execution provider para sa CPU fallback
- Awtomatikong pag-optimize at pag-optimize ng graph

**Mga Browser API:**
- WebGPU para sa access sa hardware
- Web Workers para sa pagproseso sa background (pagpapahusay sa hinaharap)
- WebAssembly para sa mahusay na pagkukuwenta

## Mga Susunod na Hakbang

- Subukan gamit ang mga custom na ONNX model
- Magpatupad ng aktuwal na pag-upload at pag-uuri ng larawan
- Magdagdag ng streaming inference para sa mas malalaking modelo
- Isama ang camera/input mula sa mikropono

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->