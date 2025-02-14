from django.http import JsonResponse
from core.services import get_all_fornecedores
from bson import ObjectId
from django.shortcuts import render, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.models import Cliente, Administrador, Produto
from django.contrib.auth.hashers import check_password, make_password 
from django.contrib import messages
from django.utils import timezone
from django.db import connection
from django.http import JsonResponse
from datetime import date
import datetime
import json
from django.shortcuts import render
from core.models import Produto, Pedido, DetalhesPedido, Administrador, FornecedorBackup
from core.models import Produto, FornecedorBackup, Administrador
from django.shortcuts import render, get_object_or_404
from django.db import connection

# Create your views here.

#TESTES LIGAÇÕES MONGODB (NÃO UTILIZADO)
def listar_fornecedores(request):
    """View para listar fornecedores do MongoDB com conversão de ObjectId."""
    fornecedores = get_all_fornecedores()

    # Converter ObjectId para string antes de retornar
    for fornecedor in fornecedores:
        if "_id" in fornecedor:
            fornecedor["_id"] = str(fornecedor["_id"])
    
    return JsonResponse(fornecedores, safe=False)

#FIM TESTES LIGAÇÕES MONGODB


#LOGIN E LOGOUT
def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        print(f"📌 Tentando login com: {email}")

        # Verificar se é Administrador
        admin = Administrador.objects.filter(email=email).first()
        if admin and password == admin.password:
            print("✅ Senha correta para admin!")
            login(request, admin)
            return redirect("admin_dashboard")

        # Verificar se é Cliente
        cliente = Cliente.objects.filter(email=email).first()
        if cliente and password == cliente.password:
            print("✅ Senha correta para cliente!")
            login(request, cliente)
            return redirect(f"/cliente_dashboard/{cliente.id}/")

        print("🚨 Credenciais inválidas!")
        return render(request, "core/login.html", {"error": "Credenciais inválidas!"})

    return render(request, "core/login.html")


def logout_view(request):
    logout(request) 
    return redirect('login') 

#FIM LOGIN E LOGOUT

#ADMIN DASHBOARD
def detalhes_user_admin(request, user_id):
    user = get_object_or_404(Cliente, id=user_id)
    return render(request, "core/detalhes_user_admin.html", {"user": user})

def admin_dashboard(request):
    clientes = listar_clientes()
    return render(request, "core/admin_dashboard.html", {"clientes": clientes})

#FIM ADMIN DASHBOARD

