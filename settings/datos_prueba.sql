USE portfolio;

-- ==========================================
-- USUARIOS
-- ==========================================
-- Contraseña para todos: 12345678 (hash de werkzeug)
INSERT INTO usuarios (id, nombre, email, password) VALUES 
(1, 'Ana', 'ana@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad'),
(2, 'Luis', 'luis@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad'),
(3, 'Sofía', 'sofia@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad'),
(4, 'Temporal', 'temporal@ejemplo.com', 'scrypt:32768:8:1$C4vUZB292BFYFun6$623cae0c900b326251b15806ceae9596f692fd931cc16dc6f89f3fdfdce6cd0133c32addb0962448e4ad8e915971b743161dfe6741e1ce64f17e63db2b3901ad');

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
(1, 3, 'avanzado');

-- Habilidades de Luis (id=2)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(2, 1, 'avanzado'),     
(2, 3, 'intermedio');   

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(2, 5, 'avanzado'),     
(2, 2, 'intermedio');   

-- Habilidades de Sofía (id=3)
INSERT INTO habilidades_lenguajes (id_usuario, id_lenguaje, nivel) VALUES 
(3, 4, 'avanzado'),     -- Ruby
(3, 2, 'basico');       -- JavaScript

INSERT INTO habilidades_tecnologias (id_usuario, id_tecnologia, nivel) VALUES 
(3, 1, 'avanzado'),     -- React
(3, 4, 'intermedio');   -- Docker

-- Temporal (id=4) no tiene habilidades ni proyectos: es para probar la baja de cuenta

-- ==========================================
-- PROYECTOS DEL USUARIO
-- ==========================================
INSERT INTO proyectos (id, id_usuario, nombre, descripcion, etapa, fecha_creacion, fecha_fin, fecha_limite) VALUES 
(1, 1, 'E-commerce Mascotas', 'Tienda online para productos de mascotas', 'produccion', '2026-05-10', '2026-08-15', NULL),
(2, 1, 'Portfolio SaaS', 'Plataforma para desarrolladores multi-tenant', 'finalizado', '2026-10-01', '2026-11-05', '2026-11-09'),
(3, 2, 'Gestor de Turnos', 'Sistema web para que un consultorio administre turnos de pacientes', 'en_desarrollo', '2026-09-15', NULL, '2026-12-20'),
(4, 2, 'Calculadora de Matrices', 'Programa de consola para operar con matrices', 'mantenimiento', '2026-03-01', '2026-04-10', NULL),
(5, 3, 'Blog de Recetas', 'Sitio para publicar y buscar recetas de cocina', 'testing', '2026-08-20', NULL, '2026-11-30');


-- ==========================================
-- CATÁLOGOS DE PROYECTOS
-- ==========================================
-- Lenguajes de los proyectos
INSERT INTO proyecto_lenguajes (id_proyecto, id_lenguaje) VALUES 
(1, 2), -- JavaScript en E-commerce
(2, 1), -- Python en Portfolio
(2, 2), -- JavaScript en Portfolio
(3, 1), -- Python en Gestor de Turnos
(4, 3), -- C++ en Calculadora de Matrices
(5, 4), -- Ruby en Blog de Recetas
(5, 2); -- JavaScript en Blog de Recetas

-- Tecnologías de los proyectos
INSERT INTO proyecto_tecnologias (id_proyecto, id_tecnologia) VALUES 
(1, 1), -- React en E-commerce
(2, 2), -- PostgreSQL en Portfolio
(2, 3), -- Git en Portfolio
(2, 4), -- Docker en Portfolio
(3, 5), -- Django en Gestor de Turnos
(3, 2), -- PostgreSQL en Gestor de Turnos
(4, 3), -- Git en Calculadora de Matrices
(5, 1), -- React en Blog de Recetas
(5, 4); -- Docker en Blog de Recetas

-- ==========================================
-- LINKS DE LOS PROYECTOS
-- ==========================================
INSERT INTO links (id_proyecto, tipo, url) VALUES 
(1, 'repositorio', 'https://github.com/ana/ecommerce'),
(1, 'demo', 'https://ecommerce-mascotas.ejemplo.com'),
(2, 'repositorio', 'https://github.com/ana/portfolio-saas'),
(2, 'documentacion', 'https://github.com/ana/portfolio-saas/docs'),
(2, 'demo', 'https://portfolio-saas.ejemplo.com'),
(3, 'repositorio', 'https://github.com/luis/gestor-turnos'),
(3, 'video', 'https://youtube.com/watch?v=gestor-turnos'),
(4, 'repositorio', 'https://github.com/luis/calculadora-matrices'),
(5, 'demo', 'https://blog-recetas.ejemplo.com'),
(5, 'documentacion', 'https://github.com/sofia/blog-recetas/wiki'),
(5, 'otro', 'https://instagram.com/blogrecetas');

-- ==========================================
-- CONSULTAS DE PRUEBA (JOINs)
-- ==========================================

-- Consulta 1: ¿Qué lenguajes sabe Ana (Usuario 1)?
SELECT u.nombre AS usuario, l.nombre AS lenguaje, h.nivel
FROM habilidades_lenguajes h
JOIN usuarios u ON u.id = h.id_usuario
JOIN lenguajes l ON l.id = h.id_lenguaje
WHERE u.id = 1;

-- Consulta 2: ¿Qué tecnologías utiliza el proyecto 'Portfolio SaaS' (Proyecto 2)?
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