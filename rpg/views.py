from django.shortcuts import render, redirect
from rpg.models import Personnage
from rpg.forms import PersonnageForm
from . import services

# Create your views here.

def home(request):
    return render(request, 'rpg/home.html')


def creer_personnage(request):
    if request.method == 'POST':
        print("POST reçu")
        form = PersonnageForm(request.POST)
        if form.is_valid():
            print("Formulaire valide")
            form.save()
            return redirect('liste-personnage')
        else:
            print(form.errors)
    else:
        form = PersonnageForm()
    return render(request, 'rpg/creer_personnage.html', {'form': form})


def liste_personnage(request):

    personnages = Personnage.objects.all()

    return render(
        request,
        'rpg/liste_personnage.html',
        {'personnages': personnages}
    )


def combat(request):
    personnages = Personnage.objects.all()

    if request.method == 'POST':
        attaquant_id = request.POST.get('attaquant')
        cible_id = request.POST.get('cible')

        if attaquant_id == cible_id:
            print("erreur = Un personnage ne peut pas s'attaquer lui-même.")
        else:
            attaquant = Personnage.objects.get(pk=attaquant_id)
            cible = Personnage.objects.get(pk=cible_id)

            print(f"Attaquant : {attaquant.name}")
            print(f"Cible : {cible.name}")

            degats = services.attaquer(attaquant, cible)
            print(
                f"{attaquant.name} attaque {cible.name} "
                f"et inflige {degats} dégâts."
                )
            print(
                f"{cible.name} possède maintenant "
                f"{cible.points_de_vie} PV."
            )

            return redirect('liste-personnage')

    return render(request, 'rpg/combat.html', {'personnages': personnages})
