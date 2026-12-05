"""
Commande pour initialiser ou synchroniser le contenu du portfolio
(profil, compétences, projets, expériences, services et distinctions).

Usage :
  python manage.py init_portfolio
  python manage.py init_portfolio --sync
"""
from datetime import date
from django.core.management.base import BaseCommand
from portfolio.models import Achievement, Experience, Profile, Project, Service, Skill


DEFAULT_ABOUT = (
    "Jeune ingénieur logiciel diplômé en Sciences Informatiques (Mention Très bien), mon parcours "
    "m'a permis de développer une approche polyvalente, allant du développement d'applications web "
    "et mobiles à la conception de systèmes connectés et intelligents.\n\n"
    "J'aime apprendre, relever des défis techniques et transformer des idées en projets fonctionnels. "
    "À la recherche d'opportunités me permettant d'acquérir de nouvelles expériences et de contribuer "
    "à des projets à fort potentiel."
)

DEFAULT_SKILLS = [
    ("Python (Django, Flask, IA)", 92),
    ("Flutter & Dart", 94),
    ("HTML / CSS / UI Design", 95),
    ("Angular & TypeScript / React", 86),
    ("Java & C++ / C# (ASP.NET)", 88),
    ("Computer Vision & Machine Learning", 84),
    ("IoT & Systèmes embarqués (Arduino, ESP32/8266)", 86),
    ("Odoo ERP & Oracle", 84),
    ("PostgreSQL / SQL Server / MySQL / SQLite", 88),
    ("Git, GitHub & Tests logiciels", 90),
]

DEFAULT_PROJECTS = [
    {
        "title": "AOCEDA",
        "resume": (
            "Système intelligent de suivi, d'analyse et de prévision de la consommation énergétique "
            "combinant IoT, systèmes embarqués et intelligence artificielle vocale (ESP32, capteurs "
            "électriques, relais connectés pour la supervision et le contrôle à distance). "
            "2e place du Prix Liberté au SIREXE Hackathon 2026 parmi plus de 200 candidatures."
        ),
        "technologies": "ESP32, IoT, IA vocale, Capteurs électriques, Relais connectés, Python, Systèmes embarqués",
        "link": "",
        "image_path": "projects/aoceda.png",
        "order": 1,
    },
    {
        "title": "Home Safety IA",
        "resume": (
            "Système intelligent de surveillance et de prévention des risques domestiques combinant "
            "intelligence artificielle, vision par ordinateur, IoT et systèmes embarqués : détection de "
            "personnes et reconnaissance faciale, détection de fumée, de gaz, de températures anormales "
            "et alertes temps réel via capteurs, Arduino/ESP32 et module GSM SIM800L."
        ),
        "technologies": "Python, Computer Vision, Machine Learning, IoT, ESP32, Arduino, SIM800L",
        "link": "https://github.com/MrthonyG72/HomeSafetyIA-",
        "image_path": "projects/home-safety-ia.jpg",
        "order": 2,
    },
    {
        "title": "DIGI-MARCHÉS",
        "resume": (
            "Plateforme Full-Stack pour la digitalisation et le suivi des marchés publics et privés "
            "en collaboration avec la Mairie de Grand-Bassam : centralisation des appels d'offres, "
            "soumission sécurisée des dossiers et automatisation du processus de validation."
        ),
        "technologies": "Python, Flask, SQLite, Bootstrap 5, HTML5",
        "link": "https://github.com/MrthonyG72/Atelier-genie-logiciel-projet",
        "order": 3,
    },
    {
        "title": "Gestion Financière IA (ABIHack)",
        "resume": (
            "Plateforme intelligente de gestion financière destinée aux acteurs du secteur informel africain, "
            "combinant intelligence artificielle, recommandations financières personnalisées et analyse des "
            "dépenses pour faciliter la gestion des budgets, l'épargne et le suivi des revenus. Conception "
            "produit, prototype, UX et présentation technique devant le jury d'ABIHack 2025."
        ),
        "technologies": "Intelligence Artificielle, Machine Learning, Python, UX/UI Design, FinTech",
        "link": "",
        "image_path": "projects/abihack-fintech.jpg",
        "order": 4,
    },
    {
        "title": "SmartEco Home",
        "resume": (
            "Système IoT de gestion intelligente de l'énergie domestique conçu avec l'équipe Génération "
            "Miracle (Vainqueur SmartWattIUA 2025) : collecte et visualisation des données en temps réel "
            "via une application web Flask et optimisation de la consommation."
        ),
        "technologies": "IoT, Python, Flask, ESP8266, Capteurs",
        "link": "",
        "order": 5,
    },
    {
        "title": "Module Odoo personnalisé",
        "resume": (
            "Développement d'un module Odoo en Python pour la gestion des stocks et des ventes, "
            "avec automatisation des devis, commandes et factures et intégration complète au système ERP."
        ),
        "technologies": "Odoo, Python, ERP, PostgreSQL",
        "link": "https://github.com/MrthonyG72/mon_odoo",
        "image_path": "projects/module-odoo.jpg",
        "order": 6,
    },
]

