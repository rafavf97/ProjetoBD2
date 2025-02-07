-- FUNÇÃO PARA LISTAR ENCOMENDAS DE UM CLIENTE ESPECÍFICO
CREATE OR REPLACE FUNCTION f_listar_encomendas_cliente(p_cliente_id BIGINT)
RETURNS TABLE (
    id_encomenda BIGINT,
    metodo_de_pagamento VARCHAR(10),
    estado VARCHAR(20),
    data_da_encomenda DATE,
    valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        encomenda.id, 
        encomenda.metodo_pagamento, 
        encomenda.estado, 
        encomenda.data_encomenda, 
        encomenda.valor_total
    FROM core_encomenda encomenda
    WHERE encomenda.cliente_id = p_cliente_id
    ORDER BY encomenda.data_encomenda DESC;
END;
$$;

-- TESTE DA FUNÇÃO PARA UM CLIENTE ESPECÍFICO (exemplo ID = 37)
SELECT * FROM f_listar_encomendas_cliente(37);
