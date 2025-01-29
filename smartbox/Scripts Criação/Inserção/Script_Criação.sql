-- Database: SMARTBOX
-- DROP DATABASE IF EXISTS "SMARTBOX";

--CRIAR CLIENTES
-- Tabela de Clientes
DROP TABLE IF EXISTS Clientes;
CREATE TABLE Clientes (
    ID_Cliente SERIAL PRIMARY KEY NOT NULL,
    Nome_Cliente VARCHAR(100),
    Email_Cliente VARCHAR(100),
    Password_Cliente VARCHAR(50),
    Telefone_Cliente INT,
    NIF_Cliente INT,
    Endereco_Cliente VARCHAR(200) 
);
--FIM CLIENTES

--CRIAR ADMINS
-- Tabela de Administradores
DROP TABLE IF EXISTS Administradores;
CREATE TABLE Administradores (
    ID_Admin SERIAL PRIMARY KEY NOT NULL ,
    Nome_Admin VARCHAR(100),
    Email_Admin VARCHAR(100),
    Password_Admin VARCHAR(50),
    Telefone_Admin INT,
    NIF_Empresa INT,
    Endereco_Empresa VARCHAR(200)
);
--FIM ADMINS

--CRIAR ENCOMENDAS
-- Tabela de Encomendas
DROP TABLE IF EXISTS Encomendas;
CREATE TYPE Estado AS ENUM('Aguarda Stock', 'Pendente', 'Enviado');
CREATE TYPE Pagamento AS ENUM('MBway', 'Cartao');
CREATE TABLE Encomendas (
    ID_Encomenda SERIAL PRIMARY KEY NOT NULL,
    ID_Cliente INT,
    ID_Admin INT,
    Metodo_Pagamento_Enc Pagamento,
    Estado_Encomenda Estado,
    Data_Encomenda DATE,
    Valor_Total_Enc DECIMAL(10,2),
    FOREIGN KEY (ID_Cliente) REFERENCES Clientes(ID_Cliente),
    FOREIGN KEY (ID_Admin) REFERENCES Administradores(ID_Admin)
);
--FIM ENCOMENDAS

--CRIAR PRODUTOS
-- Tabela de Produtos
DROP TABLE IF EXISTS Produtos;
CREATE TABLE Produtos (
    ID_Produto SERIAL PRIMARY KEY NOT NULL,
    Nome_Produto VARCHAR(100),
    Descricao_Produto TEXT,
    Quantidade_Disponivel INT,
    Quantidade_Reservada INT,
    Preco_Compra_Produto DECIMAL(10,2),
    Preco_Venda_Produto DECIMAL(10,2)
);
--FIM PRODUTOS

--CRIAR DETALHES_ENCOMENDA
-- Tabela de Detalhes_Encomenda
DROP TABLE IF EXISTS Detalhes_Encomenda;
CREATE TABLE Detalhes_Encomenda (
    ID_Detalhes_Encomenda SERIAL PRIMARY KEY NOT NULL,
    ID_Encomenda INT NOT NULL,
    ID_Produto INT NOT NULL,
    Quantidade_Enc INT,
    Preco_Unidade DECIMAL(10,2),
    FOREIGN KEY (ID_Encomenda) REFERENCES Encomendas(ID_Encomenda),
    FOREIGN KEY (ID_Produto) REFERENCES Produtos(ID_Produto)
);
--FIM DETALHES_ENCOMENDA

--CRIAR FORNECEDORES_BACKUP
-- Tabela de Fornecedores_Backup
DROP TABLE IF EXISTS Fornecedores_Backup; 
CREATE TABLE Fornecedores_Backup (
    ID_Fornecedor SERIAL PRIMARY KEY NOT NULL,
    Nome_Fornecedor VARCHAR(100),
    Email_Fornecedor VARCHAR(100),
    Telefone_Fornecedor INT,
    NIF_Fornecedor INT,
    Endereco_Fornecedor VARCHAR(300)
);
--FIM FORNECEDORES_BACKUP

--CRIAR PEDIDOS
-- Tabela de Pedidos
DROP TABLE IF EXISTS Pedidos;
CREATE TYPE Estado_pedido AS ENUM('Enviado');
--CREATE TYPE Pagamento AS ENUM('MBway', 'Cartao');
CREATE TABLE Pedidos (
    ID_Pedido SERIAL PRIMARY KEY NOT NULL,
    ID_Fornecedor INT NOT NULL, 
    ID_Admin INT NOT NULL,
    Metodo_Pagamento_Ped Pagamento,
    Estado_Pedido Estado_pedido,
    Data_Pedido DATE,
    Valor_Total_Ped DECIMAL(10,2),
    FOREIGN KEY (ID_Fornecedor) REFERENCES Fornecedores_Backup(ID_Fornecedor),
    FOREIGN KEY (ID_Admin) REFERENCES Administradores(ID_Admin)
);
--FIM PEDIDOS

--CRIAR DETALHES_PEDIDO
-- Tabela de Detalhes_Pedido
DROP TABLE IF EXISTS Detalhes_Pedido;
CREATE TABLE Detalhes_Pedido (
    ID_Detalhes_Pedido SERIAL PRIMARY KEY NOT NULL,
    ID_Pedido INT NOT NULL,
    ID_Produto INT NOT NULL,
    Quantidade_Ped INT,
    Preco_Unidade DECIMAL(10,2),
    FOREIGN KEY (ID_Pedido) REFERENCES Pedidos(ID_Pedido),
    FOREIGN KEY (ID_Produto) REFERENCES Produtos(ID_Produto)
);
--FIM DETALHES_PEDIDO

--CRIAR FATURAS
-- Tabela de Faturas
DROP TABLE IF EXISTS Faturas;
CREATE TABLE Faturas (
    ID_Fatura SERIAL PRIMARY KEY NOT NULL,
    ID_Encomenda INT NOT NULL, 
    ID_Pedido INT NOT NULL,
    Data_Fatura DATE,
    Valor_Total DECIMAL(10,2),
    FOREIGN KEY (ID_Encomenda) REFERENCES Encomendas(ID_Encomenda),
    FOREIGN KEY (ID_Pedido) REFERENCES Pedidos(ID_Pedido)
);
--FIM FATURAS



