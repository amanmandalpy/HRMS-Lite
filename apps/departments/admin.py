from django.contrib import admin

from apps.departments.models import Department


@admin.register(Department)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "created_at", "updated_at")
    search_fields = ("name",)
    ordering = ("name",)
