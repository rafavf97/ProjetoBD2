-- FUNÇÃO PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UMA ENCOMENDA
CREATE OR REPLACE FUNCTION f_listar_detalhes_completos_fatura_encomenda(p_fatura_id BIGINT)
RETURNS TABLE (
    fatura_id BIGINT,
    cliente_nome VARCHAR(100),
    cliente_email VARCHAR(100),
    cliente_telefone INT,
    cliente_nif INT,
    cliente_endereco VARCHAR(200),
    admin_empresa_nome VARCHAR(100),
    admin_nif_empresa INT,
    admin_endereco_empresa VARCHAR(200),
    admin_telefone INT,
    admin_email VARCHAR(100),
    produto_nome VARCHAR(100),
    produto_preco_unitario DECIMAL(10,2),
    produto_quantidade INT,
    encomenda_valor_total DECIMAL(10,2),
    encomenda_data DATE,
    encomenda_estado VARCHAR(20),
    encomenda_metodo_pagamento VARCHAR(10)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        f.id AS fatura_id,
        c.nome AS cliente_nome,
        c.email AS cliente_email,
        c.telefone AS cliente_telefone,
        c.nif AS cliente_nif,
        c.endereco AS cliente_endereco,
        'SMARTBOX'::VARCHAR(100) AS admin_empresa_nome,
        a.nif_empresa AS admin_nif_empresa,
        a.endereco_empresa AS admin_endereco_empresa,
        a.telefone AS admin_telefone,
        a.email AS admin_email,
        p.nome AS produto_nome,
        de.preco_unidade AS produto_preco_unitario,
        de.quantidade AS produto_quantidade,
        e.valor_total AS encomenda_valor_total,
        e.data_encomenda AS encomenda_data,
        e.estado AS encomenda_estado,
        e.metodo_pagamento AS encomenda_metodo_pagamento
    FROM core_fatura f
    JOIN core_encomenda e ON f.encomenda_id = e.id
    JOIN core_detalhesencomenda de ON e.id = de.encomenda_id
    JOIN core_produto p ON de.produto_id = p.id
    JOIN core_cliente c ON e.cliente_id = c.id
    JOIN core_administrador a ON e.admin_id = a.id
    WHERE f.id = p_fatura_id;
END;
$$;

-- TESTE
SELECT * FROM f_listar_detalhes_completos_fatura_encomenda(19);
select * from core_fatura
