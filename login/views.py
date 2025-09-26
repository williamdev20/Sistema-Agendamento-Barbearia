from django.shortcuts import render, redirect
from cliente.models import Cliente
from barbeiro.models import Barbeiro

# Create your views here.
def login(request):
	return render(request, "login/index.html")


# Login do Cliente
def cliente_view(request):
	error = ""

	if request.method == "POST":
		email = request.POST.get('email')
		senha = request.POST.get('senha')

		if Cliente.objects.filter(email=email, senha=senha).exists():
			cliente = Cliente.objects.get(email=email, senha=senha)
			return redirect("agendamento")
		else:
			error = "Email ou senha incorretos!"

	return render(request, "login/cliente.html", {"error": error})


# Login do Barbeiro
def barbeiro_view(request):
	error = ""

	if request.method == "POST":
		email = request.POST.get('email')
		senha = request.POST.get('senha')

		if Barbeiro.objects.filter(email=email, senha=senha).exists():
			barbeiro = Barbeiro.objects.get(email=email, senha=senha)
			return redirect("agendados", id=barbeiro.id)
		else:
			error = "Email ou senha incorretos!"

	return render(request, "login/barbeiro.html", {"error": error})
