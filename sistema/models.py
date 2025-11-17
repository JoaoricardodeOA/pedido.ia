from django.db import models

class Mesa(models.Model):
    numero = models.IntegerField(unique=True)
    descricao = models.CharField(max_length=100, blank=True)  # ⚡ deve existir se usar no form

    def __str__(self):
        return f"Mesa {self.numero}"

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    telefone = models.CharField(max_length=20, blank=True)  # ⚡ deve existir se usar no form

    def __str__(self):
        return self.nome

class Pedido(models.Model):
    mesa = models.ForeignKey(Mesa, on_delete=models.CASCADE)
    cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, blank=True)
    item = models.CharField(max_length=200)
    quantidade = models.IntegerField(default=1)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item} (Mesa {self.mesa.numero})"
