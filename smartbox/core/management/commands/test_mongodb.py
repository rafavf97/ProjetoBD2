from django.core.management.base import BaseCommand
from core.services import get_all_fornecedores

class Command(BaseCommand):
    help = "Teste a conexão com o MongoDB"

    def handle(self, *args, **kwargs):
        fornecedores = get_all_fornecedores()
        if fornecedores:
            self.stdout.write("Fornecedores encontrados no MongoDB:")
            for fornecedor in fornecedores:
                self.stdout.write(f"- {fornecedor}")
        else:
            self.stdout.write("Nenhum fornecedor encontrado no MongoDB.")
