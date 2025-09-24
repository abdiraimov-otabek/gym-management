from django import forms
from django.core.exceptions import ValidationError
from .models import GymTenant


class GymTenantForm(forms.ModelForm):
    """Form for creating and editing gym tenants"""

    class Meta:
        model = GymTenant
        fields = [
            "name",
            "slug",
            "description",
            "address",
            "phone",
            "email",
            "website",
            "subscription_plan",
            "subscription_end_date",
            "timezone",
            "currency",
            "language",
            "logo",
            "primary_color",
            "secondary_color",
        ]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Enter gym name"}
            ),
            "slug": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "gym-slug (used in subdomain)",
                }
            ),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 3,
                    "placeholder": "Brief description of your gym",
                }
            ),
            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                    "placeholder": "Full address",
                }
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "+1 (555) 123-4567"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "contact@gym.com"}
            ),
            "website": forms.URLInput(
                attrs={"class": "form-control", "placeholder": "https://www.gym.com"}
            ),
            "subscription_plan": forms.Select(attrs={"class": "form-control"}),
            "subscription_end_date": forms.DateInput(
                attrs={"class": "form-control", "type": "date"}
            ),
            "timezone": forms.Select(attrs={"class": "form-control"}),
            "currency": forms.Select(attrs={"class": "form-control"}),
            "language": forms.Select(attrs={"class": "form-control"}),
            "logo": forms.FileInput(
                attrs={"class": "form-control", "accept": "image/*"}
            ),
            "primary_color": forms.TextInput(
                attrs={"class": "form-control", "type": "color"}
            ),
            "secondary_color": forms.TextInput(
                attrs={"class": "form-control", "type": "color"}
            ),
        }

    def clean_slug(self):
        slug = self.cleaned_data.get("slug")
        if slug:
            # Check if slug is already taken
            queryset = GymTenant.objects.filter(slug=slug)
            if self.instance.pk:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise ValidationError(
                    "This slug is already taken. Please choose another one."
                )

            # Validate slug format
            if not slug.replace("-", "").replace("_", "").isalnum():
                raise ValidationError(
                    "Slug can only contain letters, numbers, hyphens, and underscores."
                )

        return slug

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if email:
            # Check if email is already used
            queryset = GymTenant.objects.filter(email=email)
            if self.instance.pk:
                queryset = queryset.exclude(pk=self.instance.pk)

            if queryset.exists():
                raise ValidationError(
                    "This email is already registered with another gym."
                )

        return email


class GymTenantQuickForm(forms.ModelForm):
    """Simplified form for quick tenant creation"""

    class Meta:
        model = GymTenant
        fields = ["name", "slug", "email", "phone", "address"]
        widgets = {
            "name": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Gym Name"}
            ),
            "slug": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "gym-slug"}
            ),
            "email": forms.EmailInput(
                attrs={"class": "form-control", "placeholder": "contact@gym.com"}
            ),
            "phone": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "+1 (555) 123-4567"}
            ),
            "address": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 2,
                    "placeholder": "Full address",
                }
            ),
        }
