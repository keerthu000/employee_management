# departments/urls.py
from django.urls import path
from .views import department_list_create, department_update

urlpatterns = [
    path('', department_list_create, name='department-list-create'),
    path('<int:pk>/', department_update, name='department-update'),
]
