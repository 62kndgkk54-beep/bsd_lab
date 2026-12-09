# RSA jouet code a la main (sans bibliotheque RSA ni pow(m, e, n))
# conventions du TP :
#   - A = 0, B = 1, ... Z = 25
#   - chaque lettre est chiffree separement (un mot de 8 lettres -> 8 nombres)
#   - il faut n > 25 pour pouvoir chiffrer toutes les lettres

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def puissance_mod(m, e, n):
    # calcul manuel : r = 1, puis repeter e fois r = (r * m) % n
    if n <= 0:
        raise ValueError("n doit etre strictement positif")
    if e < 0:
        raise ValueError("l'exposant doit etre positif ou nul")
    r = 1
    for _ in range(e):
        r = (r * m) % n
    return r


def est_e_valide(e, phi):
    # aucun nombre de 2 a e ne doit diviser a la fois e et phi
    if e < 2 or phi <= 1:
        return False
    for div in range(2, e + 1):
        if e % div == 0 and phi % div == 0:
            return False
    return True


def trouver_d(e, phi):
    # essayer d = 1, 2, 3... jusqu'a ce que (e * d) mod phi = 1
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d
    raise ValueError("impossible de trouver d (e et phi ne sont pas premiers entre eux)")


def fabriquer_cles(p, q, e):
    # calcule n, phi et d a partir de p, q et e
    if p < 2 or q < 2:
        raise ValueError("p et q doivent etre superieurs ou egaux a 2")
    n = p * q
    phi = (p - 1) * (q - 1)
    if not est_e_valide(e, phi):
        raise ValueError("e invalide : e et phi partagent un diviseur >= 2")
    d = trouver_d(e, phi)
    return n, phi, d


def chiffrer_nombre(m, e, n):
    return puissance_mod(m, e, n)


def dechiffrer_nombre(c, d, n):
    return puissance_mod(c, d, n)


def chiffrer_mot(mot, e, n):
    # chaque lettre est chiffree seule : A=0 ... Z=25
    if n <= 25:
        raise ValueError("n doit etre strictement superieur a 25")
    mot = mot.strip().upper()
    nombres = []
    for c in mot:
        if c not in ALPHABET:
            raise ValueError(f"caractere non supporte (lettres A-Z uniquement) : {c}")
        m = ord(c) - ord('A')
        nombres.append(puissance_mod(m, e, n))
    return nombres


def dechiffrer_mot(nombres, d, n):
    # dechiffre une liste de nombres (ou une chaine d'entiers separes par des espaces)
    if n <= 25:
        raise ValueError("n doit etre strictement superieur a 25")
    if isinstance(nombres, str):
        nombres = [int(x) for x in nombres.split()]
    resultat = ""
    for c in nombres:
        m = puissance_mod(c, d, n)
        if m < 0 or m > 25:
            raise ValueError(f"valeur dechiffree hors alphabet [0..25] : {m}")
        resultat += chr(m + ord('A'))
    return resultat


def factoriser(n):
    # essaie les diviseurs 2, 3, 4... pour retrouver p et q
    if n < 4:
        raise ValueError("n est trop petit pour etre factorise")
    div = 2
    while div * div <= n:
        if n % div == 0:
            return div, n // div
        div += 1
    raise ValueError("aucun diviseur trouve pour n")


def casser(n, e, nombres):
    # casse RSA a partir de la cle publique (n, e) uniquement :
    #   1) factoriser n en p et q
    #   2) calculer phi = (p - 1) * (q - 1)
    #   3) trouver d
    #   4) dechiffrer le message
    p, q = factoriser(n)
    phi = (p - 1) * (q - 1)
    d = trouver_d(e, phi)
    clair = dechiffrer_mot(nombres, d, n)
    return p, q, phi, d, clair
