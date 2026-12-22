from django.contrib import admin
from apps.employees.models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "employee_id",
        "first_name",
        "last_name",
        "email",
        "designation",
        "department",
        "joining_date",
        "is_active",
    )

    search_fields = (
        "employee_id",
        "first_name",
        "last_name",
        "email",
    )

    list_filter = (
        "department",
        "is_active",
        "joining_date",
    )

    ordering = ("first_name", "last_name")
