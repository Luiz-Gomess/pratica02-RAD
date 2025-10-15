from django.contrib import admin
from .models import Livro, Editora, Autor, Publica

# Register your models here.
admin.site.register(Livro)
admin.site.register(Editora)
admin.site.register(Autor)
admin.site.register(Publica)