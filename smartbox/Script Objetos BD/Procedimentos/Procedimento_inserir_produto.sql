--PROCEDIMENO PARA ADICIONAR UM NOVO PRODUTO
CREATE OR REPLACE PROCEDURE p_inserir_produto(
    /*p_id_p BIGINT,*/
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
    INSERT INTO core_produto (nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda)
    VALUES (p_nome_p, p_descricao_p, p_quantidade_disponivel_p, p_quantidade_reservada_p, p_preco_compra_p, p_preco_venda_p);
END;
$$;

--Conta Philippe
CALL p_inserir_produto (/*Nome Produto*/'Xiaomi', /*descrição Produto*/'inserção teste', /*quantidade disponivel*/10, /*quantidade reservada*/ 0, /*preço compra*/ 20, /*preço venda*/50);
--FIM PROCEDIMENTO ADICIONAR CLIENTE

select * from core_produto;