DEFAULT_EXPERIENCES = [
    {
        "role": "SIREXE Hackathon 2026 — 2e Prix Liberté (Projet AOCEDA)",
        "company_name": "Ministère des Mines, du Pétrole et de l'Énergie",
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 9, 1),
        "contract_type": "Hackathon · 2e Prix (+200 candidatures)",
        "description": (
            "Conception et développement d'AOCEDA, système intelligent de suivi, d'analyse et de prévision "
            "énergétique combinant ESP32, capteurs électriques, relais connectés et IA vocale pour la "
            "supervision et le contrôle à distance — 2e place du Prix Liberté parmi plus de 200 candidatures."
        ),
    },
    {
        "role": "DIGI-MARCHÉS — Plateforme de gestion des appels d'offres",
        "company_name": "Mairie de Grand-Bassam",
        "start_date": date(2026, 1, 1),
        "end_date": date(2026, 6, 30),
        "contract_type": "Projet Full-Stack",
        "description": (
            "Analyse des besoins, modélisation et conception d'une plateforme Full-Stack pour la digitalisation "
            "et le suivi des marchés publics et privés, avec centralisation des appels d'offres et automatisation "
            "du processus de validation."
        ),
    },
    {
        "role": "Home Safety IA — Système intelligent de sécurité domestique",
        "company_name": "IA, Vision par ordinateur & IoT",
        "start_date": date(2026, 2, 1),
        "end_date": date(2026, 7, 30),
        "contract_type": "Projet Ingénierie",
        "description": (
            "Conception d'un système intelligent de surveillance domestique : détection de personnes, "
            "reconnaissance faciale, détection de fumée et gaz, capteurs, microcontrôleurs ESP32/Arduino et GSM."
        ),
    },
    {
        "role": "ABIHACK 2025 — Plateforme IA de Gestion Financière",
        "company_name": "Google · Alpha Yele · Meraky Tech · ENSEA",
        "start_date": date(2025, 7, 18),
        "end_date": date(2025, 7, 20),
        "contract_type": "Hackathon IA",
        "description": (
            "Conception produit, prototypage, UX et présentation technique devant le jury d'une plateforme "
            "intelligente de gestion financière pour le secteur informel africain (IA, recommandations "
            "personnalisées, analyse des dépenses, budgets et épargne)."
        ),
    },
    {
        "role": "Hackathon SmartWattIUA — Vainqueur",
        "company_name": "Institut Universitaire d'Abidjan (IUA) · Ghost Protocol",
        "start_date": date(2025, 6, 11),
        "end_date": date(2025, 6, 14),
        "contract_type": "Hackathon · 1er Prix",
        "description": (
            "Vainqueur avec l'équipe Génération Miracle grâce au projet SmartEco Home sur le thème "
            "« L'innovation énergétique au service de demain » (IoT, capteurs et supervision web Flask)."
        ),
    },
    {
        "role": "Module Odoo personnalisé",
        "company_name": "Développement ERP Python",
        "start_date": date(2025, 1, 1),
        "end_date": date(2025, 12, 31),
        "contract_type": "ERP Odoo",
        "description": (
            "Développement d'un module Odoo en Python pour la gestion des stocks et des ventes : "
            "automatisation des devis, commandes et factures avec intégration ERP."
        ),
    },
]

