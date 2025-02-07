-- FUNÇÃO PARA OBTER OS DETALHES DE UMA ENCOMENDA ESPECÍFICA
CREATE OR REPLACE FUNCTION f_detalhes_encomenda(p_encomenda_id BIGINT)
RETURNS TABLE (
    encomenda_id BIGINT,
    cliente_nome VARCHAR(100),
    cliente_email VARCHAR(255),
    cliente_telefone INT,
    produto_nome VARCHAR(100),
    preco_unidade DECIMAL(10,2),
    quantidade INT,
    valor_total DECIMAL(10,2),
    data_encomenda DATE,
    estado VARCHAR(20),
    metodo_pagamento VARCHAR(10)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        e.id AS encomenda_id,
        c.nome AS cliente_nome,
        c.email AS cliente_email,
        c.telefone AS cliente_telefone,
        pr.nome AS produto_nome,
        de.preco_unidade,
        de.quantidade,
        e.valor_total,
        e.data_encomenda,
        e.estado,
        e.metodo_pagamento
    FROM core_encomenda e
    JOIN core_cliente c ON e.cliente_id = c.id
    JOIN core_detalhesencomenda de ON e.id = de.encomenda_id
    JOIN core_produto pr ON de.produto_id = pr.id
    WHERE e.id = p_encomenda_id;
END;
$$;

-- TESTE:
SELECT * FROM f_detalhes_encomenda(1);

