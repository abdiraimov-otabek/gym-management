from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import AttendanceRecord

# Register your models here.


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(ModelAdmin):
    list_display = ("user", "date")
    list_filter = ("date", "user")
    search_fields = ("user__username", "user__email")
    date_hierarchy = "date"
    ordering = ("-date", "user")