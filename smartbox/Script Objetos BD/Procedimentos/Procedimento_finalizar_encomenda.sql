CREATE OR REPLACE PROCEDURE p_finalizar_encomenda(p_encomenda_id BIGINT)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE core_produto 
    SET quantidade_disponivel = quantidade_disponivel - (
        SELECT quantidade 
        FROM core_detalhesencomenda 
        WHERE core_detalhesencomenda.produto_id = core_produto.id 
        AND core_detalhesencomenda.encomenda_id = p_encomenda_id
    ),
    quantidade_reservada = quantidade_reservada - (
        SELECT quantidade 
        FROM core_detalhesencomenda 
        WHERE core_detalhesencomenda.produto_id = core_produto.id 
        AND core_detalhesencomenda.encomenda_id = p_encomenda_id
    )
    WHERE EXISTS (
        SELECT 1 FROM core_detalhesencomenda 
        WHERE core_detalhesencomenda.produto_id = core_produto.id 
        AND core_detalhesencomenda.encomenda_id = p_encomenda_id
    );
END;
$$;

