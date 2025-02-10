#PROCEDIMENTO PARA ATUALIZAR O STOCK DOS PRODUTOS PARA OS PEDIDOS
CREATE OR REPLACE PROCEDURE p_atualizar_stock_pedido(p_pedido_id BIGINT)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Atualiza a quantidade disponível dos produtos pedidos
    UPDATE core_produto 
    SET quantidade_disponivel = quantidade_disponivel + (
        SELECT quantidade 
        FROM core_detalhespedido 
        WHERE core_detalhespedido.produto_id = core_produto.id 
        AND core_detalhespedido.pedido_id = p_pedido_id
    )
    WHERE EXISTS (
        SELECT 1 FROM core_detalhespedido 
        WHERE core_detalhespedido.produto_id = core_produto.id 
        AND core_detalhespedido.pedido_id = p_pedido_id
    );
END;
$$;

#TESTE
CALL p_atualizar_stock_pedido(41);