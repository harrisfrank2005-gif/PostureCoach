"""Exp 7: validation for uploaded files."""
import os

from django.core.exceptions import ValidationError

MAX_IMAGE_MB = 2
MAX_VIDEO_MB = 50


def validate_image_file(f):
    ext = os.path.splitext(f.name)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png", ".gif", ".webp"):
        raise ValidationError("Only JPG, PNG, GIF or WEBP images are allowed.")
    if f.size > MAX_IMAGE_MB * 1024 * 1024:
        raise ValidationError(f"Image is too large. Maximum size is {MAX_IMAGE_MB} MB.")


def validate_profile_photo(f):
    ext = os.path.splitext(f.name)[1].lower()
    if ext not in (".jpg", ".jpeg", ".png"):
        raise ValidationError("Profile photo must be a JPG or PNG file.")
    if f.size > MAX_IMAGE_MB * 1024 * 1024:
        raise ValidationError(f"Photo is too large. Maximum size is {MAX_IMAGE_MB} MB.")


def validate_video_file(f):
    ext = os.path.splitext(f.name)[1].lower()
    if ext not in (".mp4", ".webm", ".mov"):
        raise ValidationError("Only MP4, WEBM or MOV videos are allowed.")
    if f.size > MAX_VIDEO_MB * 1024 * 1024:
        raise ValidationError(f"Video is too large. Maximum size is {MAX_VIDEO_MB} MB.")
