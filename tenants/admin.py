from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import GymTenant, GymDomain


@admin.register(GymTenant)
class GymTenantAdmin(ModelAdmin):
    list_display = (
        "name",
        "slug",
        "owner",
        "subscription_plan",
        "is_active",
        "is_subscription_active",
        "created_at",
    )
    list_filter = (
        "subscription_plan",
        "is_active",
        "created_at",
        "subscription_start_date",
    )
    search_fields = ("name", "slug", "owner__username", "owner__email", "email")
    date_hierarchy = "created_at"
    ordering = ("-created_at",)

    fieldsets = (
        ("Basic Information", {"fields": ("name", "slug", "description", "owner")}),
        ("Contact Information", {"fields": ("address", "phone", "email", "website")}),
        (
            "Subscription",
            {
                "fields": (
                    "subscription_plan",
                    "subscription_start_date",
                    "subscription_end_date",
                    "is_active",
                )
            },
        ),
        (
            "Settings",
            {"fields": ("timezone", "currency", "language"), "classes": ("collapse",)},
        ),
        (
            "Branding",
            {
                "fields": ("logo", "primary_color", "secondary_color"),
                "classes": ("collapse",),
            },
        ),
    )

    readonly_fields = ("created_at", "updated_at")

    def get_queryset(self, request):
        """Filter tenants based on user permissions"""
        qs = super().get_queryset(request)
        if not request.user.is_superuser:
            # Non-superusers can only see their own tenants
            qs = qs.filter(owner=request.user)
        return qs


@admin.register(GymDomain)
class GymDomainAdmin(ModelAdmin):
    list_display = ("domain", "tenant", "is_primary")
    list_filter = ("is_primary", "tenant")
    search_fields = ("domain", "tenant__name")
    ordering = ("domain",)

    fieldsets = (
        ("Domain Information", {"fields": ("domain", "tenant", "is_primary")}),
    )
