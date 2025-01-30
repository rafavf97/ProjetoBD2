from django.urls import path
from . import views
from .views import login_view, admin_dashboard, cliente_dashboard
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('fornecedores/', views.listar_fornecedores, name='listar_fornecedores'),
    path('produtos/', views.listar_produtos, name='listar_produtos'),
    path("login/", login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path("admin_dashboard/", admin_dashboard, name="admin_dashboard"),
    path("cliente_dashboard/", cliente_dashboard, name="cliente_dashboard"),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]