# Uso de herramientas de inteligencia artificial

Durante el desarrollo usamos herramientas de inteligencia artificial como apoyo para resolver dudas y errores de implementación. Probamos cada respuesta antes de aplicarla, y no incluimos en el proyecto código que no entendiéramos ni pudiéramos explicar en la defensa.

**Integrantes:** 
-  Gala, María Florencia 
-  Sánchez, Antonela Magalí 
-  Yáñez, Sergio Miguel

---

##  Criterios que seguimos

- La IA se usó como **asistente**: para explicar conceptos, revisar código, proponer alternativas y detectar errores. Las decisiones las tomamos nosotros.
-  No le dimos a la IA acceso para hacer commits ni para subir cambios al repositorio.
- Cada cambio pasó por una rama propia y un *pull request* a `Dev`, revisado por el grupo.
- Lo que la IA propuso lo probamos con Bruno, en el navegador o en MySQL. Si no funcionaba o no lo entendíamos, no lo usamos.
- **Nunca compartimos** el archivo `.env`, la contraseña de la base ni la `Grupo-Access-Key` de la API del profesor.
- Cada integrante tiene que poder explicar cualquier parte del sistema, incluida la que se hizo con ayuda de IA.

---

---

## María Florencia 

**Problema:** organización para llegar cómodos a la primer entrega y promosionar sin descuidar el resto de las materias.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA nos sugirió un cronograma y nos repartió las tareas para que no nos pisemos en la primer etapa sin el uso del git hasta que podamos comenzar a subir todo.

**Problema:** al hacer `git pull` en la rama del README, la API dejó de arrancar con `ImportError: cannot import name 'requiere_autenticacion'`.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA indicó que la rama estaba desactualizada respecto de `Dev`, donde ya existía el decorador nuevo. Traje `Dev` a la rama con `git pull --no-rebase origin Dev` y resolví el conflicto que apareció en `.env.example`.

**Problema:** el *pull request* del README mostraba commits viejos que no tenían nada que ver con el cambio.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA sugirió crear una rama limpia desde `Dev` y copiar solo los archivos del README con `git checkout <rama> -- <archivos>`. Así el PR quedó solo con los cambios de documentación.

**Problema:** los tests de Bruno daban 404 o 409 al correrlos por segunda vez.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA indicó que los tests dependen del orden y de los datos que quedan en la base de corridas anteriores, por ejemplo un usuario ya registrado o un proyecto ya borrado. Recreamos la base con los datos de prueba antes de cada corrida completa.

**Problema:** al probar la página, las fechas de los proyectos se veían un día antes.
**IA utilizada:** Claude
**Uso de la respuesta:** la IA explicó que Flask envía las fechas en formato `"Sun, 10 May 2026 00:00:00 GMT"` y que `new Date()` las convierte a la hora de Argentina, que es tres horas menos. Propuso enviarlas como `AAAA-MM-DD` y formatearlas sin `new Date()`. *[actualizar cuando esté aplicado]*



---

## Antonela Sánchez

**Problema:** *[completar]*
**IA utilizada:** *[completar]*
**Uso de la respuesta:** *[completar]*

---

## Sergio Yáñez

**Problema:** *[completar]*
**IA utilizada:** *[completar]*
**Uso de la respuesta:** *[completar]*

## 6. Reflexión

*[completar entre los tres: qué nos sirvió, qué no, y qué aprendimos usando IA en el proyecto]*