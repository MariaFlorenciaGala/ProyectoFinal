# Portfolio de proyectos y Desarrolladores

Es una plataforma donde desarrolladores publican sus habilidades y proyectos;
Tiene como base una implementación SaaS y es multi-tenant: cada usuario solo modifica lo suyo; 
Cada portfolio es público, lo que permitirá tener un acceso a programadores y acceder a sus proyectos 

Proyecto Final Grupal - Proyecto Informático - UPSO 2026

## Tecnologias 

- Backend 
Python, Flask, mysql-connector-python
- Base de datos 
MySQL
- Autenticación 
JWT (PyJWT)
- Validación 
JSON Schema (jsonschema)
- Cliente web 
HTML, CSS y JavaScript puro 
- Pruebas 
Bruno

El catálogo de lenguajes y tecnologías se obtiene de la API provista por el profesor.

## Estructura del proyecto
proyectoGit/
├── api/            # Backend (Flask)
│   ├── models/     # Modelos: acceso a la base de datos
│   ├── routes/     # Rutas de la API (Blueprints)
│   ├── schemas/    # Contratos JSON Schema
│   ├── services/   # Conexión con la API del profesor
│   └── utils/      # Decoradores y excepciones
├── front/          # Cliente web (HTML, CSS, JS)
├── bruno/          # Colección de pruebas de Bruno
├── docs/           # Documentación: diagramas, decisiones, protocolo
├── settings/       # Scripts SQL y requirements.txt
├── .env.example    # Modelo de variables de entorno
└── main.py         # Punto de entrada de la API
## Instalación

### Requisitos

- Python 3.12 o superior
- MySQL (por ejemplo, con XAMPP)
- Git
- Bruno (para las pruebas)

### 1. Clonar el repositorio

```bash
git clone https://github.com/MariaFlorenciaGala/ProyectoFinal.git
cd ProyectoFinal
```

### 2. Entorno virtual y dependencias

```bash
python -m venv .venv
source .venv/Scripts/activate     
pip install -r settings/requirements.txt
```

### 3. Variables de entorno

Copiar `.env.example` como `.env` y completar los valores:

|    Variable     | Descripción |
|-----------------|-------------|
| `DB_HOST`       |  |
| `DB_PORT`       | ✏️ |
| `DB_USER`       | ✏️ |
| `DB_PASSWORD`   | ✏️ |
| `DB_NAME`       | ✏️ |
| `PROF_BASE_URL` | ✏️ |
| `PROF_KEY`      | ✏️ |
| `JWT_SECRET`    | ✏️ |

Para generar un `JWT_SECRET`:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

El archivo `.env` nunca se sube al repositorio.

### 4. Base de datos

Ejecutar los scripts de `settings/` en este orden, como usuario `root`:

1. `creacion_estructuras.sql`: crea la base `portfolio` y sus tablas.
2. `creacion_usuario.sql`: crea el usuario de la API 
3. `datos_prueba.sql`: carga usuarios, catálogo, habilidades y proyectos de prueba.

---

## Ejecución

### API

```bash
python main.py
```

La API queda disponible en `http://localhost:5000`.
Para verificarla: `http://localhost:5000/` responde `{"mensaje": "Api en funcionamiento"}`.

### Cliente web

Con la API prendida, abrir `front/login.html` en el navegador
(con doble clic o con la extensión Live Server de VS Code).


## Endpoints de la API

|   Método |        Ruta                |   Token    |                Descripción                  |
|----------|----------------------------|------------|---------------------------------------------|
| `POST`   | `/auth/registro`           | No         | Registra un usuario                         |
| `POST`   | `/auth/login`              | No         | Inicia sesión y devuelve el JWT             |
| `GET`    | `/lenguajes`               | No         | Catálogo de lenguajes (filtro `?nombre=`)   |
| `GET`    | `/tecnologias`             | No         | Catálogo de tecnologías (filtro `?nombre=`) |
| `GET`    | `/portfolio`               | No         | Listado público de desarrolladores          |
| `PUT`    | `/usuarios/{id}`           | Sí (dueño) | Edita el propio perfil                      |
| `GET`    | `/habilidades`             | Sí         | Habilidades del usuario logueado            |
| `POST`   | `/habilidades`             | Sí         | Agrega una habilidad (validada)             |
| `PUT`    | `/habilidades`             | Sí         | Cambia el nivel de una habilidad            |
| `DELETE` | `/habilidades/{tipo}/{id}` | Sí         | Elimina una habilidad                       |
| `GET`    | `/proyectos`               | No         | Lista los proyectos                         |
| `GET`    | `/proyectos/{id}`          | No         | Detalle de un proyecto                      |
| `POST`   | `/proyectos`               | Sí         | Crea un proyecto                            |
| `PUT`    | `/proyectos/{id}`          | Sí (dueño) | Edita un proyecto                           |
| `DELETE` | `/proyectos/{id}`          | Sí (dueño) | Elimina un proyecto                         |

- Las rutas con token requieren el header `Authorization: Bearer <token>`.
- "Dueño" significa que solo el usuario que creó el recurso puede modificarlo: si no, responde **403**.
- El catálogo es de solo lectura: `POST`, `PUT` y `DELETE` sobre `/lenguajes` y `/tecnologias` responden **405**.

### Códigos de respuesta

|   Código  |                Significado                        |
|-----------|---------------------------------------------------|
| 200 / 201 | OK / creado                                       |
| 400       | Datos inválidos (no cumplen el JSON Schema)       |
| 401       | Falta el token, o es inválido o está vencido      |
| 403       | El recurso pertenece a otro usuario               |
| 404       | El recurso no existe                              |
| 405       | Método no permitido (catálogo)                    |
| 409       | Dato duplicado (por ejemplo, email ya registrado) |

---

## Pruebas con Bruno

1. Abrir Bruno → **Open Collection** → carpeta `bruno/PortfolioSaas`.
2. Elegir el entorno **`local`**.
3. Con la API prendida, clic derecho en una carpeta → **Run**.

|        Carpeta    | Qué prueba |
|-------------------|------------|
| `01 Auth` | Registro y login (OK, email repetido, contraseña corta o incorrecta) |

| `04 Proyectos` | Crear, editar y borrar proyectos, y el control de dueño (403) |

---

## Documentación

- `docs/`: diagramas (clases, entidad-relación, secuencia) y decisiones de diseño.
- `api/schemas/`: contratos JSON Schema de cada recurso.

---

## Equipo

✏️ Nombres completos de los tres