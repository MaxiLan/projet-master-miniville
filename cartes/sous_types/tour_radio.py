from cartes.sous_types.monument import Monument


class Tour_radio(Monument):
    def __init__(self):
        super().__init__("Tour radio", 22, "img/tour_radio.png")

    def effet(self, c: bool, joueur_t, joueur_p, liste_joueurs, banque, reserve):
        # if joueur._tour.nom == joueur.nom:
        # joueur.relancer(c)
        pass

    def explication(self) -> str:
        return "Une fois par tour, vous pouvez choisir de relancer vos dés"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
