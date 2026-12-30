from rest_framework.test import APITestCase

from rest_app.models import Student

RAHUL = {"name": "Rahul", "age": 21, "city": "Pune"}


class StudentApiTests(APITestCase):
    def test_get_returns_json_list(self):
        Student.objects.create(**RAHUL)
        response = self.client.get('/rest_app/display_student/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), [dict(RAHUL, id=1)])

    def test_get_on_empty_table_returns_empty_list(self):
        self.assertEqual(self.client.get('/rest_app/display_student/').json(), [])

    def test_post_creates_with_201(self):
        response = self.client.post('/rest_app/add_student/', RAHUL, format='json')
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json()['name'], 'Rahul')
        self.assertEqual(Student.objects.count(), 1)

    def test_post_with_missing_fields_returns_400(self):
        response = self.client.post('/rest_app/add_student/', {"name": "Rahul"}, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn('age', response.json())
        self.assertIn('city', response.json())
        self.assertEqual(Student.objects.count(), 0)

    def test_put_replaces_all_fields(self):
        student = Student.objects.create(**RAHUL)
        new = {"name": "Rahul Patil", "age": 22, "city": "Mumbai"}
        response = self.client.put(f'/rest_app/update_student/{student.pk}/', new, format='json')
        self.assertEqual(response.status_code, 200)
        student.refresh_from_db()
        self.assertEqual((student.name, student.age, student.city), ("Rahul Patil", 22, "Mumbai"))

    def test_put_with_missing_fields_returns_400(self):
        student = Student.objects.create(**RAHUL)
        response = self.client.put(f'/rest_app/update_student/{student.pk}/', {"city": "Nashik"}, format='json')
        self.assertEqual(response.status_code, 400)

    def test_patch_changes_only_given_field(self):
        student = Student.objects.create(**RAHUL)
        response = self.client.patch(
            f'/rest_app/partial_update_student/{student.pk}/', {"city": "Nashik"}, format='json')
        self.assertEqual(response.status_code, 200)
        student.refresh_from_db()
        self.assertEqual((student.name, student.age, student.city), ("Rahul", 21, "Nashik"))

    def test_delete_returns_204(self):
        student = Student.objects.create(**RAHUL)
        response = self.client.delete(f'/rest_app/delete_student/{student.pk}/')
        self.assertEqual(response.status_code, 204)
        self.assertEqual(Student.objects.count(), 0)

    def test_missing_id_returns_404_for_put_patch_delete(self):
        self.assertEqual(self.client.put('/rest_app/update_student/99/', RAHUL, format='json').status_code, 404)
        self.assertEqual(
            self.client.patch('/rest_app/partial_update_student/99/', {"city": "X"}, format='json').status_code, 404)
        self.assertEqual(self.client.delete('/rest_app/delete_student/99/').status_code, 404)

    def test_wrong_method_returns_405(self):
        self.assertEqual(self.client.get('/rest_app/add_student/').status_code, 405)
        self.assertEqual(self.client.post('/rest_app/display_student/', RAHUL, format='json').status_code, 405)

    def test_non_integer_id_does_not_match_the_url(self):
        self.assertEqual(self.client.delete('/rest_app/delete_student/abc/').status_code, 404)
