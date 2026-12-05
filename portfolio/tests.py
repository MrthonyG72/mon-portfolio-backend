from unittest.mock import patch

from django.core import mail
from django.core.management import call_command
from django.test import TestCase, override_settings
from rest_framework.test import APIClient


class PortfolioApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        call_command("init_portfolio", "--sync")

    def test_profile_and_collections_endpoints(self):
        self.assertEqual(self.client.get("/api/v1/profile/").status_code, 200)
        skills = self.client.get("/api/v1/skills/")
        self.assertEqual(skills.status_code, 200)
        self.assertGreaterEqual(len(skills.json()), 10)

        projects = self.client.get("/api/v1/projects/")
        self.assertEqual(projects.status_code, 200)
        self.assertGreaterEqual(len(projects.json()), 6)

        experiences = self.client.get("/api/v1/experiences/")
        self.assertEqual(experiences.status_code, 200)
        self.assertGreaterEqual(len(experiences.json()), 6)

        services = self.client.get("/api/v1/services/")
        self.assertEqual(services.status_code, 200)
        self.assertEqual(len(services.json()), 5)

        achievements = self.client.get("/api/v1/achievements/")
        self.assertEqual(achievements.status_code, 200)
        self.assertEqual(len(achievements.json()), 5)

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        DEFAULT_FROM_EMAIL="Portfolio Anzouan <anzouangomisthony@gmail.com>",
        CONTACT_RECIPIENT_EMAIL="anzouangomisthony@gmail.com",
        CONTACT_VERIFY_EMAIL_MX=True,
    )
    @patch("portfolio.serializer.domain_can_receive_email", return_value=True)
    def test_contact_creation_accepts_long_subject_and_sends_email(self, mock_mx):
        res = self.client.post(
            "/api/v1/contacts/create/",
            {
                "full_name": "Recruteur Tech",
                "email": "recruteur@entreprise-reelle.ci",
                "object": "Proposition d'opportunité Ingénieur Logiciel Full-Stack & IA",
                "message": "Bonjour Anzouan, votre parcours et vos prix en hackathon nous intéressent beaucoup.",
            },
            format="json",
        )
        self.assertEqual(res.status_code, 201)
        mock_mx.assert_called_once_with("entreprise-reelle.ci")
        self.assertEqual(len(mail.outbox), 1)
        sent = mail.outbox[0]
        self.assertEqual(sent.to, ["anzouangomisthony@gmail.com"])
        self.assertEqual(sent.reply_to, ["recruteur@entreprise-reelle.ci"])
        self.assertIn("Proposition d'opportunité", sent.subject)
        self.assertIn("Recruteur Tech", sent.body)
        self.assertEqual(len(sent.alternatives), 1)
        self.assertEqual(sent.alternatives[0][1], "text/html")

    @override_settings(
        EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
        CONTACT_VERIFY_EMAIL_MX=True,
    )
    def test_contact_rejects_disposable_and_nonexistent_domains(self):
        res_disposable = self.client.post(
            "/api/v1/contacts/create/",
            {
                "full_name": "Test Jetable",
                "email": "fake@yopmail.com",
                "object": "Test",
                "message": "Un message de test avec une adresse jetable.",
            },
            format="json",
        )
        self.assertEqual(res_disposable.status_code, 400)
        self.assertIn("email", res_disposable.json())
        self.assertEqual(len(mail.outbox), 0)

        with patch("portfolio.serializer.domain_can_receive_email", return_value=False):
            res_fake = self.client.post(
                "/api/v1/contacts/create/",
                {
                    "full_name": "Test Faux Domaine",
                    "email": "user@fauxdomaine123.xyz",
                    "object": "Test",
                    "message": "Un message avec un domaine qui n'existe pas.",
                },
                format="json",
            )
            self.assertEqual(res_fake.status_code, 400)
            self.assertIn("email", res_fake.json())
            self.assertEqual(len(mail.outbox), 0)
