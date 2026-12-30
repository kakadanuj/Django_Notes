from django.test import TestCase

from database_app.models import Student


class StudentModelTests(TestCase):
    def test_str_returns_name_and_roll_no_is_primary_key(self):
        student = Student.objects.create(
            roll_no=1, name='Rohan', email='rohan@example.com', address='Pune', phone='9000000001')
        self.assertEqual(str(student), 'Rohan')
        self.assertEqual(student.pk, 1)
