from django.core.management.base import BaseCommand
from core.models import Produto

class Command(BaseCommand):
    help = "Popula a base de dados com produtos."

    def handle(self, *args, **kwargs):
        produtos_data = [
            {
                "nome": "Samsung Galaxy S24+ 128GB",
                "descricao": "Armazenamento: 128GB - RAM: 8GB - CAMARA: 50mpx",
                "quantidade_disponivel": 100,
                "quantidade_reservada": 0,
                "preco_compra": 510.50,
                "preco_venda": 800.00,
            },
            {
                "nome": "iPhone 16 Pro Max",
                "descricao": "Armazenamento: 500GB - RAM: 16GB - CAMARA: 50mpx",
                "quantidade_disponivel": 100,
                "quantidade_reservada": 0,
                "preco_compra": 500.00,
                "preco_venda": 1000.00,
            },
        ]

        # Inserir produtos na base de dados
        for produto in produtos_data:
            Produto.objects.create(**produto)

        self.stdout.write(self.style.SUCCESS("Produtos inseridos com sucesso!"))
