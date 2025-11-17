from django.urls import path
from .views.login import login_view, logout_view
from .views.dashboard import dashboard
from .views.mesas import mesas_list
from .views.clientes import clientes_list
from .views.pedidos import pedidos_list
from .views.register import register_view

urlpatterns = [
    path("", login_view, name="login"),
    path("register/", register_view, name="register"),
    path("logout/", logout_view, name="logout"),
    path("dashboard/", dashboard, name="dashboard"),
    path("mesas/", mesas_list, name="mesas_list"),
    path("clientes/", clientes_list, name="clientes_list"),
    path("pedidos/", pedidos_list, name="pedidos_list"),
]

