--FUNÇÃO PARA CONSULTAR UM CLIENTE ATRAVÉS DO NOME
CREATE OR REPLACE FUNCTION f_ler_cliente(p_nome_cliente varchar(100))
RETURNS TABLE(
    id_cliente bigINT,
    nome_c VARCHAR(100),
    email_c VARCHAR(100),
    password_c VARCHAR(50),
    telefone_c INT,
    nif_c INT,
    endereco_c VARCHAR(200)
)
LANGUAGE plpgsql
AS $$
BEGIN
	RETURN QUERY SELECT id, nome, email, password, telefone, nif, endereco 
    FROM core_cliente 
    WHERE core_cliente.nome = p_nome_cliente;
END;
$$;

DROP FUNCTION f_ler_cliente;


SELECT * FROM f_ler_cliente('Philippe Direito');
--FIM FUNÇÃO CONSULTAR CLIENTE NOME