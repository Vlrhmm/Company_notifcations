from django.core.mail import send_mail
from datetime import date, timedelta
from .models import Notification, Staff, Driver, AlertRecipient


def send_upcoming_event_emails():
    today = date.today()
    next_week = today + timedelta(days=7)

    upcoming_events = Notification.objects.filter(event_date__range=[today, next_week])

    if not upcoming_events:
        return

    subject = "Upcoming Company Events (Next 7 Days)"
    message = ""
    for e in upcoming_events:
        message += f"{e.event_date}: {e.title}\n{e.message}\n\n"

    # Get all staff emails from the database
    staff_emails = list(Staff.objects.values_list('email', flat=True))

    if not staff_emails:
        return

    send_mail(
        subject,
        message,
        None,
        staff_emails,
        fail_silently=False,
    )


def send_license_expiry_alerts():
    today = date.today()
    soon = today + timedelta(days=30)   # alert 30 days before expiry

    expiring_drivers = Driver.objects.filter(license_expiry_date__lte=soon)

    if not expiring_drivers:
        return

    subject = "🚨 Driver License Expiry Alert"
    message = "The following drivers have license expiring soon:\n\n"

    for d in expiring_drivers:
        message += f"{d.name} — {d.license_number} — Expiry: {d.license_expiry_date}\n"

    # Get all alert recipients emails from the database
    recipients = list(AlertRecipient.objects.values_list('email', flat=True))

    if not recipients:
        return

    send_mail(
        subject,
        message,
        None,
        recipients,
        fail_silently=False,
    )
def create_birthday_notifications():
    today = date.today()

    staff_birthdays = Staff.objects.filter(
        date_of_birth__month=today.month,
        date_of_birth__day=today.day
    )

    driver_birthdays = Driver.objects.filter(
        date_of_birth__month=today.month,
        date_of_birth__day=today.day
    )

    # Create notifications for staff birthdays
    for s in staff_birthdays:
        Notification.objects.get_or_create(
            title=f"Birthday Alert: {s.full_name}",
            message=f"Today is {s.full_name}'s birthday.",
            event_date=today
        )

    # Create notifications for driver birthdays
    for d in driver_birthdays:
        Notification.objects.get_or_create(
            title=f"Birthday Alert: {d.name}",
            message=f"Today is {d.name}'s birthday.",
            event_date=today
        )
