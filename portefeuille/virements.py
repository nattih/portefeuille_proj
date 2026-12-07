# Module de virement entre deux comptes, avec conversion si devises différentes
#     Vire un montant du compte source vers le compte destination si les devises diffèrent sinon taux = 1

from portefeuille.taux import obtenir_taux


def virement(source, destination, montant):
    if source is destination:
        raise ValueError("Impossible de virer vers le même compte")

    if source.devise == destination.devise:
        taux = 1
    else:
        taux = obtenir_taux(source.devise, destination.devise)

    print(f"Taux appliqué : 1 {source.devise} = {taux} {destination.devise}")

    source.retirer(montant)
    print(f"{montant} {source.devise} retirés de {source.titulaire}")

    montant_recu = montant * taux
    destination.deposer(montant_recu)
    print(f"{montant_recu:.2f} {destination.devise} déposés à {destination.titulaire}")

    return montant_recu