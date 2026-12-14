# Ejemplo de la sesión 5: orquestación multiagente

Este ejemplo muestra un patrón de coordinador y especialistas que usa el endpoint compatible con OpenAI de Foundry Local.

## Ejecutar (cmd.exe)
```cmd
cd Module08
.\.venv\Scripts\activate
python -m samples.05.agents.coordinator
```

El SDK descarga y carga el modelo predeterminado `qwen3-0.6b` modelo y luego inicia su servicio HTTP opcional.

## Solución de problemas
- Si VS Code marca `import specialists` como no resuelto en `coordinator.py`, asegúrate de ejecutarlo como módulo y de que el intérprete apunte a `Module08/.venv`:
	- Ejecuta: `python -m samples.05.agents.coordinator`
	- Seleccionar intérprete: `Module08/.venv/Scripts/python.exe` (Ctrl+Shift+P → Python: Seleccionar intérprete)

## Referencias
- Foundry Local (Más información): https://learn.microsoft.com/azure/ai-foundry/foundry-local/
- Descripción general de Azure AI Agents: https://learn.microsoft.com/azure/ai-services/agents/overview
- Ejemplo de llamada a funciones (Foundry Local): https://github.com/microsoft/Foundry-Local/tree/main/samples/python/functioncalling

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->