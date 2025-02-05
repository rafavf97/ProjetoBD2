-- PROCEDIMENTO PARA INSERIR UMA NOVA FATURA
CREATE OR REPLACE PROCEDURE p_criar_fatura_pedido(
    p_encomenda_id BIGINT,
    p_pedido_id BIGINT,
    p_data_fatura DATE,
    p_valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Insere um novo registro na tabela de faturas
    INSERT INTO core_fatura (encomenda_id, pedido_id, data_fatura, valor_total)
    VALUES (p_encomenda_id, p_pedido_id, p_data_fatura, p_valor_total);
END;
$$;

-- EXEMPLO DE CHAMADA PARA TESTE:
CALL p_criar_fatura(5, 12, CURRENT_DATE, 1000.00);


-- PROCEDIMENTO PARA INSERIR UMA NOVA FATURA
CREATE OR REPLACE PROCEDURE p_criar_fatura(
    p_pedido_id BIGINT DEFAULT NULL,
    p_encomenda_id BIGINT DEFAULT NULL,
    p_data_fatura DATE,
    p_valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Garante que pelo menos um dos IDs seja informado
    IF p_pedido_id IS NULL AND p_encomenda_id IS NULL THEN
        RAISE EXCEPTION 'É necessário informar um pedido_id ou encomenda_id';
    END IF;

    -- Insere uma nova fatura na tabela, preenchendo apenas os campos relevantes
    INSERT INTO core_fatura (pedido_id, encomenda_id, data_fatura, valor_total)
    VALUES (p_pedido_id, p_encomenda_id, p_data_fatura, p_valor_total);
END;
$$;

-- EXEMPLOS DE CHAMADA PARA TESTE:
CALL p_criar_fatura(5, NULL, CURRENT_DATE, 1000.00); -- Fatura para um pedido
CALL p_criar_fatura(NULL, 12, CURRENT_DATE, 750.00); -- Fatura para uma encomenda
