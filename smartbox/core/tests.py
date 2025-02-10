from django.test import TestCase, Client
from django.urls import reverse
from django.db import connection
from core.models import Cliente, Administrador, Produto, Pedido, DetalhesPedido, Encomenda, DetalhesEncomenda, Fatura
import json
# Create your tests here.

from django.test import TestCase
from django.db import connection

class AlterarSenhaTest(TestCase):
    def setUp(self):
        """Configuração inicial: cria um cliente fictício no banco"""
        with connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO core_cliente (id, nome, email, password, telefone, nif, endereco)
                VALUES (1, 'Teste User', 'pd17183@gmail.com', 'senha_antiga', '912345678', '123456789', 'Rua Exemplo 123')
            """)

    def test_alterar_senha_sucesso(self):
        """Testa se a função altera corretamente a senha do cliente"""
        with connection.cursor() as cursor:
            # Chama a função f_alterar_senha
            cursor.execute("SELECT f_alterar_senha(%s, %s)", ['pd17183@gmail.com', 'nova_senha123'])

            # Busca a senha atualizada
            cursor.execute("SELECT password FROM core_cliente WHERE email = %s", ['pd17183@gmail.com'])
            nova_senha = cursor.fetchone()[0]

        # Verifica se a senha foi alterada corretamente
        self.assertEqual(nova_senha, 'nova_senha123')

    def test_alterar_senha_email_inexistente(self):
        """Testa se a função gera erro ao tentar alterar a senha de um email que não existe"""
        with self.assertRaises(Exception) as context:
            with connection.cursor() as cursor:
                cursor.execute("SELECT f_alterar_senha(%s, %s)", ['email_inexistente@gmail.com', 'senha_teste'])

        self.assertIn('Email não encontrado', str(context.exception))

    def tearDown(self):
        """Limpa os dados inseridos após os testes"""
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM core_cliente WHERE email = 'pd17183@gmail.com'")
