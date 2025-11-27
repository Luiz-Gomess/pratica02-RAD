from django.urls import path
from . import views

app_name = "livraria"

urlpatterns = [
    path("livro/novo/", views.livro_create, name="livro_create"),
    path("livro/listar/", views.livro_list, name="livro_list"),
    path("autor/novo/", views.autor_create, name="autor_create"),
    path("autor/listar/", views.autor_list, name="autor_list"),
    path("editora/novo/", views.editora_create, name="editora_create"),
    path("editora/listar/", views.editora_list, name="editora_list"),
    path("publica/novo/", views.publica_create, name="publica_create"),
    path("publica/listar/", views.publica_list, name="publica_list"),
    path("signup/", views.sign_up, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
]
