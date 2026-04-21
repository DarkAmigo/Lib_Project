"""
CustomUser model — this file is CORRECT.

Shown for context so you know what User looks like in this project.
DO NOT modify this file.
"""

from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra):
        if not email:
            raise ValueError('Email is required')

        email = self.normalize_email(email)
        user = self.model(email=email, **extra)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra):
        extra.setdefault('is_staff', True)
        extra.setdefault('is_superuser', True)
        extra.setdefault('is_active', True)

        return self.create_user(email, password, **extra)


class CustomUser(AbstractUser):
    username = None
    email = models.EmailField(unique=True)

    role = models.CharField(
        max_length=20,
        choices=[
            ('admin', 'Admin'),
            ('student', 'Student'),
        ],
        default='student'
    )

    is_active = models.BooleanField(default=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    def __str__(self):
        return self.email