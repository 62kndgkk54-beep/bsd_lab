# tests avec les exemples donnes dans le sujet du TP3
# lancer avec : python3 -m tests.test_tp3

import os
import tempfile

from cryptobox import rsa, sha256


def test_rsa_cles():
    # exemple 1 : p = 5, q = 11, e = 3 -> n = 55, phi = 40, d = 27
    assert rsa.fabriquer_cles(5, 11, 3) == (55, 40, 27)
    # exemple 2 : p = 61, q = 53, e = 17 -> n = 3233, d = 2753
    n, phi, d = rsa.fabriquer_cles(61, 53, 17)
    assert n == 3233
    assert phi == 3120
    assert d == 2753


def test_rsa_verification_e():
    # e = 2 partage un diviseur avec phi = 40 -> doit lever ValueError
    assert not rsa.est_e_valide(2, 40)
    assert not rsa.est_e_valide(5, 40)
    assert rsa.est_e_valide(3, 40)
    try:
        rsa.fabriquer_cles(5, 11, 2)
        assert False, "aurait du refuser e=2 pour phi=40"
    except ValueError:
        pass


def test_rsa_nombres():
    # exemple 1 : chiffrer 9 donne 14, dechiffrer 14 donne 9
    assert rsa.chiffrer_nombre(9, 3, 55) == 14
    assert rsa.dechiffrer_nombre(14, 27, 55) == 9

    # exemple 2 : chiffrer 65 donne 2790 (avec n=3233, e=17, d=2753)
    assert rsa.chiffrer_nombre(65, 17, 3233) == 2790
    assert rsa.dechiffrer_nombre(2790, 2753, 3233) == 65


def test_rsa_mots():
    # exemple du sujet : chiffrer BSD donne 1 2 27
    assert rsa.chiffrer_mot("BSD", 3, 55) == [1, 2, 27]
    assert rsa.dechiffrer_mot([1, 2, 27], 27, 55) == "BSD"
    assert rsa.dechiffrer_mot("1 2 27", 27, 55) == "BSD"


def test_rsa_casser():
    # on chiffre un mot puis on le casse avec uniquement (n, e)
    n, _, _ = rsa.fabriquer_cles(61, 53, 17)
    chiffre = rsa.chiffrer_mot("CRYPTO", 17, n)
    p, q, phi, d, clair = rsa.casser(n, 17, chiffre)
    assert p * q == n
    assert phi == 3120
    assert d == 2753
    assert clair == "CRYPTO"


def test_sha256_textes():
    # exemples du sujet
    assert (
        sha256.empreinte_texte("abc")
        == "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"
    )
    assert (
        sha256.empreinte_texte("")
        == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
    )
    assert (
        sha256.empreinte_texte("BSD")
        == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
    )


def test_sha256_fichiers():
    with tempfile.TemporaryDirectory() as tmpdir:
        f1 = os.path.join(tmpdir, "a.txt")
        f2 = os.path.join(tmpdir, "b.txt")
        f3 = os.path.join(tmpdir, "c.txt")

        with open(f1, "w", encoding="utf-8") as f:
            f.write("BSD")
        with open(f2, "w", encoding="utf-8") as f:
            f.write("BSD")
        with open(f3, "w", encoding="utf-8") as f:
            f.write("BSD!")

        assert (
            sha256.empreinte_fichier(f1)
            == "49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93"
        )
        identiques, _, _ = sha256.comparer_fichiers(f1, f2)
        assert identiques is True
        identiques, _, _ = sha256.comparer_fichiers(f1, f3)
        assert identiques is False


def test_sha256_force_brute():
    cible = sha256.empreinte_texte("ABBA")
    assert sha256.retrouver_mdp_4_lettres(cible) == "ABBA"


if __name__ == "__main__":
    test_rsa_cles()
    test_rsa_verification_e()
    test_rsa_nombres()
    test_rsa_mots()
    test_rsa_casser()
    test_sha256_textes()
    test_sha256_fichiers()
    test_sha256_force_brute()
    print("TP3 : tous les tests passent")
