from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Measurements

# Register your models here.


@admin.register(Measurements)
class MeasurementsAdmin(ModelAdmin):
    list_display = ("user", "height", "weight", "bmi", "date_recorded")
    list_filter = ("date_recorded", "user")
    search_fields = ("user__username", "user__email")
    date_hierarchy = "date_recorded"
    ordering = ("-date_recorded", "user")
    fieldsets = (
        ("User Information", {"fields": ("user", "date_recorded")}),
        ("Body Measurements", {"fields": ("height", "weight", "bmi")}),
        (
            "Detailed Measurements",
            {
                "fields": (
                    "bicep",
                    "forearm",
                    "shoulder",
                    "chest",
                    "waist",
                    "thigh",
                    "calf",
                ),
                "classes": ("collapse",),
            },
        ),
    )