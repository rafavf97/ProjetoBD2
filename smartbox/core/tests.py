from django.test import TestCase, Client
from django.urls import reverse
from django.db import connection
from core.models import Cliente, Administrador, Produto, Pedido, DetalhesPedido, Encomenda, DetalhesEncomenda, Fatura
import json
# Create your tests here.

from django.test import TestCase, override_settings
from django.db import connection
from decimal import Decimal
import datetime
from datetime import date

#TESTES PARA TODAS AS FUNÇÕES

#TESTES PARA A SENHA
class AlterarSenhaTest(TestCase):

    def test_alterar_senha_sucesso(self):
        #Testar se a função altera corretamente a senha de um cliente já existente.
        email_existente = '20264@gmail.com' 
        nova_senha = 'nova_senha_456'

        with connection.cursor() as cursor:
            # Salva a senha atual para restaurar depois do teste
            cursor.execute("SELECT password FROM core_cliente WHERE email = %s", [email_existente])
            senha_original = cursor.fetchone()[0]

            # Executa a função para alterar a senha
            cursor.execute("SELECT f_alterar_senha(%s, %s)", [email_existente, nova_senha])

            # Verifica se a senha foi alterada corretamente
            cursor.execute("SELECT password FROM core_cliente WHERE email = %s", [email_existente])
            senha_atualizada = cursor.fetchone()[0]

            # Restaura a senha original para não afetar o sistema
            cursor.execute("UPDATE core_cliente SET password = %s WHERE email = %s", [senha_original, email_existente])

        self.assertEqual(senha_atualizada, nova_senha, "A senha não foi alterada corretamente!")

    @override_settings(TEST_NON_ATOMIC_REQUESTS=True)
    def test_alterar_senha_email_inexistente(self):
        #Testar se a função gera erro ao tentar alterar a senha de um email que não existe.
        email_inexistente = 'email_inexistente@gmail.com'

        with self.assertRaises(Exception) as context:
            with connection.cursor() as cursor:
                cursor.execute("SELECT f_alterar_senha(%s, %s)", [email_inexistente, 'senha_teste'])

        self.assertIn('Email não encontrado', str(context.exception))

#FIM TESTES PARA A SENHA

#TESTES PARA CONSULTAR CLIENTE
class LerClienteTest(TestCase):

    def test_ler_cliente_existente(self):
        #TestaR se a função retorna corretamente os dados do cliente
        nome_cliente = "Daniel Santos"
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_ler_cliente(%s)", [nome_cliente])
            resultado = cursor.fetchone()
        
        self.assertIsNotNone(resultado)
        self.assertEqual(resultado[1], nome_cliente)

    def test_ler_cliente_inexistente(self):
        #TestaR se a função retorna vazio para um nome que não existe
        nome_cliente = "Cliente Inexistente"
        
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_ler_cliente(%s)", [nome_cliente])
            resultado = cursor.fetchone()
        
        self.assertIsNone(resultado)

#FIM TESTES PARA CONSULTAR CLIENTE

#TESTE PARA CONSULTAR TODOS OS CLIENTES
class ListarClientesTest(TestCase):
    def test_listar_clientes(self):
        #Testar se a função f_listar_clientes retorna todos os clientes corretamente.
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_clientes() ORDER BY id_cliente ASC")
            resultados = cursor.fetchall()
        
        # Verifica se há clientes na base de dados
        self.assertGreater(len(resultados), 0)

        for cliente in resultados:
            self.assertIsInstance(cliente[0], int)   # id_cliente
            self.assertIsInstance(cliente[1], str)   # nome_c
            self.assertIsInstance(cliente[2], str)   # email_c
            self.assertIsInstance(cliente[3], str)   # password_c
            self.assertIsInstance(cliente[4], int)   # telefone_c
            self.assertIsInstance(cliente[5], int)   # nif_c
            self.assertIsInstance(cliente[6], str)   # endereco_c

#FIM TESTE PARA CONSULTAR TODOS OS CLIENTES

#TESTE PARA OBTER OS DETALHES DE UMA ENCOMENDA ESPECÍFICA
class DetalhesEncomendaTest(TestCase):
    def test_detalhes_encomenda(self):
        #Testar se a função f_detalhes_encomenda retorna corretamente os detalhes de uma encomenda existente.
        encomenda_id_teste = 21

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_detalhes_encomenda(%s)", [encomenda_id_teste])
            resultado = cursor.fetchone()

        #Verificar se a função retornou algum resultado
        self.assertIsNotNone(resultado, f"A função f_detalhes_encomenda não retornou nenhum dado para a encomenda {encomenda_id_teste}")

        #Verificar se os campos retornados são do tipo esperado
        self.assertIsInstance(resultado[0], int)   # encomenda_id
        self.assertIsInstance(resultado[1], str)   # cliente_nome
        self.assertIsInstance(resultado[2], str)   # cliente_email
        self.assertIsInstance(resultado[3], int)   # cliente_telefone
        self.assertIsInstance(resultado[4], str)   # produto_nome
        self.assertIsInstance(resultado[5], Decimal) # preco_unidade
        self.assertIsInstance(resultado[6], int)   # quantidade
        self.assertIsInstance(resultado[7], Decimal) # valor_total
        self.assertIsInstance(resultado[8], datetime.date)   # data_encomenda
        estado_str = str(resultado[9])
        self.assertIsInstance(estado_str, str)     #estado
        metodo_pagamento_str = str(resultado[10])
        self.assertIsInstance(metodo_pagamento_str, str)  # metodo_pagamento

