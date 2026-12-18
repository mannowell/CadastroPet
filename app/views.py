from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Animal

MAX_LEN = 255


def _validar(request):
    """Devolve (nome, especie, erro). Vazio é erro honesto, nada é inventado."""
    nome = (request.POST.get("animal") or "").strip()
    especie = (request.POST.get("especie") or "").strip()
    if not nome or not especie:
        return nome, especie, "Nome e espécie são obrigatórios."
    if len(nome) > MAX_LEN or len(especie) > MAX_LEN:
        return nome, especie, f"Nome e espécie têm no máximo {MAX_LEN} caracteres."
    return nome, especie, None


def home(request):
    return render(request, "animais/home.html")


def animais(request):
    if request.method == "POST":
        nome, especie, erro = _validar(request)
        if erro:
            return render(request, "animais/home.html",
                          {"erro": erro, "nome": nome, "especie": especie}, status=400)
        Animal.objects.create(nome=nome, especie=especie)
        return redirect("ls_animais")
    return render(request, "animais/usuarios.html", {"animais": Animal.objects.all()})


def editar(request, id_animal):
    animal = get_object_or_404(Animal, id_animal=id_animal)
    if request.method == "POST":
        nome, especie, erro = _validar(request)
        if erro:
            animal.nome, animal.especie = nome, especie
            return render(request, "animais/edicao.html",
                          {"animal": animal, "erro": erro}, status=400)
        animal.nome, animal.especie = nome, especie
        animal.save(update_fields=["nome", "especie"])
        return redirect("ls_animais")
    return render(request, "animais/edicao.html", {"animal": animal})


@require_POST
def deletar(request, id_animal):
    animal = get_object_or_404(Animal, id_animal=id_animal)
    animal.delete()
    return redirect("ls_animais")
