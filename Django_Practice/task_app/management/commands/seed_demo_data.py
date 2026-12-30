from io import BytesIO

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand
from PIL import Image, ImageDraw

from crud_app.models import Intern as CrudIntern
from intern_app.models import Intern
from rest_app.models import Student
from task_app.models import Products


def make_image(text, color):
    image = Image.new('RGB', (600, 400), color)
    draw = ImageDraw.Draw(image)
    draw.text((30, 180), text, fill='white')
    buffer = BytesIO()
    image.save(buffer, format='PNG')
    return ContentFile(buffer.getvalue())


class Command(BaseCommand):
    help = 'Adds a few sample records so every demo page has something to show (made-up data).'

    def handle(self, *args, **options):
        for name, price, quantity, color in [
            ('Shirt', 500, 5, '#306998'),
            ('Shorts', 1000, 2, '#16794b'),
            ('Jeans', 700, 1, '#8a2be2'),
        ]:
            product, created = Products.objects.get_or_create(
                product_name=name, defaults={'price': price, 'quantity': quantity})
            if created:
                product.image.save(f'{name.lower()}.png', make_image(name, color), save=True)

        for name, age, city in [('Rahul', 21, 'Pune'), ('Meera', 22, 'Nashik'), ('Amit', 20, 'Nagar')]:
            Student.objects.get_or_create(name=name, defaults={'age': age, 'city': city})

        for name, email, phone, department in [
            ('Anuj', 'anuj@example.com', '9000000001', 'Python Full Stack'),
            ('Rohan', 'rohan@example.com', '9000000002', 'Data Analytics'),
        ]:
            CrudIntern.objects.get_or_create(
                email=email, defaults={'name': name, 'phone': phone, 'department': department})
            Intern.objects.get_or_create(
                email=email,
                defaults={'name': name, 'phone': phone, 'department': department,
                          'start_date': '2026-08-24', 'end_date': '2027-02-24'})

        self.stdout.write(self.style.SUCCESS('Sample data added.'))
