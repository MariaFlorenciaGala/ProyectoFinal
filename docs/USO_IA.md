# Uso de herramientas de inteligencia artificial

Durante el desarrollo usamos herramientas de inteligencia artificial como apoyo para resolver dudas y errores de implementación. Probamos cada respuesta antes de aplicarla, y no incluimos en el proyecto código que no entendiéramos ni pudiéramos explicar en la defensa.

**Integrantes:**
- Gala, María Florencia
- Sánchez, Antonela Magalí
- Yáñez, Sergio Miguel

---

## Criterios que seguimos

- La IA se usó como **asistente**: para explicar conceptos, revisar código, proponer alternativas y detectar errores. Las decisiones las tomamos nosotros.
- No le dimos a la IA acceso para hacer commits ni para subir cambios al repositorio.
- Cada cambio pasó por una rama propia y un *pull request* a `Dev`, revisado por el grupo.
- Lo que la IA propuso lo probamos con Bruno, en el navegador o en MySQL. Si no funcionaba o no lo entendíamos, no lo usamos.
- **Nunca compartimos** el archivo `.env`, la contraseña de la base ni la `Grupo-Access-Key` de la API del profesor.
- Cada integrante tiene que poder explicar cualquier parte del sistema, incluida la que se hizo con ayuda de IA.

---

## María Florencia Gala

**Problema:** organizarnos para llegar cómodos a la primera entrega y promocionar sin descuidar el resto de las materias.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA nos sugirió un cronograma y una forma de repartir las tareas para no pisarnos en la primera etapa, antes de empezar a trabajar todos sobre el repositorio.

**Problema:** al hacer `git pull` en la rama del README, la API dejó de arrancar con `ImportError: cannot import name 'requiere_autenticacion'`.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA indicó que la rama estaba desactualizada respecto de `Dev`, donde ya existía el decorador nuevo. Traje `Dev` a la rama con `git pull --no-rebase origin Dev` y resolví el conflicto que apareció en `.env.example`.

**Problema:** el *pull request* del README mostraba commits viejos que no tenían nada que ver con el cambio.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA sugirió crear una rama limpia desde `Dev` y copiar solo los archivos del README con `git checkout <rama> -- <archivos>`. Así el PR quedó solo con los cambios de documentación.

**Problema:** el indicador seguía en verde después de apagar la API.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA explicó que el indicador solo se actualiza cuando la página hace un pedido a la API, y que una respuesta de error del servidor igual significa que la API está funcionando. Lo dejamos como en el cliente del profesor y lo probamos recargando la página con la API apagada.

**Problema:** los tests de Bruno daban 404 o 409 al correrlos por segunda vez.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA indicó que los tests dependen del orden y de los datos que quedan en la base de corridas anteriores, por ejemplo un usuario ya registrado o un proyecto ya borrado. Recreamos la base con los datos de prueba antes de cada corrida completa.

**Problema:** con la API corriendo, la página abierta con Live Server titilaba y se recargaba sola.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA indicó que la API escribe en `api.log` dentro de la carpeta del proyecto y que Live Server recarga la página cada vez que cambia un archivo. Agregamos `**/*.log` a `liveServer.settings.ignoreFiles` en `.vscode/settings.json` y dejó de pasar.

**Problema:** necesitabamos documentar en logs propio los errores de comunicación como pedía la consigna por lo que pedi que me explicara detalladamente como hacerlo y me enseñe a hacerlo.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA explicó el uso de `logging`, que registra los errores en un archivo sin cortar la ejecución de la API, y que eso permite revisar qué pasó después de una falla. Lo usamos para encontrar errores que en Bruno solo aparecían como un 500.

---

## Antonela Sánchez

**Problema:** las tarjetas de habilidades en la interfaz web mostraban un `undefined` en lugar del nombre del lenguaje, ya que la base solo almacenaba el ID numérico.
**IA utilizada:** Gemini
**Uso de la respuesta:** la IA sugirió modificar el método `mostrar_habilidades_por_usuario` en Flask para incorporar un `JOIN` relacional entre la tabla de habilidades y los catálogos locales, permitiendo devolver el campo `item_nombre` listo para renderizar.

**Problema:** desincronización de parámetros y errores (400 Bad Request, "failed to fetch" y referencias no definidas) al guardar, actualizar y borrar habilidades.
**IA utilizada:** Gemini
**Uso de la respuesta:** usamos la IA para depurar la comunicación entre `panel.js`, `api.js` y el backend. Ajustamos las propiedades del JSON (ej. `id_item_catalogo` en lugar de `item_id`), corregimos las rutas que exigían múltiples parámetros en la URL para el DELETE, y unificamos el objeto del PUT para que coincida con lo que esperaba el validador.

**Problema:** estructurar y ajustar los estilos CSS del frontend, especialmente para organizar la maquetación del panel de control.
**IA utilizada:** Gemini
**Uso de la respuesta:** la IA me ayudó a resolver problemas de alineación utilizando Flexbox, a corregir comportamientos de desbordamiento en las tarjetas de habilidades/proyectos, y a definir reglas visuales para que la interfaz sea limpia y se adapte correctamente a distintos tamaños de pantalla.

