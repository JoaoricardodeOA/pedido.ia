from django.shortcuts import render, redirect
from ..models import Mesa
from ..forms import MesaForm
from django.contrib.auth.decorators import login_required

@login_required
def mesas_list(request):
    if request.method == "POST":
        form = MesaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("mesas_list")
    else:
        form = MesaForm()

    mesas = Mesa.objects.all()
    return render(request, "sistema/mesas_list.html", {"form": form, "mesas": mesas})
