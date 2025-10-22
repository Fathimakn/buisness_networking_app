# profiles/models.py
from django.db import models
from django.conf import settings

class UserProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE),
    company_name = models.CharField(max_length=100),
    company_service = models.CharField(max_length=100),
    phone = models.CharField(max_length=20, blank=True),
    place=models.CharField(max_length=100, blank=True),
    address = models.TextField(blank=True),
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.company_name}"
