from django.db import models
from django.contrib.auth.models import User
from django_tenants.models import TenantMixin, DomainMixin


class GymTenant(TenantMixin):
    """
    Tenant model representing a gym organization.
    Each tenant (gym) has completely isolated data.
    """

    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, help_text="Used in subdomain")
    schema_name = models.CharField(
        max_length=63, unique=True, help_text="Database schema name"
    )
    description = models.TextField(blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="owned_gyms")

    # Gym specific information
    address = models.TextField()
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    website = models.URLField(blank=True)

    # Subscription and billing
    subscription_plan = models.CharField(
        max_length=50,
        choices=[
            ("basic", "Basic"),
            ("premium", "Premium"),
            ("enterprise", "Enterprise"),
        ],
        default="basic",
    )
    subscription_start_date = models.DateField(auto_now_add=True)
    subscription_end_date = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    # Settings
    timezone = models.CharField(max_length=50, default="UTC")
    currency = models.CharField(max_length=3, default="USD")
    language = models.CharField(max_length=5, default="en")

    # Branding
    logo = models.ImageField(upload_to="tenant_logos/", blank=True, null=True)
    primary_color = models.CharField(max_length=7, default="#3B82F6")  # Hex color
    secondary_color = models.CharField(max_length=7, default="#1E40AF")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    auto_create_schema = True
    auto_drop_schema = True

    class Meta:
        db_table = "gym_tenants"
        verbose_name = "Gym Tenant"
        verbose_name_plural = "Gym Tenants"

    def __str__(self):
        return self.name

    @property
    def is_subscription_active(self):
        """Check if subscription is still active"""
        if not self.is_active:
            return False
        if not self.subscription_end_date:
            return True
        from django.utils import timezone

        return timezone.now().date() <= self.subscription_end_date


class GymDomain(DomainMixin):
    """
    Domain model for tenant subdomains.
    Each tenant can have multiple domains/subdomains.
    """

    tenant = models.ForeignKey(
        GymTenant, on_delete=models.CASCADE, related_name="domains"
    )

    class Meta:
        db_table = "gym_domains"
        verbose_name = "Gym Domain"
        verbose_name_plural = "Gym Domains"

    def __str__(self):
        return f"{self.domain} -> {self.tenant.name}"