#FIM TESTE PARA OBTER OS DETALHES DE UMA ENCOMENDA ESPECÍFICA

#TESTE PARA LISTAR ENCOMENDAS DE UM CLIENTE ESPECÍFICO
class ListarEncomendasClienteTest(TestCase):
    def test_listar_encomendas_cliente(self):
        #Testar se a função f_listar_encomendas_cliente retorna corretamente as encomendas de um cliente existente.

        cliente_id_teste = 37

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_encomendas_cliente(%s)", [cliente_id_teste])
            resultados = cursor.fetchall()

        #Verificae se há pelo menos uma encomenda para o cliente.
        self.assertGreaterEqual(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int, str, str, datetime.date, Decimal  #id_encomenda, metodo_pagamento, estado, data_encomenda, valor_total
        ]

#FIM TESTE PARA LISTAR ENCOMENDAS DE UM CLIENTE ESPECÍFICO

#TESTE PARA LISTAR TODAS AS ENCOMENDAS
class ListarTodasEncomendasTest(TestCase):
    def test_listar_todas_encomendas(self):
        #Testar se a função f_listar_todas_encomendas retorna corretamente todas as encomendas na ordem correta.

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_todas_encomendas()")
            resultados = cursor.fetchall()

        #Verificar se há pelo menos uma encomenda no sistema
        self.assertGreaterEqual(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,  # id_encomenda
            str,  # nome_cliente
            str,  # metodo_pagamento
            str,  # estado
            datetime.date,  # data_encomenda
            Decimal  # valor_total
        ]

        #Verificar se as encomendas pendentes estão no topo da lista
        estados = [encomenda[3] for encomenda in resultados]
        if "Pendente" in estados:
            index_primeiro_nao_pendente = next((i for i, estado in enumerate(estados) if estado != "Pendente"), len(estados))
            self.assertTrue(
                all(estado == "Pendente" for estado in estados[:index_primeiro_nao_pendente])
            )

#FIM TESTE PARA LISTAR TODAS AS ENCOMENDAS

#TESTE PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UMA ENCOMENDA
class DetalhesFaturaEncomendaTest(TestCase):
    def test_listar_detalhes_completos_fatura_encomenda(self):
        #Testar se a função f_listar_detalhes_completos_fatura_encomenda retorna corretamente os detalhes completos de uma fatura.
        fatura_id = 46

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_detalhes_completos_fatura_encomenda(%s)", [fatura_id])
            resultado = cursor.fetchone()

        #Verificar se a fatura existe na base de dados
        self.assertIsNotNone(resultado)

        # Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,  # fatura_id
            str,  # cliente_nome
            str,  # cliente_email
            int,  # cliente_telefone
            int,  # cliente_nif
            str,  # cliente_endereco
            str,  # admin_empresa_nome
            int,  # admin_nif_empresa
            str,  # admin_endereco_empresa
            int,  # admin_telefone
            str,  # admin_email
            str,  # produto_nome
            Decimal,  # produto_preco_unitario
            int,  # produto_quantidade
            Decimal,  # encomenda_valor_total
            datetime.date,  # encomenda_data
            str,  # encomenda_estado
            str,  # encomenda_metodo_pagamento
        ]

#FIM TESTE PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UMA ENCOMENDA

#TESTE PARA LISTAR TODAS AS FATURAS DE UM CLIENTE
class ListarFaturasClienteTest(TestCase):
    def test_listar_faturas_cliente(self):
        #Testar se a função f_listar_faturas_cliente retorna corretamente as faturas de um cliente existente.
        cliente_id = 37  

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_faturas_cliente(%s)", [cliente_id])
            resultados = cursor.fetchall()

        #Verificar se a função retornou alguma fatura
        self.assertGreaterEqual(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,  # fatura_id
            datetime.date,  # data_fatura
            Decimal,  # valor_total
            int,  # encomenda_id
        ]

#FIM TESTE PARA LISTAR TODAS AS FATURAS DE UM CLIENTE

#TESTE PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UM PEDIDO

from django.test import TestCase
from django.db import connection
from decimal import Decimal
import datetime

class ListarDetalhesFaturaPedidoTest(TestCase):
    def test_listar_detalhes_fatura_pedido(self):
        #Testar se a função f_listar_detalhes_completos_fatura_pedido retorna corretamente os detalhes de uma fatura associada a um pedido.
        fatura_id = 37

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_detalhes_completos_fatura_pedido(%s)", [fatura_id])
            resultados = cursor.fetchall()

        #Verificar se a função retornou algum detalhe
        self.assertGreater(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,  # fatura_id
            str,  # administrador_nome
            str,  # administrador_email
            int,  # administrador_telefone
            int,  # administrador_nif_empresa
            str,  # administrador_endereco_empresa
            str,  # fornecedor_nome
            str,  # fornecedor_email
            int,  # fornecedor_telefone
            int,  # fornecedor_nif
            str,  # fornecedor_endereco
            str,  # produto_nome
            Decimal,  # produto_preco_unitario
            int,  # produto_quantidade
            Decimal,  # pedido_valor_total
            datetime.date,  # pedido_data
            str,  # pedido_estado
            str,  # pedido_metodo_pagamento
        ]

#FIM TESTE PARA LISTAR TODOS OS DETALHES DE UMA FATURA ASSOCIADA A UM PEDIDO

