CREATE OR REPLACE PROCEDURE GerarFatura(
    p_id_encomenda INT
)
LANGUAGE plpgsql AS $$
DECLARE
    v_valor_total DECIMAL(10,2);
BEGIN
    -- Obter o valor total da encomenda
    SELECT Valor_Total_Enc INTO v_valor_total
    FROM Encomendas
    WHERE ID_Encomenda = p_id_encomenda;

    -- Criar fatura
    INSERT INTO Faturas (ID_Encomenda, Data_Fatura, Valor_Total)
    VALUES (p_id_encomenda, CURRENT_DATE, v_valor_total);
END;
$$;

CALL GerarFatura(41); -- ID da Encomenda
