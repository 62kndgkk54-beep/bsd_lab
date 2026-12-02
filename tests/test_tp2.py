# tests avec les exemples donnes dans le sujet du TP2
# lancer avec : python3 -m tests.test_tp2

import os

from cryptobox import vigenere, casseur_vigenere

ICI = os.path.dirname(__file__)


def lire(*chemin):
    with open(os.path.join(ICI, *chemin), encoding="utf-8") as f:
        return f.read()


def test_vigenere_chiffrer():
    # exemple 1 du sujet : cle CLE, ATTAQUE A L'AUBE -> CEXCBYG L P'CFFG
    assert vigenere.chiffrer("ATTAQUE A L'AUBE", "CLE") == "CEXCBYG L P'CFFG"
    # exemple 2 du sujet : cle TP, LA CLE, 14H -> EP VAX, 14W
    assert vigenere.chiffrer("LA CLE, 14H", "TP") == "EP VAX, 14W"


def test_vigenere_dechiffrer():
    # on dechiffre ce qu'on vient de chiffrer
    assert vigenere.dechiffrer("CEXCBYG L P'CFFG", "CLE") == "ATTAQUE A L'AUBE"
    assert vigenere.dechiffrer("EP VAX, 14W", "TP") == "LA CLE, 14H"


def test_vigenere_roundtrip():
    # chiffrer puis dechiffrer doit redonner le texte original
    msg = "BONJOUR LE MONDE, IL FAIT 25 DEGRES !"
    cle = "SECRET"
    assert vigenere.dechiffrer(vigenere.chiffrer(msg, cle), cle) == msg


def test_vigenere_accents_et_minuscules():
    # convention : "Cle a l'ecole" (avec accents) devient "CLE A L'ECOLE" avant de chiffrer
    assert vigenere.normaliser("Clé à l'école") == "CLE A L'ECOLE"
    assert vigenere.chiffrer("Clé à l'école", "cle") == vigenere.chiffrer("CLE A L'ECOLE", "CLE")
    assert vigenere.dechiffrer(vigenere.chiffrer("Clé à l'école", "CLE"), "CLE") == "CLE A L'ECOLE"


def test_vigenere_cle_invalide():
    # une cle sans aucune lettre est refusee proprement
    for cle in ["", "  ", "123"]:
        try:
            vigenere.chiffrer("ABC", cle)
            assert False, "une cle vide aurait du etre refusee"
        except ValueError:
            pass


def test_casseur_garder_lettres():
    assert casseur_vigenere.garder_lettres("AB, CD! 12 EF") == "ABCDEF"


def test_casseur_decouper_colonnes():
    cols = casseur_vigenere.decouper_colonnes("ABCDEFGHI", 3)
    assert cols == ["ADG", "BEH", "CFI"]


def test_casseur_lettre_plus_frequente():
    assert casseur_vigenere.lettre_plus_frequente("AABBBCC") == "B"


def test_casseur_texte_independant():
    # le casseur doit marcher sur n'importe quel texte francais assez long,
    # pas seulement celui du sujet : on chiffre notre propre texte avec plusieurs cles
    clair = lire("data", "texte_francais.txt")
    for cle in ["BSD", "CLEF", "GENOME", "BIOINFO", "SECURITE"]:
        chiffre = vigenere.chiffrer(clair, cle)
        assert casseur_vigenere.casser(chiffre, len(cle)) == cle
        assert vigenere.dechiffrer(chiffre, cle) == vigenere.normaliser(clair)


def test_casseur_longueur_inconnue():
    # sans donner L : on doit retrouver la plus petite longueur lisible
    # (CLEF et pas CLEFCLEF, meme si L = 8 donne aussi un texte lisible)
    clair = lire("data", "texte_francais.txt")
    for cle in ["CLEF", "GENOME", "PISTACHE"]:
        L, cle_trouvee, texte, essais = casseur_vigenere.casser_longueur_inconnue(
            vigenere.chiffrer(clair, cle))
        assert (L, cle_trouvee) == (len(cle), cle)
        assert texte == vigenere.normaliser(clair)
        assert len(essais) == 9  # L = 2 a 10


def test_score_lisible():
    assert casseur_vigenere.score_lisible("LE CHAT EST SUR LA TABLE") > 0.5
    assert casseur_vigenere.score_lisible("XQ ZRKW PLM VYT") == 0.0


def test_challenges_binome_44():
    # les flags du sujet (groupe 44) sont retrouves par l'outil
    assert vigenere.dechiffrer("MVIUCYSC", "ZXQCQWZZ") == "NYSSMCTD"
    casseur = lire("..", "challenges", "data", "casseur.txt")
    assert casseur_vigenere.casser(casseur, 9) == "YPAVABHFK"
    bonus = lire("..", "challenges", "data", "bonus.txt")
    L, cle, _, _ = casseur_vigenere.casser_longueur_inconnue(bonus)
    assert (L, cle) == (8, "TGMHOJWA")


if __name__ == "__main__":
    test_vigenere_chiffrer()
    test_vigenere_dechiffrer()
    test_vigenere_roundtrip()
    test_vigenere_accents_et_minuscules()
    test_vigenere_cle_invalide()
    test_casseur_garder_lettres()
    test_casseur_decouper_colonnes()
    test_casseur_lettre_plus_frequente()
    test_casseur_texte_independant()
    test_casseur_longueur_inconnue()
    test_score_lisible()
    test_challenges_binome_44()
    print("TP2 : tous les tests passent")
