# Menu console de la mini-banque

from portefeuille.clients import Client
from portefeuille.comptes import CompteCourant, CompteEpargne
from portefeuille.taux import convertir
from portefeuille.virements import virement
from portefeuille.sauvegarde import sauvegarder


def menu():
    client = Client("Halidou")
    cc = CompteCourant("Halidou", 5000, devise="EUR")   # courant en EUR
    ce = CompteEpargne("Halidou", 4000, devise="XOF")   # épargne en XOF

    client.ajouter_compte(cc)
    client.ajouter_compte(ce)

    while True:
        print("\n---MENU: Veuillez choisir le code correspondant---")
        print("\nSoldes : 1- Voir les soldes")
        print("Compte courant (EUR) : 2-Déposer  3-Retirer")
        print("Compte épargne (XOF) : 4-Déposer  5-Retirer  6-Ajouter intérêt")
        print("7- Convertir les soldes en EUR")
        print("8- Faire un virement")
        print("0- Quitter")
        choix = input("Choix : ")

        try:
            if choix == "1":
               # print(f"Total des comptes de {client.nom} : {client.total()} XOF"
                print(f"\nSoldes de {client.nom} :")
                print(f"  Courant : {cc.solde} {cc.devise}")
                print(f"  Épargne : {ce.solde} {ce.devise}")

            elif choix == "2":
                cc.deposer(float(input("Montant : ")))
                print(f"Montant déposé. Nouveau solde courant : {cc.solde} {cc.devise}")

            elif choix == "3":
                cc.retirer(float(input("Montant : ")))
                print(f"Montant retiré. Nouveau solde courant : {cc.solde} {cc.devise}")

            elif choix == "4":
                ce.deposer(float(input("Montant : ")))
                print(f"Montant déposé. Nouveau solde épargne : {ce.solde} {ce.devise}")

            elif choix == "5":
                ce.retirer(float(input("Montant : ")))
                print(f"Montant retiré. Nouveau solde épargne : {ce.solde} {ce.devise}")

            elif choix == "6":
                ce.ajouter_interet()
                print(f"Intérêts ajoutés. Nouveau solde épargne : {ce.solde} {ce.devise}")

            elif choix == "7":
                print(f"\nSoldes de {client.nom} en EUR :")
                courant_eur = convertir(cc.solde, cc.devise, "EUR")
                epargne_eur = convertir(ce.solde, ce.devise, "EUR")
                print(f"  Courant : {cc.solde} {cc.devise} → {courant_eur:.2f} EUR")
                print(f"  Épargne : {ce.solde} {ce.devise} → {epargne_eur:.2f} EUR")

            elif choix == "8":
                #  Virement dans les deux sens
                print("\n--- VIREMENT ---")
                print("a- Compte courant (EUR)")
                print("b- Compte épargne (XOF)")

                src = input("Compte source (a/b) : ")
                dst = input("Compte destination (a/b) : ")
                montant = float(input("Montant à virer : "))

                comptes_map = {"a": cc, "b": ce}
                source = comptes_map[src]
                destination = comptes_map[dst]

                recu = virement(source, destination, montant)
                print(f"Virement effectué : {montant} {source.devise} → {recu:.2f} {destination.devise}")

            elif choix == "0":
                sauvegarder(client) # sauvegarde dans data/comptes.json
                print("Fin d'opération, au revoir !")
                break

            else:
                print("Choix invalide")

        except ValueError as e:
            print("Opération refusée :", e)