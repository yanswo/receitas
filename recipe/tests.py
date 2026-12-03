from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Receita, VotoReceita


User = get_user_model()


class ReceitaActionsTests(TestCase):
    def setUp(self):
        self.usuario = User.objects.create_user(username='cozinheiro', password='senha-segura-123')
        self.receita = Receita.objects.create(
            name='Bolo de teste',
            ingredients='farinha',
            preparationmethod='misturar e assar',
        )
        self.client.login(username='cozinheiro', password='senha-segura-123')

    def test_like_can_be_added_and_removed_without_infinite_count(self):
        url = f'/like/{self.receita.pk}/'
        self.client.post(url, {'action': 'like'})
        self.receita.refresh_from_db()
        self.assertEqual(self.receita.like, 1)
        self.assertEqual(VotoReceita.objects.count(), 1)

        self.client.post(url, {'action': 'like'})
        self.receita.refresh_from_db()
        self.assertEqual(self.receita.like, 0)
        self.assertFalse(VotoReceita.objects.exists())

    def test_switching_vote_changes_only_the_selected_counter(self):
        url = f'/like/{self.receita.pk}/'
        self.client.post(url, {'action': 'like'})
        self.client.post(url, {'action': 'deslike'})
        self.receita.refresh_from_db()
        self.assertEqual(self.receita.like, 0)
        self.assertEqual(self.receita.deslike, 1)
        self.assertEqual(VotoReceita.objects.get().tipo, VotoReceita.DESLIKE)

    def test_favorite_is_private_to_the_logged_in_user_and_toggleable(self):
        url = f'/favorito/{self.receita.pk}/'
        self.client.post(url)
        self.assertTrue(self.receita.favoritos.filter(pk=self.usuario.pk).exists())
        self.assertContains(self.client.get('/favoritos/'), self.receita.name)

        self.client.post(url)
        self.assertFalse(self.receita.favoritos.filter(pk=self.usuario.pk).exists())
        self.assertNotContains(self.client.get('/favoritos/'), self.receita.name)

# Create your tests here.
