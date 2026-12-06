from unittest.mock import patch

from banque import Banque
from cartes.sous_types.boulangerie import Boulangerie
from cartes.sous_types.cafe import Cafe
from cartes.sous_types.centre_commercial import Centre_commercial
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
from joueur import Joueur
from reserve import Reserve


def test_champs_de_ble():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Champs_de_ble()
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a
    assert j1.argent == d + 1
    assert b.argent == c - 1


def test_ferme():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Ferme()
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a
    assert j1.argent == d + 1
    assert b.argent == c - 1


def test_foret():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Foret()
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a
    assert j1.argent == d + 1
    assert b.argent == c - 1


def test_mine():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Mine()
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a
    assert j1.argent == d + 5
    assert b.argent == c - 5


def test_verger():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Verger()
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a
    assert j1.argent == d + 3
    assert b.argent == c - 3


if __name__ == "__main__":
    test_champs_de_ble()
    test_ferme()
    test_foret()
    test_mine()
    test_verger()
    print("Tous les tests des cartes bleues sont passés ✓")


def test_cafe():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    j1.monuments = [Centre_commercial()]
    carte = Cafe()
    j.recevoir(5)
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a - 1
    assert j1.argent == d + 1
    assert b.argent == c


def test_restaurant():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    j1.monuments = [Centre_commercial()]
    carte = Restaurant()
    j.recevoir(5)
    a = j.argent
    c = b.argent
    d = j1.argent
    j1.ajouter_carte(carte)
    carte.effet(j, j1, [j1], b, r)
    assert j.argent == a - 2
    assert j1.argent == d + 2
    assert b.argent == c


if __name__ == "__main__":
    test_cafe()
    test_restaurant()
    print("Tous les tests des cartes rouges sont passés ✓")


def test_fabrique_de_meuble():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Fabrique_de_meubles()
    carte1 = Foret()
    a = j.argent
    c = b.argent
    d1 = j1.argent
    j1.ajouter_carte(carte)
    j1.ajouter_carte(carte1)
    j1.ajouter_carte(carte1)
    carte.effet(j1, j1, [], b, r)
    assert j.argent == a
    assert j1.argent == d1 + 6
    assert b.argent == c - 6


def test_boulangerie():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Boulangerie()
    a = j.argent
    c = b.argent
    d1 = j1.argent
    j.ajouter_carte(carte)
    carte.effet(j, j, [], b, r)
    assert j.argent == a + 1
    assert b.argent == c - 1
    assert j1.argent == d1


def test_superette():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Superette()
    a = j.argent
    c = b.argent
    d1 = j1.argent
    carte.effet(j, j, [], b, r)
    assert j.argent == a + 3
    assert b.argent == c - 3
    assert j1.argent == d1


def test_fromagerie():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Fromagerie()
    carte1 = Ferme()
    a = j.argent
    c = b.argent
    d1 = j1.argent
    j1.ajouter_carte(carte)
    j1.ajouter_carte(carte1)
    j1.ajouter_carte(carte1)
    carte.effet(j1, j1, [], b, r)
    assert j.argent == a
    assert j1.argent == d1 + 6
    assert b.argent == c - 6


def test_marche_fruits_et_legumes():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)
    carte = Marche_de_fruits_et_legumes()
    carte1 = Champs_de_ble()
    a = j.argent
    c = b.argent
    d1 = j1.argent
    j1.ajouter_carte(carte)
    j1.ajouter_carte(carte1)
    j1.ajouter_carte(carte1)
    carte.effet(j1, j1, [], b, r)
    assert j.argent == a
    assert j1.argent == d1 + 4
    assert b.argent == c - 4


if __name__ == "__main__":
    test_boulangerie()
    test_superette()
    test_fabrique_de_meuble()
    test_fromagerie()
    test_marche_fruits_et_legumes()
    print("Tous les tests des cartes vertes sont passés ✓")


def test_stade():
    b = Banque()
    r = Reserve(3)
    j = Joueur(0)
    j1 = Joueur(1)
    j2 = Joueur(2)
    j.recevoir(5)
    j2.recevoir(5)
    carte = Stade()
    a = j.argent
    c = b.argent
    d = j1.argent
    e = j2.argent
    j1.ajouter_carte(carte)
    carte.effet(j1, j1, [j, j2], b, r)
    assert j.argent == a - 2
    assert j1.argent == d + 4
    assert j2.argent == e - 2
    assert b.argent == c


def test_chaine_de_television():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)

    j1.recevoir(10)
    carte = Chaine_de_television()
    j.ajouter_carte(carte)

    a = j.argent
    d = j1.argent

    with patch("builtins.input", side_effect=["2"]):
        carte.effet(j, j, [j1], b, r)

    assert j.argent == a + 5
    assert j1.argent == d - 5


def test_centre_d_affaires():
    b = Banque()
    r = Reserve(2)
    j = Joueur(0)
    j1 = Joueur(1)

    ca = Centre_d_affaires()
    ble = Champs_de_ble()
    mine = Mine()

    j.ajouter_carte(ca)
    j.ajouter_carte(ble)
    j1.ajouter_carte(mine)

    with patch("builtins.input", side_effect=["y", "2", "y", "Mine", "Champs de blé"]):
        ca.effet(j, j, [j1], b, r)

    assert any(isinstance(c, Mine) for c in j.cartes)
    assert any(isinstance(c, Champs_de_ble) for c in j1.cartes)


if __name__ == "__main__":
    test_centre_d_affaires()
    test_stade()
    test_chaine_de_television()
    print("Tous les tests des cartes violettes sont passés ✓")
