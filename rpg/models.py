from django.db import models

# Create your models here.

class Arme(models.Model):
    name = models.CharField(max_length=100)
    degats = models.PositiveIntegerField(default=5)
    
    def __str__(self):
        return self.nom



class Personnage(models.Model):
    name = models.CharField(max_length=100)
    classe = models.CharField(max_length=100)
    niveau = models.PositiveIntegerField(default=1)
    points_de_vie = models.PositiveIntegerField(default=100)
    force = models.PositiveIntegerField(default=10)
    intelligence = models.PositiveIntegerField()
    
    arme = models.ForeignKey(
        Arme,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
        )
    
    

    def __str__(self):
        return f"{self.name} - {self.classe} - {self.niveau} - {self.points_de_vie} - {self.force} - {self.intelligence}"



<<<<<<< HEAD
=======


>>>>>>> arme