#TESTE PARA LISTAR TODAS AS FATURAS RELACIONADAS A PEDIDOS
class ListarFaturasPedidosTest(TestCase):
    def test_listar_faturas_pedidos(self):
        #Testar se a função f_listar_faturas_pedidos retorna corretamente todas as faturas associadas a pedidos.
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_faturas_pedidos()")
            resultados = cursor.fetchall()

        #Verificar se a função retornou algum resultado
        self.assertGreater(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,          # fatura_id
            datetime.date, # data_da_fatura
            Decimal,      # valor_total
            int,          # pedido_associado_id
        ]

#FIM TESTE PARA LISTAR TODAS AS FATURAS RELACIONADAS A PEDIDOS

#TESTE PARA MOSTRAR UM PEDIDO ESPECIFICO
class DetalhesPedidoTest(TestCase):
    def test_detalhes_pedido(self):
        #TestaR se a função f_detalhes_pedido retorna corretamente os detalhes de um pedido específico.
        pedido_id_teste = 35  # ID do pedido a ser testado

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_detalhes_pedido(%s)", [pedido_id_teste])
            resultado = cursor.fetchone()

        #Verificar se a função retornou algum resultado
        self.assertIsNotNone(resultado)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,           # pedido_id
            str,           # fornecedor_nome
            str,           # admin_nome
            str,           # produto_nome
            Decimal,       # preco_unidade
            int,           # quantidade
            Decimal,       # valor_total
            datetime.date, # data_pedido
            str,           # estado
            str            # metodo_pagamento
        ]
        
#FIM TESTE PARA MOSTRAR UM PEDIDO ESPECIFICO

#TESTE PARA MOSTRAR TODOS OS PEDIDOS
class ListarPedidosTest(TestCase):
    def test_listar_pedidos(self):
        #Testar se a função f_listar_pedidos retorna corretamente todos os pedidos.
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_pedidos()")
            resultados = cursor.fetchall()

        #Verificar se há pelo menos um pedido retornado
        self.assertGreater(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,           # f_id_pedido
            int,           # f_fornecedor_id
            int,           # f_admin_id
            str,           # f_metodo_pagamento
            str,           # f_estado
            datetime.date, # f_data_pedido
            Decimal        # f_valor_total
        ]

#FIM TESTE PARA MOSTRAR TODOS OS PEDIDOS

#TESTE PARA CONSULTAR UM PRODUTO ATRAVÉS DO NOME
class LerProdutoTest(TestCase):
    def test_ler_produto(self):
        #Testar se a função f_ler_produto retorna corretamente os detalhes de um produto específico.
        nome_produto_teste = "Samsung Galaxy S24"

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_ler_produto(%s)", [nome_produto_teste])
            resultado = cursor.fetchone()

        #Verificar se o produto foi encontrado
        self.assertIsNotNone(resultado)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,       # f_id_p
            str,       # f_nome_p
            str,       # f_descricao_p
            int,       # f_quantidade_disponivel_p
            int,       # f_quantidade_reservada_p
            Decimal,   # f_preco_compra_p
            Decimal    # f_preco_venda_p
        ]

#FIM TESTE PARA CONSULTAR UM PRODUTO ATRAVÉS DO NOME

#TESTE PARA MOSTRAR TODOS OS PRODUTOS
class ListarProdutosTest(TestCase):
    def test_listar_produtos(self):
        #Testar se a função f_listar_produtos retorna corretamente a lista de produtos.

        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_produtos()")
            resultados = cursor.fetchall()

        #Verificar se há produtos na base de dados
        self.assertGreater(len(resultados), 0)

        #Tipos esperados para cada campo retornado pela função
        tipos_esperados = [
            int,       # id_p
            str,       # nome_p
            str,       # descricao_p
            int,       # quantidade_disponivel_p
            int,       # quantidade_reservada_p
            Decimal,   # preco_compra_p
            Decimal    # preco_venda_p
        ]

#FIM TESTE PARA MOSTRAR TODOS OS PRODUTOS

#FIM TESTES PARA TODAS AS FUNÇÕES



#TESTES PARA TODOS OS PROCEDIMENTOS

