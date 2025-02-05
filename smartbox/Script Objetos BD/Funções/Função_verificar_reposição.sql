CREATE OR REPLACE FUNCTION f_verificar_reposicao()
RETURNS TABLE (id_produto BIGINT, nome_produto VARCHAR, quantidade_atual INT) 
LANGUAGE plpgsql
AS $$
BEGIN
    RETURN QUERY 
    SELECT id, nome, quantidade_disponivel 
    FROM core_produto 
    WHERE quantidade_disponivel <= 5;
END;
$$;
