from django.contrib import admin
from .models import Cliente, Administrador, Produto, Encomenda, DetalhesEncomenda, FornecedorBackup, Pedido, DetalhesPedido, Fatura

# Register your models here.

admin.site.register(Cliente)
admin.site.register(Administrador)
admin.site.register(Produto)
admin.site.register(Encomenda)
admin.site.register(DetalhesEncomenda)
admin.site.register(FornecedorBackup)
admin.site.register(Pedido)
admin.site.register(DetalhesPedido)
admin.site.register(Fatura)