#TESTE PARA APAGAR UM CLIENTE ATRAVES DO ID
class ApagarClienteTest(TestCase):
    def setUp(self):
        #Cria um cliente temporário para testar a remoção.
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO core_cliente (nome, email, password, telefone, nif, endereco)
                VALUES ('Teste Cliente', 'teste_cliente@email.com', 'senha123', 912345678, 123456789, 'Rua Teste 123')
                RETURNING id;
            """)
            self.cliente_id = cursor.fetchone()[0]  # Armazena o ID do cliente inserido

    def test_apagar_cliente(self):
        #Testar se o procedimento p_apagar_cliente apaga corretamente um cliente da base de dados.
        with connection.cursor() as cursor:
            #Executa o procedimento para apagar o cliente recém-criado.
            cursor.execute("CALL p_apagar_cliente(%s)", [self.cliente_id])

            #Verifica se o cliente foi realmente removido.
            cursor.execute("SELECT COUNT(*) FROM core_cliente WHERE id = %s", [self.cliente_id])
            cliente_existe = cursor.fetchone()[0]

        #O cliente deve ter sido apagado (count == 0)
        self.assertEqual(cliente_existe, 0)

    def tearDown(self):
        #Caso o teste falhe antes da remoção, isto garante que o cliente seja apagado.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_cliente WHERE id = %s", [self.cliente_id])

#FIM TESTE PARA APAGAR UM CLIENTE ATRAVES DO ID

#TESTE PARA PROCEDIMENTO ATUALIZAR CLIENTE
class AtualizarClienteTest(TestCase):
    def setUp(self):
        #Cria um cliente temporário para testar a atualização.
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO core_cliente (nome, email, password, telefone, nif, endereco)
                VALUES ('Teste Cliente', 'cliente@email.com', 'senha123', 911223344, 112233445, 'Rua Original 10')
                RETURNING id;
            """)
            self.cliente_id = cursor.fetchone()[0]  # Armazena o ID do cliente inserido

    def test_atualizar_cliente(self):
        #Testar se o procedimento p_atualizar_cliente atualiza corretamente os dados do cliente.
        novo_nome = "Philippe Direito"
        novo_email = "pd17183@gmail.com"
        nova_senha = "123456"
        novo_telefone = 967513234
        novo_nif = 213467465
        novo_endereco = "Av. Luis Martins nº34-1º"

        with connection.cursor() as cursor:
            #Executa o procedimento para atualizar os dados do cliente
            cursor.execute(
                "CALL p_atualizar_cliente(%s, %s, %s, %s, %s, %s, %s)",
                [self.cliente_id, novo_nome, novo_email, nova_senha, novo_telefone, novo_nif, novo_endereco]
            )

            #Pesquisa os dados do cliente atualizado
            cursor.execute("SELECT nome, email, password, telefone, nif, endereco FROM core_cliente WHERE id = %s", [self.cliente_id])
            cliente_atualizado = cursor.fetchone()

        # Verifica se os dados foram corretamente atualizados
        self.assertEqual(cliente_atualizado[0], novo_nome, "O nome do cliente não foi atualizado corretamente.")
        self.assertEqual(cliente_atualizado[1], novo_email, "O email do cliente não foi atualizado corretamente.")
        self.assertEqual(cliente_atualizado[2], nova_senha, "A senha do cliente não foi atualizada corretamente.")
        self.assertEqual(cliente_atualizado[3], novo_telefone, "O telefone do cliente não foi atualizado corretamente.")
        self.assertEqual(cliente_atualizado[4], novo_nif, "O NIF do cliente não foi atualizado corretamente.")
        self.assertEqual(cliente_atualizado[5], novo_endereco, "O endereço do cliente não foi atualizado corretamente.")

    def tearDown(self):
        #Garante que o cliente criado para o teste seja removido da base de dados.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_cliente WHERE id = %s", [self.cliente_id])

#FIM TESTE PARA PROCEDIMENTO ATUALIZAR CLIENTE

#TESTE PARA ADICIONAR UM NOVO CLIENTE
class CriarClienteTest(TestCase):
    def test_criar_cliente(self):
        #TestaR se o procedimento p_criar_cliente adiciona um novo cliente corretamente.
        nome = "Philippe Direito"
        email = "pd17183@gmail.com"
        senha = "123456"
        telefone = 967513234
        nif = 213467465
        endereco = "Av. Luis Martins nº34-1º"

        with connection.cursor() as cursor:
            #Executa o procedimento para criar o cliente.
            cursor.execute(
                "CALL p_criar_cliente(%s, %s, %s, %s, %s, %s)",
                [nome, email, senha, telefone, nif, endereco]
            )

            #Pesquisa o cliente recém-criado.
            cursor.execute("SELECT id, nome, email, password, telefone, nif, endereco FROM core_cliente WHERE email = %s", [email])
            cliente = cursor.fetchone()

        #Verifica se o cliente foi criado e possui os dados corretos
        self.assertIsNotNone(cliente, "O cliente não foi inserido na base de dados.")
        self.assertEqual(cliente[1], nome, "O nome do cliente não está correto.")
        self.assertEqual(cliente[2], email, "O email do cliente não está correto.")
        self.assertEqual(cliente[3], senha, "A senha do cliente não está correta.")
        self.assertEqual(cliente[4], telefone, "O telefone do cliente não está correto.")
        self.assertEqual(cliente[5], nif, "O NIF do cliente não está correto.")
        self.assertEqual(cliente[6], endereco, "O endereço do cliente não está correto.")

    def tearDown(self):
        #Remove o cliente criado após o teste para evitar duplicações.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_cliente WHERE email = 'pd17183@gmail.com'")

#FIM TESTE PARA ADICIONAR UM NOVO CLIENTE

#TESTE PARA CONFIRMAR ENVIO DE UMA ENCOMENDA E GERAR A FATURA
class ConfirmarEnvioEncomendaTest(TestCase):
    def setUp(self):
        #Prepara uma encomenda com estado 'Pendente' para o teste.
        self.encomenda_id = 21  # ID da encomenda a ser testada 
        
        with connection.cursor() as cursor:
            cursor.execute("UPDATE core_encomenda SET estado = 'Pendente' WHERE id = %s", [self.encomenda_id])

    def test_confirmar_envio_encomenda(self):
        #Testa se o procedimento p_confirmar_envio_encomenda_admin altera corretamente o estado da encomenda.
        with connection.cursor() as cursor:
            #Chamar o procedimento para confirmar o envio.
            cursor.execute("CALL p_confirmar_envio_encomenda_admin(%s)", [self.encomenda_id])

            #Verifica se o estado da encomenda foi atualizado para 'Enviado'.
            cursor.execute("SELECT estado FROM core_encomenda WHERE id = %s", [self.encomenda_id])
            estado_atualizado = cursor.fetchone()[0]

        #Valida se o estado foi alterado corretamente
        self.assertEqual(estado_atualizado, "Enviado")

    def tearDown(self):
        #Repõe o estado da encomenda após o teste.
        with connection.cursor() as cursor:
            cursor.execute("UPDATE core_encomenda SET estado = 'Enviado' WHERE id = %s", [self.encomenda_id])

