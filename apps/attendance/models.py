from django.db import models
from apps.common.models import BaseModel
from apps.employees.models import Employee
from django.core.exceptions import ValidationError


class Attendance(BaseModel):

    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        HALF_DAY = "HALF_DAY", "Half Day"
        LEAVE = "LEAVE", "Leave"

    employee = models.ForeignKey(
        Employee, on_delete=models.PROTECT, related_name="attendances"
    )

    date = models.DateField()

    check_in = models.TimeField(null=True, blank=True)

    check_out = models.TimeField(null=True, blank=True)

    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PRESENT
    )

    remarks = models.TextField(blank=True)

    class Meta:
        db_table = "attendance"
        ordering = ["-date"]
        verbose_name = "Attendance"
        verbose_name_plural = "Attendances"
        constraints = [
            models.UniqueConstraint(
                fields=["employee", "date"], name="unique_employee_attendance_per_day"
            )
        ]

    def clean(self):
        super().clean()

        if self.check_in and self.check_out:
            if self.check_out <= self.check_in:
                raise ValidationError(
                    {"check_out": "Check-out time must be later than check-in time."}
                )

    def __str__(self):
        return f"{self.employee} - {self.date} - {self.status}"
