from django.urls import path
from . import views
from .views import login_view, admin_dashboard, cliente_dashboard, criar_conta, recuperar_senha, gerir_user, detalhes_user_admin, pesquisar_utilizador, apagar_utilizador, editar_utilizador
from django.contrib.auth import views as auth_views
from core.views import cliente_encomendar, comprar, detalhes_fatura_admin, gestao_faturas_admin, historico_pedidos, detalhes_pedido_admin, gestao_pedidos, confirmar_pedido, pesquisar_utilizador, pesquisar_produto, gerir_produtos, detalhes_produto_admin, editar_produto, apagar_produto
from django.urls import path
from core.views import faturas_cliente, fatura_detalhada_cliente
from core.views import pagina_grafico, obter_vendas_10_dias  
from .views import contar_encomendas_por_dia


urlpatterns = [
    path('fornecedores/', views.listar_fornecedores, name='listar_fornecedores'),
    path('produtos/', views.listar_produtos, name='listar_produtos'),
    path("login/", login_view, name="login"),
    path('logout/', views.logout_view, name='logout'),
    path("admin_dashboard/", views.admin_dashboard, name="admin_dashboard"),
    path('cliente_dashboard/<int:cliente_id>/', views.cliente_dashboard, name='cliente_dashboard'),
    path('criar_conta/', views.criar_conta, name='criar_conta'),
    path('recuperar_senha/', recuperar_senha, name='recuperar_senha'),
    path('gerir_user/', gerir_user, name='gerir_user'),
    path('detalhes_user_admin/<int:user_id>/', views.detalhes_user_admin, name='detalhes_user_admin'),
    path('gerir_produtos/', views.gerir_produtos, name='gerir_produtos'),
    path('detalhes_produto_admin/<int:produto_id>/', views.detalhes_produto_admin, name='detalhes_produto_admin'), 
    path('criar_produto/', views.criar_produto, name='criar_produto'),  # New URL pattern
    path('pesquisar_utilizador/', pesquisar_utilizador, name='pesquisar_utilizador'),
    path('pesquisar_produto/', pesquisar_produto, name='pesquisar_produto'),
    path('apagar_utilizador/<int:user_id>/', apagar_utilizador, name='apagar_utilizador'),
    path('editar_utilizador/<int:user_id>/', editar_utilizador, name='editar_utilizador'),
    path('apagar_produto/<int:produto_id>/', apagar_produto, name='apagar_produto'),
    path('editar_produto/<int:produto_id>/', editar_produto, name='editar_produto'),
    path("gestao_pedidos/", gestao_pedidos, name="gestao_pedidos"),
    path("confirmar_pedido/", confirmar_pedido, name="confirmar_pedido"),
    path('comprar/<int:cliente_id>/', views.comprar, name='comprar'),
    path('perfil/<int:cliente_id>/', views.perfil, name='perfil'),
    path('editar_cliente/<int:cliente_id>/', views.editar_cliente, name='editar_cliente'),
    path("historico_pedidos/", historico_pedidos, name="historico_pedidos"),
    path("detalhes_pedido_admin/<int:pedido_id>/", detalhes_pedido_admin, name="detalhes_pedido_admin"),
    path('gestao_faturas_admin/', views.gestao_faturas_admin, name='gestao_faturas_admin'),
    path('detalhes_fatura_admin/<int:fatura_id>/', views.detalhes_fatura_admin, name='detalhes_fatura_admin'),
    path('cliente_encomendar/<int:cliente_id>/', views.cliente_encomendar, name='cliente_encomendar'),
    path('cliente_encomendas/<int:cliente_id>/', views.cliente_ver_encomendas, name='cliente_ver_encomendas'),
    path('cliente_encomenda_detalhes/<int:cliente_id>/<int:encomenda_id>/', views.cliente_detalhes_encomenda, name='detalhes_encomenda_cliente'),
    path('gestao_encomendas/', views.gestao_encomendas, name='gestao_encomendas'),
    path('detalhes_encomenda_admin/<int:encomenda_id>/', views.detalhes_encomenda_admin, name='detalhes_encomenda_admin'),
    path('detalhes_fatura_cliente_admin/<int:fatura_id>/', views.detalhes_fatura_cliente_admin, name='detalhes_fatura_cliente_admin'),
    path("faturas_cliente/<int:cliente_id>/", views.faturas_cliente, name="faturas_cliente"),
    path("fatura_detalhada_cliente/<int:fatura_id>/", views.fatura_detalhada_cliente, name="fatura_detalhada_cliente"),
    
    
    #_________________________________________________________________________
    #___________________________MONGODB_______________________________________
    
    path('pagina-grafico/', views.pagina_grafico, name='pagina_grafico'),
    path('obter-vendas-10-dias/', views.obter_vendas_10_dias, name='obter_vendas_10_dias'),
    
    path('encomendas_por_dia/', contar_encomendas_por_dia, name='encomendas_por_dia'),
    
    
    #_________________________________________________________________________
    #_________________________________________________________________________
]