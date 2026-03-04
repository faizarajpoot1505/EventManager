from django.urls import path
from .views import create_event, register_event, success, ticket

urlpatterns = [
    path('create-event/', create_event, name='create_event'),
    path('register/', register_event, name='register_event'),
    path('success/', success, name='success'),   
    path('ticket/<int:attendee_id>/', ticket, name='ticket'),

]