from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Registers, Trainers

# Register your models here.


@admin.register(Registers)
class RegistersAdmin(ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "email",
        "mobile_number",
        "sex",
        "age",
        "join_date",
    )
    list_filter = ("sex", "join_date", "age")
    search_fields = ("first_name", "last_name", "email", "mobile_number")
    date_hierarchy = "join_date"
    ordering = ("last_name", "first_name")
    fieldsets = (
        (
            "Personal Information",
            {"fields": ("user", "first_name", "last_name", "sex", "age")},
        ),
        ("Contact Information", {"fields": ("email", "mobile_number", "address")}),
        ("Membership Information", {"fields": ("join_date",)}),
    )


@admin.register(Trainers)
class TrainersAdmin(ModelAdmin):
    list_display = (
        "first_name",
        "last_name",
        "email",
        "mobile_number",
        "sex",
        "age",
        "hire_date",
    )
    list_filter = ("sex", "hire_date", "age")
    search_fields = ("first_name", "last_name", "email", "mobile_number")
    date_hierarchy = "hire_date"
    ordering = ("last_name", "first_name")
    fieldsets = (
        (
            "Personal Information",
            {"fields": ("user", "first_name", "last_name", "sex", "age")},
        ),
        ("Contact Information", {"fields": ("email", "mobile_number")}),
        ("Employment Information", {"fields": ("hire_date",)}),
    )
