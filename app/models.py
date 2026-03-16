from django.db import models

class Animal(models.Model):
    id_animal = models.AutoField(primary_key=True)
    nome = models.TextField(max_length=255)
    especie = models.TextField(max_length=255)
