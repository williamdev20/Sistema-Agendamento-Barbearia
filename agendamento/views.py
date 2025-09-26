from django.shortcuts import render
from django.http import HttpResponse
from barbeiro.models import Barbeiro
from .models import Agendamento
from cliente.models import Cliente
from django.db import IntegrityError

# Create your views here.
def home_agendamento(request):
	barbearias = Barbeiro.objects.all()

	return render(request, "agendamento/home.html", {"barbearias": barbearias})


def agendar(request, id):
	barbearia = Barbeiro.objects.get(id=id)
	error = ""

	if request.method == "POST":
		nomeCliente = request.POST.get('nomeCliente')
		data = request.POST.get('data')
		horario = request.POST.get('horario')
		corte = request.POST.get('corte')

		try:
			Agendamento.objects.create(barbeiro=barbearia, nomeCliente=nomeCliente, data=data, horario=horario, corte=corte)
			return HttpResponse("Agendamento marcado com sucesso!")
		except IntegrityError:
			error = "Esse horário já está reservado por outra pessoa"

	return render(request, "agendamento/agendar.html", {"barbearia": barbearia, "error": error})


def agendados(request, id):
	barbeiro = Barbeiro.objects.get(id=id)
	agendamentos = Agendamento.objects.filter(barbeiro=barbeiro)

	return render(request, "agendamento/agendados.html", {"barbeiro": barbeiro, "agendamentos": agendamentos})