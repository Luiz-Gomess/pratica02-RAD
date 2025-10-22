from django.shortcuts import render, redirect
from django.urls import reverse
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm




def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('livraria:autor_create'))
    else:
        form = AutorForm()
    return render(request, 'livraria/autor_form.html', {'form': form})

def autor_list(request):
    from .models import Autor
    autores = Autor.objects.all()
    return render(request, 'livraria/autor_list.html', {'autores': autores})



def editora_create(request):
    if request.method == 'POST':
        form = EditoraForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('livraria:editora_create'))
    else:
        form = EditoraForm()
    return render(request, 'livraria/editora_form.html', {'form': form})

def editora_list(request):
    from .models import Editora
    editoras = Editora.objects.all()
    return render(request, 'livraria/editora_list.html', {'editoras': editoras})




def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('livraria:livro_create'))
    else:
        form = LivroForm()
    return render(request, 'livraria/livro_form.html', {'form': form})


def livro_list(request):
    from .models import Livro 
    livros = Livro.objects.all()
    return render(request, 'livraria/livro_list.html', {'livros': livros})

def publica_create(request):
    if request.method == 'POST':
        form = PublicaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('livraria:publica_create'))
    else:
        form = PublicaForm()
    return render(request, 'livraria/publica_form.html', {'form': form})

def publica_list(request):
    from .models import Publica
    publicacoes = Publica.objects.all()
    return render(request, 'livraria/publica_list.html', {'publicacoes': publicacoes})