**Problema:** comprender el flujo de ejecución y cómo se conecta la interfaz visual (HTML) con la lógica de los archivos JavaScript (`api.js` y `panel.js`).
**IA utilizada:** Gemini
**Uso de la respuesta:** la IA me explicó de manera didáctica cómo funciona la manipulación del DOM y la captura de eventos. Me ayudó a entender paso a paso cómo se enlazan las acciones del usuario en el frontend con las funciones específicas en los `.js` para procesar los datos y actualizar la pantalla.

**Problema:** comprender cómo se comunican los archivos JavaScript del frontend (`api.js` y `panel.js`) con las rutas de la API en el backend. También 
**IA utilizada:** Gemini
**Uso de la respuesta:** además de las clases del profesor, la IA me explicó nuevamente, paso a paso, el flujo de las peticiones HTTP utilizando `fetch`. Me ayudó a entender cómo armar las URLs correctas, cómo enviar los datos empaquetados en formato JSON desde el cliente, y cómo capturar y procesar las respuestas del servidor para que la interfaz se actualice tras cada acción.

**Problema:** estructurar, redactar y organizar la documentación técnica del proyecto, ya que el equipo necesitaba presentar los informes de forma prolija y formal.
**IA utilizada:** Gemini
**Uso de la respuesta:** la IA nos asistió en la creación, maquetado y organización de los archivos de documentación en formato Markdown (`.md`). Nos ayudó a redactar y estructurar el protocolo de integración de Git, los UMLs y este mismo registro de uso, asegurando que la presentación visual y técnica sea de nivel profesional.

---

## Sergio Yáñez

**Problema:** Al guardar o visualizar proyectos, las fechas aparecían con un día de atraso (por ej: se guardaba el 10, pero se mostraba el 9).
**IA utilizada:** Gemini
**Uso de la respuesta:** La IA explicó que este es un problema común de zonas horarias entre la base de datos (UTC) y JavaScript (hora local). Me indicó cómo forzar a toLocaleDateString a usar { timeZone: 'UTC' } en la lectura y cómo extraer el string YYYY-MM-DD directo en la escritura, evitando que el navegador del usuario reste 3 horas al procesar la fecha.

**Problema:** La ruta PUT de /usuarios/<id> podía recibir un body vacío o campos erróneos sin fallar.
**IA utilizada:** Gemini
**Uso de la respuesta:** Le pedí a la IA que me explicara cómo implementar el esquema requerido por la consigna. Me guió para crear el usuario_edicion.schema.json e integrarlo en mi clase Usuario usando el decorador @validar_json, delegándole la responsabilidad de rechazar peticiones inválidas antes de que lleguen a la lógica del modelo.

**Problema:** Al hacer un pull request de los cambios de otra rama en perfil.js, se generó un conflicto en el código porque ambos habíamos tocado la misma zona del archivo (estilos vs visualización de biografía).
**IA utilizada:** Gemini
**Uso de la respuesta:** Consulté a la IA compartiendo una captura del código en github. Me indicó que no debía descartar ninguno, sino usar la opción "Accept both changes" y revisar la estructura HTML, logrando después de una hora (inserte sticker de llanto aquí) integrar la biografía que armé yo con los estilos y correcciones de email que sumó Flor.

**Problema:** estructurar la generación dinámica del HTML para las tarjetas de proyectos sin depender de bloques gigantes de texto.
**IA utilizada:** Gemini
Uso de la respuesta: la IA me asistió para migrar la inyección de tarjetas de un innerHTML masivo hacia una estructura más limpia y segura usando document.createElement. Esto me permitió entender cómo construir el DOM nodo por nodo y asignar los addEventListener directamente a los botones de editar y borrar sin perder las referencias.

**Problema:** comprender por qué ciertas pruebas en Bruno fallaban inesperadamente tras hacer cambios en el código de validación del backend.
**IA utilizada:** Gemini
**Uso de la respuesta:** usé la IA para analizar los payloads enviados desde Bruno frente a los nuevos esquemas JSON. Me ayudó a detectar que los errores 400 se debían a que los tests no enviaban arreglos obligatorios (como tecnologias_ids), lo que me permitió ajustar las pruebas y entender mejor cómo estructurarlas.

**Problema:** fallas de conexión y bloqueos entre la API y Laragon, lo que me llevó unas 3 horas resolver.
**IA utilizada:** Gemini
**Uso de la respuesta:** utilicé la IA para revisar paso a paso las variables de entorno, la cadena de conexión de MySQL y los puertos de Laragon. Tras romperme la cabeza, depurar el código y descartar errores de sintaxis o de credenciales con la ayuda de la IA, intentar de todo, lo que finalmente resolvió el problema fue reiniciar la PC.

**Problema:** manejar la información del usuario autenticado de forma limpia sin tener que consultar la base de datos repetidamente en cada función o pasar variables de más.
**IA utilizada:** Gemini
**Uso de la respuesta:** le pedí a la IA que me explicara cómo funcionaba el objeto global g de Flask. Con eso pude implementarlo para guardar los datos del usuario temporalmente durante el ciclo de vida de la petición (request), lo que facilitó muchísimo el manejo de la sesión en las rutas protegidas. Finalmente se decidió modificar esto y no se usa en la versión final del programa.

**Problema:** complicaciones en el manejo de las rutas/endpoints, dificultades de organización con los compañeros, falta de modularización
**IA utilizada:** Gemini
**Uso de la respuesta:** Gemini sugirió la posibilidad de usar los Blueprints de Flask, dado que son un standar moderno y de fácil implementación
---
