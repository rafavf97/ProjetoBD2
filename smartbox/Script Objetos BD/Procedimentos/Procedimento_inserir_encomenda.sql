--PROCEDIMENTO PARA INSERIR UM ENCOMENDA
CREATE OR REPLACE PROCEDURE p_inserir_encomenda(
    p_id_cliente INT,
    p_metodo_pagamento PAGAMENTO,
    p_produtos INT[],
    p_quantidades INT[]
)
LANGUAGE plpgsql
AS $$
DECLARE
    new_id_encomenda INT;
	i_id_encomenda INT;
BEGIN
    -- Verificar se os arrays de produtos e quantidades têm o mesmo tamanho
    IF array_length(p_produtos, 1) <> array_length(p_quantidades, 1) THEN
        RAISE EXCEPTION 'Os arrays de produtos e quantidades devem ter o mesmo tamanho.';
    END IF;

    -- Iniciar uma transação para garantir a consistência dos dados
    BEGIN
        -- Inserir a encomenda principal e capturar o ID da nova encomenda
        INSERT INTO Encomendas (ID_Cliente, Metodo_Pagamento_Enc, Data_Encomenda, id_admin)
        VALUES (p_id_cliente, p_metodo_pagamento, NOW(), 1)
        RETURNING ID_Encomenda AS new_id_encomenda
        INTO i_id_encomenda;

        -- Iterar sobre os produtos e quantidades para inserir os detalhes da encomenda
        FOR i IN 1..array_length(p_produtos, 1) LOOP
            -- Verificar se há stock suficiente
            IF (SELECT Quantidade_Disponivel FROM Produtos WHERE ID_Produto = p_produtos[i]) < p_quantidades[i] THEN
                RAISE EXCEPTION 'Não há stock suficiente para o produto %.', p_produtos[i];
            END IF;

            -- Inserir o detalhe da encomenda
            INSERT INTO Detalhes_Encomenda (ID_Encomenda, ID_Produto, Quantidade_Enc, Preco_Unidade)
            VALUES (
                i_id_encomenda,
                p_produtos[i],
                p_quantidades[i],
                (SELECT Preco_Venda_Produto FROM Produtos WHERE ID_Produto = p_produtos[i])
            );

            -- Atualizar a quantidade disponível e reservada do produto
            UPDATE Produtos
            SET Quantidade_Disponivel = Quantidade_Disponivel - p_quantidades[i],
                Quantidade_Reservada = Quantidade_Reservada + p_quantidades[i]
            WHERE ID_Produto = p_produtos[i];
        END LOOP;

        -- Atualizar o valor total da encomenda
        UPDATE Encomendas
        SET Valor_Total_Enc = (
            SELECT SUM(Quantidade_Enc * Preco_Unidade)
            FROM Detalhes_Encomenda
            WHERE ID_Encomenda = i_id_encomenda
        )
        WHERE ID_Encomenda = i_id_encomenda;

        
    END;
END;
$$;

CALL p_inserir_encomenda(/*Id cliente*/2,/*Metodo de pagamento*/'MBway',/*IDs dos produtos*/ ARRAY[1, 2],/*Quantidade de cada produto*/ ARRAY[62, 58]);
--FIM PROCEDIMENTO INSERIR ENCOMENDA
SELECT * FROM encomendas;

SELECT * from detalhes_encomenda;

sELECT * FROM produtos;

SELECT * from administradores;

DELETE from detalhes_encomenda;
DELETE FROM encomendas;

DELETE FROM produtos;


/*
CREATE OR REPLACE PROCEDURE p_inserir_encomenda(
    p_id_cliente INT,
    p_metodo_pagamento PAGAMENTO,
    p_produtos INT[],
    p_quantidades INT[]
)
LANGUAGE plpgsql
AS $$
DECLARE
    new_id_encomenda INT;
    i_id_encomenda INT;
    falta_stock BOOLEAN := FALSE; -- Variável para indicar falta de stock
    quantidade_disponivel INT;   -- Variável para capturar o estoque disponível
    quantidade_reservada INT;    -- Variável para capturar o estoque reservado
    quantidade_a_reservar INT;   -- Variável para calcular o que vai para o reservado
BEGIN
    -- Verificar se os arrays de produtos e quantidades têm o mesmo tamanho
    IF array_length(p_produtos, 1) <> array_length(p_quantidades, 1) THEN
        RAISE EXCEPTION 'Os arrays de produtos e quantidades devem ter o mesmo tamanho.';
    END IF;

    -- Inserir a encomenda principal e capturar o ID da nova encomenda
    INSERT INTO Encomendas (ID_Cliente, Metodo_Pagamento_Enc, Data_Encomenda, ID_Admin, Estado_Encomenda)
    VALUES (
        p_id_cliente,
        p_metodo_pagamento,
        NOW(),
        1,
        'Pendente'::Estado -- Inicialmente como "Pendente"
    )
    RETURNING ID_Encomenda AS new_id_encomenda
    INTO i_id_encomenda;

    -- Iterar sobre os produtos e quantidades para inserir os detalhes da encomenda
    FOR i IN 1..array_length(p_produtos, 1) LOOP
        -- Obter o estoque disponível e reservado atual para o produto
        SELECT Quantidade_Disponivel, Quantidade_Reservada
        INTO quantidade_disponivel, quantidade_reservada
        FROM Produtos
        WHERE ID_Produto = p_produtos[i];

        -- Calcular o que será reservado
        IF quantidade_disponivel >= p_quantidades[i] THEN
            -- Se há estoque suficiente, apenas deduzir de Quantidade_Disponivel
            UPDATE Produtos
            SET Quantidade_Disponivel = Quantidade_Disponivel - p_quantidades[i]
            WHERE ID_Produto = p_produtos[i];
        ELSE
            -- Caso contrário, reservar o restante necessário
            falta_stock := TRUE; -- Marcar como falta de stock
            quantidade_a_reservar := p_quantidades[i] - quantidade_disponivel;

            UPDATE Produtos
            SET Quantidade_Disponivel = 0,
                Quantidade_Reservada = Quantidade_Reservada + quantidade_a_reservar
            WHERE ID_Produto = p_produtos[i];
        END IF;

        -- Inserir o detalhe da encomenda
        INSERT INTO Detalhes_Encomenda (ID_Encomenda, ID_Produto, Quantidade_Enc, Preco_Unidade)
        VALUES (
            i_id_encomenda,
            p_produtos[i],
            p_quantidades[i],
            (SELECT Preco_Venda_Produto FROM Produtos WHERE ID_Produto = p_produtos[i])
        );
    END LOOP;

    -- Atualizar o estado da encomenda com base na disponibilidade de stock
    UPDATE Encomendas
    SET Estado_Encomenda = CASE
        WHEN falta_stock THEN 'Aguarda Stock'::Estado
        ELSE 'Pendente'::Estado
    END
    WHERE ID_Encomenda = i_id_encomenda;

    -- Atualizar o valor total da encomenda
    UPDATE Encomendas
    SET Valor_Total_Enc = (
        SELECT SUM(Quantidade_Enc * Preco_Unidade)
        FROM Detalhes_Encomenda
        WHERE ID_Encomenda = i_id_encomenda
    )
    WHERE ID_Encomenda = i_id_encomenda;

END;
$$;
*/