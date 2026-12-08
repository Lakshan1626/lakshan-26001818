from django.core.management.base import BaseCommand
from students.models import Student

class Command(BaseCommand):
    help = "Add ten illustrative students for the CRUD demonstration."

    def handle(self, *args, **options):
        rows = [
            ("Asha Raman", "asha.raman@example.edu"),
            ("Dev Patel", "dev.patel@example.edu"),
            ("Ira Thomas", "ira.thomas@example.edu"),
            ("Kiran Das", "kiran.das@example.edu"),
            ("Maya Nair", "maya.nair@example.edu"),
            ("Nikhil Rao", "nikhil.rao@example.edu"),
            ("Priya Shah", "priya.shah@example.edu"),
            ("Rohan Iyer", "rohan.iyer@example.edu"),
            ("Sara Joseph", "sara.joseph@example.edu"),
            ("Vikram Menon", "vikram.menon@example.edu"),
        ]
        for name, email in rows:
            Student.objects.get_or_create(email=email, defaults={"name": name})
        self.stdout.write(self.style.SUCCESS("Ten sample student records are ready."))
