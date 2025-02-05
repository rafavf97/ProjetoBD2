from django.core.management.base import BaseCommand
from core.models import Cliente, Administrador

class Command(BaseCommand):
    help = "Popula a base de dados com clientes e administradores."

    def handle(self, *args, **kwargs):
        clientes_data = [
            {
                "nome": "Philippe Direito",
                "email": "pd17183@gmail.com",
                "password": "123456",
                "telefone": 967513234,
                "nif": 213467465,
                "endereco": "Av. Luis Martins nº34-1º",
            },
            {
                "nome": "Daniel Santos",
                "email": "ds20264@gmail.com",
                "password": "123",
                "telefone": 968576452,
                "nif": 998745126,
                "endereco": "Rua Direita nº2-5º",
            },
            {
                "nome": "Luis Anselmo",
                "email": "la20245@hotmail.com",
                "password": "xpto",
                "telefone": 964566522,
                "nif": 154786352,
                "endereco": "Tv. Rua Nova de Jugueiros nº5",
            },
            {
                "nome": "Henrique Romeu",
                "email": "HRomeu@hotmail.com",
                "password": "Soulindo123",
                "telefone": 969696969,
                "nif": 969696969,
                "endereco": "Rua das 3 casas, casa nº28",
            },
        ]

        admin_data = {
            "nome": "Rafael Alves",
            "email": "admra15256@hotmail.com",
            "password": "ezpz",
            "telefone": 968545698,
            "nif_empresa": 123456789,
            "endereco_empresa": "Rua do Palacio do Gelo nº1-9",
        }

        # Inserir clientes
        for cliente in clientes_data:
            Cliente.objects.create(**cliente)
        self.stdout.write(self.style.SUCCESS("Clientes inseridos com sucesso."))

        # Inserir administrador
        Administrador.objects.create(**admin_data)
        self.stdout.write(self.style.SUCCESS("Administrador inserido com sucesso."))
