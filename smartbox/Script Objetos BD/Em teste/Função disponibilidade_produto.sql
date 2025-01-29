CREATE OR REPLACE FUNCTION VerificarDisponibilidadeProduto(
    p_id_produto INT
) RETURNS BOOLEAN AS $$
DECLARE
    quantidade_disponivel INT;
BEGIN
    SELECT Quantidade_Disponivel INTO quantidade_disponivel
    FROM Produtos
    WHERE ID_Produto = p_id_produto;

    RETURN quantidade_disponivel > 0;
END;
$$ LANGUAGE plpgsql;

SELECT VerificarDisponibilidadeProduto(1);
