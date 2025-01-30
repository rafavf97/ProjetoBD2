from django.db import models
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import UserManager
from django.utils import timezone


# Create your models here.

<<<<<<< Updated upstream
class Cliente(models.Model):
=======
from django.contrib.auth.hashers import make_password

'''class Cliente(models.Model):
>>>>>>> Stashed changes
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    telefone = models.IntegerField()
    nif = models.IntegerField()
    endereco = models.CharField(max_length=200)
    last_login = models.DateTimeField(null=True, blank=True)  # Adiciona o campo last_login

    class Meta:
<<<<<<< Updated upstream
        db_table = 'core_cliente'  # Nome da tabela no PostgreSQL

=======
        db_table = 'core_cliente'

    def save(self, *args, **kwargs):
        # Antes de salvar, verifica se a senha foi modificada e encripta
        if self.password and not self.password.startswith('$'):  # Verifica se não está criptografada
            self.password = make_password(self.password)'
        super().save(*args, **kwargs)  # Chama o método save original
>>>>>>> Stashed changes

    def __str__(self):
        return self.nome
    
    def set_password(self, raw_password):
        """Define a senha criptografada"""
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """Verifica se a senha digitada está correta"""
        return check_password(raw_password, self.password)'''

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)  # Agora armazena senha em texto puro
    telefone = models.IntegerField()
    nif = models.IntegerField()
    endereco = models.CharField(max_length=200)
    last_login = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'core_cliente'

    def save(self, *args, **kwargs):
        """Salva o objeto Cliente sem encriptar a senha"""
        super().save(*args, **kwargs)  # Chama o método save original

    def __str__(self):
        return self.nome

    '''def set_password(self, raw_password):
        """Define a senha em texto simples (NÃO RECOMENDADO)"""
        self.password = raw_password  # Apenas salva o texto puro

    def check_password(self, raw_password):
        """Verifica a senha com uma simples comparação (NÃO SEGURO)"""
        return self.password == raw_password'''


class AdministradorManager(UserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("O email deve ser fornecido")
        email = self.normalize_email(email)
        admin = self.model(email=email, **extra_fields)
        admin.set_password(password)
        admin.save(using=self._db)
        return admin

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(email, password, **extra_fields)

    def authenticate(self, email, password):
        admin = self.get(email=email)
        if admin and check_password(password, admin.password):
            return admin
        return None

class Administrador(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    telefone = models.IntegerField()
    nif_empresa = models.IntegerField()
    endereco_empresa = models.CharField(max_length=200)
    last_login = models.DateTimeField(null=True, blank=True)  # Adiciona o campo last_login

    objects = AdministradorManager()

    class Meta:
        db_table = 'core_administrador'  # Nome da tabela no PostgreSQL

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