#CLIENTE DASHBOARD
def cliente_dashboard(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    with connection.cursor() as cursor:
        cursor.execute("SELECT nome FROM core_cliente WHERE id = %s", [cliente_id])
        cliente = cursor.fetchone()

    return render(request, "core/cliente_dashboard.html", {
        "cliente_id": cliente_id,
        "cliente": {"nome": cliente[0]} if cliente else None
    })


def recuperar_senha(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        nova_senha = request.POST.get('nova_senha')
        confirmar_senha = request.POST.get('confirmar_senha')

        if nova_senha != confirmar_senha:
            messages.error(request, "As senhas não coincidem.")
            return render(request, 'core/recuperar_senha.html')

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT f_alterar_senha(%s, %s)", [email, nova_senha])
            messages.success(request, "Senha alterada com sucesso! Faça login com a nova senha.")
            '''return redirect('login')'''
        except Exception as e:
            messages.error(request, f"Erro: {e}")
            return render(request, 'core/recuperar_senha.html')

    return render(request, 'core/recuperar_senha.html')

def criar_conta(request):
    origem = request.GET.get("origem", "login")

    if request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")
        password = request.POST.get("password")
        telefone = request.POST.get("telefone")
        nif = request.POST.get("nif")
        endereco = request.POST.get("endereco")

        # Verificação de dados recebidos
        print(f"🔍 Senha recebida: {password}")
        print(f"🔍 Dados recebidos: Nome: {nome}, Email: {email}, Telefone: {telefone}, NIF: {nif}, Endereço: {endereco}")

        if not password:
            return render(request, "core/criar_conta.html", {"error": "A senha não pode estar vazia!"})

        with connection.cursor() as cursor:
            cursor.execute("CALL p_criar_cliente(%s, %s, %s, %s, %s, %s)", [nome, email, password, telefone, nif, endereco])

        if origem == "admin":
            return redirect("gerir_user")
        return redirect("login")

    return render(request, "core/criar_conta.html", {"origem": origem})

def perfil(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)

    if request.method == 'POST':
        cliente.email = request.POST.get('email')
        cliente.telefone = request.POST.get('telefone')
        cliente.nome = request.POST.get('nome')
        cliente.nif = request.POST.get('nif')
        cliente.password = request.POST.get('password')
        cliente.endereco = request.POST.get('endereco')
        
        cliente.save()

    return render(request, 'core/perfil.html', {
        'core_cliente': {
            "id": cliente.id,
            "email": cliente.email,
            "telefone": cliente.telefone,
            "nome": cliente.nome,
            "nif": cliente.nif,
            "password": cliente.password,
            "endereco": cliente.endereco
        },
        "cliente_id": cliente.id, "cliente": {"nome": cliente.nome}
    })

def editar_cliente(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    if request.method == 'POST':
        cliente.email = request.POST['email']
        cliente.telefone = request.POST['telefone']
        cliente.nome = request.POST['nome']
        cliente.nif = request.POST['nif']
        cliente.password = request.POST['password']
        cliente.endereco = request.POST['endereco']
        cliente.save()
        return redirect('perfil', cliente_id=cliente.id)

def faturas_cliente(request, cliente_id):
    """Lista todas as faturas do cliente autenticado"""
    cliente = get_object_or_404(Cliente, id=cliente_id)

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_faturas_cliente(%s)", [cliente_id])
        faturas = cursor.fetchall()

    faturas_list = [
        {
            "fatura_id": f[0],
            "data_fatura": f[1],
            "valor_total": f[2],
            "pedido_id": f[3] if f[3] else "-"
        }
        for f in faturas
    ]

    return render(request, "core/faturas_cliente.html", {
        "faturas": faturas_list,
        "core_cliente": {
            "id": cliente.id,
            "email": cliente.email,
            "telefone": cliente.telefone,
            "nome": cliente.nome,
            "nif": cliente.nif,
            "password": cliente.password,
            "endereco": cliente.endereco
        },
        "cliente_id": cliente.id,
        "cliente": {"nome": cliente.nome}
    })

def fatura_detalhada_cliente(request, fatura_id):
    """Exibe os detalhes de uma fatura específica do cliente"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_detalhes_completos_fatura_encomenda(%s)", [fatura_id])
        fatura = cursor.fetchone()

    if not fatura:
        return redirect("faturas_cliente")

    cliente = get_object_or_404(Cliente, email=fatura[2])  #Pesquisa cliente por email na fatura

    fatura_dict = {
        "fatura_id": fatura[0],
        "cliente_nome": fatura[1],
        "cliente_email": fatura[2],
        "cliente_telefone": fatura[3],
        "cliente_nif": fatura[4],
        "cliente_endereco": fatura[5],
        "administrador_nome": "SMARTBOX",
        "administrador_nif_empresa": fatura[7],
        "administrador_endereco_empresa": fatura[8],
        "administrador_telefone": fatura[9],
        "administrador_email": fatura[10],
        "produto_nome": fatura[11],
        "produto_preco_unitario": fatura[12],
        "produto_quantidade": fatura[13],
        "encomenda_valor_total": fatura[14],
        "encomenda_data": fatura[15],
        "encomenda_estado": fatura[16],
        "encomenda_metodo_pagamento": fatura[17],
    }

    # Garantir que os dados do cliente estão no contexto do template
    return render(request, "core/fatura_detalhada_cliente.html", {
        "fatura": fatura_dict,
        "core_cliente": {
            "id": cliente.id,
            "email": cliente.email,
            "telefone": cliente.telefone,
            "nome": cliente.nome,
            "nif": cliente.nif,
            "password": cliente.password,
            "endereco": cliente.endereco
        },
        "cliente_id": cliente.id,
        "cliente": {"nome": cliente.nome}
    })

def cliente_ver_encomendas(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)

    with connection.cursor() as cursor:
        # Chamar a função PostgreSQL para listar encomendas do cliente
        cursor.execute("SELECT * FROM f_listar_encomendas_cliente(%s)", [cliente_id])
        encomendas = cursor.fetchall()

    return render(request, "core/cliente_ver_encomendas.html", {
        "cliente_id": cliente_id,
        "cliente": {"id": cliente.id, "nome": cliente.nome},
        "encomendas": encomendas
    })

def cliente_detalhes_encomenda(request, cliente_id, encomenda_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)

    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_detalhes_encomenda(%s)", [encomenda_id])
        detalhes = cursor.fetchone()

    if detalhes:
        detalhes_dict = {
            "encomenda_id": detalhes[0],  
            "cliente_nome": detalhes[1],  
            "cliente_email": detalhes[2],  
            "cliente_telefone": detalhes[3],  
            "produto_nome": detalhes[4],  
            "preco_unidade": detalhes[5], 
            "quantidade": detalhes[6], 
            "valor_total": detalhes[7],  
            "data_encomenda": detalhes[8],  
            "estado": detalhes[9],  
            "metodo_pagamento": detalhes[10], 
        }
    else:
        detalhes_dict = None

    return render(request, "core/cliente_detalhes_encomenda.html", {
        "cliente_id": cliente_id,
        "cliente": {"id": cliente.id, "nome": cliente.nome},
        "encomenda_id": encomenda_id,
        "detalhes": detalhes_dict
    })

#FIM CLIENTE DASHBOARD

#PRODUTOS
def listar_produtos():
    #Chama a função do PostgreSQL para listar os produtos ordenados pelo ID
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_produtos() ORDER BY id_p ASC")
            produtos = cursor.fetchall()
        return produtos
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
        return []

def gerir_produtos(request):
    produtos = listar_produtos() 
    produtos_list = [
        {
            "id": row[0], "nome": row[1], "descricao": row[2],
            "quantidade_disponivel": row[3], "quantidade_reservada": row[4],
            "preco_compra": row[5], "preco_venda": row[6]
        } for row in produtos
    ]
    return render(request, 'core/gerir_produtos.html', {'produtos': produtos_list})


def detalhes_produto_admin(request, produto_id):
    """Mostra os detalhes de um produto específico."""
    produto = get_object_or_404(Produto, pk=produto_id)
    return render(request, 'core/detalhes_produto_admin.html', {'produto': produto})

def criar_produto(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        preco_compra = request.POST.get('preco_compra')
        preco_venda = request.POST.get('preco_venda')

        # Define sempre como zero
        quantidade_disponivel = 0
        quantidade_reservada = 0

        with connection.cursor() as cursor:
            cursor.execute(
                "CALL p_inserir_produto(%s, %s, %s, %s, %s, %s)", 
                [nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda]
            )

        redirect_url = request.POST.get('redirect_url', 'core/gerir_produtos/')  

        return HttpResponseRedirect(redirect_url)

    return render(request, 'core/criar_produto.html')

def pesquisar_produto(request):
    query = request.GET.get('query', '').strip()
    print(f"🔍 A procurar produtos com o nome: {query}")

    with connection.cursor() as cursor:
        if query == "" or query.lower() == "todos":
            cursor.execute("SELECT * FROM f_listar_produtos() ORDER BY id_p ASC")
        else:
            cursor.execute("SELECT * FROM f_ler_produto(%s)", [query])

        rows = cursor.fetchall()

    print(f"📌 Produtos retornados da BD: {rows}") 

    produtos = [
        {
            "id": row[0], "nome": row[1], "descricao": row[2],
            "quantidade_disponivel": row[3], "quantidade_reservada": row[4],
            "preco_compra": row[5], "preco_venda": row[6]
        } for row in rows
    ]

    return JsonResponse(produtos, safe=False)

def apagar_produto(request, produto_id):
    #Apaga um produto pelo ID através do procedimento p_apagar_produto.
    with connection.cursor() as cursor:
        cursor.execute("CALL p_apagar_produto(%s)", [produto_id])

    return redirect('gerir_produtos')

def editar_produto(request, produto_id):
    #Atualiza um produto pelo ID através de p_atualizar_produto.
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        quantidade_disponivel = request.POST.get('quantidade_disponivel')
        quantidade_reservada = request.POST.get('quantidade_reservada')
        preco_compra = request.POST.get('preco_compra')
        preco_venda = request.POST.get('preco_venda')

        with connection.cursor() as cursor:
            cursor.execute(
                "CALL p_atualizar_produto(%s, %s, %s, %s, %s, %s, %s)",
                [produto_id, nome, descricao, quantidade_disponivel, quantidade_reservada, preco_compra, preco_venda]
            )

        return redirect('detalhes_produto_admin', produto_id=produto_id)
    
    return render(request, 'core/detalhes_produto_admin.html', {'produto_id': produto_id})

#FIM PRODUTOS

#CLIENTES ADMIN
def listar_clientes():
    #Chama a função do PostgreSQL para listar os clientes ordenados por ID."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_clientes() ORDER BY id_cliente ASC")
        clientes = cursor.fetchall()

    return [
        {
            "id": row[0], "nome": row[1], "email": row[2], "password": row[3],
            "telefone": row[4], "nif": row[5], "endereco": row[6]
        } for row in clientes
    ]

def gerir_user(request):
    #Renderiza a página com a lista de utilizadores
    clientes = listar_clientes()
    return render(request, 'core/gerir_user.html', {'clientes': clientes})

def pesquisar_utilizador(request):
    #Pesquisa um utilizador pelo nome ou retorna todos
    query = request.GET.get('query', '').strip()

    with connection.cursor() as cursor:
        if not query or query.lower() == "todos":
            cursor.execute("SELECT * FROM f_listar_clientes() ORDER BY id_cliente ASC") 
        else:
            cursor.execute("SELECT * FROM f_ler_cliente(%s)", [query]) 

        rows = cursor.fetchall()

    clientes = [
        {
            "id": row[0], "nome": row[1], "email": row[2], "password": row[3],
            "telefone": row[4], "nif": row[5], "endereco": row[6]
        } for row in rows
    ]

    return JsonResponse(clientes, safe=False)

def apagar_utilizador(request, user_id):
    #Executa o procedimento no PostgreSQL para apagar um utilizador
    with connection.cursor() as cursor:
        cursor.execute("CALL p_apagar_cliente(%s)", [user_id])

    return redirect("gerir_user")

def editar_utilizador(request, user_id):
    #Atualiza os dados do utilizador com o procedimento
    user = get_object_or_404(Cliente, id=user_id)

    if request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")
        password = request.POST.get("password")
        telefone = request.POST.get("telefone")
        nif = request.POST.get("nif")
        endereco = request.POST.get("endereco")

        with connection.cursor() as cursor:
            cursor.execute("CALL p_atualizar_cliente(%s, %s, %s, %s, %s, %s, %s)", 
                           [user_id, nome, email, password, telefone, nif, endereco])

        return redirect("detalhes_user_admin", user_id=user_id)

    return render(request, "core/detalhes_user_admin.html", {"user": user})

#FIM CLIENTE ADMIN

#PEDIDOS

def listar_produtos_pedidos():
    #Chama a função do PostgreSQL para listar os produtos ordenados pelo ID.
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_produtos() ORDER BY id_p ASC")
            rows = cursor.fetchall()
        
        produtos = [
            {
                "id": row[0],
                "nome": row[1],
                "descricao": row[2],
                "quantidade_disponivel": row[3],
                "quantidade_reservada": row[4],
                "preco_compra": row[5],
                "preco_venda": row[6],
            }
            for row in rows
        ]
        return produtos
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
        return []


def gestao_pedidos(request):
    #Exibe a página de gestão de pedidos com a lista de produtos disponíveis.
    produtos = listar_produtos_pedidos()  #Obtem produtos do PostgreSQL via função

    print("🔍 Produtos encontrados:", produtos)

    return render(request, "core/gestao_pedidos.html", {"produtos": produtos})

def confirmar_pedido(request):
    #Recebe um pedido do formulário e insere na BD, gerando também uma fatura.
    if request.method == "POST":
        try:
            # Captura os dados enviados pelo fetch
            data = json.loads(request.body)
            produto_id = data.get("produto_id")
            quantidade = int(data.get("quantidade"))
            metodo_pagamento = data.get("metodo_pagamento")

            # Verifica se os dados são válidos
            if not produto_id or quantidade <= 0 or not metodo_pagamento:
                return JsonResponse({"success": False, "error": "Dados inválidos!"}, status=400)

            # Obtem o produto e seu preço de compra
            produto = Produto.objects.get(id=produto_id)
            preco_compra = produto.preco_compra
            valor_total = preco_compra * quantidade

            #Obtem o fornecedor
            fornecedor = FornecedorBackup.objects.first()
            if not fornecedor:
                return JsonResponse({"success": False, "error": "Nenhum fornecedor encontrado!"}, status=400)

            #Obtem um administrador para registrar o pedido
            admin = Administrador.objects.first()
            if not admin:
                return JsonResponse({"success": False, "error": "Nenhum administrador encontrado!"}, status=400)

            #Insere o pedido na tabela core_pedido via procedimento
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL p_criar_pedido(%s, %s, %s, 'Enviado', CURRENT_DATE, %s)",
                    [fornecedor.id, admin.id, metodo_pagamento, valor_total]
                )
                
                #Recupera o ID do último pedido inserido
                cursor.execute("SELECT MAX(id) FROM core_pedido")
                pedido_id = cursor.fetchone()[0]

            #Insere os detalhes do pedido na tabela core_detalhespedido via procedimento
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL p_criar_detalhes_pedido(%s, %s, %s, %s)",
                    [pedido_id, produto.id, quantidade, preco_compra]
                )

            #Atualiza o stock via procedimento
            with connection.cursor() as cursor:
                cursor.execute("CALL p_atualizar_stock_pedido(%s)", [pedido_id])

            #Insere a fatura do pedido via procedimento
            with connection.cursor() as cursor:
                cursor.execute("CALL p_criar_fatura(CURRENT_DATE, %s, %s, %s)",
                    [valor_total, pedido_id, None])

            return JsonResponse({"success": True})

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    return JsonResponse({"success": False, "error": "Método inválido!"}, status=405)


def historico_pedidos(request):
    #Mostra o histórico de pedidos
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_pedidos() ORDER BY f_data_pedido ASC")
            rows = cursor.fetchall()
        
        pedidos = [
            {
                "id": row[0],
                "fornecedor": row[1],
                "admin": row[2],
                "metodo_pagamento": row[3],
                "estado": row[4],
                "data_pedido": row[5],
                "valor_total": row[6],
            }
            for row in rows
        ]

    except Exception as e:
        print(f"Erro ao listar pedidos: {e}")
        pedidos = []

    return render(request, "core/historico_pedidos.html", {"pedidos": pedidos})

def detalhes_pedido_admin(request, pedido_id):
    #Obtem os detalhes do pedido pelo ID
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_detalhes_pedido(%s)", [pedido_id])
        row = cursor.fetchone()

    if row:
        pedido = {
            "pedido_id": row[0],
            "fornecedor": row[1],       
            "administrador": row[2],    
            "produto": row[3],          
            "preco_unitario": row[4],   
            "quantidade": row[5],       
            "valor_total": row[6],      
            "data": row[7],             
            "estado": row[8],           
            "metodo_pagamento": row[9]  
        }
    else:
        pedido = None

    return render(request, "core/detalhes_pedido_admin.html", {"pedido": pedido})

#FIM PEDIDOS

#FATURAS

def gestao_faturas_admin(request):
    #Lista todas as faturas relacionadas a pedidos
    with connection.cursor() as cursor:
        #cursor.execute("SELECT * FROM f_listar_faturas_pedidos() ORDER BY fatura_id DESC")
        cursor.execute("SELECT * FROM f_listar_faturas_pedidos()")
        rows = cursor.fetchall()

    faturas = [
        {
            "id": row[0],
            "data_fatura": row[1],
            "valor_total": row[2],
            "pedido_id": row[3],
        }
        for row in rows
    ]

    return render(request, "core/gestao_faturas_admin.html", {"faturas": faturas})

def detalhes_fatura_admin(request, fatura_id):
    #Exibe os detalhes completos de uma fatura associada a um pedido
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_detalhes_completos_fatura_pedido(%s)", [fatura_id])
        row = cursor.fetchone()

    if row:
        fatura = {
            "fatura_id": row[0],
            "administrador_nome": row[1],
            "administrador_email": row[2],
            "administrador_telefone": row[3],
            "administrador_nif_empresa": row[4],
            "administrador_endereco_empresa": row[5],
            "fornecedor_nome": row[6],
            "fornecedor_email": row[7],
            "fornecedor_telefone": row[8],
            "fornecedor_nif": row[9],
            "fornecedor_endereco": row[10],
            "produto_nome": row[11],
            "produto_preco_unitario": row[12],
            "produto_quantidade": row[13],
            "pedido_valor_total": row[14],
            "pedido_data": row[15],
            "pedido_estado": row[16],
            "pedido_metodo_pagamento": row[17],
        }
    else:
        fatura = None

    return render(request, "core/detalhes_fatura_admin.html", {"fatura": fatura})

#FIM FATURAS

#_________________________________________________________________________
#___________________________MONGODB_______________________________________

from django.shortcuts import render
from django.http import JsonResponse
from datetime import datetime, timedelta
from django.conf import settings
from pymongo import MongoClient
from django.db import connection

MONGO_COLLECTION = settings.MONGO_COLLECTION  

def pagina_grafico(request):
    # Lógica da view, como processar dados e renderizar um template
    dados_atualizados = sincronizar_vendas()
    return render(request, 'core/pagina_grafico.html',  {'dados_atualizados': dados_atualizados})
    
def obter_vendas_10_dias(request):
    # Conectar ao MongoDB
    client = MongoClient('mongodb://localhost:27017/') 



#__________________________________________________________________________
    
    
def obter_vendas_10_dias(request):
    # Conectar ao MongoDB
    
    #Conectar ao MongoDB Cluster (base de dados online)

    MONGO_URI = "mongodb+srv://philippedireito:1234@smartbox.pwzoc.mongodb.net/?authMechanism=SCRAM-SHA-1"
    client = MongoClient(MONGO_URI)
    db = client['smartbox']
    collection = db['encomendas_por_dia']     

    #Conectar ao MongoDB localhost
    '''
    client = MongoClient('mongodb://localhost:27017/')  # para localhost
    db = client['SMARTBOX']
    collection = db['encomendas_por_dia']
    '''     

    # Definir a data de hoje e calcular a data de 10 dias atrás
    hoje = datetime.now().strftime("%Y-%m-%d")
    data_limite = (datetime.now() - timedelta(days=10)).strftime("%Y-%m-%d")

    # Pesquisar os últimos 10 dias no MongoDB, ordenados por data
    vendas = collection.find(
        {"data": {"$gte": data_limite, "$lte": hoje}}, 
        {"_id": 0, "data": 1, "total_vendas": 1}
    ).sort("data", 1)

    # Converter os resultados para uma lista
    vendas_lista = [{"data": v["data"], "vendas": v["total_vendas"]} for v in vendas]

    return JsonResponse(vendas_lista, safe=False)

#____________________________Vendas_______________________________________


def contar_encomendas_por_dia(request):
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT data_encomenda, COUNT(*) AS total_encomendas
            FROM core_encomenda
            GROUP BY data_encomenda
            ORDER BY data_encomenda DESC
        """)
        resultados = cursor.fetchall()

    # Converter os dados para o formato do MongoDB
    dados = [{"data": str(linha[0]), "total_vendas": linha[1]} for linha in resultados]
    
#Conectar ao MongoDB localhost
    '''
    mongo_client = settings.MONGO_CLIENT
    mongo_db = settings.MONGO_DB
    mongo_collection = mongo_db["encomendas_por_dia"] 
    '''   
    
#Conectar ao MongoDB Cluster (base de dados online)

    MONGO_URI = "mongodb+srv://philippedireito:1234@smartbox.pwzoc.mongodb.net/?authMechanism=SCRAM-SHA-1"
    mongo_client = MongoClient(MONGO_URI)
    mongo_db = mongo_client["smartbox"]  
    mongo_collection = mongo_db["encomendas_por_dia"]  
    mongo_collection = mongo_db["encomendas_por_dia"]  


    # Atualizar os dados no MongoDB
    for registro in dados:
        mongo_collection.update_one(
            {"data": registro["data"]},  
            {"$set": registro},  
            upsert=True  
        )

    return JsonResponse(dados, safe=False)


#_______________________Sincronizar Vendas_______________________________________

def sincronizar_vendas():
    #Pesquisa os dados do PostgreSQL e insere/atualiza no MongoDB.
    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT data_encomenda, COUNT(*) AS total_vendas
            FROM core_encomenda
            GROUP BY data_encomenda
            ORDER BY data_encomenda DESC
            LIMIT 10
        """)
        resultados = cursor.fetchall()

    vendas_mongo = []
    for data, total in resultados:
        data_str = data.strftime('%Y-%m-%d')

        # Atualiza ou insere no MongoDB
        MONGO_COLLECTION.update_one(
            {"data": data_str},
            {"$set": {"total_vendas": total}},
            upsert=True 
        )

        vendas_mongo.append({"data": data_str, "vendas": total})

    return vendas_mongo

def obter_vendas_e_sincronizar(request):
    #View que sincroniza PostgreSQL para MongoDB e retorna os dados.
    dados_atualizados = sincronizar_vendas()
    return JsonResponse(dados_atualizados, safe=False)

#_________________________________________________________________________
#_________________________________________________________________________

#MOSTRAR PRODUTOS PARA O CLIENTE
def comprar(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id) 
    
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_produtos()")
        produtos = cursor.fetchall()
    
    return render(request, "core/comprar.html", {
        "produtos": produtos,
        "cliente_id": cliente_id,  
        "cliente": {"nome": cliente.nome}
    })

#FIM MOSTRAR PRODUTOS PARA O CLIENTE

#FAZER ENCOMENDA (CLIENTE) E ACEITAR ENCOMENDA (ADMIN)

def cliente_encomendar(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    with connection.cursor() as cursor:
        #Pesquisa detalhes do produto selecionado
        produto_id = request.GET.get("produto_id") 
        cursor.execute("SELECT * FROM f_listar_produtos() WHERE id_p = %s", [produto_id])
        produto = cursor.fetchone()

    if request.method == "POST":
        quantidade = int(request.POST.get("quantidade"))
        metodo_pagamento = request.POST.get("metodo_pagamento")

        if quantidade > produto[3]:  #Verifica se há stock suficiente
            return redirect("cliente_encomendar", cliente_id=cliente_id)

        with connection.cursor() as cursor:
            #Criar a encomenda
            cursor.execute(
                "CALL p_criar_encomenda(%s, %s, %s, %s, %s, %s)",
                [cliente_id, 1, metodo_pagamento, "Pendente", date.today(), quantidade * produto[6]]
            )

            #Recuperar o ID da última encomenda criada
            cursor.execute("SELECT id FROM core_encomenda ORDER BY id DESC LIMIT 1")
            encomenda_id = cursor.fetchone()[0]

            #Criar detalhes da encomenda
            cursor.execute(
                "CALL p_criar_detalhes_encomenda(%s, %s, %s, %s)",
                [encomenda_id, produto_id, quantidade, produto[6]]
            )

            #Atualizar o stock do produto
            cursor.execute(
                "CALL p_atualizar_stock_encomenda(%s)", [encomenda_id]
                
            )

        return redirect("cliente_dashboard", cliente_id=cliente_id)
    print("CLIENTE ID:", cliente_id)
    return render(request, "core/cliente_encomendar.html", {"produto": produto, "cliente_id": cliente_id, "cliente": {"nome": cliente.nome}})


def gestao_encomendas(request):
    with connection.cursor() as cursor:
        #cursor.execute("SELECT * FROM f_listar_todas_encomendas() ORDER BY id_encomenda DESC")
        cursor.execute("SELECT * FROM f_listar_todas_encomendas()")
        encomendas = cursor.fetchall()

    return render(request, "core/gestao_encomendas.html", {
        "encomendas": encomendas
    })

def detalhes_encomenda_admin(request, encomenda_id):
    with connection.cursor() as cursor:
        #Pesquisar detalhes da encomenda
        cursor.execute("SELECT * FROM f_detalhes_encomenda(%s)", [encomenda_id])
        detalhes = cursor.fetchone()

        #Pesquisar a fatura associada
        cursor.execute("SELECT id FROM core_fatura WHERE encomenda_id = %s", [encomenda_id])
        fatura = cursor.fetchone()

        fatura_id = fatura[0] if fatura else None
    
    if detalhes:
        detalhes_dict = {
            "encomenda_id": detalhes[0],
            "cliente_nome": detalhes[1],
            "cliente_email": detalhes[2],
            "cliente_telefone": detalhes[3],
            "produto_nome": detalhes[4],
            "preco_unidade": detalhes[5],
            "quantidade": detalhes[6],
            "valor_total": detalhes[7],
            "data_encomenda": detalhes[8],
            "estado": detalhes[9],
            "metodo_pagamento": detalhes[10],
            "fatura_id": fatura_id
        }
    else:
        detalhes_dict = None

    if request.method == "POST" and detalhes_dict["estado"] == "Pendente":
        with connection.cursor() as cursor:
            # Atualizar o estado da encomenda para 'Enviado'
            cursor.execute("CALL p_confirmar_envio_encomenda_admin(%s)", [encomenda_id])

            # Criar a fatura para essa encomenda
            cursor.execute("CALL p_criar_fatura(CURRENT_DATE, %s, NULL, %s)", [detalhes_dict["valor_total"], encomenda_id])

        return redirect("gestao_encomendas")

    return render(request, "core/detalhes_encomenda_admin.html", {
        "detalhes": detalhes_dict
    })

def detalhes_fatura_cliente_admin(request, fatura_id):
    with connection.cursor() as cursor:
        #Pesquisar detalhes da fatura associada à encomenda
        cursor.execute("SELECT * FROM f_listar_detalhes_completos_fatura_encomenda(%s)", [fatura_id])
        fatura = cursor.fetchone()

    print(f"FATURA ID: {fatura_id}")
    print(f"FATURA DETALHES: {fatura}") 


    if fatura is None:
        return redirect("gestao_encomendas")

    fatura_dict = {
        "fatura_id": fatura[0],
        "cliente_nome": fatura[1],
        "cliente_email": fatura[2],
        "cliente_telefone": fatura[3],
        "cliente_nif": fatura[4],
        "cliente_endereco": fatura[5],
        "administrador_nome": fatura[6],
        "administrador_nif_empresa": fatura[7],
        "administrador_endereco_empresa": fatura[8],
        "administrador_telefone": fatura[9],
        "administrador_email": fatura[10],
        "produto_nome": fatura[11],
        "produto_preco_unitario": fatura[12],
        "produto_quantidade": fatura[13],
        "encomenda_valor_total": fatura[14],
        "encomenda_data": fatura[15],
        "encomenda_estado": fatura[16],
        "encomenda_metodo_pagamento": fatura[17],
        
    }

    return render(request, "core/detalhes_fatura_cliente_admin.html", {
        "fatura": fatura_dict
    })
#FIM FAZER ENCOMENDA (CLIENTE) E ACEITAR ENCOMENDA (ADMIN)