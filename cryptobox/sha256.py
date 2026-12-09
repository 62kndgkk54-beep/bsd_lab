# Empreintes SHA-256 (avec la bibliotheque standard hashlib)
# fonctions :
#   - calculer l'empreinte d'un texte
#   - calculer l'empreinte d'un fichier
#   - comparer deux fichiers (identiques ou modifies)
#   - retrouver un mot de passe de 4 lettres majuscules par force brute

import hashlib
from itertools import product

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def empreinte_texte(texte):
    # retourne l'empreinte SHA-256 hexadecimale d'une chaine UTF-8
    return hashlib.sha256(texte.encode("utf-8")).hexdigest()


def empreinte_fichier(chemin):
    # lit le fichier par blocs en binaire et calcule son empreinte SHA-256
    h = hashlib.sha256()
    with open(chemin, "rb") as f:
        while True:
            bloc = f.read(65536)
            if not bloc:
                break
            h.update(bloc)
    return h.hexdigest()


def comparer_fichiers(chemin1, chemin2):
    # compare deux fichiers via leur empreinte SHA-256
    h1 = empreinte_fichier(chemin1)
    h2 = empreinte_fichier(chemin2)
    return h1 == h2, h1, h2


def retrouver_mdp_4_lettres(empreinte_cible):
    # essaie AAAA, AAAB... jusqu'a ZZZZ et garde celui qui a la meme empreinte
    cible = empreinte_cible.strip().lower()
    for lettres in product(ALPHABET, repeat=4):
        mdp = "".join(lettres)
        if empreinte_texte(mdp) == cible:
            return mdp
    return None
