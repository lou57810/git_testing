from django.db import models

# Create your models here.


class Personnage(models.Model):
    name = models.CharField(max_length=100)
    classe = models.CharField(max_length=100)
    niveau = models.PositiveIntegerField()
    points_de_vie = models.PositiveIntegerField()
    force = models.PositiveIntegerField()
    intelligence = models.PositiveIntegerField()

    def __str__(self):
        return self.name

