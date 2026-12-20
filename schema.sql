-- Instalação nova apenas. Não execute migrações destrutivas em bancos existentes.
-- Selecione seu schema no MySQL Workbench antes de executar.
CREATE TABLE IF NOT EXISTS cadastro (
    idcadastro INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    codigo VARCHAR(13) NOT NULL UNIQUE,
    preco DECIMAL(10,2) NOT NULL,
    quantidade INT NOT NULL
) CHARACTER SET utf8mb4;

CREATE TABLE IF NOT EXISTS usuarios (
    id INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    senha VARCHAR(255) NOT NULL
) CHARACTER SET utf8mb4;
