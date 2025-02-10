#PROCEDIMENTO PARA ATUALIZAR O STOCK DOS PRODUTOS PARA AS ENCOMENDAS
CREATE OR REPLACE PROCEDURE p_atualizar_stock_encomenda(p_encomenda_id BIGINT)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Atualiza a quantidade disponível dos produtos encomendados
    UPDATE core_produto 
    SET quantidade_disponivel = quantidade_disponivel - (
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

#TESTE
CALL p_atualizar_stock_encomenda(34);