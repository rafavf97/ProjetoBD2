#PROCEDIMENO PARA ATUALIZAR UM PRODUTO
CREATE OR REPLACE PROCEDURE p_atualizar_produto(
    p_id_produto bigINT,
    p_nome_p VARCHAR(100),
    p_descricao_p TEXT,
    p_quantidade_disponivel_p INT,
    p_quantidade_reservada_p INT,
    p_preco_compra_p DECIMAL(10,2),
    p_preco_venda_p DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    UPDATE core_produto
    SET nome = p_nome_p,
        descricao = p_descricao_p,
        quantidade_disponivel = p_quantidade_disponivel_p,
        quantidade_reservada = p_quantidade_reservada_p,
        preco_compra = p_preco_compra_p,
        preco_venda = p_preco_venda_p
    WHERE id = p_id_produto;
END;
$$;


CALL p_atualizar_produto (
    /*ID DO PRODUTO A DAR UPDATE*/73, 
    /*Nome*/'a',
    /*Descricao*/'d',
    /*Quantidade Disponivel*/50, 
    /*Quantidade Reservada*/0, 
    /*Preco Compra*/800, 
    /*Preco Venda*/1000);
    
#FIM PROCEDIMENTO ATUALIZAR PRODUTO