from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Exercise, WorkoutPlan
from .forms import ExerciseForm, WorkoutPlanForm


@login_required
def exercise_list(request):
    """List all exercises"""
    exercises = Exercise.objects.all()
    context = {"exercises": exercises, "title": "Exercises"}
    return render(request, "workout/exercise_list.html", context)


@login_required
def add_exercise(request):
    """Add a new exercise"""
    if request.method == "POST":
        form = ExerciseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Exercise added successfully!")
            return redirect("workout_setup:exercise_list")
    else:
        form = ExerciseForm()

    context = {"form": form, "title": "Add Exercise"}
    return render(request, "workout/exercise_form.html", context)


@login_required
def edit_exercise(request, exercise_id):
    """Edit an existing exercise"""
    exercise = get_object_or_404(Exercise, id=exercise_id)

    if request.method == "POST":
        form = ExerciseForm(request.POST, instance=exercise)
        if form.is_valid():
            form.save()
            messages.success(request, "Exercise updated successfully!")
            return redirect("workout_setup:exercise_list")
    else:
        form = ExerciseForm(instance=exercise)

    context = {"form": form, "exercise": exercise, "title": "Edit Exercise"}
    return render(request, "workout/exercise_form.html", context)


@login_required
def delete_exercise(request, exercise_id):
    """Delete an exercise"""
    exercise = get_object_or_404(Exercise, id=exercise_id)

    if request.method == "POST":
        exercise.delete()
        messages.success(request, "Exercise deleted successfully!")
        return redirect("workout_setup:exercise_list")

    context = {"exercise": exercise, "title": "Delete Exercise"}
    return render(request, "workout/delete_exercise.html", context)


@login_required
def workout_plan_list(request):
    """List workout plans for the current user"""
    workout_plans = WorkoutPlan.objects.filter(user=request.user)
    context = {"workout_plans": workout_plans, "title": "My Workout Plans"}
    return render(request, "workout/workout_plan_list.html", context)


@login_required
def create_workout_plan(request):
    """Create a new workout plan"""
    if request.method == "POST":
        form = WorkoutPlanForm(request.POST)
        if form.is_valid():
            workout_plan = form.save(commit=False)
            workout_plan.user = request.user
            workout_plan.save()
            messages.success(request, "Workout plan created successfully!")
            return redirect("workout_setup:workout_plan_list")
    else:
        form = WorkoutPlanForm()

    context = {"form": form, "title": "Create Workout Plan"}
    return render(request, "workout/create_workout_plan.html", context)


@login_required
def edit_workout_plan(request, plan_id):
    """Edit an existing workout plan"""
    workout_plan = get_object_or_404(WorkoutPlan, id=plan_id, user=request.user)

    if request.method == "POST":
        form = WorkoutPlanForm(request.POST, instance=workout_plan)
        if form.is_valid():
            form.save()
            messages.success(request, "Workout plan updated successfully!")
            return redirect("workout_setup:workout_plan_list")
    else:
        form = WorkoutPlanForm(instance=workout_plan)

    context = {"form": form, "workout_plan": workout_plan, "title": "Edit Workout Plan"}
    return render(request, "workout/create_workout_plan.html", context)


@login_required
def delete_workout_plan(request, plan_id):
    """Delete a workout plan"""
    workout_plan = get_object_or_404(WorkoutPlan, id=plan_id, user=request.user)

    if request.method == "POST":
        workout_plan.delete()
        messages.success(request, "Workout plan deleted successfully!")
        return redirect("workout_setup:workout_plan_list")

    context = {"workout_plan": workout_plan, "title": "Delete Workout Plan"}
    return render(request, "workout/delete_workout_plan.html", context)
