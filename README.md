# Protocolo de Integración y Trabajo en Equipo (Fase Pre-Git)

Este documento define la estructura y el flujo de trabajo que utilizaremos para gestionar el código fuente del proyecto. El objetivo principal es establecer pautas claras para evitar la sobrescritura accidental de archivos y garantizar una integración estable hasta que tengamos habilitado el repositorio en GitHub.

## 1. Organización del Espacio de Trabajo
* **Directorio Centralizado:** La única versión estable, oficial e integrada del proyecto reside en la carpeta compartida de Drive (`portfolio-saas`).
* **Entorno Local:** Todo el desarrollo debe realizarse de forma aislada. Antes de iniciar cualquier tarea, es obligatorio descargar la última versión del directorio centralizado a la computadora personal.

## 2. Roles y Propiedad del Código
* **Responsabilidad de Integración:** Existe un único rol encargado de la integración (actualmente asignado a Florencia Gala). Ningún otro miembro del equipo debe modificar ni subir archivos directamente a la carpeta oficial.
* **Propiedad Exclusiva:** Cada archivo del sistema tiene un dueño designado. Únicamente el dueño tiene autorización para editar ese código.
* **Archivos Transversales:** Existen archivos estructurales que requieren la intervención de todos (ej. el enrutador principal `app.py`, el esquema de base de datos `schema.sql`, o los estilos globales). La edición de estos archivos sigue siendo exclusiva de su dueño. Si un desarrollador necesita agregar una línea en estos archivos, debe solicitarlo explícitamente mediante un comentario en la herramienta de gestión de tareas.

## 3. Flujo de Desarrollo y Entregas
Para garantizar un trabajo ordenado, el ciclo de cada tarea debe seguir estos pasos:
1. **Sincronización:** Actualizar el estado de la tarea en el tablero a "En curso".
2. **Desarrollo:** Escribir y probar el código de forma completamente local.
3. **Entrega Aislada:** Al finalizar, subir *exclusivamente* los archivos modificados a la subcarpeta personal de entregas en Drive (ej. `entregas/nombre-del-desarrollador/`). No subir el proyecto entero.
4. **Solicitud de Integración:** Notificar al rol integrador a través del tablero, detallando qué archivos están listos y especificando si hay dependencias con archivos transversales.
5. **Validación:** El integrador consolida los archivos en la versión oficial, ejecuta pruebas de humo y, si todo funciona correctamente, marca la tarea como finalizada.

## 4. Mantenimiento del Historial
* **Prohibición de Borrado Local:** No se deben eliminar los archivos locales terminados, incluso después de que hayan sido integrados con éxito en Drive.
* **Preparación para Git:** Cada desarrollador debe conservar todo su trabajo local intacto. Esto es un requisito para que, una vez que el profesor habilite GitHub, cada miembro pueda subir (pushear) sus propios cambios y mantener la autoría de sus líneas de código.

## 5. Políticas de Seguridad
* **Protección de Credenciales:** Los archivos de variables de entorno (como `.env`) y las claves de acceso a APIs externas (como la `Grupo-Access-Key`) son estrictamente locales. **Bajo ninguna circunstancia** deben subirse a Drive, ni adjuntarse en entregas, ni compartirse en texto plano.

## 6. Estándares de Código
* **Nomenclatura:** Se establece el uso de `snake_case` (palabras en minúsculas separadas por guiones bajos, por ejemplo: `usuario_id`, `nueva_habilidad`) como estándar obligatorio para nombrar todas las variables y funciones a lo largo del desarrollo.

## Herramientas que utilizaremos
# ProyectoFinal
## Herramientas para organizarnos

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



