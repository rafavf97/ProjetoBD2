===================INSTRUÇÕES DE INSTALAÇÃO PARA A ENTREGA=============================

________________________MongoDB___________________________

No que toca à instalação para base de dados MongoDb não será necessário grandes instalações.
Utilizando o Visual Studio Code pode-se apenas instalar a extenção "MongoDB for VS Code".
Para a ligação conectar através de string:
mongodb+srv://Tester:1234@smartbox.pwzoc.mongodb.net/?authMechanism=SCRAM-SHA-1

Se preferirem fazer a partir do LocalHost terão de fazer alterações no código nomeadamente:

  Em Settings.py:

 Descomentar este

#Conectar ao MongoDB localhost

'''MONGO_CLIENT = MongoClient('localhost', 27017)
MONGO_DB = MONGO_CLIENT['SMARTBOX']
MONGO_COLLECTION = MONGO_DB["encomendas_por_dia"]
MONGO_COLLECTION = settings.MONGO_COLLECTION '''


E comentar este de baixo
#Conectar ao MongoDB Cluster (base de dados online)

MONGO_URI = "mongodb+srv://philippedireito:1234@smartbox.pwzoc.mongodb.net/?authMechanism=SCRAM-SHA-1"

# Conectar ao MongoDB Atlas
MONGO_CLIENT = MongoClient(MONGO_URI)

# Selecionar o banco de dados correto
MONGO_DB = MONGO_CLIENT['smartbox']  # Nome do banco conforme a imagem

# Selecionar a coleção correta
MONGO_COLLECTION = MONGO_DB["encomendas_por_dia"]

MONGO_COLLECTION = settings.MONGO_COLLECTION


  
  Em Views.py proceder de forma identica mas para seguintes pontos:

    - obter_vendas_10_dias;
    - contar_encomendas_por_dia.


#______________________________________Fim parte do MongoDb______________________________________________
#________________________________________________________________________________________________________




    