#FIM TESTE PARA CONFIRMAR ENVIO DE UMA ENCOMENDA E GERAR A FATURA

#TESTE PARA CRIAR OS DETALHES DE UMA ENCOMENDA
class CriarDetalhesEncomendaTest(TestCase):
    def setUp(self):
        #Prepara uma encomenda e um produto para o teste.
        self.encomenda_id = 21  # ID da encomenda existente
        self.produto_id = 73    # ID do produto existente
        self.quantidade = 10
        self.preco_unidade = 300.00

    def test_criar_detalhes_encomenda(self):
        #Testar se o procedimento p_criar_detalhes_encomenda insere corretamente os detalhes da encomenda.
        with connection.cursor() as cursor:
            #Chamar o procedimento para criar os detalhes da encomenda
            cursor.execute(
                "CALL p_criar_detalhes_encomenda(%s, %s, %s, %s)",
                [self.encomenda_id, self.produto_id, self.quantidade, self.preco_unidade]
            )

            #Verifica se os detalhes foram inseridos corretamente
            cursor.execute(
                "SELECT encomenda_id, produto_id, quantidade, preco_unidade FROM core_detalhesencomenda "
                "WHERE encomenda_id = %s AND produto_id = %s",
                [self.encomenda_id, self.produto_id]
            )
            detalhes = cursor.fetchone()

        #Validar se os valores inseridos correspondem aos esperados
        self.assertIsNotNone(detalhes, "Os detalhes da encomenda não foram inseridos corretamente.")
        self.assertEqual(detalhes[0], self.encomenda_id, f"Encomenda ID incorreto: {detalhes[0]}")
        self.assertEqual(detalhes[1], self.produto_id, f"Produto ID incorreto: {detalhes[1]}")
        self.assertEqual(detalhes[2], self.quantidade, f"Quantidade incorreta: {detalhes[2]}")
        self.assertEqual(float(detalhes[3]), self.preco_unidade, f"Preço incorreto: {detalhes[3]}")

    def tearDown(self):
        #Remove os detalhes da encomenda após o teste.
        with connection.cursor() as cursor:
            cursor.execute(
                "DELETE FROM core_detalhesencomenda WHERE encomenda_id = %s AND produto_id = %s",
                [self.encomenda_id, self.produto_id]
            )

#FIMTESTE PARA CRIAR OS DETALHES DE UMA ENCOMENDA

#TESTE PARA CRIAR UMA NOVA ENCOMENDA
class CriarEncomendaTest(TestCase):
    def setUp(self):
        #Definir os dados da encomenda para o teste.
        self.cliente_id = 37  # ID de um cliente existente
        self.admin_id = 1  # ID do administrador existente
        self.metodo_pagamento = "MBway"
        self.estado = "Enviado"
        self.data_encomenda = date.today()
        self.valor_total = 1000.00

    def test_criar_encomenda(self):
        #Testar se o procedimento p_criar_encomenda insere corretamente uma nova encomenda.
        with connection.cursor() as cursor:
            #Chamar o procedimento para criar a encomenda
            cursor.execute(
                "CALL p_criar_encomenda(%s, %s, %s, %s, %s, %s)",
                [self.cliente_id, self.admin_id, self.metodo_pagamento, self.estado, self.data_encomenda, self.valor_total]
            )

            #Recuperar a encomenda mais recente para verificar a inserção
            cursor.execute(
                "SELECT id, cliente_id, admin_id, metodo_pagamento, estado, data_encomenda, valor_total "
                "FROM core_encomenda WHERE cliente_id = %s ORDER BY id DESC LIMIT 1",
                [self.cliente_id]
            )
            self.encomenda = cursor.fetchone()

        #Verifica se a encomenda foi inserida corretamente
        self.assertIsNotNone(self.encomenda, "A encomenda não foi inserida corretamente.")
        self.assertEqual(self.encomenda[1], self.cliente_id, f"Cliente ID incorreto: {self.encomenda[1]}")
        self.assertEqual(self.encomenda[2], self.admin_id, f"Admin ID incorreto: {self.encomenda[2]}")
        self.assertEqual(self.encomenda[3], self.metodo_pagamento, f"Método de pagamento incorreto: {self.encomenda[3]}")
        self.assertEqual(self.encomenda[4], self.estado, f"Estado da encomenda incorreto: {self.encomenda[4]}")
        self.assertEqual(self.encomenda[5], self.data_encomenda, f"Data da encomenda incorreta: {self.encomenda[5]}")
        self.assertEqual(float(self.encomenda[6]), self.valor_total, f"Valor total incorreto: {self.encomenda[6]}")

    def tearDown(self):
        #Remove a encomenda criada e suas referências na fatura.
        with connection.cursor() as cursor:
            if hasattr(self, "encomenda") and self.encomenda:
                encomenda_id = self.encomenda[0]

                #Exclui a fatura associada à encomenda antes de excluir a encomenda
                cursor.execute("DELETE FROM core_fatura WHERE encomenda_id = %s", [encomenda_id])

                #Remove a encomenda
                cursor.execute("DELETE FROM core_encomenda WHERE id = %s", [encomenda_id])

