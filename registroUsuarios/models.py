from django.db import models

# Create your models here.
class Usuario(models.Model):
    rut = models.CharField(max_length = 10, primary_key = True, unique = True)
    nombre = models.CharField(max_length = 30)
    apellido = models.CharField(max_length = 50)
    fono = models.CharField(max_length = 20, null = True, blank = True)
    email = models.EmailField()
    contraseña = models.CharField(max_length = 128)