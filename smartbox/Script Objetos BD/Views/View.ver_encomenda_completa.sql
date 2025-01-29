---VISTA PARA CONSULTAR TODOS OS DADOS DE UMA ENCOMENDA
CREATE  OR REPLACE VIEW ver_encomenda_completa AS
SELECT 
    e.ID_Encomenda,
    c.Nome_Cliente,
    p.Nome_Produto,
    de.Quantidade_Enc,
    de.Preco_Unidade,
    e.Metodo_Pagamento_Enc,
    e.Data_Encomenda,
    e.Valor_Total_Enc
FROM
    Encomendas e
INNER JOIN Detalhes_Encomenda de ON e.ID_Encomenda = de.ID_Encomenda
INNER JOIN Clientes c ON e.ID_Cliente = c.ID_Cliente
INNER JOIN Produtos p ON de.ID_Produto = p.ID_Produto;

SELECT * FROM ver_encomenda_completa WHERE ID_Encomenda = 41;
--FIM VISTA CONSULTAR DADOS ENCOMENDA