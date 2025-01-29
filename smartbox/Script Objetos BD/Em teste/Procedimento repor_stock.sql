CREATE OR REPLACE PROCEDURE ReporStock(
    p_id_admin INT
)
LANGUAGE plpgsql AS $$
DECLARE
    v_id_pedido INT;
    v_produto RECORD;
BEGIN
    -- Criar pedido
    INSERT INTO Pedidos (ID_Fornecedor, ID_Admin, Metodo_Pagamento_Ped, Estado_Pedido, Data_Pedido, Valor_Total_Ped)
    VALUES (1, p_id_admin, 'Cartao', 'Pendente', CURRENT_DATE, 0)
    RETURNING ID_Pedido INTO v_id_pedido;

    -- Adicionar detalhes do pedido para produtos em falta
    FOR v_produto IN
        SELECT ID_Produto, Quantidade_Reservada, Preco_Compra_Produto
        FROM Produtos
        WHERE Quantidade_Reservada > 0
    LOOP
        INSERT INTO Detalhes_Pedido (ID_Pedido, ID_Produto, Quantidade_Ped, Preco_Unidade)
        VALUES (v_id_pedido, v_produto.ID_Produto, v_produto.Quantidade_Reservada, v_produto.Preco_Compra_Produto);

        -- Atualizar estoque
        UPDATE Produtos
        SET Quantidade_Disponivel = Quantidade_Disponivel + Quantidade_Reservada,
            Quantidade_Reservada = 0
        WHERE ID_Produto = v_produto.ID_Produto;
    END LOOP;

    -- Atualizar valor total do pedido
    UPDATE Pedidos
    SET Valor_Total_Ped = (
        SELECT SUM(Quantidade_Ped * Preco_Unidade)
        FROM Detalhes_Pedido
        WHERE ID_Pedido = v_id_pedido
    )
    WHERE ID_Pedido = v_id_pedido;

    -- Atualizar estado do pedido
    UPDATE Pedidos
    SET Estado_Pedido = 'Enviado'
    WHERE ID_Pedido = v_id_pedido;
END;
$$;


CALL ReporStock(1); -- ID do Admin (para este exemplo, sempre será 1)
