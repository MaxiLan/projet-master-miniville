from entite import Entite


class Banque:
    def __init__(self):
        self.argent = 171

    def recevoir(self, somme: int):
        """
        La banque reçoit de l'argent.

        Parameters
        ----------
        somme : int
            Somme positive d'argent à recevoir.

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """
        if somme < 0:
            raise ValueError("La somme d'argent à recevoir ne peut pas être négative")

        self.argent += somme

    def payer(self, beneficiaire: Entite, somme: int):
        """
        La banque paye le bénéficiaire.

        Parameters
        ----------
        beneficiaire :  Entite
            Bénéficiaire du paiement
        somme : int
            Somme positive d'argent à payer.

        Raises
        ------
        ValueError
            Si `somme` est négatif.
        """
        if somme < 0:
            raise ValueError("La somme d'argent à payer ne peut pas être négative")

        q = min(somme, self.argent)
        self.argent -= q
        beneficiaire.recevoir(q)
        return q  # on renvoie le vrai montant payé

    @staticmethod
    def test_non_regression_banque():
        from joueur import Joueur

        banque = Banque()
        print(
            "======================================== Test sur recevoir ========================================"
        )
        # Scénario 1 : La banque reçoit 5€
        a = banque.argent
        banque.recevoir(5)

        assert banque.argent == a + 5

        # Scénario 2 : La banque reçoit -5€ : erreur
        erreur = False
        try:
            banque.recevoir(-5)
        except ValueError:
            erreur = True

        assert erreur == True

        print(
            "======================================== Test sur payer ========================================"
        )
        # Scénario 1 : La banque paye le joueur 1 : 5€
        joueur = Joueur(0)

        banque.argent = 10

        a = joueur.argent
        b = banque.argent

        q = banque.payer(joueur, 5)

        assert joueur.argent == a + 5
        assert banque.argent == b - 5
        assert q == 5  # q est bien l'argent payé

        # Scénario 2 : La banque paye le joueur 1 : 5€ (pas assez de sous)
        banque.argent = 4

        a = joueur.argent
        b = banque.argent

        q = banque.payer(joueur, 5)

        assert joueur.argent == a + q
        assert banque.argent == 0
        assert q == 4  # q est bien l'argent payé

        # Scénario 3 : La banque paye le joueur 1 : -5€

        erreur = False
        try:
            q = banque.payer(joueur, -5)
        except ValueError:
            erreur = True

        assert erreur == True

        # Scénario 4 : La banque paye le joueur 1, mais n'a plus de sous
        banque.argent = 0

        a = joueur.argent
        b = banque.argent

        q = banque.payer(joueur, 5)

        assert joueur.argent == a
        assert banque.argent == b
        assert q == 0  # q est bien l'argent payé

        print("Tous les tests sont passés ✓")


if __name__ == "__main__":
    Banque.test_non_regression_banque()
