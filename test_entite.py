from entite import Entite

class _EntiteTest(Entite):
    def type(self):
        return "test"

    def lancer(self):
        return 1, False

    def tour(self, banque, reserve, joueurs_restants):
        return False

_EntiteTest.test_non_regression_entite()