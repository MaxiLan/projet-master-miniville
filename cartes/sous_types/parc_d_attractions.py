from cartes.sous_types.monument import Monument


class Parc_d_attractions(Monument):
    def __init__(self):
        super().__init__("Parc d'attractions", 16, "img/parc_d_attractions.png")

    def effet(self, joueur_t, joueur_p, joueurs_restants, banque, reserve):
        pass

    def explication(self) -> str:
        return "Si votre jet de dés est un double, rejouez un tour après celui ci"

    def dessine(self, screen, x: int, y: int):
        screen.blit(self.img, (x, y))
