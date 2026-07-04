from django.core.management.base import BaseCommand
from marketplace.models import Community


class Command(BaseCommand):
    help = "Create a new community with an invite code, e.g. python manage.py create_community 'Green Valley Apartments' GV2026"

    def add_arguments(self, parser):
        parser.add_argument('name', type=str)
        parser.add_argument('invite_code', type=str)

    def handle(self, *args, **options):
        name = options['name']
        code = options['invite_code']
        community, created = Community.objects.get_or_create(
            invite_code=code, defaults={'name': name}
        )
        if created:
            self.stdout.write(self.style.SUCCESS(f"Created community '{name}' with invite code '{code}'"))
        else:
            self.stdout.write(self.style.WARNING(f"A community with invite code '{code}' already exists: {community.name}"))
