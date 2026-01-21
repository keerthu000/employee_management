# employee/urls.py
from django.urls import path
from .views import (
    create_employee,
    list_employees,
    get_employee,
    login,
    update_employee,
    delete_employee,
    login,
)

urlpatterns = [
    path('', list_employees, name='employee-list'),
    path('create/', create_employee, name='employee-create'),
    path('<int:pk>/', get_employee, name='employee-detail'),
    path('<int:pk>/update/', update_employee, name='employee-update'),
    path('<int:pk>/delete/', delete_employee, name='employee-delete'),
    path('login/', login, name='employee-login'),
]