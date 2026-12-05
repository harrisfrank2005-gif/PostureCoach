from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.utils import timezone

from .models import CheckIn, Exercise, Profile


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("An account with this email already exists.")
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user


class ExerciseForm(forms.ModelForm):
    class Meta:
        model = Exercise
        fields = ["name", "category", "difficulty", "description", "common_mistakes", "correction_tips",
                  "image", "image_incorrect", "animation", "video_url", "video_file"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
            "common_mistakes": forms.Textarea(attrs={"rows": 4}),
            "correction_tips": forms.Textarea(attrs={"rows": 4}),
        }


class CheckInForm(forms.ModelForm):
    class Meta:
        model = CheckIn
        fields = ["exercise", "date", "posture_rating", "issue_noticed", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
            "posture_rating": forms.NumberInput(attrs={"min": 1, "max": 10}),
            "notes": forms.Textarea(attrs={"rows": 3, "maxlength": 300}),
        }

    def clean_date(self):
        date = self.cleaned_data["date"]
        if date > timezone.localdate():
            raise forms.ValidationError("The date cannot be in the future.")
        return date


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["photo", "level", "goal"]
