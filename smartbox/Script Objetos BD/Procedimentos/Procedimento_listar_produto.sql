--FUNÇÃO PARA MOSTRAR TODOS OS PRODUTOS
CREATE OR REPLACE FUNCTION f_listar_produtos()
RETURNS TABLE(
    id_p BIGINT,
    nome_p VARCHAR(100),
    descricao_p TEXT,
    quantidade_disponivel_p INT,
    quantidade_reservada_p INT,
    preco_compra_p DECIMAL(10,2),
    preco_venda_p DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY SELECT id, nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda 
    FROM core_produto; 
END;
$$;

DROP FUNCTION f_listar_produtos;


SELECT * FROM f_listar_produtos();
--FIM FUNÇÃO MOSTRAR TODOS OS PRODUTOS