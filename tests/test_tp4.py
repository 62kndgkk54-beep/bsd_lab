# tests du TP4 (comparaison d'empreintes + dechiffrement du message)
# lancer avec : python3 -m tests.test_tp4

import numpy as np

from cryptobox import empreintes, vigenere


def fausse_empreinte(graine):
    # image de test : bruit lisse en niveaux de gris (pas une vraie empreinte)
    rng = np.random.RandomState(graine)
    img = (rng.rand(200, 160) * 255).astype(np.uint8)
    import cv2
    return cv2.GaussianBlur(img, (0, 0), 2)


def test_score_trace_identique():
    # un morceau du centre de l'empreinte (sans rotation) doit avoir un score proche de 1
    emp = fausse_empreinte(1)
    h, w = emp.shape
    trace = emp[h // 8:7 * h // 8, w // 8:7 * w // 8]
    assert empreintes.score(trace, emp) > 0.9


def test_score_autre_doigt():
    a = fausse_empreinte(1)
    b = fausse_empreinte(2)
    h, w = a.shape
    trace = a[h // 8:7 * h // 8, w // 8:7 * w // 8]
    assert empreintes.score(trace, b) < 0.6


def test_vigenere_message():
    # on chiffre une phrase au format du sujet puis on la dechiffre avec la cle
    phrase = "BRAVO, LE CODE EST ABC."
    c = vigenere.chiffrer(phrase, "EBENE")
    assert vigenere.dechiffrer(c, "EBENE") == phrase


if __name__ == "__main__":
    test_score_trace_identique()
    test_score_autre_doigt()
    test_vigenere_message()
    print("TP4 : tous les tests passent")
