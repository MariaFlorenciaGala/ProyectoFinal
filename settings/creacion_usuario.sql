-- Usuario en localhost --
-- Crear un nuevo usuario con una contraseña segura
CREATE USER 'user_api_portfolio'@'localhost' IDENTIFIED BY 'TheFarmDeveloper2026';

-- Conceder todos los privilegios en la base de datos 
GRANT ALL PRIVILEGES ON portfolio.* TO 'user_api_portfolio'@'localhost' WITH GRANT OPTION;

-- Aplicar los cambios de privilegios
FLUSH PRIVILEGES;

-- Verificar los privilegios del nuevo usuario
SHOW GRANTS FOR 'user_api_portfolio'@'localhost';