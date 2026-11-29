from django.test import TestCase

from django.urls import reverse

from .models import Tache


class SupprimerTacheTests(TestCase):
    def setUp(self):
        self.tache = Tache.objects.create(titre='Tâche à supprimer')
        self.url = reverse('taches:supprimer_tache', args=[self.tache.pk])

    def test_post_supprime_la_tache_et_redirige_vers_la_liste(self):
        response = self.client.post(self.url, follow=True)

        self.assertEqual(response.redirect_chain[-1][0], reverse('taches:liste_taches'))
        self.assertFalse(Tache.objects.filter(pk=self.tache.pk).exists())
        self.assertContains(
            response,
            'La tâche a été supprimée avec succès.',
        )

    def test_get_ne_supprime_pas_la_tache(self):
        response = self.client.get(self.url)

        self.assertEqual(response.status_code, 405)
        self.assertTrue(Tache.objects.filter(pk=self.tache.pk).exists())
