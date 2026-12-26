from banque import CompteBancaire


def test_deposer():
    compte = CompteBancaire("Alice", 1000)
    compte.deposer(200)
    assert compte.solde == 1200


def test_retirer():
    compte = CompteBancaire("Alice", 1000)
    compte.retirer(300)
    assert compte.solde == 700


def test_retirer_solde_insuffisant():
    compte = CompteBancaire("Alice", 100)
    compte.retirer(500)
    assert compte.solde == 100      # le solde n'a pas changé
