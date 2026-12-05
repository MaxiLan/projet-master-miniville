from cartes.sous_types.monument import Monument


class Centre_commercial(Monument):
    def __init__(self):
        super().__init__("Centre commercial", 10, "img/centre_commercial.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        pass

    def explication(self) -> str:
        return "Vos établissements de type 'Tasse' et 'Brioche' rapportent une pièce de plus"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
