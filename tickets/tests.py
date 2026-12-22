from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from .models import Category, Ticket


class CampusFixTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.user = User.objects.create_user(username="owner", password="test-pass-123")
        self.other = User.objects.create_user(username="other", password="test-pass-123")
        self.category = Category.objects.create(name="Network")
        self.ticket = Ticket.objects.create(
            title="Wi-Fi issue",
            description="Wi-Fi is slow.",
            category=self.category,
            reporter=self.user,
        )

    def test_ticket_defaults_to_medium(self):
        self.assertEqual(self.ticket.priority, "medium")

    def test_category_with_ticket_is_protected(self):
        from django.db.models import ProtectedError
        with self.assertRaises(ProtectedError):
            self.category.delete()

    def test_owner_can_edit_ticket(self):
        self.client.login(username="owner", password="test-pass-123")
        response = self.client.get(reverse("ticket_update", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_edit_ticket(self):
        self.client.login(username="other", password="test-pass-123")
        response = self.client.get(reverse("ticket_update", args=[self.ticket.pk]))
        self.assertEqual(response.status_code, 403)
