from datetime import date
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

def welcome(request):
    return HttpResponse("Bem-vindo ao meu blog!")

def eco(request, nome):
    return HttpResponse(f"Você digitou: '{nome}'")

def info(request):
    return JsonResponse(
        {
            "disciplina":"RAD", 
            "framework": "Django", 
            "semestre":"2025.2"
        }
    )

def nome(request, nome):
    return render(request, "nome.html", {"nome": nome})

def numero(request, numero:int):
    return render(request, "numero.html", {"numero": numero*2})

def data(request):
    return render(request, "data.html", {"data": date.today()})

def logged(request):
    is_logged_in = False
    return render(request, "logged.html", {"is_logged_in": is_logged_in})

def idade(request, idade:int):
    return render(request, "idade.html", {"idade": idade})

def role(request, role:str):
    return render(request, "roles.html", {"role": role})

def produtos(request):
    produtos = [
        {"nome": "maçã", "preco": 5},
        {"nome": "banana", "preco": 15},
        {"nome": "uva", "preco": 25},
        {"nome": "melancia", "preco": 35},
    ]
    return render(request, "produtos.html", {"produtos": produtos})

def home(request):
    return render(request, "home.html")
def contato(request, telefone):
    return render(request, "contato.html", {"telefone": telefone})

def home2(request):
    return render(request, "heranca/2home.html")
def sobre(request):
    return render(request, "heranca/about.html")
