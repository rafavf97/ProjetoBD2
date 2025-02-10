-- FUNÇÃO PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UM PEDIDO
CREATE OR REPLACE FUNCTION f_listar_detalhes_completos_fatura_pedido(p_fatura_id BIGINT)
RETURNS TABLE (
    fatura_id BIGINT,
    administrador_nome VARCHAR(100),
    administrador_email VARCHAR(100),
    administrador_telefone INT,
    administrador_nif_empresa INT,
    administrador_endereco_empresa VARCHAR(200),
    fornecedor_nome VARCHAR(100),
    fornecedor_email VARCHAR(100),
    fornecedor_telefone INT,
    fornecedor_nif INT,
    fornecedor_endereco VARCHAR(300),
    produto_nome VARCHAR(100),
    produto_preco_unitario DECIMAL(10,2),
    produto_quantidade INT,
    pedido_valor_total DECIMAL(10,2),
    pedido_data DATE,
    pedido_estado VARCHAR(20),
    pedido_metodo_pagamento VARCHAR(10)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        fatura.id AS fatura_id,
        administrador.nome AS administrador_nome,
        administrador.email AS administrador_email,
        administrador.telefone AS administrador_telefone,
        administrador.nif_empresa AS administrador_nif_empresa,
        administrador.endereco_empresa AS administrador_endereco_empresa,
        fornecedor.nome AS fornecedor_nome,
        fornecedor.email AS fornecedor_email,
        fornecedor.telefone AS fornecedor_telefone,
        fornecedor.nif AS fornecedor_nif,
        fornecedor.endereco AS fornecedor_endereco,
        produto.nome AS produto_nome,
        detalhes_pedido.preco_unidade AS produto_preco_unitario,
        detalhes_pedido.quantidade AS produto_quantidade,
        pedido.valor_total AS pedido_valor_total,
        pedido.data_pedido AS pedido_data,
        pedido.estado AS pedido_estado,
        pedido.metodo_pagamento AS pedido_metodo_pagamento
    FROM core_fatura fatura
    JOIN core_pedido pedido ON fatura.pedido_id = pedido.id
    JOIN core_detalhespedido detalhes_pedido ON pedido.id = detalhes_pedido.pedido_id
    JOIN core_produto produto ON detalhes_pedido.produto_id = produto.id
    JOIN core_administrador administrador ON pedido.admin_id = administrador.id
    JOIN core_fornecedorbackup fornecedor ON pedido.fornecedor_id = fornecedor.id
    WHERE fatura.id = p_fatura_id;
END;
$$;

SELECT * FROM f_listar_detalhes_completos_fatura_pedido(5);
