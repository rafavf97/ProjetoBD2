-- PROCEDIMENTO PARA CONFIRMAR ENVIO DE UMA ENCOMENDA E GERAR A FATURA
CREATE OR REPLACE PROCEDURE p_confirmar_envio_encomenda_admin(p_encomenda_id BIGINT)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Atualiza o estado da encomenda para 'Enviado'
    UPDATE core_encomenda
    SET estado = 'Enviado'
    WHERE id = p_encomenda_id;
END;
$$;

-- TESTAR:
CALL p_confirmar_envio_encomenda_admin(1);