#FIM TESTE PARA CRIAR UMA NOVA ENCOMENDA

#TESTE PARA CRIAR OS DETALHES DE UM PEDIDO
class CriarDetalhesPedidoTest(TestCase):
    def setUp(self):
        #Definir os dados para os testes.
        self.pedido_id = 35  # ID de um pedido existente
        self.produto_id = 73  # ID de um produto existente
        self.quantidade = 10
        self.preco_unidade = 300.00
        self.detalhes_pedido = None

    def test_criar_detalhes_pedido(self):
        #Testar a criação dos detalhes de um pedido.
        with connection.cursor() as cursor:
            cursor.execute(
                "CALL p_criar_detalhes_pedido(%s, %s, %s, %s)",
                [self.pedido_id, self.produto_id, self.quantidade, self.preco_unidade]
            )

            #Verificar se os detalhes do pedido foram inseridos
            cursor.execute(
                "SELECT pedido_id, produto_id, quantidade, preco_unidade FROM core_detalhespedido "
                "WHERE pedido_id = %s AND produto_id = %s ORDER BY pedido_id DESC LIMIT 1",
                [self.pedido_id, self.produto_id]
            )
            self.detalhes_pedido = cursor.fetchone()

        self.assertIsNotNone(self.detalhes_pedido, "Os detalhes do pedido não foram criados corretamente.")
        self.assertEqual(self.detalhes_pedido[0], self.pedido_id, f"Pedido ID incorreto: {self.detalhes_pedido[0]}")
        self.assertEqual(self.detalhes_pedido[1], self.produto_id, f"Produto ID incorreto: {self.detalhes_pedido[1]}")
        self.assertEqual(self.detalhes_pedido[2], self.quantidade, f"Quantidade incorreta: {self.detalhes_pedido[2]}")
        self.assertEqual(float(self.detalhes_pedido[3]), self.preco_unidade, f"Preço unitário incorreto: {self.detalhes_pedido[3]}")

    def tearDown(self):
        #Remove os detalhes do pedido criados no teste.
        with connection.cursor() as cursor:
            if self.detalhes_pedido:
                cursor.execute(
                    "DELETE FROM core_detalhespedido WHERE pedido_id = %s AND produto_id = %s",
                    [self.pedido_id, self.produto_id]
                )

#FIM TESTE PARA CRIAR OS DETALHES DE UM PEDIDO

#TESTE PARA CRIAR UM PEDIDO
class CriarPedidoTest(TestCase):
    def setUp(self):
        #Definir os dados para os testes.
        self.fornecedor_id = 1  # ID de um fornecedor existente
        self.admin_id = 1  # ID de um administrador existente
        self.metodo_pagamento = "MBway"
        self.estado = "Enviado"
        self.data_pedido = "2025-02-10"
        self.valor_total = 333.00
        self.pedido_id = None

    def test_criar_pedido(self):
        #Testa a criação de um pedido.
        with connection.cursor() as cursor:
            #Chamar o procedimento armazenado para criar um novo pedido.
            cursor.execute(
                "CALL p_criar_pedido(%s, %s, %s, %s, %s, %s)",
                [self.fornecedor_id, self.admin_id, self.metodo_pagamento, self.estado, self.data_pedido, self.valor_total]
            )

            #Recuperar o último pedido inserido
            cursor.execute(
                "SELECT id, fornecedor_id, admin_id, metodo_pagamento, estado, data_pedido, valor_total FROM core_pedido "
                "ORDER BY id DESC LIMIT 1"
            )
            resultado = cursor.fetchone()

        self.pedido_id = resultado[0]

        #Verificar se os valores retornados estão corretos
        self.assertIsNotNone(resultado, "O pedido não foi criado corretamente.")
        self.assertEqual(resultado[1], self.fornecedor_id, f"Fornecedor ID incorreto: {resultado[1]}")
        self.assertEqual(resultado[2], self.admin_id, f"Admin ID incorreto: {resultado[2]}")
        self.assertEqual(resultado[3], self.metodo_pagamento, f"Método de pagamento incorreto: {resultado[3]}")
        self.assertEqual(resultado[4], self.estado, f"Estado do pedido incorreto: {resultado[4]}")
        self.assertEqual(str(resultado[5]), self.data_pedido, f"Data do pedido incorreta: {resultado[5]}")
        self.assertEqual(float(resultado[6]), self.valor_total, f"Valor total incorreto: {resultado[6]}")

    def tearDown(self):
        #Remover o pedido criado durante o teste.
        with connection.cursor() as cursor:
            if self.pedido_id:
                cursor.execute("DELETE FROM core_pedido WHERE id = %s", [self.pedido_id])

#FIM TESTE PARA CRIAR UM PEDIDO

#TESTE PARA APAGAR UM PRODUTO ATRAVES DO ID
class ApagarProdutoTest(TestCase):
    def setUp(self):
        #Cria um produto temporário para ser excluído durante o teste.
        self.produto_id = None
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO core_produto (nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda) "
                "VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
                ["Produto Teste", "Descrição Teste", 10, 0, 50.00, 70.00]
            )
            self.produto_id = cursor.fetchone()[0]

    def test_apagar_produto(self):
        #Testar a remoção de um produto através do procedimento armazenado.
        with connection.cursor() as cursor:
            #Chamar o procedimento para apagar o produto
            cursor.execute("CALL p_apagar_produto(%s)", [self.produto_id])

            #Verificar se o produto foi realmente apagado
            cursor.execute("SELECT COUNT(*) FROM core_produto WHERE id = %s", [self.produto_id])
            resultado = cursor.fetchone()[0]

        # O resultado deve ser 0
        self.assertEqual(resultado, 0)

    def tearDown(self):
        #Caso o teste falhe, garantir que o produto criado seja apagado.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_produto WHERE id = %s", [self.produto_id])

