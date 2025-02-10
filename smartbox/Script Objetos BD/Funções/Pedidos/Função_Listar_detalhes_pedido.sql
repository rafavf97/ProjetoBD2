#FUNÇÃO PARA MOSTRAR UM PEDIDO ESPECIFICO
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
        pedido.id AS identificador_pedido,
        fornecedor.nome AS nome_fornecedor,
        administrador.nome AS nome_administrador,
        produto.nome AS nome_produto,
        detalhes_pedido.preco_unidade AS preco_por_unidade,
        detalhes_pedido.quantidade AS quantidade_produto,
        pedido.valor_total AS valor_total_pedido,
        pedido.data_pedido AS data_realizacao_pedido,
        pedido.estado AS estado_pedido,
        pedido.metodo_pagamento AS metodo_pagamento_utilizado
    FROM core_pedido pedido
    JOIN core_fornecedorbackup fornecedor ON pedido.fornecedor_id = fornecedor.id
    JOIN core_administrador administrador ON pedido.admin_id = administrador.id
    JOIN core_detalhespedido detalhes_pedido ON pedido.id = detalhes_pedido.pedido_id
    JOIN core_produto produto ON detalhes_pedido.produto_id = produto.id
    WHERE pedido.id = pedido_identificador;
END;
$$;

SELECT * FROM f_detalhes_pedido(35);
