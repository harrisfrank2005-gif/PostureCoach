from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.core.paginator import Paginator
from django.db.models import Avg, Count, Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import CheckInForm, ExerciseForm, ProfileForm, SignUpForm
from .models import CheckIn, Exercise, Profile


def _paginate(request, queryset, per_page):
    """Exp 8: returns (page, extra_query_string) so filters survive page changes."""
    page = Paginator(queryset, per_page).get_page(request.GET.get("page"))
    params = request.GET.copy()
    params.pop("page", None)
    qs = params.urlencode()
    return page, (qs + "&") if qs else ""


# ---------- Public pages ----------
def home(request):
    context = {
        "featured": Exercise.objects.order_by("-created_at")[:3],
        "exercise_count": Exercise.objects.count(),
        "checkin_count": CheckIn.objects.count(),
        "user_count": User.objects.count(),
    }
    return render(request, "coach/home.html", context)


# ---------- Exercises (CRUD) ----------
def exercise_list(request):
    exercises = Exercise.objects.all()
    q = request.GET.get("q", "").strip()
    category = request.GET.get("category", "")
    if q:
        exercises = exercises.filter(Q(name__icontains=q) | Q(description__icontains=q))
    if category:
        exercises = exercises.filter(category=category)
    page, qs = _paginate(request, exercises, 4)
    return render(request, "coach/exercise_list.html", {
        "page_obj": page, "qs": qs, "q": q, "category": category,
        "categories": Exercise.CATEGORIES,
    })


def exercise_detail(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    stats = exercise.checkins.aggregate(avg=Avg("posture_rating"), n=Count("id"))
    can_edit = request.user.is_authenticated and (request.user.is_staff or exercise.created_by == request.user)
    return render(request, "coach/exercise_detail.html", {
        "exercise": exercise, "stats": stats, "can_edit": can_edit,
    })


@login_required
def exercise_create(request):
    form = ExerciseForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        exercise = form.save(commit=False)
        exercise.created_by = request.user
        exercise.save()
        messages.success(request, f'"{exercise.name}" was added.')
        return redirect(exercise)
    return render(request, "coach/exercise_form.html", {"form": form, "title": "Add an exercise"})


@login_required
def exercise_update(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    if not (request.user.is_staff or exercise.created_by == request.user):
        messages.error(request, "You can only edit exercises you added.")
        return redirect(exercise)
    form = ExerciseForm(request.POST or None, request.FILES or None, instance=exercise)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Exercise updated.")
        return redirect(exercise)
    return render(request, "coach/exercise_form.html", {"form": form, "title": f"Edit {exercise.name}"})


@login_required
def exercise_delete(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk)
    if not (request.user.is_staff or exercise.created_by == request.user):
        messages.error(request, "You can only delete exercises you added.")
        return redirect(exercise)
    if request.method == "POST":
        exercise.delete()
        messages.success(request, "Exercise deleted.")
        return redirect("exercise_list")
    return render(request, "coach/confirm_delete.html", {
        "object_name": exercise.name, "cancel_url": exercise.get_absolute_url()})


# ---------- Check-ins (CRUD, per user) ----------
@login_required
def checkin_list(request):
    checkins = CheckIn.objects.filter(user=request.user).select_related("exercise")
    exercise_id = request.GET.get("exercise", "")
    if exercise_id.isdigit():
        checkins = checkins.filter(exercise_id=exercise_id)
    page, qs = _paginate(request, checkins, 5)
    return render(request, "coach/checkin_list.html", {
        "page_obj": page, "qs": qs, "exercises": Exercise.objects.all(), "selected": exercise_id,
    })


@login_required
def checkin_create(request):
    initial = {}
    if request.GET.get("exercise", "").isdigit():
        initial["exercise"] = request.GET["exercise"]
    form = CheckInForm(request.POST or None, initial=initial)
    if request.method == "POST" and form.is_valid():
        checkin = form.save(commit=False)
        checkin.user = request.user
        checkin.save()
        messages.success(request, "Check-in saved. Keep it up!")
        return redirect("checkin_list")
    return render(request, "coach/checkin_form.html", {"form": form, "title": "New posture check-in"})


@login_required
def checkin_update(request, pk):
    checkin = get_object_or_404(CheckIn, pk=pk, user=request.user)
    form = CheckInForm(request.POST or None, instance=checkin)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Check-in updated.")
        return redirect("checkin_list")
    return render(request, "coach/checkin_form.html", {"form": form, "title": "Edit check-in"})


@login_required
def checkin_delete(request, pk):
    checkin = get_object_or_404(CheckIn, pk=pk, user=request.user)
    if request.method == "POST":
        checkin.delete()
        messages.success(request, "Check-in deleted.")
        return redirect("checkin_list")
    return render(request, "coach/confirm_delete.html", {
        "object_name": f"{checkin.exercise.name} check-in on {checkin.date}",
        "cancel_url": "/checkins/"})


@login_required
def dashboard(request):
    checkins = CheckIn.objects.filter(user=request.user).select_related("exercise")
    recent = list(checkins.order_by("-date", "-id")[:10])[::-1]
    by_exercise = checkins.values("exercise__name").annotate(avg=Avg("posture_rating")).order_by("exercise__name")
    top_issue = (checkins.exclude(issue_noticed="No issue").values("issue_noticed")
                 .annotate(n=Count("id")).order_by("-n").first())
    chart_data = {
        "labels": [c.date.strftime("%d %b") for c in recent],
        "ratings": [c.posture_rating for c in recent],
        "ex_labels": [row["exercise__name"] for row in by_exercise],
        "ex_avgs": [round(row["avg"], 1) for row in by_exercise],
    }
    avg = checkins.aggregate(a=Avg("posture_rating"))["a"]
    return render(request, "coach/dashboard.html", {
        "chart_data": chart_data,
        "total": checkins.count(),
        "average": round(avg, 1) if avg else None,
        "top_issue": top_issue["issue_noticed"] if top_issue else None,
    })


# ---------- Auth & profile ----------
def signup(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Welcome to PostureCoach, {user.username}!")
        return redirect("home")
    return render(request, "coach/signup.html", {"form": form})


@login_required
def profile(request):
    profile_obj, _ = Profile.objects.get_or_create(user=request.user)
    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile_obj)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile_obj)
    return render(request, "coach/profile.html", {
        "form": form, "profile": profile_obj,
        "checkin_total": CheckIn.objects.filter(user=request.user).count(),
    })
