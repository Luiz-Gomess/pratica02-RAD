from django.urls import path
from . import views

urlpatterns = [
    path("welcome/", views.welcome),
    path("eco/<str:nome>", views.eco),
    path("info/", views.info),
    path("nome/<str:nome>", views.nome),
    path("numero/<int:numero>", views.numero),
    path("data/", views.data),
    path("logged/", views.logged),
    path("idade/<int:idade>", views.idade),
    path("role/<str:role>", views.role),
    path("produtos/", views.produtos),
    # path("home/", views.home, name="home"),
    path("home2/", views.home2, name="home"),
    path("about/", views.sobre, name="about"),
    path("contato/<str:telefone>/", views.contato, name="contato"),
]
