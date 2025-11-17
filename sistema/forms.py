from django import forms
from .models import Mesa, Cliente, Pedido

class MesaForm(forms.ModelForm):
    class Meta:
        model = Mesa
        fields = ['numero']

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nome', 'telefone']

class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['mesa', 'cliente', 'item', 'quantidade']