DEFAULT_SERVICES = [
    {
        "name": "Développement Web Full-Stack",
        "service_type": "Développement Web",
        "details": (
            "Conception de plateformes et d'applications web rapides, sécurisées et réactives, de la modélisation "
            "métier jusqu'au déploiement d'API REST robustes et d'interfaces modernes."
        ),
        "tools": "Angular, React, TypeScript, Django, Django REST Framework, Flask, ASP.NET, PostgreSQL",
        "icon_class": "web",
    },
    {
        "name": "Développement d'Applications Mobiles",
        "service_type": "Développement Mobile",
        "details": (
            "Création d'applications mobiles fluides et intuitives pour Android et iOS avec une architecture "
            "maintenable, une expérience utilisateur soignée et une synchronisation temps réel."
        ),
        "tools": "Flutter, Dart, API REST, SQLite, Figma, Git",
        "icon_class": "mobile",
    },
    {
        "name": "Intelligence Artificielle & Vision par Ordinateur",
        "service_type": "IA & Computer Vision",
        "details": (
            "Intégration de modèles d'intelligence artificielle et de vision par ordinateur : détection de personnes, "
            "reconnaissance faciale, analyse prédictive et automatisation intelligente."
        ),
        "tools": "Python, Computer Vision, Machine Learning, API IA",
        "icon_class": "ai",
    },
    {
        "name": "Systèmes Embarqués & IoT",
        "service_type": "IoT & Embarqué",
        "details": (
            "Conception de systèmes connectés complets mêlant microcontrôleurs, capteurs physiques, alertes temps réel "
            "et tableaux de bord web de supervision et d'optimisation énergétique."
        ),
        "tools": "Arduino, ESP32, ESP8266, C++, Capteurs, Flask",
        "icon_class": "iot",
    },
    {
        "name": "Solutions ERP Odoo & Automatisation",
        "service_type": "ERP Odoo",
        "details": (
            "Développement de modules Odoo personnalisés en Python pour structurer la gestion des stocks, des ventes, "
            "des devis, des commandes et de la facturation au cœur du système d'information."
        ),
        "tools": "Odoo, Python, Oracle, PostgreSQL, SQL Server",
        "icon_class": "erp",
    },
]

DEFAULT_ACHIEVEMENTS = [
    {
        "title": "Diplôme de Licence en Sciences Informatiques",
        "subtitle": "Informatique et Génie Logiciel · Mention Très bien",
        "issuer": "Institut Ivoirien de Technologie (IIT), Grand-Bassam",
        "date_label": "3 août 2026",
        "year": 2026,
        "category": "diplome",
        "badge": "Mention Très bien",
        "reference": "N° IIT-0243",
        "description": (
            "Diplôme officiel de Licence en Sciences Informatiques obtenu avec la mention Très bien "
            "pour des compétences exceptionnelles en Informatique et Génie Logiciel."
        ),
        "image_path": "achievements/diplome-licence-iit-2026.jpg",
        "order": 1,
    },
    {
        "title": "SIREXE Hackathon 2026 — Deuxième-Prix Liberté",
        "subtitle": "Projet AOCEDA · Compétition de l'Innovation · +200 candidatures",
        "issuer": "SIREXE Hackathon 2026",
        "date_label": "2026",
        "year": 2026,
        "category": "trophee",
        "badge": "2e Prix Liberté · AOCEDA",
        "reference": "",
        "description": (
            "Trophée du Deuxième-Prix Liberté remporté parmi plus de 200 candidatures grâce à AOCEDA, "
            "système intelligent de suivi, d'analyse et de prévision énergétique combinant ESP32, capteurs "
            "électriques, relais connectés et IA vocale."
        ),
        "image_path": "achievements/sirexe-hackathon-2026-trophee.jpg",
        "order": 2,
    },
    {
        "title": "SIREXE Hackathon 2026 — Attestation de Finaliste",
        "subtitle": "Phase finale du jeu concours SIREXE Hackathon 2026",
        "issuer": "Ministère des Mines, du Pétrole et de l'Énergie · Côte d'Ivoire",
        "date_label": "2026",
        "year": 2026,
        "category": "hackathon",
        "badge": "Finaliste officiel",
        "reference": "",
        "description": (
            "Attestation officielle de participation à la phase finale du SIREXE Hackathon 2026, "
            "signée par Mamadou Sangafowa-Coulibaly, Ministre des Mines, du Pétrole et de l'Énergie."
        ),
        "image_path": "achievements/sirexe-hackathon-2026-attestation.jpg",
        "order": 3,
    },
    {
        "title": "SmartWattIUA Hackathon 2025 — Vainqueur",
        "subtitle": "Équipe Génération Miracle · L'innovation énergétique au service de demain",
        "issuer": "Institut Universitaire d'Abidjan (IUA) · Ghost Protocol · Eranove Academy",
        "date_label": "11 – 14 juin 2025",
        "year": 2025,
        "category": "hackathon",
        "badge": "Vainqueur · SmartEco Home",
        "reference": "",
        "description": (
            "Vainqueur du Hackathon SmartWattIUA 2025 à l'IUA avec l'équipe Génération Miracle "
            "grâce au projet SmartEco Home."
        ),
        "image_path": "achievements/smartwattiua-hackathon-2025-certificat.jpg",
        "order": 4,
    },
    {
        "title": "ABIHACK 2025 — AI Hackathon en partenariat avec Google",
        "subtitle": "Plateforme IA de gestion financière pour le secteur informel africain",
        "issuer": "Google · Alpha Yele · Meraky Tech · Kontuteur · ENSEA · INP-HB",
        "date_label": "20 juillet 2025",
        "year": 2025,
        "category": "hackathon",
        "badge": "AI Hackathon · Google",
        "reference": "",
        "description": (
            "Certificat décerné lors de la 1re édition d'ABIHACK 2025 (en partenariat avec Google) pour "
            "la conception et le prototypage d'une plateforme IA de gestion financière dédiée au secteur "
            "informel africain (analyse des dépenses, budget, épargne et recommandations personnalisées)."
        ),
        "image_path": "achievements/abihack-2025-google-certificat.jpg",
        "order": 5,
    },
]


