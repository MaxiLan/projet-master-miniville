from cartes.sous_types.monument import Monument


class Gare(Monument):
    def __init__(self):
        super().__init__("Gare", 4, "img/gare.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        pass

    def explication(self) -> str:
        return "Vous pouvez lancer deux dés"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
