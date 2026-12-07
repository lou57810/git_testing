def attaquer(attacker, defender):

    degats = attacker.force

    defender.points_de_vie -= degats

    if defender.points_de_vie < 0:
        defender.points_de_vie = 0

    defender.save()


def subir_attaque(attacker, defender):
    defender.points_de_vie -= attacker.force
