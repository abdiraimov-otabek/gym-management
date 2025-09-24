from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from tenants.models import GymTenant, GymDomain


class Command(BaseCommand):
    help = "Create a new gym tenant"

    def add_arguments(self, parser):
        parser.add_argument("--name", type=str, help="Gym name")
        parser.add_argument("--slug", type=str, help="Gym slug")
        parser.add_argument("--owner", type=str, help="Owner username")
        parser.add_argument("--email", type=str, help="Gym email")
        parser.add_argument("--phone", type=str, help="Gym phone")
        parser.add_argument("--address", type=str, help="Gym address")

    def handle(self, *args, **options):
        name = options.get("name") or "Demo Gym"
        slug = options.get("slug") or "demo-gym"
        owner_username = options.get("owner") or "admin"
        email = options.get("email") or "demo@gym.com"
        phone = options.get("phone") or "+1 (555) 123-4567"
        address = options.get("address") or "123 Demo Street, Demo City"

        try:
            owner = User.objects.get(username=owner_username)
        except User.DoesNotExist:
            self.stdout.write(
                self.style.ERROR(f'User "{owner_username}" does not exist')
            )
            return

        # Create tenant
        tenant = GymTenant.objects.create(
            name=name,
            slug=slug,
            schema_name=slug.replace("-", "_"),
            owner=owner,
            email=email,
            phone=phone,
            address=address,
            subscription_plan="basic",
            is_active=True,
        )

        # Create domain
        domain = GymDomain.objects.create(
            domain=f"{slug}.localhost", tenant=tenant, is_primary=True
        )

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created tenant "{name}" with slug "{slug}"'
            )
        )
        self.stdout.write(f"Access your gym at: http://{slug}.localhost:8000/admin/")
