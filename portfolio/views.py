import logging

from rest_framework import generics, permissions
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView
from rest_framework.response import Response
from drf_spectacular.utils import extend_schema
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.utils.html import escape

logger = logging.getLogger(__name__)

from .models import (
    Profile,
    Skill,
    Project,
    Experience,
    Service,
    PriseDeContact,
    SocialNetwork,
    Location,
    Achievement,
)
from .serializer import (
    ProfileSerializer,
    SkillSerializer,
    ProjectSerializer,
    ExperienceSerializer,
    ServiceSerializer,
    PriseDeContactSerializer,
    SocialNetworkSerializer,
    LocationSerializer,
    AchievementSerializer,
)


# Profile: retourne le premier profil ou null
@extend_schema(tags=["Profile"])
class ProfileDetailView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        profile = Profile.objects.first()
        if not profile:
            return Response(None)
        return Response(ProfileSerializer(profile, context={'request': request}).data)


@extend_schema(tags=["Skills"])
class SkillListView(generics.ListAPIView):
    queryset = Skill.objects.all()
    serializer_class = SkillSerializer
    permission_classes = [permissions.AllowAny]


# Projects
@extend_schema(tags=["Projects"])
class ProjectListView(generics.ListAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Projects"])
class ProjectCreateView(generics.CreateAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Projects"])
class ProjectDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]


# Experiences
@extend_schema(tags=["Experiences"])
class ExperienceListView(generics.ListAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Experiences"])
class ExperienceCreateView(generics.CreateAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Experiences"])
class ExperienceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Experience.objects.all()
    serializer_class = ExperienceSerializer
    permission_classes = [permissions.AllowAny]


# Services
@extend_schema(tags=["Services"])
class ServiceListView(generics.ListAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Services"])
class ServiceCreateView(generics.CreateAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Services"])
class ServiceDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]


# Contact
@extend_schema(tags=["Contacts"])
class PriseDeContactListView(generics.ListAPIView):
    queryset = PriseDeContact.objects.all()
    serializer_class = PriseDeContactSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Contacts"])
class PriseDeContactCreateView(generics.CreateAPIView):
    queryset = PriseDeContact.objects.all()
    serializer_class = PriseDeContactSerializer
    permission_classes = [permissions.AllowAny]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "contact"

    def perform_create(self, serializer):
        contact = serializer.save()
        subject = f"[Portfolio] {contact.object}"
        text_body = (
            f"Nouveau message reçu depuis ton portfolio\n"
            f"{'=' * 44}\n\n"
            f"Nom    : {contact.full_name}\n"
            f"Email  : {contact.email}\n"
            f"Objet  : {contact.object}\n\n"
            f"Message :\n{contact.message}\n\n"
            f"---\n"
            f"Astuce : clique directement sur « Répondre » pour écrire à {contact.email}."
        )
        html_message = escape(contact.message).replace("\n", "<br>")
        html_body = f"""
        <div style="font-family: 'Segoe UI', Arial, sans-serif; max-width: 600px; margin: 0 auto; background: #0e0e11; color: #f4f4f5; border-radius: 8px; overflow: hidden; border: 1px solid #26262c;">
          <div style="padding: 24px 28px; background: #050507; border-bottom: 2px solid #f9861a;">
            <p style="margin: 0; font-size: 11px; letter-spacing: 3px; text-transform: uppercase; color: #f9861a; font-weight: 700;">Portfolio · Nouveau contact</p>
            <h2 style="margin: 8px 0 0; font-size: 20px; font-weight: 600; color: #ffffff;">{escape(contact.object)}</h2>
          </div>
          <div style="padding: 24px 28px;">
            <table style="width: 100%; border-collapse: collapse; margin-bottom: 20px;">
              <tr>
                <td style="padding: 6px 0; color: #a1a1aa; font-size: 13px; width: 90px;">Expéditeur</td>
                <td style="padding: 6px 0; color: #ffffff; font-size: 14px; font-weight: 600;">{escape(contact.full_name)}</td>
              </tr>
              <tr>
                <td style="padding: 6px 0; color: #a1a1aa; font-size: 13px;">Email</td>
                <td style="padding: 6px 0; font-size: 14px;"><a href="mailto:{escape(contact.email)}" style="color: #f9861a; text-decoration: none;">{escape(contact.email)}</a></td>
              </tr>
            </table>
            <div style="padding: 18px 20px; background: #16161b; border-left: 3px solid #f9861a; border-radius: 4px; color: #e4e4e7; font-size: 14px; line-height: 1.65;">
              {html_message}
            </div>
            <p style="margin: 22px 0 0; font-size: 12px; color: #71717a;">
              Clique simplement sur <strong>Répondre</strong> dans Gmail pour répondre directement à {escape(contact.full_name)}.
            </p>
          </div>
        </div>
        """

        from_email = getattr(settings, "DEFAULT_FROM_EMAIL", None)
        recipient = getattr(settings, "CONTACT_RECIPIENT_EMAIL", None) or from_email
        backend = getattr(settings, "EMAIL_BACKEND", "")
        uses_smtp = backend.endswith("smtp.EmailBackend")

        if uses_smtp and (not settings.EMAIL_HOST_USER or not settings.EMAIL_HOST_PASSWORD):
            logger.warning(
                "Email non envoyé : EMAIL_HOST_USER ou EMAIL_HOST_PASSWORD manquant (message #%s enregistré en base).",
                contact.id,
            )
            return

        if from_email and recipient:
            try:
                email = EmailMultiAlternatives(
                    subject=subject,
                    body=text_body,
                    from_email=from_email,
                    to=[recipient],
                    reply_to=[contact.email],
                )
                email.attach_alternative(html_body, "text/html")
                email.send(fail_silently=False)
            except Exception:
                # On journalise l'erreur SMTP sans bloquer l'API : le message reste stocké en base.
                logger.exception("Échec de l'envoi de l'email de contact #%s", contact.id)


@extend_schema(tags=["Contacts"])
class PriseDeContactDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = PriseDeContact.objects.all()
    serializer_class = PriseDeContactSerializer
    permission_classes = [permissions.AllowAny]


# Social networks
@extend_schema(tags=["Social Networks"])
class SocialNetworkListView(generics.ListAPIView):
    queryset = SocialNetwork.objects.all()
    serializer_class = SocialNetworkSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Social Networks"])
class SocialNetworkCreateView(generics.CreateAPIView):
    queryset = SocialNetwork.objects.all()
    serializer_class = SocialNetworkSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Social Networks"])
class SocialNetworkDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = SocialNetwork.objects.all()
    serializer_class = SocialNetworkSerializer
    permission_classes = [permissions.AllowAny]


# Location
@extend_schema(tags=["Locations"])
class LocationListView(generics.ListAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Locations"])
class LocationCreateView(generics.CreateAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Locations"])
class LocationDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Location.objects.all()
    serializer_class = LocationSerializer
    permission_classes = [permissions.AllowAny]


# Achievements (Diplômes, trophées & certificats hackathons)
@extend_schema(tags=["Achievements"])
class AchievementListView(generics.ListAPIView):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer
    permission_classes = [permissions.AllowAny]


@extend_schema(tags=["Achievements"])
class AchievementDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Achievement.objects.all()
    serializer_class = AchievementSerializer
    permission_classes = [permissions.AllowAny]

