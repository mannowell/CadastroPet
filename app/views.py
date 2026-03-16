from django.shortcuts import render, redirect, get_object_or_404
from .models import Animal

def home(request):
    return render(request,'animais/home.html')

def animais(request):
    if request.method == 'POST':
        novo_animal = Animal()
        novo_animal.nome = request.POST.get('animal')
        novo_animal.especie = request.POST.get('especie')
        novo_animal.save()
        return redirect('ls_animais')
    
    context = {
        'animais': Animal.objects.all()
    }
    
    return render(request, 'animais/usuarios.html', context)

def editar(request, id_animal):
    animal = get_object_or_404(Animal, id_animal=id_animal)
    if request.method == 'POST':
        animal.nome = request.POST.get('animal')
        animal.especie = request.POST.get('especie')
        animal.save()
        return redirect('ls_animais')
    
    return render(request, 'animais/edicao.html', {'animal': animal})

def deletar(request, id_animal):
    animal = get_object_or_404(Animal, id_animal=id_animal)
    animal.delete()
    return redirect('ls_animais')