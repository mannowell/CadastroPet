from django.contrib import admin
from django.urls import path

from app import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("animais/", views.animais, name="ls_animais"),
    path("animais/editar/<int:id_animal>/", views.editar, name="editar_animal"),
    path("animais/deletar/<int:id_animal>/", views.deletar, name="deletar_animal"),
]
