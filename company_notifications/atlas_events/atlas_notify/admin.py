from django.contrib import admin

# Register your models here.

from .models import Notification, Staff, AlertRecipient, Driver

admin.site.register(Notification)
admin.site.register(Staff)
admin.site.register(AlertRecipient)

admin.site.register(Driver)
