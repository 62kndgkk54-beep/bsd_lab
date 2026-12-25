# Comparaison d'empreintes digitales (TP4 - "L'interro a fuite")
# on compare la trace (morceau de doigt, tourne, flou) avec chaque empreinte complete
# avec le programme de score du sujet : rotation de la trace + matchTemplate (OpenCV)
#
# convention de nommage des fichiers dans le dossier des suspects :
#   team42_SEQUOIA.png  ->  nom de la team + "_" + cle de Vigenere

import os

import cv2


def charger_gris(chemin):
    # images en niveaux de gris, comme demande dans le sujet
    img = cv2.imread(chemin, 0)
    if img is None:
        raise FileNotFoundError(f"image introuvable ou illisible : {chemin}")
    return img


def score_detail(trace, empreinte):
    # programme de score du sujet, avec en plus l'angle et la position du meilleur match
    # (utile pour annoter l'empreinte du coupable : bonus)
    t = cv2.resize(trace, None, fx=0.5, fy=0.5)
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    h, w = t.shape
    meilleur = -1
    meilleur_angle = 0
    meilleur_pos = (0, 0)
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w / 2, h / 2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        centre = r[h // 4:3 * h // 4, w // 4:3 * w // 4]
        res = cv2.matchTemplate(e, centre, cv2.TM_CCOEFF_NORMED)
        _, maxi, _, pos = cv2.minMaxLoc(res)
        if maxi > meilleur:
            meilleur = maxi
            meilleur_angle = angle
            meilleur_pos = pos
    return meilleur, meilleur_angle, meilleur_pos


def score(trace, empreinte):
    # exactement le score du sujet
    return score_detail(trace, empreinte)[0]


def lister_suspects(dossier):
    # renvoie [(nom_team, cle, chemin), ...] a partir des noms de fichiers
    # accepte teamXX_CLE.png ainsi que CLE.png (sans prefixe de team)
    suspects = []
    for nom_fichier in sorted(os.listdir(dossier)):
        base, ext = os.path.splitext(nom_fichier)
        if ext.lower() not in (".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff"):
            continue
        if "_" in base:
            team, cle = base.rsplit("_", 1)
        else:
            team, cle = "-", base
        suspects.append((team, cle.upper(), os.path.join(dossier, nom_fichier)))
    return suspects


def comparer(chemin_trace, dossier):
    # score de la trace contre chaque suspect, trie du plus eleve au plus bas
    trace = charger_gris(chemin_trace)
    resultats = []
    for team, cle, chemin in lister_suspects(dossier):
        s, angle, pos = score_detail(trace, charger_gris(chemin))
        resultats.append({"team": team, "cle": cle, "chemin": chemin,
                          "score": s, "angle": angle, "pos": pos})
    resultats.sort(key=lambda r: r["score"], reverse=True)
    return resultats


def annoter(trace, empreinte, angle, pos, chemin_sortie):
    # bonus : dessine un rectangle sur l'empreinte du coupable, la ou la trace a ete prise
    # (le score travaille a l'echelle 0.5 -> on remet les coordonnees a l'echelle 1)
    h, w = trace.shape
    largeur = (3 * w // 4 - w // 4) * 2
    hauteur = (3 * h // 4 - h // 4) * 2
    x, y = pos[0] * 2, pos[1] * 2
    img = cv2.cvtColor(empreinte, cv2.COLOR_GRAY2BGR)
    cv2.rectangle(img, (x, y), (x + largeur, y + hauteur), (0, 0, 255), 2)
    cv2.putText(img, f"trace (rotation {angle} deg)", (5, 15),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 255), 1)
    cv2.imwrite(chemin_sortie, img)
