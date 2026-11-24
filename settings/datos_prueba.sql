USE portfolio;

-- ==========================================
-- USUARIOS
-- ==========================================
-- Contraseña para todos: 12345678 (hash de werkzeug)
INSERT INTO usuarios (id, nombre, email, password, bio) VALUES 
(1, 'Ana', 'ana@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Desarrolladora Full Stack especializada en Python y React. Apasionada por construir APIs RESTful escalables, arquitectura limpia y experiencias web rápidas y accesibles.'),
(2, 'Luis', 'luis@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Ingeniero de Software enfocado en desarrollo Backend, bases de datos relacionales y sistemas de alto rendimiento en Python y C++. Entusiasta del código limpio y las pruebas automatizadas.'),
(3, 'Sofía', 'sofia@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Desarrolladora Frontend & UI con experiencia en React, Ruby y despliegue de aplicaciones con Docker. Me interesa conectar diseño funcional con buenas prácticas de ingeniería.'),
(4, 'Temporal', 'temporal@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', NULL),
(5, 'Mateo', 'mateo@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Desarrollador Backend y entusiasta de DevOps. Trabajo principalmente con Django, PostgreSQL y contenedores Docker para automatizar despliegues y microservicios.'),
(6, 'Valentina', 'valentina@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Estudiante avanzada de Desarrollo de Software. Enfoco mis proyectos en aplicaciones web interactivas con JavaScript, React y consumo de APIs REST.'),
(7, 'Lucas', 'lucas@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad', 'Programador orientado a automatización, análisis de datos en Python y herramientas de línea de comandos en C++. Colaborador activo en proyectos open source.');

-- ==========================================
-- CATÁLOGOS LOCALES (Simulando API del profe)
-- ==========================================
INSERT INTO lenguajes (id, nombre) VALUES 
(1, 'Python'),
(2, 'JavaScript'),
(3, 'C++'),
(4, 'Ruby');

INSERT INTO tecnologias (id, nombre, categoria) VALUES 
(1, 'React', 'framework'),
(2, 'PostgreSQL', 'base de datos'),
(3, 'Git', 'herramienta'),
(4, 'Docker', 'herramienta'),
(5, 'Django', 'framework');

-- ==========================================
-- HABILIDADES DEL USUARIO
-- ==========================================
-- Habilidades de Ana (id=1)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(1, 1, 'avanzado'),
(1, 2, 'intermedio');

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(1, 1, 'intermedio'),
(1, 3, 'avanzado'),
(1, 4, 'basico');

-- Habilidades de Luis (id=2)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(2, 1, 'avanzado'),     
(2, 3, 'intermedio');   

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(2, 5, 'avanzado'),     
(2, 2, 'intermedio'),
(2, 3, 'avanzado');

-- Habilidades de Sofía (id=3)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(3, 4, 'avanzado'),     -- Ruby
(3, 2, 'basico');       -- JavaScript

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(3, 1, 'avanzado'),     -- React
(3, 4, 'intermedio');   -- Docker

-- Temporal (id=4) no tiene habilidades ni proyectos: es para probar la baja de cuenta

-- Habilidades de Mateo (id=5)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(5, 1, 'avanzado'),     -- Python
(5, 2, 'intermedio'),   -- JavaScript
(5, 4, 'basico');       -- Ruby

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(5, 5, 'avanzado'),     -- Django
(5, 2, 'avanzado'),     -- PostgreSQL
(5, 4, 'avanzado'),     -- Docker
(5, 3, 'intermedio');   -- Git

-- Habilidades de Valentina (id=6)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(6, 2, 'avanzado'),     -- JavaScript
(6, 1, 'intermedio');   -- Python

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(6, 1, 'avanzado'),     -- React
(6, 3, 'intermedio');   -- Git

-- Habilidades de Lucas (id=7)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(7, 3, 'avanzado'),     -- C++
(7, 1, 'avanzado');     -- Python

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(7, 2, 'basico'),       -- PostgreSQL
(7, 3, 'avanzado'),     -- Git
(7, 4, 'intermedio');   -- Docker

