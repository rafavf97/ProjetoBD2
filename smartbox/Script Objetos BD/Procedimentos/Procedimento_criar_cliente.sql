--PROCEDIMENO PARA ADICIONAR UM NOVO CLIENTE
CREATE OR REPLACE PROCEDURE p_criar_cliente(
    p_nome VARCHAR(100),
    p_email VARCHAR(100),
    p_password VARCHAR(50),
    p_telefone INT,
    p_nif INT,
    p_endereco VARCHAR(200)
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO Clientes (Nome_Cliente, Email_Cliente, Password_Cliente, Telefone_Cliente, NIF_Cliente, Endereco_Cliente)
    VALUES (p_nome, p_email, p_password, p_telefone, p_nif, p_endereco);
END;
$$;

--Conta Philippe
CALL p_criar_cliente (/*Nome*/'Philippe Direito', /*email*/'pd17183@gmail.com', /*password*/'123456', /*telefone*/ 967513234, /*NIF*/ 213467465, /*Morada*/'Av. Luis Martins nº34-1º');
--FIM PROCEDIMENTO ADICIONAR CLIENTE
