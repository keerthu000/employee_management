# attendance/urls.py
from django.urls import path
from .views import (
    check_in,
    check_out,
)

urlpatterns = [
    path('check-in/', check_in, name='attendance-check-in'),
    path('check-out/', check_out, name='attendance-check-out'),
]