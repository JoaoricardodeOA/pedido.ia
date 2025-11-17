from django.shortcuts import render
from ..models import Pedido
from collections import Counter
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    pedidos = Pedido.objects.all()
    itens = [p.item for p in pedidos]
    ranking = Counter(itens).most_common(5)

    return render(request, "sistema/dashboard.html", {
        "ranking": ranking,
        "total_pedidos": pedidos.count()
    })