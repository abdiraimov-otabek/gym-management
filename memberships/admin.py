from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Plan, Payment

# Register your models here.


@admin.register(Plan)
class PlanAdmin(ModelAdmin):
    list_display = ("name", "price", "duration")
    list_filter = ("duration",)
    search_fields = ("name", "description")
    ordering = ("name",)


@admin.register(Payment)
class PaymentAdmin(ModelAdmin):
    list_display = (
        "user",
        "plan",
        "amount",
        "payment_date",
        "start_date",
        "expiry_date",
    )
    list_filter = ("payment_date", "start_date", "expiry_date", "plan")
    search_fields = ("user__username", "user__email", "plan__name")
    date_hierarchy = "payment_date"
    ordering = ("-payment_date",)
    fieldsets = (
        ("Payment Information", {"fields": ("user", "plan", "amount")}),
        ("Membership Period", {"fields": ("start_date", "expiry_date")}),
    )
    readonly_fields = ("payment_date",)
