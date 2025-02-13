#PROCEDIMENTO PARA CRIAR UM PEDIDO
CREATE OR REPLACE PROCEDURE p_criar_pedido(
    p_fornecedor_id BIGINT,
    p_admin_id BIGINT,
    p_metodo_pagamento VARCHAR(10),
	p_estado VARCHAR(10),
    p_data_pedido DATE,
    p_valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    -- Insere o pedido na tabela
    INSERT INTO core_pedido (fornecedor_id, admin_id, metodo_pagamento, estado, data_pedido, valor_total)
    VALUES (p_fornecedor_id, p_admin_id, p_metodo_pagamento, p_estado, p_data_pedido, p_valor_total);
END;
$$;

#TESTE
CALL p_criar_pedido(1,1,'MBway','Enviado', CURRENT_DATE, 333);