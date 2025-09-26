from django.urls import path
from . import views

urlpatterns = [
	path("", views.home_agendamento, name="agendamento"),
	path("<int:id>/", views.agendar, name="agendar"),
	path("agendados/<int:id>/", views.agendados, name="agendados")
]