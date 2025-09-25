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