from pymongo import MongoClient

# Configuração do MongoDB
MONGO_HOST = "localhost"
MONGO_PORT = 27017
MONGO_DB_NAME = "SMARTBOX"

# Criar o cliente do MongoDB
client = MongoClient(MONGO_HOST, MONGO_PORT)
db = client[MONGO_DB_NAME]
