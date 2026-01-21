# accounts/models.py
from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

class CustomUserManager(BaseUserManager):
    def create_user(self, username, password=None, email=None, role='employee', **extra_fields):
        if not username:
            raise ValueError("Username is required")

        email = self.normalize_email(email)

        extra_fields.setdefault('is_active', True)

        user = self.model(
            username=username,
            email=email,
            role=role,
            **extra_fields
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, username, password=None, email=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        return self.create_user(
            username=username,
            password=password,
            email=email,
            role='admin',
            **extra_fields
        )

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('HR', 'HR'),
        ('employee', 'Employee'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'username'
    REQUIRED_FIELDS = ['email']

    objects = CustomUserManager()
    def __str__(self):
        return self.username