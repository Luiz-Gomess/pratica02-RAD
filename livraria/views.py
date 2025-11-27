from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm, SignUpForm
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm




def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('livraria:autor_create'))
    else:
        form = AutorForm()
    return render(request, 'livraria/autor_form.html', {'form': form})

@login_required


@login_required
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

@login_required



@login_required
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

@login_required



@login_required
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


@login_required
def publica_list(request):
    from .models import Publica
    publicacoes = Publica.objects.all()
    return render(request, 'livraria/publica_list.html', {'publicacoes': publicacoes})

def sign_up(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(reverse('livraria:livro_list'))
    else:
        form = SignUpForm()
    return render(request, 'livraria/sign_up.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(reverse('livraria:livro_list'))
    else:
        form = AuthenticationForm()
    return render(request, 'livraria/login.html', {'form': form})


@login_required
def logout_view(request):
    logout(request)
    return redirect(reverse('livraria:login'))