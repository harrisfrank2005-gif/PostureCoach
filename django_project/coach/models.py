from django.contrib.auth.models import User
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.urls import reverse
from django.utils import timezone

from .validators import validate_image_file, validate_profile_photo, validate_video_file


class Exercise(models.Model):
    CATEGORIES = [
        ("strength", "Strength"),
        ("core", "Core"),
        ("desk", "Desk / Office"),
        ("mobility", "Mobility"),
    ]
    LEVELS = [("Beginner", "Beginner"), ("Intermediate", "Intermediate"), ("Advanced", "Advanced")]

    name = models.CharField(max_length=100, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORIES)
    difficulty = models.CharField(max_length=20, choices=LEVELS, default="Beginner")
    description = models.TextField()
    common_mistakes = models.TextField(help_text="One mistake per line")
    correction_tips = models.TextField(help_text="One tip per line")
    image = models.ImageField("Correct form image", upload_to="exercises/", blank=True,
                              validators=[validate_image_file])
    image_incorrect = models.ImageField("Incorrect form image", upload_to="exercises/", blank=True,
                                        validators=[validate_image_file])
    animation = models.ImageField("Animated demo (GIF)", upload_to="exercises/", blank=True,
                                  validators=[validate_image_file])
    video_url = models.URLField("YouTube link", blank=True, help_text="Paste a YouTube watch/share link")
    video_file = models.FileField("Video file", upload_to="videos/", blank=True,
                                  validators=[validate_video_file])
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name="exercises")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("exercise_detail", args=[self.pk])

    @property
    def mistakes_list(self):
        return [m.strip() for m in self.common_mistakes.splitlines() if m.strip()]

    @property
    def tips_list(self):
        return [t.strip() for t in self.correction_tips.splitlines() if t.strip()]

    @property
    def embed_url(self):
        """Turn a normal YouTube link into an embeddable one."""
        url = self.video_url.strip()
        if "youtube.com/watch" in url and "v=" in url:
            return "https://www.youtube.com/embed/" + url.split("v=")[1].split("&")[0]
        if "youtu.be/" in url:
            return "https://www.youtube.com/embed/" + url.split("youtu.be/")[1].split("?")[0]
        if "youtube.com/embed/" in url:
            return url
        return ""


class CheckIn(models.Model):
    ISSUES = [
        ("No issue", "No issue - good form!"),
        ("Rounded back", "Rounded back"),
        ("Forward head", "Forward head"),
        ("Hunched shoulders", "Hunched shoulders"),
        ("Knees caving in", "Knees caving in"),
        ("Hips sagging", "Hips sagging"),
        ("Arched lower back", "Arched lower back"),
        ("Other", "Other"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="checkins")
    exercise = models.ForeignKey(Exercise, on_delete=models.CASCADE, related_name="checkins")
    posture_rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)], help_text="1 = poor, 10 = perfect")
    issue_noticed = models.CharField(max_length=50, choices=ISSUES)
    notes = models.TextField(blank=True, max_length=300)
    date = models.DateField(default=timezone.localdate)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-id"]

    def __str__(self):
        return f"{self.user.username} - {self.exercise.name} ({self.posture_rating}/10)"


class Profile(models.Model):
    LEVELS = [("Beginner", "Beginner"), ("Intermediate", "Intermediate"), ("Advanced", "Advanced")]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    photo = models.ImageField(upload_to="profiles/", blank=True, validators=[validate_profile_photo])
    level = models.CharField(max_length=20, choices=LEVELS, default="Beginner")
    goal = models.CharField(max_length=150, blank=True, help_text="e.g. Fix my desk posture")

    def __str__(self):
        return f"Profile of {self.user.username}"


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.get_or_create(user=instance)
