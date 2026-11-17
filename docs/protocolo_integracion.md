# Protocolo de Integración y Trabajo en Equipo (Git & GitHub)

Este documento define la estructura y el flujo de trabajo que utilizaremos para gestionar el código fuente del proyecto. El objetivo principal es establecer pautas claras para evitar conflictos de códigos (merfe conflicts) y garantizar una integración estable en el repositorio oficial.

## 1. Organización del Espacio de Trabajo
* **Repositorio Centralizado:** La versión estable e integrada del proyecto se almacena en la rama `main` del repositorio en GitHub.
* **Entorno Local:** Todo el desarrollo debe realizarse de forma aislada. Antes de iniciar cualquier tarea, es obligatorio sincronizar el entorno local trayendo los últimos cambios con `git switch dev` y `git pull origin dev`.

## 2. Roles y Propiedad del Código
* **Responsabilidad de Integración:** Existe un único rol encargado de la integración final (asignado a Florencia Gala). Ningún otro miembro del equipo debe hacer *merge* directo hacia la rama principal (`main`).
* **Propiedad Exclusiva:** Cada archivo del sistema tiene un dueño designado. Únicamente el dueño tiene autorización para editar ese código.
* **Archivos Transversales:** Existen archivos estructurales que requieren la intervención de todos (ej. el enrutador `app.py`, la base de datos `schema.sql`). Si un integrante necesita modificar uno, debe hacerlo en su propia rama y detallar los cambios en un Pull Request.

## 3. Flujo de Desarrollo y Entregas
Para garantizar un trabajo ordenado, el ciclo de cada tarea debe seguir el flujo estándar de Git:
1. **Sincronización:** Actualizar el estado local situándose en la rama principal (`git checkout dev` y `git pull`).
2. **Creación de Rama:** Por cada tarea o *feature* nueva, crear una rama separada (ej. `git checkout -b docs/diagramas-uml` o `feature/nuevo-endpoint`).
3. **Desarrollo:** Escribir y probar el código localmente.
4. **Commits y Push:** Agrupar el trabajo con `git add .` y guardarlo con un mensaje claro usando `git commit -m "mensaje descriptivo"`. Subir la rama a GitHub con `git push origin nombre-de-la-rama`.
5. **Solicitud de Integración (Pull Request):** Crear un PR en GitHub y notificar a la integradora a través de Trello.
6. **Validación:** El integrador revisa el código, resuelve posibles conflictos, fusiona el PR hacia la rama `dev` y marca la tarea como finalizada.

## 4. Mantenimiento de Ramas
* **Limpieza de Repositorio:** Una vez que un Pull Request (PR) es aprobado y fusionado exitosamente, la rama temporal que se utilizó para el desarrollo debe ser eliminada tanto en GitHub como en el entorno local (`git branch -d nombre-rama`) para evitar acumular ramas obsoletas.

## 5. Políticas de Seguridad
* **Protección de Credenciales:** Los archivos de variables de entorno (como `.env`) y las claves de acceso a APIs externas (como la `Grupo-Access-Key`) son estrictamente locales. **Bajo ninguna circunstancia** deben subirse a GitHub. 
* **Regla de Bloqueo:** Para prevenir accidentes, el archivo `.env` debe estar permanentemente declarado dentro del archivo `.gitignore`.

## 6. Estándares de Código
* **Nomenclatura:** Se establece el uso de `snake_case` (palabras en minúsculas separadas por guiones bajos, por ejemplo: `usuario_id`, `nueva_habilidad`) como estándar obligatorio para nombrar todas las variables y funciones a lo largo del desarrollo.

## Herramientas que utilizaremos
# ProyectoFinal
## Herramientas para organizarnos

### GitHub
Repositorio oficial del código y control de versiones
https://github.com/MariaFlorenciaGala/ProyectoFinal

### Trello 
Organización general
https://trello.com/b/lLqku1HV/proyecto-final

### Draw.io
https://app.diagrams.net/#G1gPlIP6izyknzbLu_oAkm4nmrH6rPd7Id#%7B%22pageId%22%3A%222QAzfZPw8FoLBELk7yHy%22%7D

### Figma 
Front
https://www.figma.com/design/nbzwgyRXICMWIXa1ZbrrQY/Untitled?node-id=1-2&t=Y5bhetOMcrr1Gtb1-1

### Carpeta  compartida
https://drive.google.com/drive/folders/1fQle6mHp0HDAyTHHhqETuJqLel1qAK6w



