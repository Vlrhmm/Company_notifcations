from django.core.management.base import BaseCommand
from atlas_notify.utils import send_license_expiry_alerts

class Command(BaseCommand):
    help = 'Send license expiry alerts'

    def handle(self, *args, **kwargs):
        send_license_expiry_alerts()
        self.stdout.write(self.style.SUCCESS('License alerts sent!'))
