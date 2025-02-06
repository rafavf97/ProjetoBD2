-- FUNÇÃO PARA LISTAR TODAS AS FATURAS RELACIONADAS A ENCOMENDAS
CREATE OR REPLACE FUNCTION f_listar_faturas_encomendas()
RETURNS TABLE (
    fatura_id BIGINT,
    data_da_fatura DATE,
    valor_total DECIMAL(10,2),
    encomenda_associada_id BIGINT
)
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY
    SELECT 
        f.id AS fatura_id, 
        f.data_fatura AS data_da_fatura, 
        f.valor_total AS valor_total, 
        f.encomenda_id AS encomenda_associada_id
    FROM core_fatura AS f
    WHERE f.encomenda_id IS NOT NULL
    ORDER BY f.id ASC;
END;
$$;

-- TESTAR:
SELECT * FROM f_listar_faturas_encomendas();
