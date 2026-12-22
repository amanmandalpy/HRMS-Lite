from django.db import models
from apps.common.models import BaseModel
from apps.departments.models import Department


class Employee(BaseModel):

    employee_id = models.CharField(max_length=20, unique=True)

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)

    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)

    designation = models.CharField(max_length=100)

    department = models.ForeignKey(
        Department, on_delete=models.PROTECT, related_name="employees"
    )

    joining_date = models.DateField()

    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "employees"
        ordering = ["first_name", "last_name"]
        verbose_name = "Employee"
        verbose_name_plural = "Employees"

    def __str__(self):
        return f"{self.employee_id} - {self.first_name} {self.last_name}"
