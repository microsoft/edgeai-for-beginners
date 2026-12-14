# Muestra de la sesión 6: Modelos como herramientas

Esta muestra implementa un enrutador mínimo y un registro de herramientas que selecciona un modelo según el mensaje del usuario y llama al endpoint compatible con OpenAI de Foundry Local.

## Archivos
- `router.py`: registro sencillo y enrutamiento heurístico; detección del endpoint y comprobación del estado.

## Ejecutar (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python samples\06\router.py "Explain how local-first AI improves privacy in two sentences."
```

## Notas
- El enrutador carga cada modelo del catálogo configurado, resuelve su ID de variante, inicia el servicio web opcional del SDK y enruta las solicitudes usando esos ID.
- Configura las variables de entorno:
```cmd
REM Override models per tool
set GENERAL_MODEL=qwen3-0.6b
set REASONING_MODEL=phi-3.5-mini
set CODE_MODEL=qwen2.5-0.5b
REM Or provide a full JSON registry
set TOOL_REGISTRY={"general":{"model":"qwen3-0.6b"},"reasoning":{"model":"phi-3.5-mini"},"code":{"model":"qwen2.5-0.5b"}}
```

## Referencias
- Foundry Local (Aprende): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Integra con SDK de inferencia: https://learn.microsoft.com/azure/ai-foundry/foundry-local/how-to/how-to-integrate-with-inference-sdks

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->