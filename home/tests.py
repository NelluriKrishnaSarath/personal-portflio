from urllib.parse import urlsplit, parse_qs
from django.test import TestCase, override_settings
from django.core import mail
from .models import Message


@override_settings(WHATSAPP_NUMBER="919876543210")
class ContactTests(TestCase):
    def test_page(self):
        response = self.client.get("/")
        self.assertContains(response, "Continue to WhatsApp")
        self.assertNotContains(response, 'name="email"')

    def test_redirect(self):
        text = "Python & Django? #1 + తెలుగు"
        response = self.client.post("/", {"name": "Ravi", "message": text, "number":"1111111"})
        self.assertEqual(response.status_code, 302)
        url = urlsplit(response.url)
        self.assertEqual((url.scheme, url.netloc, url.path), ("https", "wa.me", "/919876543210"))
        self.assertEqual(parse_qs(url.query)["text"], ["Hi Krishna, this is Ravi. I found your portfolio.\n\n" + text])
        self.assertFalse(mail.outbox)
        self.assertFalse(Message.objects.exists())

    def test_empty(self):
        response = self.client.post("/", {"name":"Ravi", "message":"  "})
        self.assertTrue(response.context["form"].errors)

    @override_settings(WHATSAPP_NUMBER="")
    def test_missing_number(self):
        response = self.client.post("/", {"name":"Ravi", "message":"Hello"})
        self.assertContains(response, "currently unavailable")
