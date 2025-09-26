from django.urls import path
from . import views

urlpatterns = [
	path("cliente/", views.register_cliente, name="register_cliente"),
	path("barbeiro/", views.register_barbeiro, name="register_barbeiro"),
]