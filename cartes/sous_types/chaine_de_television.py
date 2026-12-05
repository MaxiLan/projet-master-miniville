import random

from cartes.sous_types.special import Special


class Chaine_de_television(Special):
    def __init__(self):
        super().__init__("Chaine de télévision", 7, [6], "img/chaine_de_television.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        reset = "\033[0m"
        violet = "\033[95m"

        if joueur_p.type() == "Joueur":
            choix = joueurs_restants[0].id
            choix_valides = [j.id for j in joueurs_restants]
            continuer = True

            # on affiche l'agent des joueurs
            s = "; ".join(
                [
                    f"[Joueur {joueur.id+1}] {joueur.argent}$"
                    for joueur in joueurs_restants
                ]
            )

            while continuer:
                choix = input(
                    f"{violet}({self.nom}){reset} Choisissez un joueur qui vous paierai 5$ (son numéro) : {s} -> "
                )
                try:
                    choix = int(choix) - 1
                    if choix in choix_valides:
                        continuer = False
                        break
                except ValueError:
                    # si le joueur ne rentre pas un numéro, on ignore l'erreur
                    pass

                print("Ce numéro n'est pas valide")

            choix_joueur = joueurs_restants[0]
            for j in joueurs_restants:
                if j.id == choix:
                    choix_joueur = j
                    break

            res = choix_joueur.payer(joueur_p, 5)
            print(f"Le joueur {choix+1} vous donne {res}$")

        elif joueur_p.type() == "RobotRandom":
            choix_joueur = random.choice(joueurs_restants)
            res = choix_joueur.payer(joueur_p, 5)
            print(
                f"{violet}({self.nom}){reset} Le joueur {choix_joueur.id+1} vous donne {res}$"
            )

    def explication(self) -> str:
        return "Recevez 5 pièces du joueur de votre choix"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
