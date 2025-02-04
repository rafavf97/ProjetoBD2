from django.urls import path
from . import views
from .views import login_view, admin_dashboard, cliente_dashboard, criar_conta, recuperar_senha, gerir_user, detalhes_user_admin, pesquisar_utilizador, apagar_utilizador, editar_utilizador
from django.contrib.auth import views as auth_views
from core.views import pesquisar_utilizador, pesquisar_produto
from django.urls import path

urlpatterns = [
    
    #____________________Login____________________________________
    path("login/", login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),
    
    #____________________Painel Utilizador________________________
    
    
    #____________________Gestão de utilizadores___________________
     path('criar_conta/', views.criar_conta, name='criar_conta'),
    path('recuperar_senha/', recuperar_senha, name='recuperar_senha'),
    path('gerir_user/', gerir_user, name='gerir_user'),
    path('detalhes_user_admin/<int:user_id>/', views.detalhes_user_admin, name='detalhes_user_admin'),
    path('apagar_utilizador/<int:user_id>/', apagar_utilizador, name='apagar_utilizador'),
    path('editar_utilizador/<int:user_id>/', editar_utilizador, name='editar_utilizador'),
       
    #____________________Dashboards_______________________________
    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("cliente_dashboard/", cliente_dashboard, name="cliente_dashboard"), 
    
    #____________________Gestão de Produtos________________________
    path('gerir_produtos/', views.gerir_produtos, name='gerir_produtos'),
    path('detalhes_produto_admin/<int:produto_id>/', views.detalhes_produto_admin, name='detalhes_produto_admin'), 
    path('criar_produto/', views.criar_produto, name='criar_produto'),
         
    #___________________Fornecedores e Produtos____________________
    path('fornecedores/', views.listar_fornecedores, name='listar_fornecedores'),
    path('produtos/', views.listar_produtos, name='listar_produtos'),
    
    #___________________Pesquisa___________________________________
    path('pesquisar_utilizador/', pesquisar_utilizador, name='pesquisar_utilizador'),
    path('pesquisar_produto/', pesquisar_produto, name='pesquisar_produto'),
    
]