-- PROCEDIMENTO PARA CONFIRMAR ENVIO DE UMA ENCOMENDA E GERAR A FATURA
CREATE OR REPLACE PROCEDURE p_confirmar_envio_encomenda_admin(p_encomenda_id BIGINT)
LANGUAGE plpgsql
AS $$
DECLARE
    v_valor_total DECIMAL(10,2);
    v_data_fatura DATE := CURRENT_DATE;
BEGIN
    -- Atualiza o estado da encomenda para 'Enviado'
    UPDATE core_encomenda
    SET estado = 'Enviado'
    WHERE id = p_encomenda_id;

    -- Obtém o valor total da encomenda
    SELECT valor_total INTO v_valor_total FROM core_encomenda WHERE id = p_encomenda_id;

    -- Insere a fatura associada à encomenda
    INSERT INTO core_fatura (encomenda_id, data_fatura, valor_total)
    VALUES (p_encomenda_id, v_data_fatura, v_valor_total);
END;
$$;

-- TESTAR:
CALL p_confirmar_envio_encomenda_admin(1);
