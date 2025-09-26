from django.db import models
from barbeiro.models import Barbeiro
from cliente.models import Cliente

# Create your models here.
class Agendamento(models.Model):
	barbeiro = models.ForeignKey(Barbeiro, on_delete=models.CASCADE)
	nomeCliente = models.CharField(max_length=200)
	data = models.DateField(null=False, blank=False)
	horario = models.TimeField(null=False, blank=False, unique=True)
	corte = models.CharField(max_length=100, null=False, blank=False)