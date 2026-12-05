from cartes.sous_types.monument import Monument


class Tour_radio(Monument):
    def __init__(self):
        super().__init__("Tour radio", 22, "img/tour_radio.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        pass

    def explication(self) -> str:
        return "Une fois par tour, vous pouvez choisir de relancer vos dés"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
