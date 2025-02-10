#PROCEDIMENTO PARA CRIAR OS DETALHES DE UM PEDIDO
CREATE OR REPLACE PROCEDURE p_criar_detalhes_pedido(
    p_pedido_id BIGINT,
    p_produto_id BIGINT,
    p_quantidade INT,
    p_preco_unidade DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO core_detalhespedido (pedido_id, produto_id, quantidade, preco_unidade)
    VALUES (p_pedido_id, p_produto_id, p_quantidade, p_preco_unidade);
END;
$$;

#TESTE
CALL p_criar_detalhes_pedido(35, 73, 10, 300);