CREATE OR REPLACE FUNCTION f_listar_encomendas_pendentes()
RETURNS TABLE (
    id_encomenda BIGINT,
    nome_cliente VARCHAR(100),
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
        cliente.nome AS nome_cliente, 
        encomenda.metodo_pagamento, 
        encomenda.estado, 
        encomenda.data_encomenda, 
        encomenda.valor_total
    FROM core_encomenda encomenda
    JOIN core_cliente cliente ON encomenda.cliente_id = cliente.id
    WHERE encomenda.estado = 'Pendente'
    ORDER BY encomenda.data_encomenda ASC;
END;
$$;

SELECT * FROM f_listar_encomendas_pendentes()