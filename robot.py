import copy
import random
import time

from cartes.sous_types.gare import Gare
from entite import Entite


class RobotRandom(Entite):
    def __init__(self, id: int):
        super().__init__(id)

    def lancer(self):
        de = 0
        nb_des = 1
        double = False

        for monument in self.monuments:
            if monument.nom == "Gare" and monument.est_construit:
                nb_des = 2

        if nb_des == 2:
            if random.randint(0, 1) == 0:
                print("Vous lancez 2 dés...")
                time.sleep(1)
                de1 = random.randint(1, 6)
                print(f"Le premier lancer donne {de1}")
                de2 = random.randint(1, 6)
                print(f"Le deuxième lancer donne {de2}")
                de = de1 + de2
                print(f"Le total est donc {de}")
                if de1 == de2:
                    double = True
            else:
                print("Vous lancez un dé...")
                time.sleep(1)
                de = random.randint(1, 6)
                print(f"Le résultat est {de}")
        else:
            print("Vous lancez un dé...")
            time.sleep(1)
            de = random.randint(1, 6)
            print(f"Le résultat est {de}")

        return de, double

    def tour(self, banque, reserve, joueurs_restants):
        """Réalise un tour du joueur"""
        de, double = self.lancer()

        # la tour radio permet de relancer les dés
        for monument in self.monuments:
            if monument.nom == "Tour radio" and monument.est_construit:
                p = random.randint(0, 1)
                if p == 0:
                    de, double = self.lancer()
                    break

        # active les effets des cartes du joueur
        for carte in self.cartes:
            if de in carte.numeros and carte.couleur != "Rouge":
                carte.effet(self, self, joueurs_restants, banque, reserve)

        # regarder chez les autres joueurs si l'effet est activable
        for j in joueurs_restants[::-1]:
            for carte in j.cartes:
                if de in carte.numeros and (
                    carte.couleur == "Bleu" or carte.couleur == "Rouge"
                ):
                    carte.effet(self, j, joueurs_restants, banque, reserve)

        print(f"\nVous avez maintenant {self.argent}$ \n")

        # choix des monuments
        construit_monument = False

        constructibles = []
        for i in range(len(self.monuments)):
            if (
                self.argent >= self.monuments[i].prix
                and not self.monuments[i].est_construit
            ):
                constructibles.append(i)

        if random.randint(0, 1) == 0 and len(constructibles) > 0:
            construit_monument = True
            p = random.choice(constructibles)
            self.monuments[p].est_construit = True
            self.payer(banque, self.monuments[p].prix)
            print(f"Vous avez construit le monument : {self.monuments[p].nom}")
            print(f"\nVous avez maintenant {self.argent}$ \n")

        # choix des cartes
        cartes_speciales = [
            carte.nom for carte in self.cartes if carte.couleur == "Violet"
        ]
        achetables = []
        for i in range(len(reserve.cartes)):
            if (
                self.argent >= reserve.cartes[i][0].prix
                and reserve.cartes[i][1] > 0
                and reserve.cartes[i][0].nom not in cartes_speciales
            ):
                achetables.append(i)

        if not construit_monument and random.randint(0, 1) == 0 and len(achetables) > 0:
            p = random.choice(achetables)
            self.payer(banque, reserve.cartes[p][0].prix)
            reserve.cartes[p][1] -= 1
            # on ajoute une copie de la carte au joueur
            self.ajouter_carte(copy.deepcopy(reserve.cartes[p][0]))
            print(f"Vous avez acheté le bâtiment : {reserve.cartes[p][0].nom}")
            print(f"\nVous avez maintenant {self.argent}$ \n")

        return double  # renvoie un booléen pour savoir si le robot rejoue

    def type(self) -> str:
        return "RobotRandom"

    @staticmethod
    def test_non_regression_robot():
        print(
            "======================================== Test sur lancer ========================================"
        )
        random.seed(9)
        joueur = RobotRandom(0)

        # Scénario 1 : lancer 1 dé (sans Gare)
        de, double = joueur.lancer()

        assert 0 < de < 7
        assert double is False

        # Scénario 2 : lancer 2 dés (avec Gare)
        joueur.monuments = [Gare()]
        joueur.monuments[0].est_construit = True

        de, double = joueur.lancer()

        assert 1 < de < 13
        assert isinstance(double, bool)  # pas forcément un double, dépend de la seed

        print("Tous les tests sont passés ✓")


if __name__ == "__main__":
    RobotRandom.test_non_regression_robot()
