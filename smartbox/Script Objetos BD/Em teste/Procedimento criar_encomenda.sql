CREATE OR REPLACE PROCEDURE CriarEncomenda(
    p_id_cliente INT,
    p_metodo_pagamento Pagamento,
    p_produtos INT[], -- Array de IDs de produtos
    p_quantidades INT[] -- Array de quantidades correspondentes aos produtos
)
LANGUAGE plpgsql AS $$
DECLARE
    v_total DECIMAL(10,2) := 0;
    v_id_encomenda INT;
    i INT;
BEGIN
    -- Criar a encomenda
    INSERT INTO Encomendas (ID_Cliente, Metodo_Pagamento_Enc, Estado_Encomenda, Data_Encomenda, Valor_Total_Enc)
    VALUES (p_id_cliente, p_metodo_pagamento, 'Aguarda Stock', CURRENT_DATE, 0)
    RETURNING ID_Encomenda INTO v_id_encomenda;

    -- Adicionar detalhes da encomenda
    FOR i IN 1..array_length(p_produtos, 1) LOOP
        DECLARE
            v_preco DECIMAL(10,2);
            v_quantidade_disponivel INT;
        BEGIN
            -- Obter o preço do produto
            SELECT Preco_Venda_Produto, Quantidade_Disponivel INTO v_preco, v_quantidade_disponivel
            FROM Produtos
            WHERE ID_Produto = p_produtos[i];

            -- Atualizar quantidade disponível e reservada
            IF v_quantidade_disponivel >= p_quantidades[i] THEN
                UPDATE Produtos
                SET Quantidade_Disponivel = Quantidade_Disponivel - p_quantidades[i]
                WHERE ID_Produto = p_produtos[i];
            ELSE
                UPDATE Produtos
                SET Quantidade_Reservada = Quantidade_Reservada + p_quantidades[i] - Quantidade_Disponivel,
                    Quantidade_Disponivel = 0
                WHERE ID_Produto = p_produtos[i];
            END IF;

            -- Inserir detalhes da encomenda
            INSERT INTO Detalhes_Encomenda (ID_Encomenda, ID_Produto, Quantidade_Enc, Preco_Unidade)
            VALUES (v_id_encomenda, p_produtos[i], p_quantidades[i], v_preco);

            -- Atualizar valor total da encomenda
            v_total := v_total + (v_preco * p_quantidades[i]);
        END;
    END LOOP;

    -- Atualizar valor total da encomenda
    UPDATE Encomendas
    SET Valor_Total_Enc = v_total
    WHERE ID_Encomenda = v_id_encomenda;
END;
$$;

CALL CriarEncomenda(
    2,                      -- ID do Cliente
    'Cartao',               -- Método de Pagamento
    ARRAY[3, 4],         -- IDs dos Produtos
    ARRAY[2, 1]          -- Quantidades de cada produto
);