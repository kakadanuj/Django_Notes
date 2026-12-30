from django.test import TestCase
from django.urls import reverse

from intern_app.models import Intern

VALID = {
    'name': 'Anuj', 'email': 'anuj@example.com', 'phone': '9000000001',
    'department': 'Python Full Stack', 'start_date': '2026-08-24', 'end_date': '2027-02-24',
}


class InternFormTests(TestCase):
    def test_read_shows_empty_table_first(self):
        response = self.client.get(reverse('intern_list'))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Intern.objects.count(), 0)

    def test_create_saves_and_redirects(self):
        response = self.client.post(reverse('intern_list'), VALID)
        self.assertRedirects(response, reverse('intern_list'))
        self.assertEqual(Intern.objects.count(), 1)
        self.assertContains(self.client.get(reverse('intern_list')), 'anuj@example.com')

    def test_duplicate_email_is_rejected(self):
        self.client.post(reverse('intern_list'), VALID)
        response = self.client.post(reverse('intern_list'), VALID)
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'already exists')
        self.assertEqual(Intern.objects.count(), 1)

    def test_empty_field_is_rejected(self):
        data = dict(VALID, name='')
        response = self.client.post(reverse('intern_list'), data)
        self.assertContains(response, 'This field is required.')
        self.assertEqual(Intern.objects.count(), 0)
