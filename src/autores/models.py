from django.db import models
from articulos.models import Articulo
# Create your models here.

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    articulo = models.ForeignKey(Articulo, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.nombre} {self.email}"