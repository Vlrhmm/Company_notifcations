from django.urls import path
from .views import notification_list
from .views import staff_list
from .views import driver_list
from .views import event_list
from .views import login_view

urlpatterns = [
    path('', notification_list, name='notification_list'),
    path('staff/', staff_list, name='staff_list'),
    path('drivers/', driver_list, name='driver_list'),
    path("events/", event_list, name="event_list"),
    path("login/", login_view, name="login"),

]
