from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Exercise, WorkoutPlan

# Register your models here.


@admin.register(Exercise)
class ExerciseAdmin(ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)


@admin.register(WorkoutPlan)
class WorkoutPlanAdmin(ModelAdmin):
    list_display = ("user", "exercise", "sets", "reps", "day_of_week")
    list_filter = ("day_of_week", "exercise")
    search_fields = ("user__username", "user__email", "exercise__name")
    ordering = ("day_of_week", "user", "exercise")
    fieldsets = (
        ("Workout Information", {"fields": ("user", "exercise", "day_of_week")}),
        ("Exercise Details", {"fields": ("sets", "reps")}),
    )