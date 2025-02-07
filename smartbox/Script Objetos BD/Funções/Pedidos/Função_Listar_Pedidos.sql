--FUNÇÃO PARA MOSTRAR TODOS OS PEDIDOS
CREATE OR REPLACE FUNCTION f_listar_pedidos()
RETURNS TABLE(
    f_id_pedido BIGINT,
    f_fornecedor_id BIGINT,
    f_admin_id BIGINT,
    f_metodo_pagamento VARCHAR(10),
	f_estado VARCHAR(10),
    f_data_pedido DATE,
    f_valor_total DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
	RETURN QUERY SELECT id, fornecedor_id, admin_id, metodo_pagamento, estado, data_pedido, valor_total 
    FROM core_pedidos; 
END;
$$;

DROP FUNCTION f_listar_pedidos;


SELECT * FROM f_listar_pedidos();
--FIM FUNÇÃO MOSTRAR TODOS OS PEDIDOS