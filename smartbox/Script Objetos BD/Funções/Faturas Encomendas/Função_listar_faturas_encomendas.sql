#FUNÇÃO PARA LISTAR TODAS AS FATURAS DE UM CLIENTE
CREATE OR REPLACE FUNCTION f_listar_faturas_cliente(p_cliente_id BIGINT)
RETURNS TABLE (
    fatura_id BIGINT,
    data_fatura DATE,
    valor_total DECIMAL(10,2),
    encomenda_id BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        f.id AS fatura_id,
        f.data_fatura,
        f.valor_total,
        f.encomenda_id
    FROM core_fatura f
    JOIN core_encomenda e ON f.encomenda_id = e.id
    WHERE e.cliente_id = p_cliente_id;
END;
$$;

-- Teste:
SELECT * FROM f_listar_faturas_cliente(37);
