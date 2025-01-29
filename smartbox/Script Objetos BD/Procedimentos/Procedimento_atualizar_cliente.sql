--PROCEDIMENO PARA ATUALIZAR UM CLIENTE
CREATE OR REPLACE PROCEDURE p_atualizar_cliente(
    p_id_cliente INT,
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
    UPDATE Clientes
    SET Nome_Cliente = p_nome,
        Email_Cliente = p_email,
        Password_Cliente = p_password,
        Telefone_Cliente = p_telefone,
        NIF_Cliente = p_nif,
        Endereco_Cliente = p_endereco
    WHERE ID_Cliente = p_id_cliente;
END;
$$;


CALL p_atualizar_cliente (/*ID DO CLIENTE A DAR UPDATE*/4, /*Nome*/'Philippe Direito', /*email*/'pd17183@gmail.com', /*password*/'123456', /*telefone*/ 967513234, /*NIF*/ 213467465, /*Morada*/'Av. Luis Martins nº34-1º');
--FIM PROCEDIMENTO ATUALIZAR CLIENTE