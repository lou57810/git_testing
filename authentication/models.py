# Create your models here.
# from django.contrib.auth import get_user_model
# from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
# from django.db import models



# from django.contrib.auth.models import AbstractUser, UserManager

from django.contrib.auth.models import AbstractUser
from django.db import models


class User(models.Model):
    CREATOR = 'CREATOR'
    SUBSCRIBER = 'SUBSCRIBER'


    ROLE_CHOICES = (
        (CREATOR, 'Créateur'),
        (SUBSCRIBER, 'Abonné'),
    )
    profile_photo = models.ImageField(verbose_name='Photo de profil')
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, verbose_name='Rôle', blank=True, null=True)
