from django.conf import settings

class Fornecedor:
    def __init__(self):
        self.collection = settings.MONGO_DB['fornecedores']

    def inserir(self, fornecedor_data):
        self.collection.insert_one(fornecedor_data)

    def listar(self):
        return list(self.collection.find())
