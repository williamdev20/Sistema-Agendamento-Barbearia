from django.shortcuts import render, redirect
from cliente.models import Cliente
from barbeiro.models import Barbeiro
from django.db import IntegrityError

# Cadastro do Cliente.
def register_cliente(request):
	error = ""

	if request.method == "POST":
		nome = request.POST.get('nomeCliente')
		email = request.POST.get('emailCliente')
		senha = request.POST.get('senhaCliente')

		try:
			Cliente.objects.create(nome=nome, email=email, senha=senha)
			return redirect("cliente")
		except IntegrityError:
			error = "Esta conta já existe!"

	return render(request, "register/cliente.html", {"error": error})


# Cadastro do Barbeiro
def register_barbeiro(request):
	error = ""

	if request.method == "POST":
		nomeBarbearia = request.POST.get('nomeBarbearia')
		cepBarbearia = request.POST.get('cepBarbearia')
		nomeBarbeiro = request.POST.get('nomeBarbeiro')
		email = request.POST.get('email')
		senha = request.POST.get('senha')

		try:
			Barbeiro.objects.create(nomeBarbearia=nomeBarbearia,
			 cepBarbearia=cepBarbearia,
			 nomeBarbeiro=nomeBarbeiro,
			 email=email,
			 senha=senha
			 )
			return redirect("barbeiro")
		except IntegrityError:
			error = "Essa conta já existe!"

	return render(request, "register/barbeiro.html", {"error": error})