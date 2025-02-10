-- FUNÇÃO PARA LISTAR TODAS AS FATURAS RELACIONADAS A PEDIDOS
CREATE OR REPLACE FUNCTION f_listar_faturas_pedidos()
RETURNS TABLE (
    fatura_id BIGINT,
    data_da_fatura DATE,
    valor_total DECIMAL(10,2),
    pedido_associado_id BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        fatura.id AS fatura_id, 
        fatura.data_fatura AS data_da_fatura, 
        fatura.valor_total AS valor_total, 
        fatura.pedido_id AS pedido_associado_id
    FROM core_fatura AS fatura
    WHERE fatura.pedido_id IS NOT NULL
    ORDER BY fatura.id ASC;
END;
$$;


SELECT * FROM f_listar_faturas_pedidos();