CREATE OR REPLACE PROCEDURE p_criar_pedido(p_admin_id BIGINT)
LANGUAGE plpgsql
AS $$
DECLARE 
    v_pedido_id BIGINT;
    v_fornecedor_id BIGINT;
BEGIN
    -- Recupera o ID do único fornecedor
    SELECT id INTO v_fornecedor_id FROM core_fornecedorbackup LIMIT 1;

    -- Cria o pedido
    INSERT INTO core_pedido (fornecedor_id, admin_id, metodo_pagamento, estado, data_pedido, valor_total)
    VALUES (v_fornecedor_id, p_admin_id, 'Cartao', 'Enviado', CURRENT_DATE, 0)
    RETURNING id INTO v_pedido_id;

    -- Adiciona detalhes do pedido com os produtos que precisam de reposição
    INSERT INTO core_detalhespedido (pedido_id, produto_id, quantidade, preco_unidade)
    SELECT v_pedido_id, id, 10, preco_compra  -- Repondo 10 unidades por padrão
    FROM core_produto WHERE quantidade_disponivel <= 5;

END;
$$;
