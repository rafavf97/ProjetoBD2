from django.http import JsonResponse
from core.services import get_all_fornecedores
from bson import ObjectId
from django.shortcuts import render, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.models import Cliente, Administrador, Produto  # Importa os teus modelos
from django.contrib.auth.hashers import check_password, make_password  # Para verificar senha
from django.contrib import messages
from django.utils import timezone
from django.db import connection
from django.http import JsonResponse
from django.db import connection
from django.shortcuts import render, get_object_or_404
from core.models import Cliente
from datetime import date
import datetime


# Create your views here.

#TESTES LIGAÇÕES POSTGRESL E MONGODB
def listar_fornecedores(request):
    """View para listar fornecedores do MongoDB com conversão de ObjectId."""
    fornecedores = get_all_fornecedores()

    # Converter ObjectId para string antes de retornar
    for fornecedor in fornecedores:
        if "_id" in fornecedor:
            fornecedor["_id"] = str(fornecedor["_id"])
    
    return JsonResponse(fornecedores, safe=False)


#FIM TESTES LIGAÇÕES POSTGRESL E MONGODB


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
            return redirect(f"/cliente_dashboard/{cliente.id}/")  # Redireciona corretamente

        print("🚨 Credenciais inválidas!")
        return render(request, "core/login.html", {"error": "Credenciais inválidas!"})

    return render(request, "core/login.html")


def logout_view(request):
    logout(request)  # Isso fará o logout do usuário
    return redirect('login')  # Redireciona para a página de login ou para outra página que você desejar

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
    return render(request, "core/cliente_dashboard.html", {"core_cliente": cliente})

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
    origem = request.GET.get("origem", "login")  # Se não houver origem, assume "login"

    if request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")
        password = request.POST.get("password")
        telefone = request.POST.get("telefone")
        nif = request.POST.get("nif")
        endereco = request.POST.get("endereco")

        # Verifique o que está sendo recebido
        print(f"🔍 Senha recebida: {password}")  # Verificar se a senha está vindo corretamente
        print(f"🔍 Dados recebidos: Nome: {nome}, Email: {email}, Telefone: {telefone}, NIF: {nif}, Endereço: {endereco}")

        if not password:  # Se a senha estiver vazia, mostrar erro
            return render(request, "core/criar_conta.html", {"error": "A senha não pode estar vazia!"})

        with connection.cursor() as cursor:
            cursor.execute("CALL p_criar_cliente(%s, %s, %s, %s, %s, %s)", [nome, email, password, telefone, nif, endereco])

        if origem == "admin":
            return redirect("gerir_user")
        return redirect("login")

    return render(request, "core/criar_conta.html", {"origem": origem})