-- ==========================================
-- PROYECTOS DEL USUARIO
-- ==========================================
INSERT INTO proyectos (id, id_usuario, nombre, descripcion, etapa, fecha_creacion, fecha_fin, fecha_limite) VALUES 
(1, 1, 'E-commerce Mascotas', 'Tienda online para productos de mascotas con carrito de compras y pasarela de pagos', 'produccion', '2026-05-10', '2026-08-15', NULL),
(2, 1, 'FolioHub SaaS', 'Plataforma multi-tenant para que desarrolladores publiquen su portfolio profesional y habilidades', 'finalizado', '2026-10-01', '2026-11-05', '2026-11-09'),
(3, 2, 'Gestor de Turnos', 'Sistema web para que un consultorio médico administre turnos, pacientes y recordatorios', 'en_desarrollo', '2026-09-15', NULL, '2026-12-20'),
(4, 2, 'Calculadora de Matrices', 'Programa de consola optimizado para operar con matrices dispersas y sistemas lineales', 'mantenimiento', '2026-03-01', '2026-04-10', NULL),
(5, 3, 'Blog de Recetas', 'Sitio colaborativo para publicar, etiquetar y buscar recetas de cocina saludables', 'testing', '2026-08-20', NULL, '2026-11-30'),
(6, 5, 'Monitor de Microservicios', 'Dashboard en tiempo real para supervisar el estado de contenedores, logs y métricas de latencia', 'produccion', '2026-04-12', '2026-07-01', '2026-07-10'),
(7, 5, 'API de Facturación Electrónica', 'Servicio RESTful para generación de comprobantes, control de stock y reportes contables', 'en_pausa', '2026-08-01', NULL, '2027-01-15'),
(8, 6, 'Tablero Kanban Colaborativo', 'Aplicación web tipo Trello con tableros arrastrables, etiquetas de prioridad y filtros por usuario', 'finalizado', '2026-06-05', '2026-09-10', '2026-09-15'),
(9, 6, 'App de Seguimiento de Hábitos', 'Plataforma minimalista para registrar rutinas diarias, rachas y estadísticas semanales', 'planificacion', '2026-11-10', NULL, '2027-02-28'),
(10, 7, 'Motor de Indexación de Texto', 'Buscador local de documentos de alta velocidad implementado en C++ con interfaz CLI en Python', 'finalizado', '2026-02-14', '2026-05-20', NULL),
(11, 7, 'Scraper de Precios Regionales', 'Herramienta automatizada para recolectar y comparar precios históricos en comercios locales', 'en_desarrollo', '2026-10-12', NULL, '2026-12-18');

-- ==========================================
-- CATÁLOGOS DE PROYECTOS
-- ==========================================
-- Lenguajes de los proyectos
INSERT INTO proyecto_lenguajes (id_proyecto, id_lenguaje) VALUES 
(1, 2), -- JavaScript en E-commerce
(2, 1), -- Python en FolioHub
(2, 2), -- JavaScript en FolioHub
(3, 1), -- Python en Gestor de Turnos
(4, 3), -- C++ en Calculadora de Matrices
(5, 4), -- Ruby en Blog de Recetas
(5, 2), -- JavaScript en Blog de Recetas
(6, 1), -- Python en Monitor de Microservicios
(6, 2), -- JavaScript en Monitor de Microservicios
(7, 1), -- Python en API Facturación
(8, 2), -- JavaScript en Tablero Kanban
(8, 1), -- Python en Tablero Kanban
(9, 2), -- JavaScript en App Hábitos
(10, 3), -- C++ en Motor Indexación
(10, 1), -- Python en Motor Indexación
(11, 1); -- Python en Scraper Precios

-- Tecnologías de los proyectos
INSERT INTO proyecto_tecnologias (id_proyecto, id_tecnologia) VALUES 
(1, 1), -- React en E-commerce
(2, 2), -- PostgreSQL en FolioHub
(2, 3), -- Git en FolioHub
(2, 4), -- Docker en FolioHub
(3, 5), -- Django en Gestor de Turnos
(3, 2), -- PostgreSQL en Gestor de Turnos
(4, 3), -- Git en Calculadora de Matrices
(5, 1), -- React en Blog de Recetas
(5, 4), -- Docker en Blog de Recetas
(6, 4), -- Docker en Monitor de Microservicios
(6, 2), -- PostgreSQL en Monitor de Microservicios
(6, 1), -- React en Monitor de Microservicios
(7, 5), -- Django en API Facturación
(7, 2), -- PostgreSQL en API Facturación
(8, 1), -- React en Tablero Kanban
(8, 3), -- Git en Tablero Kanban
(9, 1), -- React en App Hábitos
(10, 3), -- Git en Motor Indexación
(11, 2), -- PostgreSQL en Scraper Precios
(11, 4); -- Docker en Scraper Precios

