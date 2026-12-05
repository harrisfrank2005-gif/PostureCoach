"""Creates sample exercises with generated images + animated GIFs.
Usage: python manage.py seed_exercises"""
from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from coach import posture_art as art
from coach.models import Exercise

CATALOG = [
    dict(key="squat", name="Bodyweight Squat", category="strength", difficulty="Beginner",
         description="The foundation of lower-body training. Done right it strengthens glutes, quads and core without stressing the lower back.",
         mistakes="Rounding the lower back at the bottom\nLeaning too far forward\nHeels lifting off the floor\nKnees collapsing inwards",
         tips="Keep your chest proud and eyes forward\nPush your hips back as if sitting on a chair\nPress the floor away through your whole foot\nPush your knees out in line with your toes"),
    dict(key="plank", name="Forearm Plank", category="core", difficulty="Beginner",
         description="An isometric core hold that teaches your body to stay in one straight line from head to heels.",
         mistakes="Hips sagging towards the floor\nHips piking up too high\nLooking up and straining the neck\nHolding your breath",
         tips="Squeeze glutes and brace your abs\nElbows directly under shoulders\nKeep your gaze on the floor between your hands\nStart with 20 seconds and build up"),
    dict(key="deadlift", name="Hip Hinge Deadlift", category="strength", difficulty="Intermediate",
         description="Teaches the hip hinge, the safest way to lift anything off the ground while protecting your spine.",
         mistakes="Rounding the lower back\nPulling with the arms instead of the legs\nBar drifting away from the body\nJerking the weight off the floor",
         tips="Keep the bar close to your shins\nPush your hips back first, then bend the knees\nLock your shoulder blades down and back\nStand tall at the top without leaning back"),
    dict(key="sitting", name="Desk Sitting Posture", category="desk", difficulty="Beginner",
         description="Most of us sit for hours. A neutral seated posture prevents neck pain, back pain and tired shoulders.",
         mistakes="Slouching with a rounded upper back\nHead pushed forward towards the screen\nCrossing legs for long periods\nScreen too low or too far away",
         tips="Hips back in the chair, back supported\nFeet flat, knees at about 90 degrees\nTop of the screen at eye level\nStand and stretch every 30 minutes"),
    dict(key="standing", name="Standing Posture Reset", category="mobility", difficulty="Beginner",
         description="A quick reset for forward head and rounded shoulders. Use the wall test: heels, hips, shoulders and head all lightly touching a wall.",
         mistakes="Chin poking forward\nShoulders rolled forward\nLocking the knees\nOver-arching the lower back",
         tips="Stand with your back against a wall\nTuck the chin slightly, like making a double chin\nRoll shoulders up, back, then down\nBreathe slowly and hold for 30 seconds"),
]


class Command(BaseCommand):
    help = "Create sample exercises with generated images and animated GIFs"

    def handle(self, *args, **options):
        created = 0
        for item in CATALOG:
            if Exercise.objects.filter(name=item["name"]).exists():
                continue
            ex = Exercise(
                name=item["name"], category=item["category"], difficulty=item["difficulty"],
                description=item["description"], common_mistakes=item["mistakes"], correction_tips=item["tips"],
            )
            key = item["key"]
            ex.image.save(f"{key}_correct.png", ContentFile(art.make_png(key, "good")), save=False)
            ex.image_incorrect.save(f"{key}_incorrect.png", ContentFile(art.make_png(key, "bad")), save=False)
            ex.animation.save(f"{key}_demo.gif", ContentFile(art.make_gif(key)), save=False)
            ex.save()
            created += 1
        self.stdout.write(self.style.SUCCESS(f"Created {created} exercises."))
