from cartes.usine import Usine


class Fabrique_de_meubles(Usine):
    def __init__(self):
        super().__init__("Fabrique de meubles", 3, [8], "img/fabrique_de_meubles.png")

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        for carte in joueur_p.liste_cartes:
            if carte.type == "Roue":
                banque.payer(joueur_p, 3)

    def explication(self) -> str:
        return "Recevez 3 pièces de la banque pour chaque établissement de type 'Roue' que vous possédez"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
