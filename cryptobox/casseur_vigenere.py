# Casseur de Vigenere
#
# on recoit un texte chiffre (en francais, assez long) et la longueur L de la cle
# on retrouve la cle tout seul :
#   1) garder seulement les lettres
#   2) decouper en L colonnes
#   3) dans chaque colonne, la lettre la plus frequente est un E chiffre
#   4) decalage = cette lettre - E  =>  lettre de cle

from cryptobox import vigenere

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def garder_lettres(texte):
    # ne garde que les lettres, en majuscules et sans accent
    resultat = ""
    for c in vigenere.normaliser(texte):
        if c in ALPHABET:
            resultat += c
    return resultat


def decouper_colonnes(lettres, L):
    # lettres 1, 1+L, 1+2L... dans la colonne 1 ; lettres 2, 2+L... dans la colonne 2, etc.
    colonnes = []
    for col in range(L):
        colonne = ""
        for i in range(col, len(lettres), L):
            colonne += lettres[i]
        colonnes.append(colonne)
    return colonnes


def lettre_plus_frequente(colonne):
    # compte chaque lettre et renvoie la plus frequente
    compteur = {}
    for c in colonne:
        if c in compteur:
            compteur[c] += 1
        else:
            compteur[c] = 1
    # on cherche le max
    meilleure = ""
    meilleur_score = 0
    for lettre, score in compteur.items():
        if score > meilleur_score:
            meilleur_score = score
            meilleure = lettre
    return meilleure


def casser(texte, L):
    # etape 1 : garder seulement les lettres
    lettres = garder_lettres(texte)

    # etape 2 : decouper en L colonnes
    colonnes = decouper_colonnes(lettres, L)

    # etape 3 & 4 : pour chaque colonne, trouver la lettre de cle
    cle = ""
    for colonne in colonnes:
        plus_freq = lettre_plus_frequente(colonne)
        # c'est un E chiffre => decalage = plus_freq - E
        decalage = (ord(plus_freq) - ord('E')) % 26
        lettre_cle = chr(decalage + ord('A'))
        cle += lettre_cle
    return cle


def indice_coincidence(texte):
    # IC = somme( ni * (ni-1) ) / ( N * (N-1) )
    # pour du francais, IC ~ 0.074 ; pour du texte aleatoire, IC ~ 0.038
    lettres = garder_lettres(texte)
    N = len(lettres)
    if N <= 1:
        return 0.0
    compteur = {}
    for c in lettres:
        if c in compteur:
            compteur[c] += 1
        else:
            compteur[c] = 1
    somme = 0
    for n in compteur.values():
        somme += n * (n - 1)
    return somme / (N * (N - 1))


def ic_moyen(texte, L):
    # on decoupe en L colonnes et on fait la moyenne des IC
    lettres = garder_lettres(texte)
    colonnes = decouper_colonnes(lettres, L)
    total = 0.0
    for col in colonnes:
        total += indice_coincidence(col)
    return total / L


# mots tres courants en francais : sert a dire si un texte dechiffre est "lisible"
# (pas de mots d'une lettre comme A ou L : on les retrouve trop souvent par hasard)
MOTS_COURANTS = {
    "LE", "LA", "LES", "DE", "DES", "DU", "UN", "UNE", "ET", "EN", "AU",
    "AUX", "QUI", "QUE", "QU", "IL", "ILS", "ELLE", "ON", "NE", "PAS", "PLUS",
    "POUR", "PAR", "SUR", "DANS", "AVEC", "CE", "CES", "SE", "SON", "SA", "SES",
    "EST", "SONT", "OU", "MAIS", "QUAND", "TOUT", "NOUS", "LEUR", "LEURS",
}


def score_lisible(texte):
    # proportion des mots du texte qui sont des mots francais tres courants
    # texte francais lisible : ~0.4 ; mauvaise cle : moins de 0.2
    mots = []
    mot = ""
    for c in vigenere.normaliser(texte):
        if c in ALPHABET:
            mot += c
        elif mot:
            mots.append(mot)
            mot = ""
    if mot:
        mots.append(mot)
    if not mots:
        return 0.0
    connus = 0
    for m in mots:
        if m in MOTS_COURANTS:
            connus += 1
    return connus / len(mots)


SEUIL_LISIBLE = 0.25


def casser_longueur_inconnue(texte, L_min=2, L_max=10):
    # on essaie chaque longueur L de L_min a L_max :
    #   - on casse la cle avec cette longueur et on dechiffre
    #   - on note l'IC moyen des colonnes et le score de lisibilite du texte obtenu
    # la bonne longueur est la PLUS PETITE qui donne un texte lisible (comme demande
    # dans le sujet) : un multiple de la vraie longueur marcherait aussi, mais avec
    # une cle repetee (ex. CLECLE au lieu de CLE).
    # si aucun texte n'est lisible (ex. texte sans espaces), on garde l'IC le plus
    # haut, en prenant la plus petite L proche de ce maximum.
    essais = []
    for L in range(L_min, L_max + 1):
        cle = casser(texte, L)
        clair = vigenere.dechiffrer(texte, cle)
        essais.append({"L": L, "ic": ic_moyen(texte, L), "cle": cle,
                       "score": score_lisible(clair), "clair": clair})

    choix = None
    for e in essais:
        if e["score"] >= SEUIL_LISIBLE:
            choix = e
            break
    if choix is None:
        ic_max = max(e["ic"] for e in essais)
        for e in essais:
            if e["ic"] >= 0.9 * ic_max:
                choix = e
                break

    return choix["L"], choix["cle"], choix["clair"], essais