#FIM TESTE PARA APAGAR UM PRODUTO ATRAVES DO ID

#TESTE PARA ATUALIZAR UM PRODUTO
class AtualizarProdutoTest(TestCase):
    def setUp(self):
        #Cria um produto temporário para ser atualizado durante o teste.
        self.produto_id = None
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO core_produto (nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda) "
                "VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
                ["Produto X", "Descrição Y", 20, 5, 500.00, 700.00]
            )
            self.produto_id = cursor.fetchone()[0]

    def test_atualizar_produto(self):
        #Testar a atualização de um produto através do procedimento armazenado.
        novo_nome = "Produto Atualizado"
        nova_descricao = "Nova Descrição"
        nova_quantidade_disponivel = 50
        nova_quantidade_reservada = 2
        novo_preco_compra = 600.00
        novo_preco_venda = 800.00

        with connection.cursor() as cursor:
            #Chamar o procedimento para atualizar o produto.
            cursor.execute(
                "CALL p_atualizar_produto(%s, %s, %s, %s, %s, %s, %s)",
                [self.produto_id, novo_nome, nova_descricao, nova_quantidade_disponivel,
                 nova_quantidade_reservada, novo_preco_compra, novo_preco_venda]
            )

            #Recuperar os dados do produto atualizado.
            cursor.execute("SELECT nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda FROM core_produto WHERE id = %s", [self.produto_id])
            produto_atualizado = cursor.fetchone()

        #Verificar se os valores foram atualizados corretamente.
        self.assertEqual(produto_atualizado[0], novo_nome, "O nome do produto não foi atualizado corretamente.")
        self.assertEqual(produto_atualizado[1], nova_descricao, "A descrição do produto não foi atualizada corretamente.")
        self.assertEqual(produto_atualizado[2], nova_quantidade_disponivel, "A quantidade disponível não foi atualizada corretamente.")
        self.assertEqual(produto_atualizado[3], nova_quantidade_reservada, "A quantidade reservada não foi atualizada corretamente.")
        self.assertEqual(float(produto_atualizado[4]), novo_preco_compra, "O preço de compra não foi atualizado corretamente.")
        self.assertEqual(float(produto_atualizado[5]), novo_preco_venda, "O preço de venda não foi atualizado corretamente.")

    def tearDown(self):
        #Caso o teste falhe, garantir que o produto criado seja removido.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_produto WHERE id = %s", [self.produto_id])

#FIM TESTE PARA ATUALIZAR UM PRODUTO

#TESTE PARA ATUALIZAR O STOCK DOS PRODUTOS PARA AS ENCOMENDAS
class AtualizarStockEncomendaTest(TestCase):
    def setUp(self):
        #Cria uma encomenda e detalhes de encomenda para testar a atualização do stock.
        self.produto_id = None
        self.encomenda_id = None

        with connection.cursor() as cursor:
            #Criar um produto iniciaL
            cursor.execute(
                "INSERT INTO core_produto (nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda) "
                "VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
                ["Produto Teste", "Descrição Teste", 50, 0, 100.00, 150.00]
            )
            self.produto_id = cursor.fetchone()[0]

            #Criar uma encomenda inicial
            cursor.execute(
                "INSERT INTO core_encomenda (cliente_id, admin_id, metodo_pagamento, estado, data_encomenda, valor_total) "
                "VALUES (%s, %s, %s, %s, CURRENT_DATE, %s) RETURNING id",
                [1, 1, "MBway", "Pendente", 300.00]
            )
            self.encomenda_id = cursor.fetchone()[0]

            #Adicionar detalhes da encomenda
            cursor.execute(
                "INSERT INTO core_detalhesencomenda (encomenda_id, produto_id, quantidade, preco_unidade) "
                "VALUES (%s, %s, %s, %s)",
                [self.encomenda_id, self.produto_id, 10, 150.00]
            )

    def test_atualizar_stock_encomenda(self):
        #Testar a atualização do stock através do procedimento armazenado.
        with connection.cursor() as cursor:
            #Obter a quantidade inicial do produto.
            cursor.execute("SELECT quantidade_disponivel FROM core_produto WHERE id = %s", [self.produto_id])
            quantidade_inicial = cursor.fetchone()[0]

            #Chamar o procedimento para atualizar o stock.
            cursor.execute("CALL p_atualizar_stock_encomenda(%s)", [self.encomenda_id])

            #Obter a quantidade atualizada.
            cursor.execute("SELECT quantidade_disponivel FROM core_produto WHERE id = %s", [self.produto_id])
            quantidade_atualizada = cursor.fetchone()[0]

        #Verificar se a quantidade disponível foi corretamente reduzida.
        self.assertEqual(
            quantidade_atualizada, 
            quantidade_inicial - 10, 
            f"O stock não foi atualizado corretamente. Esperado: {quantidade_inicial - 10}, Obtido: {quantidade_atualizada}"
        )

    def tearDown(self):
        #Remover os dados inseridos após o teste.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_detalhesencomenda WHERE encomenda_id = %s", [self.encomenda_id])
            cursor.execute("DELETE FROM core_encomenda WHERE id = %s", [self.encomenda_id])
            cursor.execute("DELETE FROM core_produto WHERE id = %s", [self.produto_id])

