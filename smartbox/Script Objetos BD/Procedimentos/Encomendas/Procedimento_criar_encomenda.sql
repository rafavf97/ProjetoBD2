#PROCEDIMENTO PARA CRIAR UMA NOVA ENCOMENDA
CREATE OR REPLACE PROCEDURE p_criar_encomenda(
    p_cliente_id BIGINT,
    p_admin_id BIGINT,
    p_metodo_pagamento VARCHAR(10),
	p_estado VARCHAR(10),
    p_data_encomenda DATE,
    p_valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Insere o pedido na tabela
    INSERT INTO core_encomenda (cliente_id, admin_id, metodo_pagamento, estado, data_encomenda, valor_total)
    VALUES (p_cliente_id, p_admin_id, p_metodo_pagamento, p_estado, p_data_encomenda, p_valor_total);
END;
$$;

#TESTE
CALL p_criar_encomenda(37,1,'MBway','Enviado', CURRENT_DATE, 1000);