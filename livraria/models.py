from django.db import models

# Create your models here.
class Autor(models.Model):
    id = models.IntegerField(primary_key=True)
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Editora(models.Model):
    id = models.IntegerField(primary_key=True)
    nome = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.nome

class Livro(models.Model):
    id = models.IntegerField(primary_key=True)
    isbn = models.CharField(max_length=13, unique=True)
    titulo = models.CharField(max_length=200)
    publicacao = models.DateTimeField()
    preco = models.DecimalField(max_digits=6, decimal_places=2)
    estoque = models.IntegerField()
    editora_id = models.ForeignKey(Editora, on_delete=models.CASCADE)

    def __str__(self):
        return self.titulo

class Publica(models.Model):
    livro_id = models.ManyToManyField(Livro)
    autor_id = models.ManyToManyField(Autor)

    def __str__(self):
        return str(self.livro_id) + " - " + str(self.autor_id)
    