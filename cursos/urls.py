from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cursos/", views.lista_cursos, name="lista_cursos"),
    path("cursos/<slug:slug>/", views.detalhe_curso, name="detalhe_curso"),
    path("sobre/", views.sobre, name="sobre"),
    path("contato/", views.contato, name="contato"),
]
