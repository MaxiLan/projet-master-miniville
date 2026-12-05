import random

from cartes.sous_types.special import Special


class Centre_d_affaires(Special):
    def __init__(self):
        super().__init__("Centre d'affaires", 8, [6], "img/centre_d_affaires.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        violet = "\033[95m"
        reset = "\033[0m"

        if joueur_p.type() == "Joueur":
            vert = "\033[32m"
            bleu = "\033[34m"
            rouge = "\033[31m"

            while True:
                choix = input(
                    f"{violet}({self.nom}){reset} Voulez-vous échanger une carte avec un autre joueur ? [y/n] : "
                )
                if choix == "y" or choix == "n":
                    break

            if choix == "n":
                return

            # choix du joueur en affichant ses cartes
            choix = joueurs_restants[0].id
            choix_joueur = joueurs_restants[0]
            choix_valides = [j.id for j in joueurs_restants]
            cartes_valides = []
            continuer = True
            while continuer:
                choix = input(
                    "Choisissez un joueur avec qui échanger ou voir ses cartes (son numéro) : "
                )
                try:
                    choix = int(choix) - 1
                    if choix in choix_valides:
                        # on récupère le joueur choisi
                        for j in joueurs_restants:
                            if j.id == choix:
                                choix_joueur = j
                                break

                        cartes_valides = [
                            carte
                            for carte in choix_joueur.cartes
                            if carte.type != "Antenne"
                        ]

                        print(f"Le joueur {choix+1} peut échanger :")
                        s = ""
                        for carte in cartes_valides:
                            nums = " ".join([str(num) for num in carte.numeros])
                            if carte.couleur == "Bleu":
                                s += f"- {bleu}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                            elif carte.couleur == "Vert":
                                s += f"- {vert}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                            if carte.couleur == "Violet":
                                s += f"- {violet}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                            if carte.couleur == "Rouge":
                                s += f"- {rouge}{carte.nom}{reset} ({nums}) : {carte.explication()}; \n"
                        print(s)

                        while True:
                            choix = input("Choisir ce joueur ? [y/n] ")
                            if choix == "y" or choix == "n":
                                break
                            print("Veuillez répondre 'y' pour oui ou 'n' pour non.")
                        if choix == "y":
                            continuer = False
                            break
                    else:
                        print("Ce numéro n'est pas valide")
                except ValueError:
                    # si le joueur ne rentre pas un numéro, on ignore l'erreur
                    print("Ce numéro n'est pas valide")
                    pass

            noms_valides = [carte.nom for carte in cartes_valides]
            continuer = True
            cpt = 0
            while continuer:
                choix = input("Entrez votre choix (nom de la carte) : ")
                for i in range(len(choix_joueur.cartes)):
                    if (
                        choix_joueur.cartes[i].nom == choix
                        and choix_joueur.cartes[i].nom in noms_valides
                    ):
                        # échange
                        cartes_echangeables = [
                            carte.nom
                            for carte in joueur_p.cartes
                            if carte.type != "Antenne"
                        ]
                        while True:
                            carte_a_echanger = input(
                                "Choisissez une de vos cartes à échanger : "
                            )
                            if carte_a_echanger in cartes_echangeables:
                                break
                            print("Cette carte n'existe pas ou est de type 'Antenne'")
                        for j in range(len(joueur_p.cartes)):
                            if joueur_p.cartes[j].nom == carte_a_echanger:
                                joueur_p.ajouter_carte(choix_joueur.cartes[i])
                                del choix_joueur.cartes[i]
                                choix_joueur.ajouter_cartes(joueur_p.cartes[j])
                                del joueur_p.cartes[j]
                                continuer = False
                                break
                    cpt += 1

                if cpt == len(choix_joueur.cartes):
                    print("Cette carte n'existe pas")

        elif joueur_p.type() == "RobotRandom":
            if random.randint(0, 1) == 0:
                choix_joueur = random.choice(joueurs_restants)
                cartes_valides = [
                    i
                    for i in range(len(choix_joueur.cartes))
                    if choix_joueur.cartes[i].type != "Antenne"
                ]
                choix_carte = random.choice(cartes_valides)
                nom1 = choix_joueur.cartes[choix_carte].nom
                cartes_echangeables = [
                    i
                    for i in range(len(joueur_p.cartes))
                    if joueur_p.cartes[i].type != "Antenne"
                ]
                carte_a_echanger = random.choice(cartes_echangeables)
                nom2 = joueur_p.cartes[carte_a_echanger].nom
                joueur_p.ajouter_carte(choix_joueur.cartes[choix_carte])
                choix_joueur.ajouter_carte(joueur_p.cartes[carte_a_echanger])
                del choix_joueur.cartes[choix_carte]
                del joueur_p.cartes[carte_a_echanger]
                print(
                    f"{violet}({self.nom}){reset} [Joueur {choix_joueur.id+1}] Le robot échange son/sa {nom2} contre votre {nom1}"
                )

    def explication(self) -> str:
        return "Vous pouvez échanger avec le joueur de votre choix un établissement qui ne soit pas de type 'Antenne'"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
