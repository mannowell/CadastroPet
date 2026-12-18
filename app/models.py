from django.db import models


class Animal(models.Model):
    id_animal = models.AutoField(primary_key=True)
    nome = models.CharField(max_length=255)
    especie = models.CharField(max_length=255)

    class Meta:
        ordering = ["nome", "id_animal"]

    def __str__(self):
        return f"{self.nome} ({self.especie})"
