from django.contrib import admin

from .models import Animal


@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ("id_animal", "nome", "especie")
    search_fields = ("nome", "especie")
