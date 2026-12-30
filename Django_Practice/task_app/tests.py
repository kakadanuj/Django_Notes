import shutil
import tempfile
from io import BytesIO
from unittest.mock import MagicMock, patch

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from task_app.models import Products

SAMPLE_USER = {
    "id": 1,
    "email": "john@example.com",
    "username": "johnd",
    "name": {"firstname": "john", "lastname": "doe"},
    "address": {"city": "kilcoole", "street": "new road", "number": 7682, "zipcode": "12926-3874",
                "geolocation": {"lat": "-37.3159", "long": "81.1496"}},
    "phone": "1-570-236-7033",
}


def fake_get(url, timeout=None):
    response = MagicMock()
    if url.endswith('/users'):
        response.json.return_value = [SAMPLE_USER, dict(SAMPLE_USER, id=2, username="mor_2314")]
    else:
        user_id = int(url.rsplit('/', 1)[1])
        response.json.return_value = dict(SAMPLE_USER, id=user_id, username=f"user{user_id}")
    return response


class ViewsAndTemplatesTests(TestCase):
    def test_display_message(self):
        response = self.client.get(reverse('display_message'))
        self.assertContains(response, "Hello, welcome at streamline tech")

    def test_about(self):
        self.assertContains(self.client.get(reverse('about')), "This is the about page")

    def test_home_template_uses_context(self):
        self.assertContains(self.client.get(reverse('home')), "Anuj Kakad")

    def test_date_page(self):
        self.assertContains(self.client.get(reverse('date')), "The current date and time is")

    def test_calculator(self):
        url = reverse('calculator')
        self.assertContains(self.client.get(url, {'a': 10, 'b': 5, 'message': 'Add'}), "15")
        self.assertContains(self.client.get(url, {'a': 10, 'b': 5, 'message': 'Sub'}), "5")
        self.assertContains(self.client.get(url, {'a': 10, 'b': 5, 'message': 'Mul'}), "50")
        self.assertContains(self.client.get(url, {'a': 10, 'b': 5, 'message': 'Div'}), "2.0")
        self.assertContains(self.client.get(url, {'a': 10, 'b': 5, 'message': 'Mod'}), "Invalid Operation")
        self.assertContains(self.client.get(url, {'a': 'x', 'b': 5, 'message': 'Add'}), "valid numbers")
        self.assertContains(self.client.get(url, {'a': 10, 'b': 0, 'message': 'Div'}), "Division by zero")

    def test_ifdemo_tags(self):
        response = self.client.get(reverse('ifdemo'))
        self.assertContains(response, "eligible for login")
        self.assertContains(response, "user age is greater than 20")
        self.assertContains(response, "rohan user is valid")

    def test_fordemo_creates_one_row_per_product(self):
        response = self.client.get(reverse('fordemo'))
        self.assertContains(response, "formal shirt")
        self.assertEqual(response.content.decode().count("<td>"), 5 * 4)


class ConsumeApiTests(TestCase):
    @patch('task_app.views.requests.get', side_effect=fake_get)
    def test_userdata_table(self, mock_get):
        response = self.client.get(reverse('userdata'))
        self.assertContains(response, "johnd")
        self.assertContains(response, "mor_2314")
        self.assertContains(response, "-37.3159")

    @patch('task_app.views.requests.get', side_effect=fake_get)
    def test_userdata2_cards(self, mock_get):
        response = self.client.get(reverse('userdata2'))
        self.assertContains(response, "https://i.pravatar.cc/200?img=1")

    @patch('task_app.views.requests.get', side_effect=fake_get)
    def test_next_and_previous_user(self, mock_get):
        self.assertContains(self.client.get(reverse('load_users')), "user1")
        response = self.client.post(reverse('load_users'), {'useridcounter': 1, 'btnNext': 'Next'})
        self.assertContains(response, "user2")
        response = self.client.post(reverse('load_users'), {'useridcounter': 10, 'btnNext': 'Next'})
        self.assertContains(response, "user1")
        response = self.client.post(reverse('load_users'), {'useridcounter': 1, 'btnPrevious': 'Previous'})
        self.assertContains(response, "user1")
        response = self.client.post(reverse('load_users'), {'useridcounter': 3, 'btnPrevious': 'Previous'})
        self.assertContains(response, "user2")

    def test_post_without_csrf_token_is_rejected(self):
        from django.test import Client
        strict_client = Client(enforce_csrf_checks=True)
        response = strict_client.post(reverse('load_users'), {'useridcounter': 1, 'btnNext': 'Next'})
        self.assertEqual(response.status_code, 403)


class StaticAndMediaTests(TestCase):
    def test_static_demo_page_links_static_files(self):
        response = self.client.get(reverse('static_demo'))
        self.assertContains(response, '/static/css/main.css')
        self.assertContains(response, '/static/js/demo.js')

    def test_products_page_empty_message(self):
        self.assertContains(self.client.get(reverse('display_products')), "No products are available.")

    def test_products_page_shows_uploaded_image(self):
        media_root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, media_root, True)
        with override_settings(MEDIA_ROOT=media_root):
            buffer = BytesIO()
            Image.new('RGB', (20, 20), 'red').save(buffer, format='PNG')
            upload = SimpleUploadedFile('shirt.png', buffer.getvalue(), content_type='image/png')
            Products.objects.create(image=upload, product_name='Shirt', price=500, quantity=5)
            response = self.client.get(reverse('display_products'))
            self.assertContains(response, 'Shirt')
            self.assertContains(response, '/media/products/')
