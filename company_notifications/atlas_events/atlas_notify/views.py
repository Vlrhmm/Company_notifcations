from django.http import HttpResponse
from django.shortcuts import render
from datetime import date, timedelta
from .models import Notification
from .models import Staff
from .models import Driver
from .utils import create_birthday_notifications
from django.core.mail import send_mail
from django.conf import settings
# from django.contrib.auth.decorators import login_required
# from .decorators import role_required
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("/")  # goes to notifications (home)

        return render(request, "atlas_notify/login.html", {
            "error": "Invalid login details"
        })

    return render(request, "atlas_notify/login.html")


def some_view(request):
    
    send_mail(
        subject='Notification Subject',
        message='This is the notification message',
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=['recipient@example.com'],
        fail_silently=False,
    )
    
    return HttpResponse('Email sent!')


def event_list(request):
    events = Notification.objects.filter(
       
    )

    return render(
        request,
        "atlas_notify/event_list.html",
        {"events": events}
    )

def staff_list(request):
    staffs = Staff.objects.all()
    return render(request, 'atlas_notify/staff_list.html', {
        'staffs': staffs
    })



def driver_list(request):
    drivers = Driver.objects.all()
    return render(request, 'atlas_notify/driver_list.html', {
        'drivers': drivers
    })

def notification_list(request):
    today = date.today()
    next_week = today + timedelta(days=7)

    todays_events = Notification.objects.filter(event_date=today)
    upcoming_events = Notification.objects.filter(event_date__range=[today, next_week])

    return render(request, 'atlas_notify/notification_list.html', {
        'todays_events': todays_events,
        'upcoming_events': upcoming_events,
    })


def notification_list(request):
    today = date.today()
    next_week = today + timedelta(days=7)

    # CREATE birthday notifications FIRST
    create_birthday_notifications()

    # Then load events
    todays_events = Notification.objects.filter(event_date=today)
    upcoming_events = Notification.objects.filter(event_date__range=[today, next_week])

    return render(request, "atlas_notify/notification_list.html",  {
        "todays_events": todays_events,
        "upcoming_events": upcoming_events,
    })



# @login_required
# def staff_list(request):
#     ...
# @login_required
# def driver_list(request):
#     ...


# @role_required(["admin", "manager"])
# def staff_list(request):
#     ...
# @role_required(["admin", "manager"])
# def driver_list(request):
#     ...
