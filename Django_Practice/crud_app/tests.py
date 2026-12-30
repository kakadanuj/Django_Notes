from django.test import TestCase
from django.urls import reverse

from crud_app.models import Intern

DATA = {'name': 'Anuj', 'email': 'anuj@example.com', 'phone': '9000000001', 'department': 'Python'}


class CrudTests(TestCase):
    def test_create_then_read(self):
        response = self.client.post(reverse('index'), dict(DATA, add=''), follow=True)
        self.assertContains(response, 'Intern added successfully!')
        self.assertContains(response, 'anuj@example.com')
        self.assertEqual(Intern.objects.count(), 1)

    def test_update(self):
        intern = Intern.objects.create(**DATA)
        response = self.client.post(
            reverse('index'),
            {'intern_id': intern.id, 'name': 'Anuj Kakad', 'email': 'anuj@example.com',
             'phone': '9000000001', 'department': 'Python', 'update': ''},
            follow=True)
        self.assertContains(response, 'Intern updated successfully!')
        intern.refresh_from_db()
        self.assertEqual(intern.name, 'Anuj Kakad')

    def test_delete(self):
        intern = Intern.objects.create(**DATA)
        response = self.client.post(reverse('index'), {'intern_id': intern.id, 'delete': ''}, follow=True)
        self.assertContains(response, 'Intern deleted successfully!')
        self.assertEqual(Intern.objects.count(), 0)

    def test_search_uses_q_objects_and_ignores_case(self):
        Intern.objects.create(**DATA)
        Intern.objects.create(name='Rohan', email='rohan@example.com', phone='9000000002', department='Data')
        response = self.client.post(reverse('index'), {'search_query': 'ANU', 'search': ''})
        self.assertContains(response, 'anuj@example.com')
        self.assertNotContains(response, 'rohan@example.com')
        response = self.client.post(reverse('index'), {'search_query': 'data', 'search': ''})
        self.assertContains(response, 'rohan@example.com')

    def test_empty_search_shows_everyone(self):
        Intern.objects.create(**DATA)
        response = self.client.post(reverse('index'), {'search_query': '', 'search': ''})
        self.assertContains(response, 'anuj@example.com')
