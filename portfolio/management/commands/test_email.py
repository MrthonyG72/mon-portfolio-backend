from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.core.management.base import BaseCommand, CommandError


class Command(BaseCommand):
    help = "Envoie un email de test vers CONTACT_RECIPIENT_EMAIL pour vérifier la configuration Gmail SMTP."

    def handle(self, *args, **options):
        user = settings.EMAIL_HOST_USER
        password = settings.EMAIL_HOST_PASSWORD
        recipient = settings.CONTACT_RECIPIENT_EMAIL
        from_email = settings.DEFAULT_FROM_EMAIL

        if not user or not password:
            raise CommandError(
                "EMAIL_HOST_USER ou EMAIL_HOST_PASSWORD est vide.\n"
                "Crée un fichier .env à la racine du backend (voir .env.example) ou configure "
                "les variables d'environnement sur Render avec un Mot de passe d'application Google."
            )

        self.stdout.write(f"Envoi d'un email de test via {settings.EMAIL_HOST}:{settings.EMAIL_PORT} vers {recipient}...")

        msg = EmailMultiAlternatives(
            subject="[Portfolio] Test de réception email Gmail",
            body=(
                "Félicitations ! La connexion entre ton portfolio et ta boîte Gmail "
                f"({recipient}) fonctionne parfaitement."
            ),
            from_email=from_email,
            to=[recipient],
        )
        msg.attach_alternative(
            "<p><strong>Félicitations !</strong> La connexion entre ton portfolio et ta boîte Gmail "
            f"(<code>{recipient}</code>) fonctionne parfaitement.</p>",
            "text/html",
        )
        try:
            msg.send(fail_silently=False)
        except Exception as exc:
            raise CommandError(
                f"Échec de l'envoi SMTP : {exc}\n"
                "Vérifie que tu utilises bien un Mot de passe d'application Google (16 caractères) "
                "et non ton mot de passe Gmail habituel."
            ) from exc

        self.stdout.write(self.style.SUCCESS(f"Email de test envoyé avec succès à {recipient} !"))
