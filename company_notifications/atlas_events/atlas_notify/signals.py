# In your app's signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import YourModel

@receiver(post_save, sender=YourModel)
def send_notification_email(sender, instance, created, **kwargs):
    if created:  # Only send when a new record is created
        send_mail(
            subject=f'New {instance.__class__.__name__} Created',
            message=f'A new item was created: {instance}',
            from_email='your-email@gmail.com',
            recipient_list=['admin@example.com'],
            fail_silently=False,
        )