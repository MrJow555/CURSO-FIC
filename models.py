from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    Data_Cadastro = models.DateField(auto_now_add=True)
    
    class Meta:
        db_table = 'Usuario'
    
    def __str__(self):
        return self.username

class Carta(models.Model):
    ID_Carta = models.AutoField(primary_key=True)
    Nome = models.CharField(max_length=100)
    Raridade = models.CharField(max_length=50)
    Expansao = models.CharField(max_length=100)
    Tipo = models.CharField(max_length=50)
    Preco = models.DecimalField(max_digits=10, decimal_places=2)
    Quantidade_Estoque = models.IntegerField()
    Descricao = models.TextField(blank=True, null=True)
    Imagem = models.ImageField(upload_to='cartas/', blank=True, null=True)
    
    class Meta:
        db_table = 'Carta'
    
    def __str__(self):
        return self.Nome

class Carrinho(models.Model):
    ID_Carrinho = models.AutoField(primary_key=True)
    ID_Usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    
    class Meta:
        db_table = 'Carrinho'
    
    def __str__(self):
        return f"Carrinho de {self.ID_Usuario.username}"

class ItemCarrinho(models.Model):
    ID_Item = models.AutoField(primary_key=True)
    ID_Carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE)
    ID_Carta = models.ForeignKey(Carta, on_delete=models.CASCADE)
    Quantidade = models.IntegerField(default=1)
    
    class Meta:
        db_table = 'ItemCarrinho'
    
    def __str__(self):
        return f"{self.Quantidade}x {self.ID_Carta.Nome}"

class Pedido(models.Model):
    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('pago', 'Pago'),
        ('enviado', 'Enviado'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]
    
    ID_Pedido = models.AutoField(primary_key=True)
    ID_Usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    Data_Pedido = models.DateTimeField(auto_now_add=True)
    Valor_Total = models.DecimalField(max_digits=10, decimal_places=2)
    Status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    
    class Meta:
        db_table = 'Pedido'
    
    def __str__(self):
        return f"Pedido #{self.ID_Pedido} - {self.ID_Usuario.username}"

class ItemPedido(models.Model):
    ID_ItemPedido = models.AutoField(primary_key=True)
    ID_Pedido = models.ForeignKey(Pedido, on_delete=models.CASCADE)
    ID_Carta = models.ForeignKey(Carta, on_delete=models.CASCADE)
    Quantidade = models.IntegerField()
    Preco_Unitario = models.DecimalField(max_digits=10, decimal_places=2)
    
    class Meta:
        db_table = 'ItemPedido'
    
    def __str__(self):
        return f"{self.Quantidade}x {self.ID_Carta.Nome} - R${self.Preco_Unitario}"