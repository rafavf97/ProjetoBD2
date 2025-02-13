________________________________________GUIA DE INSTALAÇÃO____________________________________________

Tivemos de recomeçar o projeto pois ocorreu um erro, posteriormente à criação da base de dados houve o erro de fazer um Makemigrations o que gerou novas tabelas e tornou o projeto inviável.
Deixamos aqui o Link para o projeto anterior para informação:
  - https://github.com/Sh0uz3r/Grupo4.git

Atualmente este é o projeto completo, o anterior é apenas de teor demonstrativo de que realmente o projeto foi recomeçado.

Neste projeto encontram todos os ficheiros necessários:
->Os protótipos estão na pasta correspondente.
->Scripts de criação e inserção na pasta "Scripts Criação" (que são os originais mas não foram utilizados);
->As funções criadas assim como os procedimentos (pasta "Script Objetos BD");
->Testes aos objetos PostgreSQL encontram-se no ficheiro "tests.py";
->Views para o projeto estão criadas no ficheiro "views.py";
->Templates html de todas as páginas criadas encontram-se na pasta "templates";


_____________________PostgreSQL___________________________

*IMPORTANTE*
As tabelas da base de dados utilizadas no projeto estão no ficheiro "models.py". 
Desse ficheiro foi feito o Makemigrations e o Migrate no terminal do vscode, para a base de dados com o nome de "teste" (que está guardada na cloud via o site: https://aiven.io/).
Para o bom funcionamento de toda a aplicação NÃO SE PODE repetir o processo pois pode corrumper todo o trabalho feito (motivo pelo qual recomeçamos o trabalho inicial).
Para visualizar a base de dados criada, basta criar uma conexão há base de dados remota do aiven.io no pgadmin4.

*CONEXÃO À BASE DE DADOS REMOTA*
No pgadmin4 criar uma nova conexão com as seguintes credênciais:
'NOME': 'teste',  #Nome da base de dados no Aivon.io
'USERNAME': 'avnadmin',
'MAINTENANCE DATABASE': 'defaultdb',
'PASSWORD': 'AVNS_dORDZbyzKyNfXhjja3C',
'HOST': 'pg-grupo4-tp-bd2.d.aivencloud.com',
'PORT': '21446'.

A partir da conexão já se tem acesso a todas as tabelas criadas (têm o prefixo 'core') e de todos os objetos criados.


*NA TENTATIVA DE APAGAR OU ATUALIZAR ALGUM ATRIBUTO, TER EM CONTA QUE VAI PREJUDICAR A APRESENTAÇÃO DO PROJETO!!!!!!*

__________________Fim Parte de PostgreSQL_________________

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

___________________GITHUB___________________

Utilizar o link 'https://github.com/Sh0uz3r/projetobd2.git', para aceder ao github do projeto.
Caso não esteja adicionado ao projeto deve contactar os alunos através dos seguintes emails para que seja adicionado:
- estgv15256@alunos.estgv.ipv.pt;
- estgv17183@alunos.estgv.ipv.pt;

No github desktop selecionar a branch 'main' e carregar no botão 'Abrir com o Visual Studio Code'.

No terminal deve ter algo parecido como 'C:\Users\rafa\Documents\GitHub\projetobd2\smartbox' para continuar. 

_________________Fim GITHUB_________________


________________________Iniciar a aplicação____________________________
Para iniciar a aplicação basta abrir um novo terminal no vscode (dentro da pasta do projeto) e correr o comando 'python manage.py runserver'.

Depois de a aplicação estar em execução, aceder a 'http://127.0.0.1:8000/core/login/' para visualizar e interagir com a mesma.

______________________Fim Iniciar a aplicação___________________________


________________________Testes____________________________
Para correr os teste basta abrir um novo terminal no vscode (dentro da pasta do projeto) e correr o comando 'python manage.py test core'.

Os testes são executados na base de dados temporária 'test_teste' criada pelo django.

__________________Fim Parte dos Testes____________________


________________________________________GUIA DE UTILIZAÇÃO____________________________________________

1-> Ao aceder ao site pelo IP: "http://127.0.0.1:8000" acrescentar "/login/" de maneira a obter isto: "http://127.0.0.1:8000/login/".
2-> Login escolher entre Admin ou Cliente:
	->Admin:
		Login: adminprof@admin.com
		Password: 123
	->Cliente:
		Login: prof@gmail.com
		Password: xpto

      2.1-> No caso de ser um Cliente Novo Pode Criar uma Conta:
        Inserir todos os parâmetros e clicar em "Criar Conta".
      2.2-> No caso de se ter esquecido qual é a senha:
         Inserir os dados necerários e clicar em "Alterar".

UTILIZAR AS OUTRAS CONTAS APENAS PARA VERIFICAÇÃO, POR FAVOR NÃO ALTERAR!!!

3-> Ao fazer Login pelo Administrador vai ter acesso a 6 opções:
	-> Utilizadores:
      Pode criar Novo Utilizador;
      Ao clicar no "+" pode alterar a informação do utilizador;
      Para pesquisar pelo Utilizador utilizar o nome completo conforme está na tabela.
	-> Encomendas:
      No caso do estado da encomenda apontar "Enviado", ao clicar no "+" pode ver os detalhes da encomenda;
      Ainda no "+" pode Clicar em "Ver Fatura" e vê diretamente a Fatura relativa à mesma Encomenda.
      No caso do estado da encomenda apontar "Pendente", ao clicar no "+" o administrador pode mudar o estado da encomenda para "Enviado" e posteriormente ver os detalhes da encomenda e então depois também aceder ao "Ver Fatura".
	-> Faturas:
      Ao clicar no "+" pode ver os detalhes da Fatura relativa ao Pedido;
	-> Vendas:
      Pode Ver o gráfico das vendas, pode atualizar o gráfico clicando no botão "Atualizar Gráfico".
      Os dados são sincronizados logo quando prime o botão ou quando dá refresh da página.
	-> Pedidos:
      Pode Selecionar o Produto que quer comprar ao Fornecedor;
      Escolhe a quantidade;
      Escolhe o método de pagamento (MBWay ou Cartão).
      Confirmar o Pedido, ao confirmar o pedido é gerada a fatura que fica disponível na página Faturas do Administrador.
      Histórico de Pedidos, pode ver os detalhes do pedido, o estado e ao clicar no "+" vê todos os detalhes relativos ao pedido.
      O botão "Cancelar" limpa o formulário.
	-> Produtos:
      Pode Criar um novo Produto;
      Ao clicar no "+" pode alterar as informações dos Produtos;
      Pode alterar as informações dos produtos ou apagar.
      TER EM CONTA QUE SE OS PRODUTOS JÁ EXISTENTES OU QUE TENHAM SIDO ENCOMENDADOS POR CLIENTES OU PEDIDOS POR UM ADMIN NÃO SERÃO APAGADOS!!!

4-> Ao fazer Login pelo Cliente vai ter acesso a 3 opções:
  -> Comprar:
      Ao clicar no "Comprar" o Cliente vai selecionar a quantidade e escolher o metodo de pagamento (MBway ou Cartão).
      Não pode selecionar uma quantidade superior à quantidade disponível.
      Para a Fatura ser gerada o "Estado de Encomenda" tem de passar a "Enviado". Para o "Estado de Encomenda" mudar o Administrador (O Admin tem de obrigatoriamente mudar o estado da Encomenda).
  -> Perfil:
      Aqui o Cliente pode alterar os seus dados e aceder às Encomendas.
      Para aceder às Encomendad tem de clicar no botão "VER ENCOMENDAS".
        Posteriormente pode clicar no "+" e ver os detalhes da Encomenda. 
  -> Faturas:
      Para o Cliente poder ver as Faturas a Encomenda tem de já ter o "Estado de Encomenda" em "Enviado".
      Posteriormente pode clicar no "Ver Fatura" e vai encontrar a Fatura relativa à Encomenda em questão.

4-> O Cliente e o Administrador podem fazer Logout.







    
