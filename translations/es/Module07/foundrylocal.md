# Foundry Local en Windows y Mac

Esta guía te ayuda a instalar, ejecutar e integrar Microsoft Foundry Local en Windows y Mac. Todos los pasos y comandos se han validado con la documentación de Microsoft Learn.

- Comenzar: https://learn.microsoft.com/azure/ai-foundry/foundry-local/get-started
- Arquitectura: https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture
- Referencia de CLI: https://learn.microsoft.com/azure/ai-foundry/foundry-local/reference/reference-cli
- Integrar SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks
- Compilar modelos HF (BYOM): https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models
- IA de Windows: local frente a la nube: https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers

## 1) Instalar / Actualizar en Windows

- Instalar:
```cmd
winget install Microsoft.FoundryLocal
```
- Actualizar:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```
- Comprobar la versión:
```cmd
foundry --version
```
     
**Instalar / Mac**

**macOS**: 
Abra una terminal y ejecute el siguiente comando:
```bash
   brew tap microsoft/foundrylocal
   brew install foundrylocal
```

## 2) Fundamentos de CLI (Tres categorías)

- Modelo:
```cmd
foundry model --help
foundry model list
foundry run qwen3-0.6b
```
- Servicio:
```cmd
foundry server --help
foundry server status
foundry status
```
- Caché:
```cmd
foundry cache --help
foundry cache list
```

Notas:
- El servicio expone una API REST compatible con OpenAI. El puerto del endpoint se asigna dinámicamente; use `foundry server status` para descubrirlo.
- Use los SDK por comodidad; estos detectan automáticamente el endpoint cuando se admite.
- En Foundry Local v2.5.0 para Windows, el alias small-chat `qwen3-0.6b` se resuelve en `qwen3-0.6b-generic-cpu:4`. Use el alias con la CLI y el ID de variante resuelto en las solicitudes compatibles con OpenAI. Las entradas del catálogo y las variantes disponibles dependen del dispositivo, el hardware y la disponibilidad del catálogo; compruebe `foundry model list` en el equipo de destino.
- Consulte las [notas de la versión de Foundry Local v2.5.0](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0), [guías de inicio rápido del SDK v2.5.0](https://github.com/microsoft/foundry-local/blob/releases/rel-2.5.0/README.md), y la [referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current).

## 3) Detectar el endpoint local (Puerto dinámico)

Foundry Local asigna un puerto dinámico cada vez que se inicia el servicio:
```cmd
foundry server status
```
Use el `http://localhost:<PORT>` como su `base_url` con rutas compatibles con OpenAI (por ejemplo, `/v1/chat/completions`).

## 4) Prueba rápida con el SDK de OpenAI para Python

```cmd
set BASE_URL=http://localhost:PORT
python - <<PY
from openai import OpenAI
client = OpenAI(base_url="%BASE_URL%/v1", api_key="")
resp = client.chat.completions.create(
    model="qwen3-0.6b-generic-cpu:4",
    messages=[{"role":"user","content":"Say hello from Foundry Local."}],
    max_tokens=64,
)
print(resp.choices[0].message.content)
PY
```
Referencias:
- Integración del SDK: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

## 5) Traiga su propio modelo (Compilar con Olive)

Si necesita un modelo que no esté en el catálogo, compílelo a ONNX para Foundry Local con Olive.

Flujo de alto nivel (consulte la documentación para ver los pasos):
```cmd
foundry cache cd models
foundry cache list
foundry run qwen3-0.6b
```
Documentación:
- Compilación de BYOM: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-compile-hugging-face-models

## 6) Solución de problemas

- Compruebe el estado y los registros del servicio:
```cmd
foundry server status
foundry status
```
- Borre o mueva la caché:
```cmd
foundry cache list
foundry cache remove <model>
foundry cache cd <path>
```
- Actualice a la versión preliminar más reciente:
```cmd
winget upgrade --id Microsoft.FoundryLocal
```

## 7) Experiencia de desarrollo de Windows relacionada

- Opciones de IA local y en la nube de Windows, incluidas Foundry Local y Windows ML:
  https://learn.microsoft.com/windows/ai/cloud-ai#key-decision-factors-for-app-developers
- Kit de herramientas de IA de VS Code con Foundry Local (use `foundry server status` para obtener la URL del endpoint de chat):
  https://learn.microsoft.com/azure/ai-foundry/foundry-local/concepts/foundry-local-architecture#key-components

[Siguiente: Desarrollador de Windows](./windowdeveloper.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->