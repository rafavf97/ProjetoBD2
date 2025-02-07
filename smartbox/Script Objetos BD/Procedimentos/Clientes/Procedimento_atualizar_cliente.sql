--PROCEDIMENO PARA ATUALIZAR UM CLIENTE
CREATE OR REPLACE PROCEDURE p_atualizar_cliente(
    p_id_cliente bigINT,
    p_nome_c VARCHAR(100),
    p_email_c VARCHAR(100),
    p_password_c VARCHAR(50),
    p_telefone_c INT,
    p_nif_c INT,
    p_endereco_c VARCHAR(200)
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE core_cliente
    SET nome = p_nome_c,
        email = p_email_c,
        password = p_password_c,
        telefone = p_telefone_c,
        nif = p_nif_c,
        endereco = p_endereco_c
    WHERE id = p_id_cliente;
END;
$$;


CALL p_atualizar_cliente (/*ID DO CLIENTE A DAR UPDATE*/4, /*Nome*/'Philippe Direito', /*email*/'pd17183@gmail.com', /*password*/'123456', /*telefone*/ 967513234, /*NIF*/ 213467465, /*Morada*/'Av. Luis Martins nº34-1º');
--FIM PROCEDIMENTO ATUALIZAR CLIENTE