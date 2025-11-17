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


'''
from django.shortcuts import render
from django.db.models import Count
from .models import Pedido, Cliente, Mesa
from django.utils.timezone import now, timedelta

def dashboard(request):
    pedidos = Pedido.objects.all()
    clientes = Cliente.objects.all()
    mesas = Mesa.objects.all()

    # Ranking de itens
    ranking_qs = (
        Pedido.objects.values('item')
        .annotate(total=Count('item'))
        .order_by('-total')
    )

    ranking = [(r['item'], r['total']) for r in ranking_qs]

    # Dados para gráficos
    labels_itens = [r['item'] for r in ranking_qs]
    dados_itens = [r['total'] for r in ranking_qs]

    # Pedidos por dia (últimos 7)
    dias = []
    valores = []
    for i in range(6, -1, -1):
        dia = now().date() - timedelta(days=i)
        dias.append(dia.strftime("%d/%m"))
        valores.append(Pedido.objects.filter(criado_em__date=dia).count())

    contexto = {
        "total_pedidos": pedidos.count(),
        "total_clientes": clientes.count(),
        "total_mesas": mesas.count(),
        "mesas_ocupadas": mesas.filter(ocupada=True).count(),
        
        "mesas": mesas,

        "ranking": ranking,
        "ultimos_pedidos": pedidos.order_by('-criado_em')[:10],

        "labels_itens": labels_itens,
        "dados_itens": dados_itens,

        "pedidos_dia_labels": dias,
        "pedidos_dia_valores": valores,
    }

    return render(request, "sistema/dashboard.html", contexto)
'''
