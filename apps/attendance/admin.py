from django import forms
from django.contrib import admin

from apps.attendance.models import Attendance


class AttendanceAdminForm(forms.ModelForm):

    class Meta:
        model = Attendance
        fields = "__all__"

    def clean(self):
        cleaned_data = super().clean()

        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")

        if check_in and check_out and check_out <= check_in:
            self.add_error(
                "check_out", "Check-out time must be later than check-in time."
            )

        return cleaned_data


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    form = AttendanceAdminForm

    list_display = (
        "id",
        "employee",
        "date",
        "check_in",
        "check_out",
        "status",
        "created_at",
    )

    search_fields = (
        "employee__employee_id",
        "employee__first_name",
        "employee__last_name",
    )

    list_filter = (
        "status",
        "date",
        "employee__department",
    )

    ordering = ("-date",)

    date_hierarchy = "date"
