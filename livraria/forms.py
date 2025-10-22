from django import forms
from .models import Autor, Editora, Livro, Publica

class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome']

class EditoraForm(forms.ModelForm):
    class Meta:
        model = Editora
        fields = ['nome']

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['isbn', 'titulo', 'publicacao', 'preco', 'estoque', 'editora_id']

class PublicaForm(forms.ModelForm):
    class Meta:
        model = Publica
        fields = ['livro_id', 'autor_id']
        widgets = {
            'livro_id': forms.CheckboxSelectMultiple(),
            'autor_id': forms.CheckboxSelectMultiple(),
        }


