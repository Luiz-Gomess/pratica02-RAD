from django.urls import path
from . import views

urlpatterns = [
    path("welcome/", views.welcome),
    path("eco/<str:nome>", views.eco),
    path("info/", views.info)
]
