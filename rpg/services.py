def attaquer(attacker, defender):

    degats = attacker.force
    print('degats:', degats)
    
    if attacker.arme:
        degats += attacker.arme.degats

    defender.points_de_vie -= degats

    if defender.points_de_vie < 0:
        defender.points_de_vie = 0

    defender.save()
    return degats


def subir_attaque(attacker, defender):
    defender.points_de_vie -= attacker.force
