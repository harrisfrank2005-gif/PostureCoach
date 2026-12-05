from django.contrib import admin

from .models import CheckIn, Exercise, Profile


@admin.register(Exercise)
class ExerciseAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "difficulty", "created_at")
    list_filter = ("category", "difficulty")
    search_fields = ("name", "description")


@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ("user", "exercise", "posture_rating", "issue_noticed", "date")
    list_filter = ("exercise", "issue_noticed", "date")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "level", "goal")
