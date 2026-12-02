from cartes.usine import Usine


class Fromagerie(Usine):
    def __init__(self):
        super().__init__("Fromagerie", 5, [7], "img/fromagerie.png")

    def effet(self, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        for carte in joueur_p.liste_cartes:
            if carte.type == "Vache":
                banque.payer(joueur_p, 3)

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
