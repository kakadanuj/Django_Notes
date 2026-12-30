from django.db import models

# Day 8: a model becomes a database table


class Student(models.Model):
    roll_no = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    address = models.CharField(max_length=200)
    phone = models.CharField(max_length=15)   # text, not a number: may start with 0 or +91

    # How one object is shown as text (for example in the admin panel)
    def __str__(self):
        return self.name

    # The default table name would be database_app_student
    class Meta:
        db_table = "StudentRecord"