class Command(BaseCommand):
    help = "Initialise ou synchronise les données du portfolio (profil, compétences, projets, expériences, services, distinctions)."

    def add_arguments(self, parser):
        parser.add_argument(
            "--sync",
            action="store_true",
            help="Met à jour les enregistrements existants avec la dernière version du CV et des distinctions.",
        )

    def handle(self, *args, **options):
        sync = options["sync"]

        profile = Profile.objects.first()
        if not profile:
            profile = Profile.objects.create(
                full_name="Anzouan Gomis Thony Axel",
                title="Ingénieur logiciel",
                email="anzouangomisthony@gmail.com",
                phone="+225 01 70 16 90 13",
                about_me=DEFAULT_ABOUT,
                github_url="https://github.com/MrthonyG72",
                linkedin_url="https://www.linkedin.com/in/gomis-thony-axel-thierry-anzouan-787a122a4/",
            )
            self.stdout.write(self.style.SUCCESS(f"Profil créé : {profile.full_name}"))
        elif sync:
            profile.full_name = "Anzouan Gomis Thony Axel"
            profile.title = "Ingénieur logiciel"
            profile.email = "anzouangomisthony@gmail.com"
            profile.phone = "+225 01 70 16 90 13"
            profile.about_me = DEFAULT_ABOUT
            profile.github_url = "https://github.com/MrthonyG72"
            profile.linkedin_url = "https://www.linkedin.com/in/gomis-thony-axel-thierry-anzouan-787a122a4/"
            profile.save()
            self.stdout.write(self.style.SUCCESS(f"Profil synchronisé : {profile.full_name}"))

        if sync:
            Skill.objects.all().delete()
        for i, (name, pct) in enumerate(DEFAULT_SKILLS):
            Skill.objects.update_or_create(
                name=name,
                defaults={"percentage": pct, "order": i},
            )
        self.stdout.write(self.style.SUCCESS(f"Compétences synchronisées : {Skill.objects.count()}"))

        for proj in DEFAULT_PROJECTS:
            obj, _ = Project.objects.update_or_create(
                title=proj["title"],
                defaults={
                    "resume": proj["resume"],
                    "technologies": proj["technologies"],
                    "link": proj["link"],
                    "order": proj["order"],
                },
            )
            if proj.get("image_path") and (not obj.image or sync):
                obj.image.name = proj["image_path"]
                obj.save(update_fields=["image"])
        self.stdout.write(self.style.SUCCESS(f"Projets synchronisés : {Project.objects.count()}"))

        if sync:
            Experience.objects.all().delete()
        for exp in DEFAULT_EXPERIENCES:
            Experience.objects.update_or_create(
                role=exp["role"],
                company_name=exp["company_name"],
                defaults={
                    "start_date": exp["start_date"],
                    "end_date": exp["end_date"],
                    "contract_type": exp["contract_type"],
                    "description": exp["description"],
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Expériences synchronisées : {Experience.objects.count()}"))

        if sync:
            Service.objects.all().delete()
        for svc in DEFAULT_SERVICES:
            Service.objects.update_or_create(
                name=svc["name"],
                defaults={
                    "service_type": svc["service_type"],
                    "details": svc["details"],
                    "tools": svc["tools"],
                    "icon_class": svc["icon_class"],
                },
            )
        self.stdout.write(self.style.SUCCESS(f"Services synchronisés : {Service.objects.count()}"))

        for ach in DEFAULT_ACHIEVEMENTS:
            obj, _ = Achievement.objects.update_or_create(
                title=ach["title"],
                defaults={
                    "subtitle": ach["subtitle"],
                    "issuer": ach["issuer"],
                    "date_label": ach["date_label"],
                    "year": ach["year"],
                    "category": ach["category"],
                    "badge": ach["badge"],
                    "reference": ach["reference"],
                    "description": ach["description"],
                    "order": ach["order"],
                },
            )
            if not obj.image or sync:
                obj.image.name = ach["image_path"]
                obj.save(update_fields=["image"])
        self.stdout.write(self.style.SUCCESS(f"Distinctions synchronisées : {Achievement.objects.count()}"))
