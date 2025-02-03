from django.urls import path
from . import views
from .views import login_view, admin_dashboard, cliente_dashboard, criar_conta, recuperar_senha, gerir_user, detalhes_user_admin
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('fornecedores/', views.listar_fornecedores, name='listar_fornecedores'),
    path('produtos/', views.listar_produtos, name='listar_produtos'),
    path("login/", login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path("cliente_dashboard/", cliente_dashboard, name="cliente_dashboard"),
    path('criar_conta/', views.criar_conta, name='criar_conta'),
    path('recuperar_senha/', recuperar_senha, name='recuperar_senha'),
    path('gerir_user/', gerir_user, name='gerir_user'),
    path('detalhes_user_admin/<int:user_id>/', views.detalhes_user_admin, name='detalhes_user_admin'),
]