from django.shortcuts import render, redirect
from ..models import Pedido
from ..forms import PedidoForm
from django.contrib.auth.decorators import login_required

@login_required
def pedidos_list(request):
    if request.method == "POST":
        form = PedidoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("pedidos_list")
    else:
        form = PedidoForm()

    pedidos = Pedido.objects.all()
    return render(request, "sistema/pedidos_list.html", {"form": form, "pedidos": pedidos})
