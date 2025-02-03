--FUNÇÃO PARA CONSULTAR UM PRODUTO ATRAVÉS DO NOME
CREATE OR REPLACE FUNCTION f_ler_produto(f_nome_produto varchar(100))
RETURNS TABLE(
    f_id_p BIGINT,
    f_nome_p VARCHAR(100),
    f_descricao_p TEXT,
    f_quantidade_disponivel_p INT,
    f_quantidade_reservada_p INT,
    f_preco_compra_p DECIMAL(10,2),
    f_preco_venda_p DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY SELECT id, nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda 
    FROM core_produto 
    WHERE core_produto.nome = f_nome_produto;
END;
$$;

DROP FUNCTION f_ler_produto;


SELECT * FROM f_ler_produto('Samsung Galaxy S24+ 128GB');
--FIM FUNÇÃO CONSULTAR PRODUTO NOME