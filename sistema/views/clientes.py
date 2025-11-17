from django.shortcuts import render, redirect
from ..models import Cliente
from ..forms import ClienteForm
from django.contrib.auth.decorators import login_required

@login_required
def clientes_list(request):
    if request.method == "POST":
        form = ClienteForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("clientes_list")
    else:
        form = ClienteForm()

    clientes = Cliente.objects.all()
    return render(request, "sistema/clientes_list.html", {"form": form, "clientes": clientes})