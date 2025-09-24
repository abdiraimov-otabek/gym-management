from django.urls import path
from . import views

app_name = 'attendance'

urlpatterns = [
    path('', views.mark_attendance, name='mark_attendance'),
    path('stats/', views.attendance_stats, name='attendance_stats'),
    path('records/', views.attendance_records, name='attendance_records'),
]
