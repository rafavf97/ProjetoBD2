--INSERIR CLIENTES NA TABELA 'CLIENTES'

--Conta Philippe
INSERT INTO Clientes (Nome_Cliente, Email_Cliente, Password_Cliente, Telefone_Cliente, NIF_Cliente, Endereco_Cliente) 
values ('Philippe Direito', 'pd17183@gmail.com', '123456', 967513234, 213467465, 'Av. Luis Martins nº34-1º');
--Conta Daniel
INSERT INTO Clientes (Nome_Cliente, Email_Cliente, Password_Cliente, Telefone_Cliente, NIF_Cliente, Endereco_Cliente) 
values ('Daniel Santos', 'ds20264@gmail.com', '123', 968576452, 998745126, 'Rua Direita nº2-5º');
--Conta Luis
INSERT INTO Clientes (Nome_Cliente, Email_Cliente, Password_Cliente, Telefone_Cliente, NIF_Cliente, Endereco_Cliente) 
values ('Luis Anselmo', 'la20245@hotmail.com', 'xpto', 964566522, 154786352, 'Tv. Rua Nova de Jugueiros nº5');

SELECT * FROM clientes;
--FIM INSERIR CLIENTES

--INSERIR ADMIN NA TABELA 'ADMINISTRADORES'

--Conta Rafael
INSERT INTO administradores (Nome_Admin, Email_Admin, Password_Admin, Telefone_Admin, NIF_Empresa, Endereco_Empresa) 
values ('Rafael Alves', 'admra15256@hotmail.com', 'ezpz', 968545698, 123456789, 'Rua do Palacio do Gelo nº1-9');

SELECT * FROM administradores;
--FIM INSIRIR ADMINISTRADORES

--INSERIR PRODUTOS NA TABELA 'PRODUTOS'

--Produto #1
INSERT INTO produtos (Nome_Produto, descricao_produto, quantidade_disponivel, preco_compra_produto, preco_venda_produto) 
values ('Samsung Galaxy S24+ 128GB', 'Armazenamento: 128GB - RAM: 8GB - CAMARA: 50mpx', 100, 510.50, 800);

--Produto #2
INSERT INTO produtos (Nome_Produto, descricao_produto, quantidade_disponivel, preco_compra_produto, preco_venda_produto) 
values ('iPhone 16 Pro Max', 'Armazenamento: 500GB - RAM: 16GB - CAMARA: 50mpx', 100, 500, 1000);

SELECT * FROM produtos;
--FIM INSERIR PRODUTOS

--INSERIR FORNECEDOR NA TABELA 'FORNECEDORES_BACKUP'

--Fornecedor_BACKUP #1
INSERT INTO fornecedores_backup (Nome_Fornecedor, Email_Fornecedor, Telefone_Fornecedor, NIF_Fornecedor, Endereco_Fornecedor) 
values ('Amazon Portugal BKUP', 'amazonptsmartbox@amz.com', 968775441, 987654321, 'Av. Bomb. Voluntarios-Quartel Novo, Repsol E.S. ALGES, 1495-023 Lisboa');

SELECT * FROM fornecedores_backup;
--FIM INSERIR FORNECEDORES_BACKUP