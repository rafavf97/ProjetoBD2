--FUNÇÃO PARA CONSULTAR UM CLIENTE ATRAVÉS DO NOME
CREATE OR REPLACE FUNCTION f_ler_cliente(p_nome_cliente varchar(100))
RETURNS TABLE(
    id_cliente INT,
    nome VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(50),
    telefone INT,
    nif INT,
    endereco VARCHAR(200)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY SELECT * FROM Clientes WHERE Nome_Cliente = p_nome_cliente;
END;
$$;

SELECT * FROM ler_cliente('Philippe Direito');
--FIM FUNÇÃO CONSULTAR CLIENTE NOME