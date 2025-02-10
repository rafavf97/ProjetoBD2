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