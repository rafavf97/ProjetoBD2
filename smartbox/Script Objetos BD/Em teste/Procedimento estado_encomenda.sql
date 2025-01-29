CREATE OR REPLACE PROCEDURE AtualizarEstadoEncomenda(
    p_id_encomenda INT
)
LANGUAGE plpgsql AS $$
DECLARE
    v_todos_disponiveis BOOLEAN := TRUE;
    v_id_produto INT;
    v_quantidade_reservada INT;
BEGIN
    FOR v_id_produto IN 
        SELECT ID_Produto
        FROM Detalhes_Encomenda
        WHERE ID_Encomenda = p_id_encomenda
    LOOP
        SELECT Quantidade_Reservada INTO v_quantidade_reservada
        FROM Produtos
        WHERE ID_Produto = v_id_produto;

        IF v_quantidade_reservada > 0 THEN
            v_todos_disponiveis := FALSE;
        END IF;
    END LOOP;

    IF v_todos_disponiveis THEN
        UPDATE Encomendas
        SET Estado_Encomenda = 'Enviado'
        WHERE ID_Encomenda = p_id_encomenda;

        -- Gerar fatura
        PERFORM GerarFatura(p_id_encomenda);
    ELSE
        UPDATE Encomendas
        SET Estado_Encomenda = 'Aguarda Stock'
        WHERE ID_Encomenda = p_id_encomenda;
    END IF;
END;
$$;

CALL AtualizarEstadoEncomenda(41); -- ID da Encomenda
