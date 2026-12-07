from django import forms

from rpg.models import Personnage


class PersonnageForm(forms.ModelForm):
    TYPE_CHOICES = [
        ('Magicien', 'Magicien'),
        ('Guerrier', 'Guerrier'),
    ]

    classe = forms.ChoiceField(choices=TYPE_CHOICES)
    class Meta:
        model = Personnage
        fields = ('name', 'classe', 'niveau', 'points_de_vie', 'force', 'intelligence')
