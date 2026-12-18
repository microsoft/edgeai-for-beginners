# Muestras del módulo 08: Guía de desarrollo local de Foundry

## Descripción general

Esta completa colección demuestra tanto los enfoques de **SDK de Foundry Local** como de **comandos de shell** para crear aplicaciones de IA listas para producción. Cada ejemplo muestra distintos aspectos del desarrollo de IA en el perímetro, desde la integración básica con REST hasta sistemas multiagente avanzados.

Los ejemplos de Python usan Foundry Local Python SDK 2.5.0. Inicializan
`FoundryLocalManager`, descargan explícitamente/y cargan un modelo del catálogo, inician el
servicio HTTP opcional y usan `manager.urls[0]` para solicitudes compatibles con OpenAI.
Los clientes externos pueden usar el punto de conexión indicado por `foundry server status`.

## Enfoque de desarrollo: SDK frente a comandos de shell

### Usa Foundry Local SDK cuando:

- **Control programático**: Necesites control total sobre el ciclo de vida de los agentes, la evaluación o los flujos de trabajo de implementación
- **Herramientas personalizadas**: Estés creando automatizaciones en torno a Foundry Local (CI/Integración de CD, orquestación multiagente)
- **Acceso granular**: Necesites metadatos detallados de los agentes, control de versiones o control del ejecutor de evaluación
- **Integración con Python**: Trabajes en entornos con mucho uso de Python o integres la lógica de Foundry en aplicaciones más amplias
- **Flujos de trabajo empresariales**: Implementes flujos de trabajo modulares y canalizaciones de evaluación reproducibles alineadas con las arquitecturas de referencia de Microsoft

### Usa comandos de shell cuando:

- **Pruebas rápidas**: Realices pruebas locales rápidas, inicies agentes manualmente o verifiques la configuración
- **Sencillez de la CLI**: Necesites operaciones sencillas de CLI para iniciar/y detener agentes, consultar registros o realizar evaluaciones básicas
- **Automatización ligera**: Crees scripts para automatizaciones sencillas sin necesidad de una integración completa del SDK
- **Iteración rápida**: Depures y desarrolles, especialmente en entornos restringidos o implementaciones a nivel de grupo de recursos
- **Configuración y validación**: Configures inicialmente el entorno y realices tareas de verificación rápida

## Procedimientos recomendados y flujo de trabajo sugerido

Basado en principios de gestión del ciclo de vida de los agentes, seguimiento de dependencias y reproducibilidad con privilegios mínimos:

### Fase 1: Fundamentos y configuración
1. **Empieza con comandos de shell** para la configuración inicial y la validación rápida
2. **Verifica el entorno** con herramientas de CLI y una implementación básica del modelo
3. **Prueba la conectividad** con llamadas REST sencillas y comprobaciones de estado

### Fase 2: Desarrollo e integración
1. **Pasa al SDK** para flujos de trabajo escalables y trazables
2. **Implementa el control programático** para interacciones complejas con agentes
3. **Crea herramientas personalizadas** para plantillas listas para la comunidad e integración con Azure OpenAI

### Fase 3: Producción y escalabilidad
1. **Enfoque híbrido** que combine la CLI para las operaciones y el SDK para la lógica de la aplicación
2. **Integración empresarial** con canalizaciones de supervisión, registro e implementación
3. **Contribución de la comunidad** mediante plantillas reutilizables y procedimientos recomendados

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->