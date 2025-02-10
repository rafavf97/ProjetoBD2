Tivemos de recomeçar o projeto pois ocorreu um erro, posteriormente à criação da base de dados houve o erro de fazer um Makemigrations o que gerou novas tabelas e tornou o projeto inviável.
Deixamos aqui o Link para o projeto anterior para informação:
  - https://github.com/Sh0uz3r/Grupo4.git

Atualmente este é o projeto completo, o anterior é apenas de teor demonstrativo de que realmente o projeto foi recomeçado.


Neste projeto encontão todos os ficheiros necessários.
Tem os Protótipos na pasta correspondente.
Scripts de criação e inserção na pasta "Scripts Criação"
As funções criadas assim como os procedimentos (nas pastas correspondentes)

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

  Posteriormente terão de em LocalHost criar uma Base de Dados com o nome SMARTBOX. A criação da coleção será automática a partir do momento em que um cliente fizer uma compra.


___________________Fim Parte do MongoDB___________________

_____________________PostgreSQL___________________________

NÂO UTILIZAR OS SCIPTS ABAIXO A MENOS QUE SEJA PARA FAZER UMA BASE DE DADOS NOVA!!!

Para Criar a Base de Dados em SQL é aconcelhado criar uma local e fazer as alterações no código para fazer a ligação.
Posteriormente será necessário de correr 2 scripts (um de cada vez):

  1º - Script_Criação.sql
  2º - Script_Inserção.sql

__________________Fim Parte de PostgreSQL_________________























    
