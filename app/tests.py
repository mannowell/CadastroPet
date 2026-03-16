from django.test import TestCase
from django.urls import reverse
from .models import Animal

class AnimalTests(TestCase):
    def setUp(self):
        self.animal = Animal.objects.create(nome="Rex", especie="Cachorro")

    def test_home_view(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'animais/home.html')

    def test_list_view(self):
        response = self.client.get(reverse('ls_animais'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'animais/usuarios.html')
        self.assertContains(response, "Rex")

    def test_create_animal(self):
        response = self.client.post(reverse('ls_animais'), {
            'animal': 'Miau',
            'especie': 'Gato'
        })
        self.assertEqual(response.status_code, 302) # Redirect
        self.assertTrue(Animal.objects.filter(nome="Miau").exists())

    def test_delete_animal(self):
        response = self.client.get(reverse('deletar_animal', args=[self.animal.id_animal]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Animal.objects.filter(id_animal=self.animal.id_animal).exists())
