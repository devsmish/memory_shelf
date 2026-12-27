from django.contrib.auth import get_user_model
from django.test import TestCase


class SetupTests(TestCase):
    def test_new_user_speaks_english_by_default(self):
        user = get_user_model().objects.create_user("anna", password="test-pass-123")
        self.assertEqual(user.language, "en")

    def test_admin_requires_login(self):
        response = self.client.get("/admin/")
        self.assertEqual(response.status_code, 302)
