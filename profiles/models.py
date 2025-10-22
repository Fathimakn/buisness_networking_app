from django.db import models
from django.conf import settings
from django.core.validators import RegexValidator
from django.core.validators import EmailValidator
def upload_to(instance, filename):
    # store profile pictures in "profile_pics/<username>/<filename>"
    return f"profile_pics/{instance.user.username}/{filename}"

class UserProfile(models.Model):
    phone_validator = RegexValidator(
        regex=r'^\d{10}$',
        message="Phone number must be exactly 10 digits."
    )
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company_name = models.CharField(max_length=100)
    company_service = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, blank=True)
    email = models.EmailField(
        max_length=100,
        unique=True, 
        validators=[EmailValidator(message="Enter a valid email address.")],
        blank=False,
        null=False  
    )
    phone = models.CharField(max_length=10,unique=True,validators=[phone_validator], blank=False,null=False)
    place = models.CharField(max_length=100, blank=True)
    profile_picture = models.ImageField(upload_to=upload_to, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.company_name}"

    @property
    def username(self):
        # fetch username directly from related user
        return self.user.username
