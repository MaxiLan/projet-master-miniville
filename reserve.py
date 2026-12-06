from cartes.sous_types.boulangerie import Boulangerie
from cartes.sous_types.cafe import Cafe
from cartes.sous_types.centre_d_affaires import Centre_d_affaires
from cartes.sous_types.chaine_de_television import Chaine_de_television
from cartes.sous_types.champs_de_ble import Champs_de_ble
from cartes.sous_types.fabrique_de_meubles import Fabrique_de_meubles
from cartes.sous_types.ferme import Ferme
from cartes.sous_types.foret import Foret
from cartes.sous_types.fromagerie import Fromagerie
from cartes.sous_types.marche_de_fruits_et_legumes import Marche_de_fruits_et_legumes
from cartes.sous_types.mine import Mine
from cartes.sous_types.restaurant import Restaurant
from cartes.sous_types.stade import Stade
from cartes.sous_types.superette import Superette
from cartes.sous_types.verger import Verger


class Reserve:
    def __init__(self, nb_joueurs: int):
        # effectif de chaque carte dans la pioche/réserve
        self.cartes = [
            [Champs_de_ble(), 6],
            [Ferme(), 6],
            [Boulangerie(), 6],
            [Cafe(), 6],
            [Superette(), 6],
            [Foret(), 6],
            [Centre_d_affaires(), nb_joueurs],
            [Stade(), nb_joueurs],
            [Chaine_de_television(), nb_joueurs],
            [Fromagerie(), 6],
            [Fabrique_de_meubles(), 6],
            [Mine(), 6],
            [Restaurant(), 6],
            [Verger(), 6],
            [Marche_de_fruits_et_legumes(), 6],
        ]

    def etat(self):
        vert = "\033[32m"
        bleu = "\033[34m"
        rose = "\033[95m"
        rouge = "\033[31m"
        reset = "\033[0m"

        print("Cartes de la réserve : <[quantité] Nom (numéro) prix>")
        s = ""
        for carte in self.cartes:
            nums = " ".join([str(num) for num in carte[0].numeros])
            if carte[0].couleur == "Bleu":
                s += f"- [{carte[1]}] {bleu}{carte[0].nom}{reset} ({nums}) {carte[0].prix}$ : {carte[0].explication()}; \n"
            elif carte[0].couleur == "Vert":
                s += f"- [{carte[1]}] {vert}{carte[0].nom}{reset} ({nums}) {carte[0].prix}$ : {carte[0].explication()}; \n"
            if carte[0].couleur == "Violet":
                s += f"- [{carte[1]}] {rose}{carte[0].nom}{reset} ({nums}) {carte[0].prix}$ : {carte[0].explication()}; \n"
            if carte[0].couleur == "Rouge":
                s += f"- [{carte[1]}] {rouge}{carte[0].nom}{reset} ({nums}) {carte[0].prix}$ : {carte[0].explication()}; \n"
        print(s)

    @staticmethod
    def test_non_regression_reserve():
        print(
            "======================================== Test sur __init__ ========================================"
        )
        reserve = Reserve(4)

        L = []
        for i in reserve.cartes:
            L.append(i[1])

        assert len(reserve.cartes) == 15
        assert L == [6, 6, 6, 6, 6, 6, 4, 4, 4, 6, 6, 6, 6, 6, 6]

        print(
            "======================================== Test sur etat ========================================"
        )
        # Scénario : on enlève un exemplaire de la carte Ferme()
        # A vérifier dans le terminal
        reserve = Reserve(6)

        reserve.etat()

        ferme = Ferme()
        nom = ferme.nom

        y = None
        z = None
        for carte in reserve.cartes:
            if nom == carte[0].nom:
                y = carte[1]
                carte[1] -= 1
                z = carte[1]

        reserve.etat()

        print(
            f"Avant achat, il y avait {y} exemplaires de Ferme, et après achat : {z}."
        )

        print("Tous les tests Entite sont passés ✓")


if __name__ == "__main__":
    Reserve.test_non_regression_reserve()
