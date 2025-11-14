from django.db import models

class Member(models.Model):
  firstname = models.CharField(max_length=255)
  lastname = models.CharField(max_length=255)
  telefono = models.IntegerField(null=True)
  fecha_nacimiento = models.DateField(null=True)
  documento = models.IntegerField(null=True)
  fecha_salida = models.DateField(null=True)
  cumpleaños = models.DateTimeField(null=True)
  
  