from django.http import JsonResponse
from core.services import get_all_fornecedores
from .models import Produto
from bson import ObjectId
from django.shortcuts import render
from django.contrib.auth import authenticate, login
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from core.models import Cliente, Administrador  # Importa os teus modelos
from django.contrib.auth.hashers import check_password  # Para verificar senha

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
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            return HttpResponseRedirect("/")  # Redireciona para a página inicial após login
        else:
            return render(request, "login.html", {"error": "Credenciais inválidas."})

    return render(request, "core/login.html")'''


'''def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        
        user = authenticate(request, username=email, password=password)  # Verifica se o utilizador existe
        
        if user is not None:
            login(request, user)

            # Verifica se o utilizador é admin ou cliente
            if Administrador.objects.filter(email=email).exists():
                return redirect("admin_dashboard")  # Nome da URL da página do admin
            elif Cliente.objects.filter(email=email).exists():
                return redirect("cliente_dashboard")  # Nome da URL da página do cliente
            else:
                return redirect("home")  # Caso não seja nenhum dos dois
            
        else:
            return render(request, "core/login.html", {"error": "Credenciais inválidas!"})
    
    return render(request, "core/login.html")'''





'''def login_view(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]

        # Verificar se é Administrador
        admin = Administrador.objects.filter(email=email).first()
        if admin and check_password(password, admin.password):
            login(request, admin)
            return redirect("admin_dashboard")

        # Verificar se é Cliente
        cliente = Cliente.objects.filter(email=email).first()
        if cliente and check_password(password, cliente.password):
            login(request, cliente)
            return redirect("cliente_dashboard")

        return render(request, "core/login.html", {"error": "Credenciais inválidas!"})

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
            if check_password(password, admin.password):
                print("✅ Senha correta!")
                login(request, admin)
                return redirect("admin_dashboard")
            else:
                print("❌ Senha incorreta para admin!")

        # Verificar se é Cliente
        cliente = Cliente.objects.filter(email=email).first()
        if cliente:
            print("🔹 Cliente encontrado:", cliente.nome)
            if check_password(password, cliente.password):
                print("✅ Senha correta!")
                login(request, cliente)
                return redirect("cliente_dashboard")
            else:
                print("❌ Senha incorreta para cliente!")

        print("🚨 Credenciais inválidas!")
        return render(request, "core/login.html", {"error": "Credenciais inválidas!"})

    return render(request, "core/login.html")


def admin_dashboard(request):
    return render(request, "core/admin_dashboard.html")

def cliente_dashboard(request):
    return render(request, "core/cliente_dashboard.html")
