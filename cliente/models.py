from django.db import models

# Create your models here.
class Cliente(models.Model):
	nome = models.CharField(max_length=200, null=False, blank=False)
	email = models.EmailField(null=False, blank=False, unique=True)
	senha = models.CharField(null=False, blank=False)
