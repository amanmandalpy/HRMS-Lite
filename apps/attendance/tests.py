from datetime import date, time

from django.db import IntegrityError, transaction
from django.test import TestCase

from apps.departments.models import Department
from apps.employees.models import Employee
from apps.attendance.models import Attendance
from django.core.exceptions import ValidationError


class AttendanceModelTest(TestCase):

    def setUp(self):
        self.department = Department.objects.create(
            name="IT", description="Information Technology"
        )

        self.employee = Employee.objects.create(
            employee_id="EMP001",
            first_name="Rahul",
            last_name="Sharma",
            email="rahul@example.com",
            designation="Python Developer",
            department=self.department,
            joining_date=date(2026, 12, 22),
        )

        self.attendance = Attendance.objects.create(
            employee=self.employee,
            date=date(2026, 12, 25),
            check_in=time(9, 30),
            check_out=time(18, 30),
            status=Attendance.Status.PRESENT,
        )

    def test_attendance_creation(self):
        self.assertEqual(self.attendance.employee, self.employee)
        self.assertEqual(self.attendance.status, Attendance.Status.PRESENT)
        self.assertEqual(self.attendance.check_in, time(9, 30))
        self.assertEqual(self.attendance.check_out, time(18, 30))

    def test_attendance_string_representation(self):
        expected = "EMP001 - Rahul Sharma - 2026-12-25 - PRESENT"
        self.assertEqual(str(self.attendance), expected)

    def test_employee_attendance_reverse_relationship(self):
        self.assertEqual(self.employee.attendances.count(), 1)
        self.assertEqual(self.employee.attendances.first(), self.attendance)

    def test_duplicate_daily_attendance_is_not_allowed(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Attendance.objects.create(
                    employee=self.employee,
                    date=date(2026, 12, 25),
                    status=Attendance.Status.PRESENT,
                )

    def test_check_out_must_be_later_than_check_in(self):
        self.attendance.check_out = time(9, 0)

        with self.assertRaises(ValidationError):
            self.attendance.full_clean()