def comprar(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    return render(request, 'core/comprar.html', {'core_cliente': cliente})

def perfil(request, cliente_id):
    # Buscar o cliente pelo ID
    cliente = get_object_or_404(Cliente, id=cliente_id)
    
    if request.method == 'POST':
        # Aqui você pode processar as atualizações do formulário
        cliente.email = request.POST.get('email')
        cliente.telefone = request.POST.get('telefone')
        cliente.nome = request.POST.get('nome')
        cliente.nif = request.POST.get('nif')
        cliente.password = request.POST.get('password')
        cliente.endereco = request.POST.get('endereco')
        
        cliente.save()  # Salvar as alterações no banco de dados

    return render(request, 'core/perfil.html', {'core_cliente': cliente})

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
        return redirect('cliente_dashboard', cliente_id=cliente.id)  # Redireciona para a página de perfil


def faturas(request, cliente_id):
    cliente = get_object_or_404(Cliente, id=cliente_id)
    return render(request, 'core/faturas.html', {'core_cliente': cliente})
#FIM CLIENTE DASHBOARD

#PRODUTOS
def listar_produtos():
    """Chama a função do PostgreSQL para listar os produtos ordenados pelo ID."""
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT * FROM f_listar_produtos() ORDER BY id_p ASC")
            produtos = cursor.fetchall()
        return produtos
    except Exception as e:
        print(f"Erro ao listar produtos: {e}")
        return []

def gerir_produtos(request):
    produtos = listar_produtos()  # Agora chamando a função correta do PostgreSQL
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

        # Obtém a URL da página anterior
        redirect_url = request.POST.get('redirect_url', 'core/gerir_produtos/')  

        return HttpResponseRedirect(redirect_url)

    return render(request, 'core/criar_produto.html')

def pesquisar_produto(request):
    query = request.GET.get('query', '').strip()
    print(f"🔍 Buscando produtos com o nome: {query}")

    with connection.cursor() as cursor:
        if query == "" or query.lower() == "todos":
            cursor.execute("SELECT * FROM f_listar_produtos() ORDER BY id_p ASC")
        else:
            cursor.execute("SELECT * FROM f_ler_produto(%s)", [query])

        rows = cursor.fetchall()

    print(f"📌 Produtos retornados do banco: {rows}")  # <-- Verifica se há resultados

    produtos = [
        {
            "id": row[0], "nome": row[1], "descricao": row[2],
            "quantidade_disponivel": row[3], "quantidade_reservada": row[4],
            "preco_compra": row[5], "preco_venda": row[6]
        } for row in rows
    ]

    return JsonResponse(produtos, safe=False)

def apagar_produto(request, produto_id):
    """Apaga um produto pelo ID usando o procedimento p_apagar_produto."""
    with connection.cursor() as cursor:
        cursor.execute("CALL p_apagar_produto(%s)", [produto_id])

    return redirect('gerir_produtos')

def editar_produto(request, produto_id):
    """Atualiza um produto pelo ID usando p_atualizar_produto."""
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
    """Chama a função do PostgreSQL para listar os clientes ordenados por ID."""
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
    """Renderiza a página com a lista de utilizadores"""
    clientes = listar_clientes()
    return render(request, 'core/gerir_user.html', {'clientes': clientes})

def pesquisar_utilizador(request):
    """Pesquisa um utilizador pelo nome ou retorna todos"""
    query = request.GET.get('query', '').strip()

    with connection.cursor() as cursor:
        if not query or query.lower() == "todos":
            cursor.execute("SELECT * FROM f_listar_clientes() ORDER BY id_cliente ASC")  # Lista todos
        else:
            cursor.execute("SELECT * FROM f_ler_cliente(%s)", [query])  # Filtra pelo nome

        rows = cursor.fetchall()

    clientes = [
        {
            "id": row[0], "nome": row[1], "email": row[2], "password": row[3],
            "telefone": row[4], "nif": row[5], "endereco": row[6]
        } for row in rows
    ]

    return JsonResponse(clientes, safe=False)

def apagar_utilizador(request, user_id):
    """Executa o procedimento no PostgreSQL para apagar um utilizador"""
    with connection.cursor() as cursor:
        cursor.execute("CALL p_apagar_cliente(%s)", [user_id])

    # Após apagar, redireciona para a página de gestão de utilizadores
    return redirect("gerir_user")

def editar_utilizador(request, user_id):
    """Atualiza os dados do utilizador com o procedimento armazenado"""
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

        # Redireciona para a página de detalhes do utilizador atualizado
        return redirect("detalhes_user_admin", user_id=user_id)

    return render(request, "core/detalhes_user_admin.html", {"user": user})

#FIM CLIENTE ADMIN

#PEDIDOS

import json
from django.http import JsonResponse
from django.shortcuts import render
from django.db import connection
from core.models import Produto, Pedido, DetalhesPedido, Administrador, FornecedorBackup

def listar_produtos_pedidos():
    """Chama a função do PostgreSQL para listar os produtos ordenados pelo ID."""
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
    """Exibe a página de gestão de pedidos com a lista de produtos disponíveis."""
    produtos = listar_produtos_pedidos()  # Obtém produtos do PostgreSQL via função

    # Depuração: verificar os produtos recebidos
    print("🔍 Produtos encontrados:", produtos)

    return render(request, "core/gestao_pedidos.html", {"produtos": produtos})





import json
import datetime
from django.http import JsonResponse
from django.db import connection
from core.models import Produto, FornecedorBackup, Administrador

def confirmar_pedido(request):
    """Recebe um pedido do formulário e insere no banco de dados, gerando também uma fatura."""
    if request.method == "POST":
        try:
            # Captura os dados enviados pelo fetch
            data = json.loads(request.body)
            produto_id = data.get("produto_id")
            quantidade = int(data.get("quantidade"))
            metodo_pagamento = data.get("metodo_pagamento")  # 🔹 Obtém o método de pagamento

            # Verifica se os dados são válidos
            if not produto_id or quantidade <= 0 or not metodo_pagamento:
                return JsonResponse({"success": False, "error": "Dados inválidos!"}, status=400)

            # Obtém o produto e seu preço de compra
            produto = Produto.objects.get(id=produto_id)
            preco_compra = produto.preco_compra
            valor_total = preco_compra * quantidade

            # Obtém o fornecedor (assumindo que há apenas um fornecedor na base)
            fornecedor = FornecedorBackup.objects.first()
            if not fornecedor:
                return JsonResponse({"success": False, "error": "Nenhum fornecedor cadastrado!"}, status=400)

            # Obtém um administrador para registrar o pedido
            admin = Administrador.objects.first()
            if not admin:
                return JsonResponse({"success": False, "error": "Nenhum administrador encontrado!"}, status=400)

            # Obtém a data atual corretamente em Python
            data_fatura = datetime.date.today()

            # Inserindo o pedido na tabela core_pedido via PROCEDIMENTO
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL p_criar_pedido(%s, %s, %s, 'Enviado', %s, %s)",
                    [fornecedor.id, admin.id, metodo_pagamento, data_fatura, valor_total]
                )
                
                # Recupera o ID do último pedido inserido
                cursor.execute("SELECT MAX(id) FROM core_pedido")
                pedido_id = cursor.fetchone()[0]

            # Inserindo os detalhes do pedido na tabela core_detalhespedido via PROCEDIMENTO
            with connection.cursor() as cursor:
                cursor.execute(
                    "CALL p_criar_detalhes_pedido(%s, %s, %s, %s)",
                    [pedido_id, produto.id, quantidade, preco_compra]
                )

            # Atualizando o estoque via PROCEDIMENTO
            with connection.cursor() as cursor:
                cursor.execute("CALL p_atualizar_stock_pedido(%s)", [pedido_id])

            # 🔹 Inserindo a fatura do pedido via PROCEDIMENTO 🔹
            with connection.cursor() as cursor:
                cursor.execute("CALL p_criar_fatura(%s, %s, %s, %s)",
                    [data_fatura, valor_total, pedido_id, None])  # Passando NULL para encomenda_id

            return JsonResponse({"success": True})  # Responde com sucesso

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=500)

    return JsonResponse({"success": False, "error": "Método inválido!"}, status=405)


