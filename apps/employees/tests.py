from datetime import date

from django.test import TestCase

from apps.departments.models import Department
from apps.employees.models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            name="IT", description="Information Technology"
        )

        self.employee = Employee.objects.create(
            employee_id="EMP001",
            first_name="Rahul",
            last_name="Sharma",
            email="rahul@example.com",
            phone="9876543210",
            designation="Python Developer",
            department=self.department,
            joining_date=date(2026, 12, 22),
            is_active=True,
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.employee_id, "EMP001")
        self.assertEqual(self.employee.first_name, "Rahul")
        self.assertEqual(self.employee.last_name, "Sharma")
        self.assertEqual(self.employee.email, "rahul@example.com")
        self.assertEqual(self.employee.department, self.department)

    def test_employee_string_representation(self):
        expected_name = "EMP001 - Rahul Sharma"
        self.assertEqual(str(self.employee), expected_name)

    def test_employee_department_relationship(self):
        self.assertEqual(self.employee.department.name, "IT")
        self.assertEqual(self.department.employees.count(), 1)