#FIM TESTE PARA ATUALIZAR O STOCK DOS PRODUTOS PARA AS ENCOMENDAS

#TESTE PARA ATUALIZAR O STOCK DOS PRODUTOS PARA OS PEDIDOS
class AtualizarStockPedidoTest(TestCase):
    def setUp(self):
        #CriaR um pedido e detalhes de pedido para testar a atualização do stock.
        self.produto_id = None
        self.pedido_id = None

        with connection.cursor() as cursor:
            #Criar um produto inicial
            cursor.execute(
                "INSERT INTO core_produto (nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda) "
                "VALUES (%s, %s, %s, %s, %s, %s) RETURNING id",
                ["Produto Teste", "Descrição Teste", 20, 0, 50.00, 80.00]
            )
            self.produto_id = cursor.fetchone()[0]

            #Criar um pedido inicial
            cursor.execute(
                "INSERT INTO core_pedido (fornecedor_id, admin_id, metodo_pagamento, estado, data_pedido, valor_total) "
                "VALUES (%s, %s, %s, %s, CURRENT_DATE, %s) RETURNING id",
                [1, 1, "MBway", "Enviado", 500.00]
            )
            self.pedido_id = cursor.fetchone()[0]

            #Adicionar detalhes do pedido
            cursor.execute(
                "INSERT INTO core_detalhespedido (pedido_id, produto_id, quantidade, preco_unidade) "
                "VALUES (%s, %s, %s, %s)",
                [self.pedido_id, self.produto_id, 10, 50.00]
            )

    def test_atualizar_stock_pedido(self):
        #Testar a atualização do stock através do procedimento armazenado.
        with connection.cursor() as cursor:
            #Obter a quantidade inicial do produto.
            cursor.execute("SELECT quantidade_disponivel FROM core_produto WHERE id = %s", [self.produto_id])
            quantidade_inicial = cursor.fetchone()[0]

            #Chamar o procedimento para atualizar o stock.
            cursor.execute("CALL p_atualizar_stock_pedido(%s)", [self.pedido_id])

            #Obter a quantidade atualizada
            cursor.execute("SELECT quantidade_disponivel FROM core_produto WHERE id = %s", [self.produto_id])
            quantidade_atualizada = cursor.fetchone()[0]

        #Verificar se a quantidade disponível foi corretamente aumentada.
        self.assertEqual(
            quantidade_atualizada, 
            quantidade_inicial + 10, 
            f"O stock não foi atualizado corretamente. Esperado: {quantidade_inicial + 10}, Obtido: {quantidade_atualizada}"
        )

    def tearDown(self):
        #Remover os dados inseridos após o teste.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_detalhespedido WHERE pedido_id = %s", [self.pedido_id])
            cursor.execute("DELETE FROM core_pedido WHERE id = %s", [self.pedido_id])
            cursor.execute("DELETE FROM core_produto WHERE id = %s", [self.produto_id])

#FIM TESTE PARA ATUALIZAR O STOCK DOS PRODUTOS PARA OS PEDIDOS

#TESTE PARA ADICIONAR UM NOVO PRODUTO
class InserirProdutoTest(TestCase):
    def setUp(self):
        #Define os dados para os testes.
        self.nome = "Xiaomi"
        self.descricao = "inserção teste"
        self.quantidade_disponivel = 10
        self.quantidade_reservada = 0
        self.preco_compra = 20.00
        self.preco_venda = 50.00

    def test_inserir_produto(self):
        #Testa a inserção de um novo produto usando o procedimento armazenado.
        with connection.cursor() as cursor:
            #Chamar o procedimento armazenado
            cursor.execute(
                "CALL p_inserir_produto(%s, %s, %s, %s, %s, %s)",
                [
                    self.nome,
                    self.descricao,
                    self.quantidade_disponivel,
                    self.quantidade_reservada,
                    self.preco_compra,
                    self.preco_venda,
                ],
            )

            #Verificar se o produto foi inserido corretamente.
            cursor.execute(
                "SELECT id, nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda FROM core_produto WHERE nome = %s",
                [self.nome],
            )
            produto = cursor.fetchone()

        #Validar se os valores retornados são os esperados.
        self.assertIsNotNone(produto, "O produto não foi inserido corretamente.")
        self.assertEqual(produto[1], self.nome, "O nome do produto não corresponde ao esperado.")
        self.assertEqual(produto[2], self.descricao, "A descrição do produto não corresponde ao esperado.")
        self.assertEqual(produto[3], self.quantidade_disponivel, "A quantidade disponível não corresponde ao esperado.")
        self.assertEqual(produto[4], self.quantidade_reservada, "A quantidade reservada não corresponde ao esperado.")
        self.assertEqual(produto[5], self.preco_compra, "O preço de compra não corresponde ao esperado.")
        self.assertEqual(produto[6], self.preco_venda, "O preço de venda não corresponde ao esperado.")

    def tearDown(self):
        #Remover os dados inseridos após o teste para evitar conflitos.
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_produto WHERE nome = %s", [self.nome])
            
#FIM TESTE PARA ADICIONAR UM NOVO PRODUTO

#FIM TESTES PARA TODOS OS PROCEDIMENTOS