CREATE OR REPLACE FUNCTION f_detalhes_pedido(p_pedido_id BIGINT)
RETURNS TABLE (
    pedido_id BIGINT,
    fornecedor_nome VARCHAR(100),
    admin_nome VARCHAR(100),
    produto_nome VARCHAR(100),
    preco_unidade DECIMAL(10,2),
    quantidade INT,
    valor_total DECIMAL(10,2),
    data_pedido DATE,
    estado VARCHAR(20),
    metodo_pagamento VARCHAR(10)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        p.id AS pedido_id,
        f.nome AS fornecedor_nome,
        a.nome AS admin_nome,
        pr.nome AS produto_nome,
        dp.preco_unidade,
        dp.quantidade,
        p.valor_total,
        p.data_pedido,
        p.estado,
        p.metodo_pagamento
    FROM core_pedido p
    JOIN core_fornecedorbackup f ON p.fornecedor_id = f.id
    JOIN core_administrador a ON p.admin_id = a.id
    JOIN core_detalhespedido dp ON p.id = dp.pedido_id
    JOIN core_produto pr ON dp.produto_id = pr.id
    WHERE p.id = p_pedido_id;
END;
$$;

SELECT * FROM f_detalhes_pedido(1); -- Substitua 1 pelo ID do pedido desejado
