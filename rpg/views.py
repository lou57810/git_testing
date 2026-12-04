from tkinter.font import names

from django.shortcuts import render
from .models import Personnage

# Create your views here.


def attaquer(request, cible):
    print(f"{Personnage.name} attaque {cible.name}")
    degats = Personnage.force * 2
    cible.subir_degats(degats)
    return render(request, 'attaquer.html')

def subir_degats(request, degats):
    Personnage.points_de_vie -= degats
    print(f"{Personnage.name} subit {degats} points de dégâts!")
