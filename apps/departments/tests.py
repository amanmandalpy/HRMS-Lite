from django.test import TestCase
from apps.departments.models import Department

# Create your tests here.


class DepartmentModelTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            name="Human Resources", description="Manages employees relations."
        )

    def test_department_creation(self):
        self.assertEqual(self.department.name, "Human Resources")
        self.assertEqual(self.department.description, "Manages employees relations.")

    def test_department_string_representation(self):
        self.assertEqual(str(self.department), "Human Resources")
