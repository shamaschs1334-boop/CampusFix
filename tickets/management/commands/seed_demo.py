from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from tickets.models import Category, Ticket


class Command(BaseCommand):
    help = "Create sample categories, users, and tickets for the CampusFix assessment."

    def handle(self, *args, **options):
        User = get_user_model()

        network, _ = Category.objects.get_or_create(name="Network")
        hardware, _ = Category.objects.get_or_create(name="Hardware")
        software, _ = Category.objects.get_or_create(name="Software")

        staff, created = User.objects.get_or_create(
            username="staff1",
            defaults={"email": "staff1@example.com", "is_staff": True},
        )
        if created:
            staff.set_password("Staff12345")
            staff.save()
        elif not staff.is_staff:
            staff.is_staff = True
            staff.save(update_fields=["is_staff"])

        student, created = User.objects.get_or_create(
            username="student1",
            defaults={"email": "student1@example.com"},
        )
        if created:
            student.set_password("Student12345")
            student.save()

        demo_tickets = [
            {
                "title": "Slow Wi-Fi in the computer lab",
                "description": "The wireless internet connection is very slow in the computer lab.",
                "priority": "high",
                "category": network,
                "reporter": student,
            },
            {
                "title": "Broken classroom projector",
                "description": "The projector does not turn on in the main lecture room.",
                "priority": "medium",
                "category": hardware,
                "reporter": staff,
            },
            {
                "title": "Software installation problem",
                "description": "The required programming software is missing from a lab PC.",
                "priority": "low",
                "category": software,
                "reporter": student,
            },
        ]

        created_count = 0
        for item in demo_tickets:
            _, created = Ticket.objects.get_or_create(
                title=item["title"],
                reporter=item["reporter"],
                defaults=item,
            )
            created_count += int(created)

        self.stdout.write(self.style.SUCCESS(
            f"Demo data ready. {created_count} sample ticket(s) created."
        ))
        self.stdout.write("Staff login: staff1 / Staff12345")
        self.stdout.write("Student login: student1 / Student12345")
