from django.core.management.base import BaseCommand
from atlas_notify.utils import send_upcoming_event_emails

class Command(BaseCommand):
    help = 'Send upcoming event email alerts'

    def handle(self, *args, **kwargs):
        send_upcoming_event_emails()
        self.stdout.write(self.style.SUCCESS('Email sent successfully!'))
