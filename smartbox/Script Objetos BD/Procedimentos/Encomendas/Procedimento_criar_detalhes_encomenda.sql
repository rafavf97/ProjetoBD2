#PROCEDIMENTO PARA CRIAR OS DETALHES DE UMA ENCOMENDA
CREATE OR REPLACE PROCEDURE p_criar_detalhes_encomenda(
    p_encomenda_id BIGINT,
    p_produto_id BIGINT,
    p_quantidade INT,
    p_preco_unidade DECIMAL(10,2)
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO core_detalhesencomenda (encomenda_id, produto_id, quantidade, preco_unidade)
    VALUES (p_encomenda_id, p_produto_id, p_quantidade, p_preco_unidade);
END;
$$;

#Teste
CALL p_criar_detalhes_encomenda(21, 73, 10, 300);