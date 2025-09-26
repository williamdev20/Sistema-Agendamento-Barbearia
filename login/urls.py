from django.urls import path
from . import views

urlpatterns = [
	path("", views.login, name="login"),
	path("cliente/", views.cliente_view, name="cliente"),
	path("barbeiro/", views.barbeiro_view, name="barbeiro"),
]