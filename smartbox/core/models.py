from django.db import models

# Create your models here.

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50)
    telefone = models.IntegerField()
    nif = models.IntegerField()
    endereco = models.CharField(max_length=200)

    def __str__(self):
        return self.nome

class Administrador(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=50)
    telefone = models.IntegerField()
    nif_empresa = models.IntegerField()
    endereco_empresa = models.CharField(max_length=200)

    def __str__(self):
        return self.nome

class Encomenda(models.Model):
    ESTADO_CHOICES = [
        ('Aguarda Stock', 'Aguarda Stock'),
        ('Pendente', 'Pendente'),
        ('Enviado', 'Enviado'),
    ]

    PAGAMENTO_CHOICES = [
        ('MBway', 'MBway'),
        ('Cartao', 'Cartão'),
    ]

    cliente = models.ForeignKey('Cliente', on_delete=models.CASCADE)
    admin = models.ForeignKey('Administrador', on_delete=models.CASCADE)
    metodo_pagamento = models.CharField(max_length=10, choices=PAGAMENTO_CHOICES)
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES)
    data_encomenda = models.DateField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Encomenda #{self.id}"
    
class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    quantidade_disponivel = models.IntegerField()
    quantidade_reservada = models.IntegerField()
    preco_compra = models.DecimalField(max_digits=10, decimal_places=2)
    preco_venda = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.nome

class DetalhesEncomenda(models.Model):
    encomenda = models.ForeignKey('Encomenda', on_delete=models.CASCADE)
    produto = models.ForeignKey('Produto', on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    preco_unidade = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Detalhes da Encomenda #{self.encomenda.id}"

class FornecedorBackup(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    telefone = models.IntegerField()
    nif = models.IntegerField()
    endereco = models.CharField(max_length=300)

    def __str__(self):
        return self.nome

class Pedido(models.Model):
    ESTADO_PEDIDO_CHOICES = [
        ('Enviado', 'Enviado'),
    ]

    PAGAMENTO_CHOICES = [
        ('MBway', 'MBway'),
        ('Cartao', 'Cartão'),
    ]

    fornecedor = models.ForeignKey('FornecedorBackup', on_delete=models.CASCADE)
    admin = models.ForeignKey('Administrador', on_delete=models.CASCADE)
    metodo_pagamento = models.CharField(max_length=10, choices=PAGAMENTO_CHOICES)
    estado = models.CharField(max_length=20, choices=ESTADO_PEDIDO_CHOICES)
    data_pedido = models.DateField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Pedido #{self.id}"

class DetalhesPedido(models.Model):
    pedido = models.ForeignKey('Pedido', on_delete=models.CASCADE)
    produto = models.ForeignKey('Produto', on_delete=models.CASCADE)
    quantidade = models.IntegerField()
    preco_unidade = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Detalhes do Pedido #{self.pedido.id}"

class Fatura(models.Model):
    encomenda = models.ForeignKey('Encomenda', on_delete=models.CASCADE)
    pedido = models.ForeignKey('Pedido', on_delete=models.CASCADE)
    data_fatura = models.DateField()
    valor_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"Fatura #{self.id}"

