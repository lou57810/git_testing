from django.shortcuts import render, redirect
from rpg.models import Personnage
from rpg.forms import PersonnageForm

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
