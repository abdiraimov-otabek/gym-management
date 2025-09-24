from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Measurements
from .forms import MeasurementForm


@login_required
def measurement_list(request):
    """List all measurements for the current user"""
    measurements = Measurements.objects.filter(user=request.user).order_by(
        "-date_recorded"
    )
    context = {"measurements": measurements, "title": "My Measurements"}
    return render(request, "measurements/measurement_list.html", context)


@login_required
def add_measurement(request):
    """Add a new measurement"""
    if request.method == "POST":
        form = MeasurementForm(request.POST)
        if form.is_valid():
            measurement = form.save(commit=False)
            measurement.user = request.user
            measurement.save()
            messages.success(request, "Measurement added successfully!")
            return redirect("measurements:measurement_list")
    else:
        form = MeasurementForm()

    context = {"form": form, "title": "Add Measurement"}
    return render(request, "measurements/add_measurement.html", context)


@login_required
def edit_measurement(request, measurement_id):
    """Edit an existing measurement"""
    measurement = get_object_or_404(Measurements, id=measurement_id, user=request.user)

    if request.method == "POST":
        form = MeasurementForm(request.POST, instance=measurement)
        if form.is_valid():
            form.save()
            messages.success(request, "Measurement updated successfully!")
            return redirect("measurements:measurement_list")
    else:
        form = MeasurementForm(instance=measurement)

    context = {"form": form, "measurement": measurement, "title": "Edit Measurement"}
    return render(request, "measurements/edit_measurement.html", context)


@login_required
def delete_measurement(request, measurement_id):
    """Delete a measurement"""
    measurement = get_object_or_404(Measurements, id=measurement_id, user=request.user)

    if request.method == "POST":
        measurement.delete()
        messages.success(request, "Measurement deleted successfully!")
        return redirect("measurements:measurement_list")

    context = {"measurement": measurement, "title": "Delete Measurement"}
    return render(request, "measurements/delete_measurement.html", context)
