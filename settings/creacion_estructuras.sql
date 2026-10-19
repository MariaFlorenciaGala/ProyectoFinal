-- Creación de la base de datos
DROP DATABASE IF EXISTS portfolio;
CREATE DATABASE portfolio
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;

-- Indicar qué base de datos usamos
USE portfolio;

-- Crear una tabla para usuarios
CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL
);

-- Catálogo: copia local de la API del profesor
CREATE TABLE lenguajes (
    id INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE tecnologias (
    id INT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    categoria VARCHAR(50) NOT NULL
);

-- ==========================================
-- HABILIDADES DEL USUARIO (Relaciones N:M)
-- ==========================================

-- Habilidades de tipo Lenguaje
CREATE TABLE IF NOT EXISTS habilidades_lenguajes (
    id_usuario INT NOT NULL,
    id_lenguaje INT NOT NULL,
    nivel ENUM('basico', 'intermedio', 'avanzado') NOT NULL,
    PRIMARY KEY (id_usuario, id_lenguaje),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE,
    FOREIGN KEY (id_lenguaje) REFERENCES lenguajes(id) ON DELETE CASCADE
);

-- Habilidades de tipo Tecnología
CREATE TABLE IF NOT EXISTS habilidades_tecnologias (
    id_usuario INT NOT NULL,
    id_tecnologia INT NOT NULL,
    nivel ENUM('basico', 'intermedio', 'avanzado') NOT NULL,
    PRIMARY KEY (id_usuario, id_tecnologia),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE,
    FOREIGN KEY (id_tecnologia) REFERENCES tecnologias(id) ON DELETE CASCADE
);

-- ==========================================
-- PROYECTOS DEL USUARIO
-- ==========================================
CREATE TABLE IF NOT EXISTS proyectos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_usuario INT NOT NULL,
    nombre VARCHAR(150) NOT NULL,
    descripcion TEXT NOT NULL,
    etapa ENUM('planificacion',
        'en_desarrollo',
        'en_pausa',
        'testing',
        'produccion',
        'mantenimiento',
        'finalizado') NOT NULL,
    fecha_creacion DATE NOT NULL,
    fecha_fin DATE NULL,
    fecha_limite DATE NULL,
    fecha_actualizacion DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id) ON DELETE CASCADE
);

-- ==========================================
-- CATÁLOGO DE PROYECTOS (Relaciones N:M)
-- ==========================================

-- Lenguajes utilizados en un proyecto
CREATE TABLE IF NOT EXISTS proyecto_lenguajes (
    id_proyecto INT NOT NULL,
    id_lenguaje INT NOT NULL,
    PRIMARY KEY (id_proyecto, id_lenguaje),
    FOREIGN KEY (id_proyecto) REFERENCES proyectos(id) ON DELETE CASCADE,
    FOREIGN KEY (id_lenguaje) REFERENCES lenguajes(id) ON DELETE CASCADE
);

-- Tecnologías utilizadas en un proyecto
CREATE TABLE IF NOT EXISTS proyecto_tecnologias (
    id_proyecto INT NOT NULL,
    id_tecnologia INT NOT NULL,
    PRIMARY KEY (id_proyecto, id_tecnologia),
    FOREIGN KEY (id_proyecto) REFERENCES proyectos(id) ON DELETE CASCADE,
    FOREIGN KEY (id_tecnologia) REFERENCES tecnologias(id) ON DELETE CASCADE
);

-- ==========================================
-- LINKS DEL PROYECTO
-- ==========================================
CREATE TABLE IF NOT EXISTS links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_proyecto INT NOT NULL,
    tipo ENUM('repositorio', 'demo', 'documentacion', 'video', 'otro') NOT NULL,
    url VARCHAR(500) NOT NULL,
    FOREIGN KEY (id_proyecto) REFERENCES proyectos(id) ON DELETE CASCADE
);

-- Verificación: tienen que aparecer 9 tablas ahora
SHOW TABLES;