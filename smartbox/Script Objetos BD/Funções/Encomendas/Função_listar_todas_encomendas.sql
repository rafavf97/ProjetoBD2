#FUNÇÃO PARA LISTAR TODAS AS ENCOMENDAS
CREATE OR REPLACE FUNCTION f_listar_todas_encomendas()
RETURNS TABLE (
    id_encomenda BIGINT,
    nome_cliente VARCHAR(100),
    metodo_pagamento VARCHAR(10),
    estado VARCHAR(20),
    data_encomenda DATE,
    valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        e.id AS id_encomenda,
        c.nome AS nome_cliente,
        e.metodo_pagamento,
        e.estado,
        e.data_encomenda,
        e.valor_total
    FROM core_encomenda e
    JOIN core_cliente c ON e.cliente_id = c.id
    ORDER BY 
        CASE WHEN e.estado = 'Pendente' THEN 1 ELSE 2 END,
        e.data_encomenda ASC;
END;
$$;

Select * from f_listar_todas_encomendas()