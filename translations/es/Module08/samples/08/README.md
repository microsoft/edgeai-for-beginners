# Ejemplo de chat para Windows 11 - Foundry Local

Este ejemplo de Electron proporciona una pequeña interfaz de chat de escritorio para un modelo que se ejecuta
en tu equipo. Electron combina una interfaz web con una aplicación de escritorio.
Empieza aquí para explorar la carga de modelos, las solicitudes de chat y un puente restringido
entre la interfaz y el proceso principal de la aplicación.

El ejemplo utiliza el SDK de JavaScript de Foundry Local **2.5.0**. Inicia el servicio HTTP
local opcional del SDK y envía solicitudes compatibles con OpenAI usando el **identificador del modelo resuelto
(ID)**, no el alias del catálogo. No utiliza un modelo en la nube ni requiere una clave de acceso a la nube.

## Requisitos previos

Utiliza Windows 11 en hardware x64 o ARM64, con al menos 8 GB de RAM y 10 GB de
almacenamiento libre. Los modelos más grandes necesitan más memoria. Se necesita acceso a Internet para instalar
las dependencias y descargar un modelo; las respuestas se generan localmente.

Instala [Node.js 26 LTS](https://nodejs.org/en/download) con npm **11.21.3 o posterior**,
y Git. Para las comprobaciones siguientes se utilizaron Node.js 26.15.0 y npm 11.21.3. El paquete
admite Node.js 22.12 o posterior, pero usa una versión LTS compatible en lugar de una
versión que haya llegado al final de su vida útil. Electron es una dependencia del proyecto, por lo que no necesitas una instalación
global de Electron.

Para realizar comprobaciones opcionales del catálogo desde la línea de comandos, instala Foundry Local **2.5.0**
siguiendo las instrucciones de [Foundry Local](https://foundrylocal.ai).
La aplicación utiliza su propio gestor del SDK; iniciar un servidor CLI independiente
no configura el punto de conexión de la aplicación.

## Configuración y ejecución

Abre PowerShell en el repositorio que clonaste y accede al directorio del ejemplo.
Ejecuta los comandos posteriores en este directorio para que utilicen el manifiesto del ejemplo.

```powershell
cd Module08\samples\08
npm ci
npm start
```

`npm ci` instala las versiones exactas de las dependencias indicadas en `package-lock.json`. El
manifiesto también registra la aprobación revisada del script de instalación nativo de Foundry Local
para versiones recientes de npm. Este ejemplo genera instaladores NSIS y
ejecutables portátiles, por lo que no necesita los paquetes de instalación Squirrel de electron-builder.
El archivo del ejemplo `.npmrc` establece `legacy-peer-deps=true`, lo que impide que npm instale
automáticamente esos paquetes de dependencias de pares que no se utilizan. Ejecuta los comandos de npm desde este directorio
para que npm utilice esa configuración.

En el primer inicio se descarga y carga `qwen3-0.6b` antes de abrir la ventana.
Esto puede tardar varios minutos. La disponibilidad del catálogo depende de tu hardware
y puede cambiar; la inclusión de un modelo local en la lista no garantiza ningún ciclo de vida
ni política de obsolescencia en la nube.

Selecciona **Modelo local** y **Cargar modelo** para cambiar de modelo. Introduce una pregunta y
selecciona **Enviar mensaje**. Las respuestas aparecen cuando finaliza la generación (esta interfaz
no transmite los tokens en tiempo real). **Nueva conversación** borra el contexto actual del chat.
Cambiar de modelo también inicia una conversación nueva.

### Versiones de las dependencias

El archivo de bloqueo registra las versiones probadas que se indican a continuación (comprobadas el 13 de diciembre de 2026).
Electron y OpenAI utilizan rangos con acento circunflejo en el manifiesto, lo que permite actualizaciones dentro
de la misma versión principal cuando actualizas el archivo de bloqueo deliberadamente. `npm ci`
sigue utilizando las versiones probadas.

| Paquete | Versión probada | Última versión de disponibilidad general comprobada |
| --- | --- | --- |
| [Electron](https://github.com/electron/electron/releases) | 45.6.1 | 45.7.0 |
| [SDK de JavaScript de OpenAI](https://github.com/openai/openai-node/releases) | 7.71.0 | 7.74.0 |
| [SDK de Foundry Local](https://github.com/microsoft/Foundry-Local/releases/tag/v2.5.0) | 2.5.0 | 2.5.0 |
| [electron-store](https://www.npmjs.com/package/electron-store) | 12.0.0 | 12.0.0 |
| [electron-window-state](https://www.npmjs.com/package/electron-window-state) | 5.0.3 | 5.0.3 |
| [electron-builder](https://github.com/electron-userland/electron-builder/releases) | 26.18.1 | 26.18.1 |

Las últimas versiones de disponibilidad general, Electron 45.7.0 y OpenAI 7.74.0, aún no se han
validado con este ejemplo. No se requieren paquetes preliminares. La aplicación utiliza
la funcionalidad integrada de Node.js `crypto.randomUUID()` en lugar de una dependencia UUID independiente.

## Cómo encajan las partes del ejemplo

El proceso de renderizado es la página web que se muestra dentro de Electron. No puede acceder directamente a Node.js ni
al modelo. El script de precarga expone un pequeño conjunto de métodos de comunicación
entre procesos (IPC) para que la página pueda solicitar la carga de modelos y el chat.

```text
08/
|-- README.md
|-- .npmrc                      Skips unused Squirrel peer packages
|-- package.json
|-- package-lock.json           Exact dependency versions and integrity hashes
|-- electron.js                 Main process, SDK manager, chat and local storage
|-- preload.js                  Restricted IPC bridge
|-- src/
|   |-- index.html              Chat form and model selector
|   |-- styles.css              System-font light/dark styling
|   `-- app.js                  Renderer events and conversation context
|-- scripts/
|   `-- smoke.cjs               Isolated Electron and native SDK startup check
`-- __tests__/
    |-- external-links.test.js  External-link policy regression tests
    `-- setup.test.js           Setup and preload contract checks
```

El SDK resuelve el alias del catálogo, descarga y carga el modelo seleccionado e
inicia su servicio web integrado. El proceso principal pasa `model.id` al cliente de OpenAI.
Los manejadores de modelos permanecen en el proceso principal; solo la información serializable
del modelo atraviesa el puente IPC.

El SDK de OpenAI sigue siendo compatible con `chat.completions.create()`, que coincide con el punto de conexión
de Foundry Local `/v1/chat/completions` . Actualizar el cliente no requiere
cambiar este ejemplo a una API en la nube. `electron-store` ahora expone una exportación predeterminada
de módulo ES, a la que se accede como `.default` desde el proceso principal CommonJS.

## Desarrollo y empaquetado

Utiliza el modo de desarrollo para abrir las herramientas de desarrollo de Electron. Las pruebas unitarias usan el ejecutor de pruebas
integrado de Node.js y no requieren un marco de pruebas independiente.

```powershell
npm run dev
npm test
npm run test:smoke
```

La prueba de verificación inicial abre la aplicación real con un perfil de configuración temporal,
carga el SDK nativo, comprueba el catálogo y el puente de precarga, y termina. No
descarga ningún modelo ni genera ninguna respuesta, y deja intactos tus chats
guardados. Las pruebas unitarias también envían una solicitud real del SDK de OpenAI a un servidor de pruebas
local; esa comprobación no es una prueba de inferencia del modelo. No hay ningún comando
de análisis estático de JavaScript configurado.

Compila en Windows para los destinos de Windows, utilizando la misma arquitectura que el
equipo en el que instalaste las dependencias (x64 en x64, ARM64 en ARM64). El paso de
instalación del SDK prepara bibliotecas nativas para ese equipo; no reutilices su directorio
`node_modules` para una arquitectura diferente. Se utiliza el icono predeterminado de Electron;
no se necesitan iconos personalizados ni recursos para el instalador. El archivo de aplicación de Electron
(ASAR) está desactivado para este ejemplo, de modo que las rutas de las bibliotecas nativas del SDK apunten a
archivos reales en disco.

```powershell
# Create an unpacked application in dist/
npm run pack

# Create Windows installers and a portable executable in dist/
npm run dist
```

Los instaladores generados no están firmados y este ejemplo educativo no tiene
un servicio de publicación de actualizaciones ni una dependencia de actualización automática. No es una
aplicación lista para producción.

En Windows 11 x64, se completaron correctamente la instalación limpia, las 10 pruebas unitarias/de API, la prueba de verificación inicial de Electron,
el punto de conexión HTTP nativo `/v1/models` , la compilación desempaquetada y los empaquetados NSIS
y portátil. Tras la actualización de dependencias de las herramientas de compilación descrita
a continuación, se completaron de nuevo correctamente la instalación limpia, las pruebas unitarias/de API, la prueba de verificación inicial, la compilación desempaquetada
y los empaquetados NSIS y portátil. La compilación desempaquetada
contenía los mismos archivos que antes de la actualización. No se han validado la descarga del modelo y la
inferencia de chat, la instalación del ejecutable generado ni el funcionamiento en
ARM64.

### Anulaciones de dependencias de las herramientas de compilación

electron-builder 26.18.1, la última versión estable, depende de versiones de
`tar`, `glob` y `minimatch` con avisos de seguridad conocidos. Estos paquetes solo
los utilizan las herramientas de compilación, no la aplicación en ejecución. El campo `overrides` de
en `package.json` hace que el compilador use las versiones más recientes que la siguiente versión principal de electron-builder
ya utiliza:

| Anulación | Efecto |
| --- | --- |
| `@electron/asar` `^4.3.4` | Sustituye `glob` 7 por `glob` 14.0.6 o posterior |
| `@electron/universal` `^3.0.6` | Utiliza ASAR 4; solo es necesario para las compilaciones universales de macOS |
| `minimatch` `^11.0.8` para `app-builder-lib` | Sustituye el elemento del compilador `minimatch` 10 |
| `tar` `^8.0.2` para `app-builder-lib` | El compilador extrae las herramientas de compilación descargadas con `tar` |

La entrada `node-gyp` mantiene `node-gyp` en `tar` 7. node-gyp 12.4.0, que
`@electron/rebuild` 4.2.1 utiliza, no puede descargar los encabezados de Node.js con `tar` 8.
node-gyp 13.2.0 añade compatibilidad con `tar` 8. Cuando esa versión esté disponible, añade una anulación de
`node-gyp` `^13.2.0` , elimina la entrada de `tar` 7 y amplía el rango de
`engines.node` para que coincida con node-gyp 13 (`^22.22.2 || ^24.15.0 || >=26.0.0`).
Este ejemplo utiliza bibliotecas nativas precompiladas, por lo que el empaquetado no ejecuta node-gyp.

Ejecuta `npm audit` para comprobar los avisos de seguridad de las dependencias. El 13 de diciembre de 2026, la
auditoría completa notificó **1 hallazgo de gravedad alta** : `tar` 7.5.24, utilizado solo por `node-gyp`
a través de `@electron/rebuild`. `npm audit --omit=dev` notificó **cero hallazgos**. No
ejecutes `npm audit fix --force` a ciegas: puede modificar el conjunto de herramientas probado.

## Solución de problemas y almacenamiento de datos

Si falla el inicio, la aplicación muestra un cuadro de diálogo de error. Comprueba el mensaje,
el espacio disponible en disco, el acceso a la red para la descarga inicial y el
catálogo de modelos. Puedes consultar los alias disponibles con `foundry model list` si la
CLI opcional está instalada. Si el alias predeterminado no está disponible, actualiza el
`model` predeterminado en `electron.js` antes del primer inicio.

La configuración y el historial de conversaciones los almacena `electron-store` en el directorio de datos
de la aplicación de Electron correspondiente a cada usuario. Este almacenamiento **no está cifrado**. Al cerrar
la aplicación se descarga el modelo actual y se libera su gestor del SDK.
No introduzcas información confidencial en este ejemplo educativo.

Si ya ejecutaste una versión anterior, cambiar el valor predeterminado en el código fuente no
sustituye la selección de modelo guardada. Con la aplicación cerrada, haz una copia de seguridad y elimina
su archivo `config.json` de la carpeta `Foundry Local Chat` o
`foundry-local-chat-windows11` ubicada en `%APPDATA%` para restablecer la configuración
y el historial. El nombre exacto de la carpeta depende de cómo se inició Electron.

El cambio a la nube, la exportación de conversaciones, los efectos Mica, las actualizaciones automáticas y
las pruebas de extremo a extremo no están implementados ni configurados en este ejemplo. Su
política de seguridad de contenido bloquea las conexiones de red del proceso de renderizado; las solicitudes al modelo
solo las realiza el proceso principal.

## Sigue aprendiendo

Explora el [ejemplo 09](../09/README.md) para la orquestación de múltiples agentes, o el
[ejemplo 10](../10/README.md) para la integración de herramientas. Para las API del SDK, consulta la
[documentación de Foundry Local JavaScript SDK v2](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->