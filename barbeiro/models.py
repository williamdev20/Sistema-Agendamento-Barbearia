from django.db import models

# Create your models here.
class Barbeiro(models.Model):
	nomeBarbearia = models.CharField(max_length=200, null=False, blank=False)
	cepBarbearia = models.CharField(max_length=9, null=False, blank=False)
	nomeBarbeiro = models.CharField(max_length=200, null=False, blank=False)
	email = models.EmailField(null=False, blank=False, unique=True)
	senha = models.CharField(null=False, blank=False)