-- ==========================================
-- LINKS DE LOS PROYECTOS
-- ==========================================
INSERT INTO links (id_proyecto, tipo, url) VALUES 
(1, 'repositorio', 'https://github.com/ana/ecommerce'),
(1, 'demo', 'https://ecommerce-mascotas.ejemplo.com'),
(2, 'repositorio', 'https://github.com/ana/foliohub-saas'),
(2, 'documentacion', 'https://github.com/ana/foliohub-saas/docs'),
(2, 'demo', 'https://foliohub.ejemplo.com'),
(3, 'repositorio', 'https://github.com/luis/gestor-turnos'),
(3, 'video', 'https://youtube.com/watch?v=gestor-turnos'),
(4, 'repositorio', 'https://github.com/luis/calculadora-matrices'),
(5, 'demo', 'https://blog-recetas.ejemplo.com'),
(5, 'documentacion', 'https://github.com/sofia/blog-recetas/wiki'),
(5, 'otro', 'https://instagram.com/blogrecetas'),
(6, 'repositorio', 'https://github.com/mateo/monitor-microservicios'),
(6, 'demo', 'https://monitor-demo.ejemplo.com'),
(6, 'documentacion', 'https://github.com/mateo/monitor-microservicios/wiki'),
(7, 'repositorio', 'https://github.com/mateo/api-facturacion'),
(7, 'documentacion', 'https://github.com/mateo/api-facturacion/docs'),
(8, 'repositorio', 'https://github.com/valentina/kanban-app'),
(8, 'demo', 'https://kanban-colaborativo.ejemplo.com'),
(8, 'video', 'https://youtube.com/watch?v=demo-kanban'),
(9, 'documentacion', 'https://github.com/valentina/habitos-app/blob/main/SPEC.md'),
(10, 'repositorio', 'https://github.com/lucas/motor-indexacion-cpp'),
(10, 'documentacion', 'https://github.com/lucas/motor-indexacion-cpp/wiki'),
(11, 'repositorio', 'https://github.com/lucas/scraper-precios');

-- ==========================================
-- CONSULTAS DE PRUEBA (JOINs)
-- ==========================================

-- Consulta 1: ¿Qué lenguajes sabe Ana (Usuario 1)?
SELECT u.nombre AS usuario, l.nombre AS lenguaje, h.nivel
FROM habilidades_lenguajes h
JOIN usuarios u ON u.id = h.id_usuario
JOIN lenguajes l ON l.id = h.id_lenguaje
WHERE u.id = 1;

-- Consulta 2: ¿Qué tecnologías utiliza el proyecto 'FolioHub SaaS' (Proyecto 2)?
SELECT p.nombre AS proyecto, t.nombre AS tecnologia, t.categoria
FROM proyecto_tecnologias pt
JOIN proyectos p ON p.id = pt.id_proyecto
JOIN tecnologias t ON t.id = pt.id_tecnologia
WHERE p.id = 2;

-- Consulta 3: Ver todos los links asociados al proyecto 1
SELECT p.nombre AS proyecto, l.tipo, l.url
FROM links l
JOIN proyectos p ON p.id = l.id_proyecto
WHERE p.id = 1;

-- ==========================================
-- PRUEBAS DE RECHAZO DE DATOS INVÁLIDOS
-- ==========================================

-- Ejecutar esta línea manualmente para comprobar que falle.
-- Tiene que dar error (Error 1265: Data truncated for column 'nivel') porque 'experto' no está en el ENUM.
-- INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES (2, 1, 'experto');

-- Prueba de restricción de categoría (debe fallar si le pasamos un valor que no cumple con nuestro diseño)
-- En este caso, la contraseña es obligatoria (NOT NULL)
-- INSERT INTO usuarios (nombre, email) VALUES ('Pedro', 'pedro@mail.com');