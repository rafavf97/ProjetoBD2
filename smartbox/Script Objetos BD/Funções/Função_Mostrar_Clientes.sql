--FUNÇÃO PARA MOSTRAR TODOS OS CLIENTES
CREATE OR REPLACE FUNCTION f_listar_clientes()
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
    FROM core_cliente; 
END;
$$;

DROP FUNCTION f_listar_clientes;


SELECT * FROM f_listar_clientes() ORDER BY id_cliente ASC;
--FIM FUNÇÃO MOSTRAR TODOS OS CLIENTES