import copy
import random
import time
from unittest.mock import patch

from banque import Banque
from cartes.sous_types.boulangerie import Boulangerie
from cartes.sous_types.ferme import Ferme
from cartes.sous_types.gare import Gare
from cartes.sous_types.parc_d_attractions import Parc_d_attractions
from cartes.sous_types.tour_radio import Tour_radio
from entite import Entite
from reserve import Reserve


class Joueur(Entite):
    def __init__(self, id: int):
        super().__init__(id)

    def lancer(self) -> tuple[int, bool]:
        """Lance un ou deux dés selon l'état du joueur

        Returns
        -------
        q : int
            Valeur du dé ou somme des deux dés lancés.
        double : bool
            Booléan étant vrai s'il y a deux dés et qu'ils ont la même valeur, faux sinon.

        """
        jaune = "\033[33m"
        reset = "\033[0m"
        de = 0
        nb_des = 1
        double = False

        for monument in self.monuments:
            if monument.nom == "Gare" and monument.est_construit:
                nb_des = 2

        if nb_des == 2:
            while True:
                choix = input(
                    f"{jaune}(Gare){reset} Vous avez 2 dés. Voulez-vous lancer les deux ? [y/n] "
                )
                if choix == "y" or choix == "n":
                    break
                print("Veuillez répondre 'y' pour oui ou 'n' pour non.")

            if choix == "y":
                input("> Lancer les 2 dés [Entrée]  <")
                print("Vous lancez 2 dés...")
                time.sleep(1)
                de1 = random.randint(1, 6)
                print(f"Le premier lancer donne {de1}")
                de2 = random.randint(1, 6)
                print(f"Le deuxième lancer donne {de2}")
                de = de1 + de2
                print(f"Le total est donc {de}")
                time.sleep(0.5)
                if de1 == de2:
                    double = True
            else:
                input("> Lancer le dé [Entrée]  <")
                print("Vous lancez un dé...")
                time.sleep(1)
                de = random.randint(1, 6)
                print(f"Le résultat est {de}")
                time.sleep(0.5)
        else:
            input("> Lancer le dé [Entrée]  <")
            print("Vous lancez un dé...")
            time.sleep(1)
            de = random.randint(1, 6)
            print(f"Le résultat est {de}")
            time.sleep(0.5)

        return de, double

    def tour(self, banque, reserve, joueurs_restants):
        """Réalise un tour du joueur"""
        jaune = "\033[33m"
        reset = "\033[0m"

        de, double = self.lancer()

        # la tour radio permet de relancer les dés
        for monument in self.monuments:
            if monument.nom == "Tour radio" and monument.est_construit:
                while True:
                    choix1 = input(
                        f"{jaune}(Tour radio){reset} Voulez-vous relancer vos dés ? [y/n] "
                    )
                    if choix1 == "y" or choix1 == "n":
                        break
                    print(f"Veuillez répondre 'y' pour oui ou 'n' pour non.")

                if choix1 == "y":
                    de, double = self.lancer()
                    break

        # active les effets des cartes du joueur
        for carte in self.cartes:
            if de in carte.numeros and carte.couleur != "Rouge":
                carte.effet(self, self, joueurs_restants, banque, reserve)

        # regarder chez les autres joueurs si l'effet est activable
        for j in joueurs_restants[::-1]:  # transaction dans le sens inverse
            for carte in j.cartes:
                if de in carte.numeros and (
                    carte.couleur == "Bleu" or carte.couleur == "Rouge"
                ):
                    carte.effet(self, j, joueurs_restants, banque, reserve)

        print(f"\nVous avez maintenant {self.argent}$ \n")

        # choix des monuments/cartes
        continuer = True
        while continuer:
            while True:
                choix_monument = input(
                    "Voulez-vous construire un de vos monuments ? [y/n] "
                )
                if choix_monument == "y" or choix_monument == "n":
                    break
                print(f"Veuillez répondre 'y' pour oui ou 'n' pour non.")
            if choix_monument == "y":
                choix3 = input("Entrez le choix du monument (nom du monument) : ")
                cpt = 0
                for monument in self.monuments:
                    if choix3 == monument.nom:
                        if self.argent >= monument.prix and not monument.est_construit:
                            monument.est_construit = True
                            self.payer(banque, monument.prix)
                            print(f"Vous avez construit le monument : {monument.nom}")
                            print(f"\nVous avez maintenant {self.argent}$ \n")
                            continuer = False
                            break
                        elif monument.est_construit:
                            print("Le monument est déjà construit")
                            break
                        else:
                            print("Vous n'avez pas assez d'argent")
                            break
                    cpt += 1
                # on a regardé tous les monuments sans trouver
                if cpt == len(self.monuments):
                    print(f"Veuillez choisir un monument existant.")
            else:
                break

        # si le joueur vient de gagner, on arrête
        if all([monument.est_construit for monument in self.monuments]):
            return double

        # si le joueur n'a pas construit de monument
        if continuer:
            # on affiche la réserve
            reserve.etat()

        while continuer:
            while True:
                choix_batiment = input("Voulez-vous construire un bâtiment ? [y/n] ")
                if choix_batiment == "y" or choix_batiment == "n":
                    break
                print(f"Veuillez répondre 'y' pour oui ou 'n' pour non.")

            if choix_batiment == "y":
                cartes_speciales = [
                    carte.nom for carte in self.cartes if carte.couleur == "Violet"
                ]
                nom = input("Entrez le choix du bâtiment (nom de la carte) : ")
                cpt = 0
                for carte in reserve.cartes:
                    if nom == carte[0].nom:
                        if self.argent >= carte[0].prix:
                            if carte[1] > 0:
                                if carte[0].nom not in cartes_speciales:
                                    self.payer(banque, carte[0].prix)
                                    carte[1] -= 1
                                    # on ajoute une copie de la carte au joueur
                                    self.ajouter_carte(copy.deepcopy(carte[0]))
                                    print(f"Vous avez acheté le bâtiment : {nom}")
                                    time.sleep(0.5)
                                    print(f"\nVous avez maintenant {self.argent}$ \n")
                                    continuer = False
                                    break
                                else:
                                    print("Vous avez déjà cette carte spéciale")
                                    break
                            else:
                                print("Cette carte est épuisée")
                                break
                        else:
                            print("Vous n'avez pas assez d'argent")
                            break
                    cpt += 1

                # traverse toutes les cartes de la reserve sans trouver
                if cpt == len(reserve.cartes):
                    print("Ce bâtiment n'existe pas")
            else:
                continuer = False

        return double  # renvoie un booléen pour savoir si le joueur rejoue

    @staticmethod
    def test_non_regression_joueur():
        print(
            "======================================== Test sur lancer ========================================"
        )
        random.seed(9)
        joueur = Joueur(0)

        # Scénario 1 : lancer 1 dé (sans Gare)
        with patch("builtins.input", return_value="y"):
            de, double = joueur.lancer()

        assert 0 < de < 7
        assert double is False

        # Scénario 2 : lancer 2 dés (avec Gare)
        joueur.monuments = [Gare()]
        joueur.monuments[0].est_construit = True

        # contourner utilisation de input
        with patch("builtins.input", return_value="y"):
            de, double = joueur.lancer()

        assert 1 < de < 13
        assert isinstance(double, bool)  # pas forcément un double, dépend de la seed

        # Scénario 3 : lancer 1 dé (avec Gare)
        # contourner utilisation de input
        with patch("builtins.input", return_value="n"):
            de, double = joueur.lancer()

        assert 0 < de < 7
        assert double is False

        print(
            "======================================== Test sur tour ========================================"
        )

        # Scénario 1 : relance de dés (Tour Radio) (à observer dans le terminal) / achat du monument Parc d'attractions
        random.seed(9)
        banque = Banque()
        reserve = Reserve(2)
        adversaire = Joueur(1)

        joueur.monuments = [Tour_radio(), Parc_d_attractions()]
        joueur.monuments[0].est_construit = True
        joueur.cartes = []

        joueur.recevoir(16)
        a = joueur._argent
        b = banque.argent

        with patch(
            "builtins.input",
            side_effect=["[Entrée]", "y", "[Entrée]", "y", "Parc d'attractions"],
        ):
            double = joueur.tour(banque, reserve, [adversaire])

        assert joueur._argent == a - 16
        assert banque.argent == b + 16
        assert joueur.monuments[1].est_construit is True

        # Scénario 2 : non relance de dés (Tour Radio) (à observer dans le terminal) / achat du batiment Ferme
        joueur.monuments = [Tour_radio(), Gare()]
        joueur.monuments[0].est_construit = True
        joueur.cartes = []

        joueur.recevoir(1)
        a = joueur._argent
        b = banque.argent

        for i in reserve.cartes:
            if i[0].nom == "Ferme":
                z = i
        qte_avant_tour = z[1]

        with patch("builtins.input", side_effect=["[Entrée]", "n", "n", "y", "Ferme"]):
            double = joueur.tour(banque, reserve, [adversaire])

        for i in reserve.cartes:
            if i[0].nom == "Ferme":
                y = i

        assert joueur._argent == a - 1
        assert banque.argent == b + 1
        assert isinstance(
            joueur.cartes[0], Ferme
        )  # ajout aux cartes et ajout qui est bien une ferme
        assert (
            qte_avant_tour - 1 == y[1]
        )  # Savoir si qte de cartes ferme est réduite dans réserve après achat

        # Scénario 3 : non relance de dés (pas Tour Radio) / activation des cartes du joueur courant et du joueur restant / aucun achat
        random.seed(9)
        banque = Banque()
        reserve = Reserve(2)
        adversaire = Joueur(1)

        joueur.monuments = [Gare()]
        joueur.cartes = [Boulangerie()]
        adversaire.cartes = [Ferme()]

        a = joueur.argent
        b = adversaire.argent

        with (
            patch("random.randint", side_effect=[2]),
            patch("builtins.input", side_effect=["[Entrée]", "n", "n"]),
        ):
            double = joueur.tour(banque, reserve, [adversaire])

        assert joueur.argent == a + 1
        assert adversaire.argent == b + 1

        print("Tous les tests sont passés ✓")

    def type(self) -> str:
        return "Joueur"

    def dessine(self, screen):  # NON FONCTIONNEL
        """Dessine ce qui est necéssaire pour le tour du joueur"""
        pass
        """
        print("dessine....")
        screen.fill("white")

        font1 = pygame.font.SysFont("Adwaita Mono", 20)
        txt1 = font1.render(f"Le joueur {self.id+1} joue son tour", True, (0, 0, 0))
        screen.blit(txt1, (screen.get_width() // 2 - txt1.get_width() // 2, 0))

        font2 = pygame.font.SysFont("Adwaita Mono", 15)
        txt2 = font2.render(f"Voici vos cartes :", True, (0, 0, 0))
        screen.blit(txt2, (0, txt1.get_height()))

        # largeur/hauteur des cartes
        w = 130
        l = 200

        delta = 10
        nb_cartes_lignes = screen.get_width() // (w + delta)
        for i in range(len(self.cartes)):
            x = (i % nb_cartes_lignes) * (w + delta)
            y = (i // nb_cartes_lignes) * (l + delta) + 50
            self.cartes[i].dessine(screen, x, y)

        pygame.display.flip()
        """


if __name__ == "__main__":
    Joueur.test_non_regression_joueur()
