from django.urls import path
from . import views

app_name = 'workout_setup'

urlpatterns = [
    path('exercises/', views.exercise_list, name='exercise_list'),
    path('exercises/add/', views.add_exercise, name='add_exercise'),
    path('exercises/<int:exercise_id>/edit/', views.edit_exercise, name='edit_exercise'),
    path('exercises/<int:exercise_id>/delete/', views.delete_exercise, name='delete_exercise'),
    path('plans/', views.workout_plan_list, name='workout_plan_list'),
    path('plans/create/', views.create_workout_plan, name='create_workout_plan'),
    path('plans/<int:plan_id>/edit/', views.edit_workout_plan, name='edit_workout_plan'),
    path('plans/<int:plan_id>/delete/', views.delete_workout_plan, name='delete_workout_plan'),
]
