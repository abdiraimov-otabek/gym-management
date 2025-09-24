from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.db import transaction
from django_tenants.utils import tenant_context
from .models import GymTenant, GymDomain
from .forms import GymTenantForm


@login_required
def tenant_list(request):
    """List all tenants owned by the current user"""
    tenants = GymTenant.objects.filter(owner=request.user)
    context = {"tenants": tenants, "title": "My Gyms"}
    return render(request, "tenants/tenant_list.html", context)


@login_required
def create_tenant(request):
    """Create a new tenant (gym)"""
    if request.method == "POST":
        form = GymTenantForm(request.POST, request.FILES)
        if form.is_valid():
            tenant = form.save(commit=False)
            tenant.owner = request.user

            # Create the tenant schema
            tenant.save()

            # Create default domain
            domain = GymDomain.objects.create(
                domain=f"{tenant.slug}.localhost",  # For development
                tenant=tenant,
                is_primary=True,
            )

            messages.success(request, f'Gym "{tenant.name}" created successfully!')
            return redirect("tenants:tenant_detail", tenant_slug=tenant.slug)
    else:
        form = GymTenantForm()

    context = {"form": form, "title": "Create New Gym"}
    return render(request, "tenants/create_tenant.html", context)


@login_required
def tenant_detail(request, tenant_slug):
    """View tenant details"""
    tenant = get_object_or_404(GymTenant, slug=tenant_slug, owner=request.user)

    # Get tenant statistics
    with tenant_context(tenant):
        from django.contrib.auth.models import User
        from registration.models import Registers, Trainers
        from memberships.models import Payment, Plan
        from attendance.models import AttendanceRecord

        stats = {
            "total_members": Registers.objects.count(),
            "total_trainers": Trainers.objects.count(),
            "total_plans": Plan.objects.count(),
            "active_payments": Payment.objects.filter(
                expiry_date__gte=timezone.now().date()
            ).count(),
            "today_attendance": AttendanceRecord.objects.filter(
                date=timezone.now().date()
            ).count(),
        }

    context = {"tenant": tenant, "stats": stats, "title": f"{tenant.name} - Details"}
    return render(request, "tenants/tenant_detail.html", context)


@login_required
def edit_tenant(request, tenant_slug):
    """Edit tenant information"""
    tenant = get_object_or_404(GymTenant, slug=tenant_slug, owner=request.user)

    if request.method == "POST":
        form = GymTenantForm(request.POST, request.FILES, instance=tenant)
        if form.is_valid():
            form.save()
            messages.success(request, f'Gym "{tenant.name}" updated successfully!')
            return redirect("tenants:tenant_detail", tenant_slug=tenant.slug)
    else:
        form = GymTenantForm(instance=tenant)

    context = {"form": form, "tenant": tenant, "title": f"Edit {tenant.name}"}
    return render(request, "tenants/edit_tenant.html", context)


@login_required
def delete_tenant(request, tenant_slug):
    """Delete a tenant"""
    tenant = get_object_or_404(GymTenant, slug=tenant_slug, owner=request.user)

    if request.method == "POST":
        tenant_name = tenant.name
        tenant.delete()
        messages.success(request, f'Gym "{tenant_name}" deleted successfully!')
        return redirect("tenants:tenant_list")

    context = {"tenant": tenant, "title": f"Delete {tenant.name}"}
    return render(request, "tenants/delete_tenant.html", context)


@login_required
def tenant_dashboard(request, tenant_slug):
    """Tenant dashboard with statistics"""
    tenant = get_object_or_404(GymTenant, slug=tenant_slug, owner=request.user)

    # Get comprehensive statistics
    with tenant_context(tenant):
        from django.contrib.auth.models import User
        from django.utils import timezone
        from registration.models import Registers, Trainers
        from memberships.models import Payment, Plan
        from attendance.models import AttendanceRecord
        from measurements.models import Measurements

        # Basic counts
        stats = {
            "total_members": Registers.objects.count(),
            "total_trainers": Trainers.objects.count(),
            "total_plans": Plan.objects.count(),
            "total_exercises": (
                Exercise.objects.count()
                if "workout_setup" in settings.TENANT_APPS
                else 0
            ),
        }

        # Payment statistics
        payments = Payment.objects.all()
        stats["total_payments"] = payments.count()
        stats["total_revenue"] = sum(p.amount for p in payments)
        stats["active_payments"] = payments.filter(
            expiry_date__gte=timezone.now().date()
        ).count()

        # Attendance statistics
        stats["today_attendance"] = AttendanceRecord.objects.filter(
            date=timezone.now().date()
        ).count()
        stats["this_week_attendance"] = AttendanceRecord.objects.filter(
            date__gte=timezone.now().date() - timezone.timedelta(days=7)
        ).count()

        # Recent activity
        recent_members = Registers.objects.order_by("-join_date")[:5]
        recent_payments = Payment.objects.order_by("-payment_date")[:5]
        recent_attendance = AttendanceRecord.objects.order_by("-date")[:10]

    context = {
        "tenant": tenant,
        "stats": stats,
        "recent_members": recent_members,
        "recent_payments": recent_payments,
        "recent_attendance": recent_attendance,
        "title": f"{tenant.name} - Dashboard",
    }
    return render(request, "tenants/tenant_dashboard.html", context)


@require_http_methods(["POST"])
@login_required
def toggle_tenant_status(request, tenant_slug):
    """Toggle tenant active status"""
    tenant = get_object_or_404(GymTenant, slug=tenant_slug, owner=request.user)
    tenant.is_active = not tenant.is_active
    tenant.save()

    status = "activated" if tenant.is_active else "deactivated"
    return JsonResponse(
        {
            "success": True,
            "message": f'Gym "{tenant.name}" has been {status}.',
            "is_active": tenant.is_active,
        }
    )
