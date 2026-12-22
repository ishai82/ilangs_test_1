from django.core.management.base import BaseCommand
from core.models import Service

DEFAULT_SERVICES = [
    {
        "name": "Développement Web sur mesure",
        "content": "Conception et mise en ligne de sites vitrines et d'applications web rapides, sécurisées et adaptées à tous les écrans.",
        "is_active": True,
    },
    {
        "name": "Maintenance et Support technique",
        "content": "Suivi régulier, mises à jour de sécurité, corrections de bugs et assistance rapide pour garder votre site toujours opérationnel.",
        "is_active": True,
    },
    {
        "name": "Optimisation SEO & Performance",
        "content": "Amélioration du temps de chargement, de l'accessibilité et du référencement naturel pour attirer plus de visiteurs.",
        "is_active": True,
    },
    {
        "name": "Intégration & Refonte UI/UX",
        "content": "Modernisation de l'interface de votre site existant avec un design épuré, lisible et centré sur la conversion.",
        "is_active": True,
    },
    {
        "name": "Automatisation & API",
        "content": "Connexion de vos outils métiers, création d'API robustes et automatisation des tâches répétitives pour gagner du temps.",
        "is_active": True,
    },
    {
        "name": "Audit technique & Conseil",
        "content": "Analyse complète de votre architecture actuelle avec un plan d'action clair pour sécuriser et faire évoluer votre projet.",
        "is_active": True,
    },
]


class Command(BaseCommand):
    help = "Crée jusqu'à 6 services de démonstration en français (sans doublons)."

    def handle(self, *args, **options):
        created_count = 0
        for item in DEFAULT_SERVICES:
            _, created = Service.objects.get_or_create(
                name=item["name"],
                defaults={
                    "content": item["content"],
                    "is_active": item["is_active"],
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed terminé : {created_count} nouveau(x) service(s) créé(s)."
            )
        )