from django.test import TestCase
from django.urls import reverse

from .models import Animal


class AnimalTests(TestCase):
    def setUp(self):
        self.animal = Animal.objects.create(nome="Rex", especie="Cachorro")

    def test_home_view(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "animais/home.html")

    def test_list_view(self):
        response = self.client.get(reverse("ls_animais"))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "animais/usuarios.html")
        self.assertContains(response, "Rex")

    def test_create_animal(self):
        response = self.client.post(reverse("ls_animais"), {"animal": "Miau", "especie": "Gato"})
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Animal.objects.filter(nome="Miau").exists())

    def test_create_trims_whitespace(self):
        self.client.post(reverse("ls_animais"), {"animal": "  Luna ", "especie": " Gata "})
        self.assertTrue(Animal.objects.filter(nome="Luna", especie="Gata").exists())

    def test_create_empty_is_400_not_500(self):
        for data in ({}, {"animal": "", "especie": "Gato"}, {"animal": "   ", "especie": "Gato"}):
            response = self.client.post(reverse("ls_animais"), data)
            self.assertEqual(response.status_code, 400)
        self.assertEqual(Animal.objects.count(), 1)

    def test_create_too_long_is_400(self):
        response = self.client.post(
            reverse("ls_animais"), {"animal": "x" * 256, "especie": "Gato"}
        )
        self.assertEqual(response.status_code, 400)
        self.assertEqual(Animal.objects.count(), 1)

    def test_edit_animal(self):
        response = self.client.post(
            reverse("editar_animal", args=[self.animal.id_animal]),
            {"animal": "Rex II", "especie": "Cão"},
        )
        self.assertEqual(response.status_code, 302)
        self.animal.refresh_from_db()
        self.assertEqual((self.animal.nome, self.animal.especie), ("Rex II", "Cão"))

    def test_edit_empty_is_400_and_keeps_original(self):
        response = self.client.post(
            reverse("editar_animal", args=[self.animal.id_animal]),
            {"animal": "", "especie": ""},
        )
        self.assertEqual(response.status_code, 400)
        self.animal.refresh_from_db()
        self.assertEqual(self.animal.nome, "Rex")

    def test_edit_missing_is_404(self):
        self.assertEqual(self.client.get(reverse("editar_animal", args=[9999])).status_code, 404)

    def test_delete_requires_post(self):
        response = self.client.get(reverse("deletar_animal", args=[self.animal.id_animal]))
        self.assertEqual(response.status_code, 405)
        self.assertTrue(Animal.objects.filter(id_animal=self.animal.id_animal).exists())

    def test_delete_animal_post(self):
        response = self.client.post(reverse("deletar_animal", args=[self.animal.id_animal]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Animal.objects.filter(id_animal=self.animal.id_animal).exists())

    def test_str(self):
        self.assertEqual(str(self.animal), "Rex (Cachorro)")
