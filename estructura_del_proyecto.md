# Estructura del Proyecto: 

En este documento adjuntamos el arbol de organización de archivos del backend (Flask y MySQL).

---

## Árbol de Directorios y Archivos

```text
proyecto_final/
├── api/
│   ├── __init__.py
│   ├── manejadores.py
│   ├── db/
│   │   └── db_config.py
│   ├── models/
│   │   ├── base.py
│   │   ├── usuario/
│   │   │   ├── __init__.py
│   │   │   ├── usuario.py
│   │   │   └── usuario_mapping.py
│   │   ├── catalogo/
│   │   │   ├── __init__.py
│   │   │   ├── catalogo.py
│   │   │   └── catalogo_mapping.py
│   │   ├── habilidad/
│   │   │   ├── __init__.py
│   │   │   ├── habilidad.py
│   │   │   └── habilidad_mapping.py
│   │   └── proyecto/
│   │       ├── __init__.py
│   │       ├── proyecto.py
│   │       └── proyecto_mapping.py
│   ├── routes/
│   │   ├── autenticacion.py
│   │   ├── catalogos.py
│   │   ├── habilidades.py
│   │   ├── proyectos.py
│   │   └── publico.py
│   ├── schemas/
│   │   ├── usuario.schema.json
│   │   ├── habilidad.schema.json
│   │   ├── usuario_login.schema.json
│   │   └── proyecto.schema.json
│   ├── services/
│   │   └── profesor_api.py
│   └── utils/
│       ├── decoradores.py
│       ├── excepciones_modelos.py
│       └── excepciones_request.py
├── docs/
│   └── endpoints.md
├── settings/
│   ├── creacion_estructuras.sql
│   ├── creacion_usuario.sql
│   ├── datos_prueba.sql
│   └── requirements.txt
├── .env
├── .gitignore
├── ESTRUCTURA.md
└── main.py
```
