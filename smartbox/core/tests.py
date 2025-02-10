from django.test import TestCase, Client
from django.urls import reverse
from django.db import connection
from core.models import Cliente, Administrador, Produto, Pedido, DetalhesPedido, Encomenda, DetalhesEncomenda, Fatura
import json
# Create your tests here.

def test_login_cliente(self):
    response = self.client.post(reverse('login'), {
        'email': self.cliente.email,
        'password': self.cliente.password
    })
    self.assertEqual(response.status_code, 302)  # Deve redirecionar
    self.assertRedirects(response, f'/cliente_dashboard/{self.cliente.id}/')