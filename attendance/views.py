from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import AttendanceRecord
from .forms import AttendanceForm


@login_required
def mark_attendance(request):
    """Mark attendance for the current user"""
    today = timezone.now().date()

    # Check if user already marked attendance today
    existing_attendance = AttendanceRecord.objects.filter(
        user=request.user, date=today
    ).first()

    if request.method == "POST":
        if existing_attendance:
            messages.warning(request, "You have already marked attendance for today!")
        else:
            form = AttendanceForm(request.POST)
            if form.is_valid():
                attendance = form.save(commit=False)
                attendance.user = request.user
                attendance.date = today
                attendance.save()
                messages.success(request, "Attendance marked successfully!")
                return redirect("attendance:mark_attendance")
    else:
        form = AttendanceForm()

    context = {
        "form": form,
        "existing_attendance": existing_attendance,
        "today": today,
        "title": "Mark Attendance",
    }
    return render(request, "attendance/mark_attendance.html", context)


@login_required
def attendance_stats(request):
    """Show attendance statistics"""
    user_attendance = AttendanceRecord.objects.filter(user=request.user).order_by(
        "-date"
    )

    # Calculate statistics
    total_days = user_attendance.count()
    this_month = user_attendance.filter(date__month=timezone.now().month).count()
    this_week = user_attendance.filter(
        date__gte=timezone.now().date() - timezone.timedelta(days=7)
    ).count()

    context = {
        "user_attendance": user_attendance[:10],  # Last 10 records
        "total_days": total_days,
        "this_month": this_month,
        "this_week": this_week,
        "title": "Attendance Statistics",
    }
    return render(request, "attendance/attendance_stats.html", context)


@login_required
def attendance_records(request):
    """Show all attendance records for the current user"""
    attendance_records = AttendanceRecord.objects.filter(user=request.user).order_by(
        "-date"
    )

    context = {
        "attendance_records": attendance_records,
        "title": "My Attendance Records",
    }
    return render(request, "attendance/attendance_records.html", context)
