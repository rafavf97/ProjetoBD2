from .mongodb import db

def get_all_fornecedores():
    """Buscar todos os fornecedores no MongoDB."""
    return list(db.fornecedores.find())

def add_fornecedor(fornecedor):
    """Adicionar um novo fornecedor no MongoDB."""
    result = db.fornecedores.insert_one(fornecedor)
    return result.inserted_id