def historico_pedidos(request):
    """Exibe o histórico de pedidos"""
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

from django.shortcuts import render, get_object_or_404
from django.db import connection

def detalhes_pedido_admin(request, pedido_id):
    """Obtém os detalhes do pedido pelo ID e os exibe na página."""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_detalhes_pedido(%s)", [pedido_id])
        row = cursor.fetchone()

    if row:
        pedido = {
            "pedido_id": row[0],
            "fornecedor": row[1],       # Nome do Fornecedor
            "administrador": row[2],    # Nome do Administrador
            "produto": row[3],          # Nome do Produto
            "preco_unitario": row[4],   # Preço Unitário do Produto
            "quantidade": row[5],       # Quantidade Comprada
            "valor_total": row[6],      # Valor Total do Pedido
            "data": row[7],             # Data do Pedido
            "estado": row[8],           # Estado do Pedido
            "metodo_pagamento": row[9]  # Método de Pagamento
        }
    else:
        pedido = None

    return render(request, "core/detalhes_pedido_admin.html", {"pedido": pedido})

#FIM PEDIDOS

#FATURAS

def gestao_faturas_admin(request):
    """Lista todas as faturas relacionadas a pedidos na página de gestão de faturas"""
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM f_listar_faturas_pedidos() ORDER BY fatura_id ASC")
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
    """Exibe os detalhes completos de uma fatura associada a um pedido."""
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


