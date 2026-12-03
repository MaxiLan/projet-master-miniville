from cartes.tomate import Tomate


class Marche_de_fruits_et_legumes(Tomate):
    def __init__(self):
        super().__init__(
            "Marché de fruits et légumes",
            2,
            [11, 12],
            "img/marche_de_fruits_et_legumes.png",
        )

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        # Pendant le tour du joueur, la banque paye 2*nbr d'établissements blé que le joueur possède
        s = 0
        for carte in joueur_p.cartes:
            if carte.type == "Blé":
                s += 2
        res = banque.payer(joueur_p, s)
        print(
            f"[Joueur {joueur_p.id+1}] (Marché de fruits et légumes) La banque vous donne {res}"
        )

    def explication(self) -> str:
        return "Recevez 2 pièces de la banque pour chaque établissement de type 'Blé' que vous possédez"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
