from django.http import JsonResponse
from core.services import get_all_fornecedores
from core.models import Cliente, Administrador
from .models import Produto
from bson import ObjectId
from django.shortcuts import render
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.models import Cliente, Administrador  # Importa os teus modelos
from django.contrib.auth.hashers import check_password, make_password  # Para verificar senha
from django.contrib import messages
from django.utils import timezone

# Create your views here.

'''def listar_fornecedores(request):
    """View para listar fornecedores do MongoDB."""
    fornecedores = get_all_fornecedores()
    return JsonResponse(fornecedores, safe=False)'''

def listar_fornecedores(request):
    """View para listar fornecedores do MongoDB com conversão de ObjectId."""
    fornecedores = get_all_fornecedores()

    # Converter ObjectId para string antes de retornar
    for fornecedor in fornecedores:
        if "_id" in fornecedor:
            fornecedor["_id"] = str(fornecedor["_id"])
    
    return JsonResponse(fornecedores, safe=False)

def listar_produtos(request):
    """View para listar produtos do PostgreSQL."""
    produtos = Produto.objects.all().values()
    return JsonResponse(list(produtos), safe=False)


'''def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        print(f"📌 Tentando login com: {email}")

        # 🔹 Verificar se é Administrador
        admin = Administrador.objects.filter(email=email).first()
        if admin:
            print("🔹 Administrador encontrado:", admin.nome)
            print("🔍 Senha armazenada (hash):", admin.password)  # Depuração
            if check_password(password, admin.password):
                print("✅ Senha correta para admin!")
                admin.last_login = timezone.now()  # Atualiza o campo last_login
                admin.save()
                login(request, admin)
                return redirect("admin_dashboard")
            else:
                print("❌ Senha incorreta para admin!")

        # 🔹 Verificar se é Cliente
        cliente = Cliente.objects.filter(email=email).first()
        if cliente:
            print("🔹 Cliente encontrado:", cliente.nome)
            print("🔍 Senha armazenada (hash):", cliente.password)  # Depuração
            if check_password(password, cliente.password):
                print("✅ Senha correta para cliente!")
                cliente.last_login = timezone.now()  # Atualiza o campo last_login
                cliente.save()
                login(request, cliente)
                return redirect("cliente_dashboard")
            else:
                print("❌ Senha incorreta para cliente!")

        # 🔹 Caso não seja encontrado nem administrador nem cliente
        print("🚨 Credenciais inválidas!")
        return render(request, "core/login.html", {"error": "Email ou senha incorretos!"})

    return render(request, "core/login.html")'''

def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        print(f"📌 Tentando login com: {email}")

        # Verificar se é Administrador
        admin = Administrador.objects.filter(email=email).first()
        if admin:
            print("🔹 Administrador encontrado:", admin.nome)
            if password == admin.password:  # Comparação direta de senhas em texto simples
                print("✅ Senha correta!")
                admin.last_login = timezone.now()  # Atualiza o campo last_login
                admin.save()  # Salva as alterações
                login(request, admin)  # Realiza o login do administrador
                return redirect("admin_dashboard")  # Redireciona para o dashboard do administrador
            else:
                print("❌ Senha incorreta para admin!")

        # Verificar se é Cliente
        cliente = Cliente.objects.filter(email=email).first()
        if cliente:
            print("🔹 Cliente encontrado:", cliente.nome)
            if password == cliente.password:  # Comparação direta de senhas em texto simples
                print("✅ Senha correta!")
                cliente.last_login = timezone.now()  # Atualiza o campo last_login
                cliente.save()  # Salva as alterações
                login(request, cliente)  # Realiza o login do cliente
                return redirect("cliente_dashboard")  # Redireciona para o dashboard do cliente
            else:
                print("❌ Senha incorreta para cliente!")

        # Caso não seja encontrado nem administrador nem cliente
        print("🚨 Credenciais inválidas!")
        return render(request, "core/login.html", {"error": "Credenciais inválidas!"})

    return render(request, "core/login.html")

def admin_dashboard(request):
    return render(request, "core/admin_dashboard.html")

def cliente_dashboard(request):
    return render(request, "core/cliente_dashboard.html")

def logout_view(request):
    logout(request)  # Isso fará o logout do usuário
    return redirect('login')  # Redireciona para a página de login ou para outra página que você desejar
<<<<<<< Updated upstream
=======

def criar_conta(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        email = request.POST.get("email")
        password = request.POST.get("password")
        telefone = request.POST.get("telefone")
        nif = request.POST.get("nif")
        endereco = request.POST.get("endereco")

        print(f"🔍 Senha recebida: {password}")  # Verificar se a senha está vindo corretamente

        if not password:  # Se a senha estiver vazia, mostrar erro
            return render(request, "core/criar_conta.html", {"error": "A senha não pode estar vazia!"})

        with connection.cursor() as cursor:
            cursor.execute("CALL p_criar_cliente(%s, %s, %s, %s, %s, %s)", [nome, email, password, telefone, nif, endereco])

        return redirect("login")  # Redireciona para login após sucesso

    return render(request, "core/criar_conta.html")
>>>>>>> Stashed changes