#=====================================================================================#
#_____________________________Página Comprar__________________________________________#
#=====================================================================================#

from .models import Produto, Encomenda, DetalhesEncomenda


def encomenda_cliente(request):
    if request.method == 'POST':
        # Recebe os dados do formulário
        produtos = request.POST.getlist('produtos')  # Lista de IDs de produtos
        quantidades = request.POST.getlist('quantidades')  # Quantidades dos produtos
        metodo_pagamento = request.POST.get('metodo_pagamento')

        # Verifica se o número de produtos e quantidades coincide
        if len(produtos) != len(quantidades):
            return render(request, 'erro.html', {'mensagem': 'Quantidade de produtos e quantidades não coincidem!'})

        valor_total = 0
        produtos_selecionados = []

        # Loop para validar se há estoque suficiente para cada produto
        for produto_id, quantidade in zip(produtos, quantidades):
            produto = Produto.objects.get(id=produto_id)  # Usando o modelo Produto
            quantidade = int(quantidade)

            # Verifica se o estoque disponível é suficiente
            if produto.quantidade_disponivel < quantidade:
                return render(request, 'erro_estoque.html', {'produto': produto})  # Página de erro de estoque

            valor_total += produto.preco_venda * quantidade
            produtos_selecionados.append({
                'produto': produto,
                'quantidade': quantidade,
                'preco': produto.preco_venda,
            })

        # Cria a encomenda se tudo estiver válido
        encomenda = Encomenda.objects.create(
            cliente=request.user.cliente,  # Assume-se que o usuário está logado e tem um cliente
            admin=Administrador.objects.first(),  # Ou o admin correto, altere conforme necessário
            metodo_pagamento=metodo_pagamento,
            estado='Pendente',
            data_encomenda=timezone.now(),
            valor_total=valor_total,
        )

        # Registra os produtos na encomenda e atualiza o estoque
        for item in produtos_selecionados:
            produto = item['produto']
            quantidade = item['quantidade']
            preco = item['preco']

            # Atualiza o estoque do produto
            produto.quantidade_disponivel -= quantidade
            produto.quantidade_reservada += quantidade
            produto.save()

            # Registra os detalhes do produto na encomenda
            DetalhesEncomenda.objects.create(
                encomenda=encomenda,
                produto=produto,
                quantidade=quantidade,
                preco_unidade=preco,
            )

        return redirect('confirmacao_encomenda', encomenda_id=encomenda.id)

    # Exibe todos os produtos se a requisição for GET
    produtos = Produto.objects.all()  # Busca todos os produtos do modelo Produto
    return render(request, 'encomenda_cliente.html', {'produtos': produtos})



#_____________________________________________________________________________________
#_____________________________Confirmar Encomenda_____________________________________

def confirmar_encomenda(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        produto_id = data.get('produto_id')
        quantidade = data.get('quantidade')
        metodo_pagamento = data.get('metodo_pagamento')

        produto = Produto.objects.get(id=produto_id)

        # Verifica se a quantidade solicitada é suficiente
        if produto.quantidade_disponivel < int(quantidade):
            return JsonResponse({'success': False, 'error': 'Estoque insuficiente para o produto selecionado.'})

        # Criação da encomenda
        encomenda = Encomenda.objects.create(
            cliente=request.user,
            metodo_pagamento=metodo_pagamento,
            valor_total=produto.preco_venda * int(quantidade),
            data_encomenda=timezone.now(),
        )

        # Adiciona o produto à encomenda
        DetalhesEncomenda.objects.create(
            encomenda=encomenda,
            produto=produto,
            quantidade=quantidade,
            preco_unidade=produto.preco_venda,
        )

        # Atualiza o estoque do produto
        produto.quantidade_disponivel -= int(quantidade)
        produto.quantidade_reservada += int(quantidade)
        produto.save()

        return JsonResponse({'success': True})
