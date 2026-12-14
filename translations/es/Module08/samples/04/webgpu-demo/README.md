# Demostración de WebGPU + ONNX Runtime

Esta demostración muestra cómo ejecutar modelos de IA directamente en el navegador mediante WebGPU para la aceleración por hardware y ONNX Runtime Web.

## Qué demuestra

- **IA en el navegador**: Ejecuta modelos íntegramente en el navegador
- **Aceleración de WebGPU**: Inferencia acelerada por hardware cuando esté disponible
- **Privacidad ante todo**: Ningún dato sale de tu dispositivo
- **Sin instalación**: Funciona en cualquier navegador compatible
- **Alternativa gradual**: Usa la CPU como alternativa si WebGPU no está disponible

## Requisitos

**Compatibilidad con navegadores:**
- Chrome/Edge 113+ con WebGPU habilitado
- Comprobar el estado de WebGPU: `chrome://gpu`
- Habilitar WebGPU: `chrome://flags/#enable-unsafe-webgpu`

## Ejecutar la demostración

### Opción 1: Servidor local (Recomendado)

```cmd
# Navigate to the demo directory
cd Module08\samples\04\webgpu-demo

# Start a local server
python -m http.server 5173

# Open browser to http://localhost:5173
```

### Opción 2: Live Server de VS Code

1. Instala la extensión «Live Server» en VS Code
2. Haz clic con el botón derecho `index.html` → «Abrir con Live Server»
3. La demostración se abre automáticamente en el navegador

## Qué verás

1. **Detección de WebGPU**: Comprueba la compatibilidad del navegador
2. **Carga del modelo**: Descarga e inicializa el clasificador MNIST
3. **Ejecución de inferencia**: Realiza una predicción con datos de muestra
4. **Métricas de rendimiento**: Muestra el tiempo de carga y la velocidad de inferencia
5. **Visualización de resultados**: Confianza de la predicción y resultados sin procesar

## Rendimiento esperado

| Proveedor de ejecución | Carga del modelo | Inferencia | Notas |
|-------------------|------------|-----------|-------|
| **WebGPU** | ~2-5 s | ~10-50 ms | Aceleración por hardware |
| **CPU (WASM)** | ~2-5 s | ~50-200 ms | Alternativa por software |

## Solución de problemas

**WebGPU no está disponible:**
- Actualiza a Chrome/Edge 113+
- Habilita WebGPU en `chrome://flags`
- Comprueba que los controladores de la GPU estén actualizados
- La demostración cambiará automáticamente a la CPU como alternativa

**Errores de carga:**
- Asegúrate de servir el contenido mediante HTTP (no file://)
- Comprueba la conexión de red para descargar el modelo
- Verifica que CORS no esté bloqueando el modelo ONNX

**Problemas de rendimiento:**
- WebGPU ofrece una mejora significativa de velocidad frente a la CPU
- La primera ejecución puede ser más lenta debido a la descarga del modelo
- Las ejecuciones posteriores usan la caché del navegador

## Integración con Foundry Local

Esta demostración de WebGPU complementa Foundry Local al mostrar:

- **Inferencia en el cliente** para una privacidad máxima
- **Capacidades sin conexión** cuando no haya Internet  
- **Implementación en el borde** para entornos con recursos limitados
- **Arquitecturas híbridas** que combinan inferencia local y en servidor

Para aplicaciones de producción, considera lo siguiente:
- Usar Foundry Local para la inferencia en el servidor
- Usar WebGPU para el preprocesamiento en el cliente/posprocesamiento
- Implementar un enrutamiento inteligente entre la inferencia local/y remota

## Detalles técnicos

**Modelo utilizado:**
- Clasificador de dígitos MNIST (Formato ONNX)
- Entrada: imágenes en escala de grises de 28x28
- Salida: distribución de probabilidad de 10 clases
- Tamaño: ~500 KB (descarga rápida)

**ONNX Runtime Web:**
- Proveedor de ejecución WebGPU para aceleración por GPU
- Proveedor de ejecución WASM como alternativa para la CPU
- Optimización automática y optimización del grafo

**API del navegador:**
- WebGPU para acceder al hardware
- Web Workers para procesamiento en segundo plano (mejora futura)
- WebAssembly para un cálculo eficiente

## Próximos pasos

- Probar con modelos ONNX personalizados
- Implementar la carga y clasificación de imágenes reales
- Añadir inferencia en flujo continuo para modelos más grandes
- Integrar con la cámara/entrada de micrófono

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->