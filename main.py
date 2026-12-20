# CryptoBox - menu principal
# lancer avec : python3 main.py

from cryptobox import cesar, substitution, transposition, vigenere, casseur_vigenere, rsa, sha256


def nettoyer(texte):
    # TP1 : on ne garde que les lettres en majuscules (pas d'espaces, pas d'accents)
    texte = texte.upper()
    resultat = ""
    for c in texte:
        if "A" <= c <= "Z":
            resultat += c
    return resultat


def demander_texte():
    return nettoyer(input("Message : "))


def menu_cesar():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    print("3. Force brute (25 cles)")
    choix = input("> ")
    msg = demander_texte()
    if choix == "1":
        k = int(input("Cle k : "))
        print("Resultat :", cesar.chiffrer(msg, k))
    elif choix == "2":
        k = int(input("Cle k : "))
        print("Resultat :", cesar.dechiffrer(msg, k))
    elif choix == "3":
        for k, texte in cesar.force_brute(msg):
            print(f"k = {k:2d} : {texte}")
    else:
        print("choix invalide")


def menu_substitution():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    choix = input("> ")
    msg = demander_texte()
    cle = input("Cle (26 lettres) : ").strip().upper()
    try:
        if choix == "1":
            print("Resultat :", substitution.chiffrer(msg, cle))
        elif choix == "2":
            print("Resultat :", substitution.dechiffrer(msg, cle))
        else:
            print("choix invalide")
    except ValueError as e:
        print("Erreur :", e)


def menu_transposition():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    choix = input("> ")
    msg = demander_texte()
    mot_cle = nettoyer(input("Mot-cle : "))
    try:
        if choix == "1":
            print("Resultat :", transposition.chiffrer(msg, mot_cle))
        elif choix == "2":
            print("Resultat :", transposition.dechiffrer(msg, mot_cle))
        else:
            print("choix invalide")
    except ValueError as e:
        print("Erreur :", e)


def menu_vigenere():
    print("1. Chiffrer")
    print("2. Dechiffrer")
    print("3. Casser (longueur connue)")
    print("4. Casser (longueur inconnue, L = 2 a 10)")
    choix = input("> ")
    if choix in ("1", "2"):
        msg = input("Message : ")
        cle = input("Cle : ").strip().upper()
        if choix == "1":
            print("Resultat :", vigenere.chiffrer(msg.upper(), cle))
        else:
            print("Resultat :", vigenere.dechiffrer(msg.upper(), cle))
    elif choix == "3":
        msg = input("Message chiffre : ")
        L = int(input("Longueur de la cle : "))
        cle = casseur_vigenere.casser(msg, L)
        print("Cle trouvee :", cle)
        print("Debut du texte dechiffre :")
        print(vigenere.dechiffrer(msg, cle)[:300])
    elif choix == "4":
        msg = input("Message chiffre : ")
        L, cle, clair = casseur_vigenere.casser_longueur_inconnue(msg)
        print("Longueur :", L, "- Cle :", cle)
        print("Debut du texte dechiffre :")
        print(clair[:300])
    else:
        print("choix invalide")


def menu_rsa():
    print("1. Fabriquer les cles (p, q, e)")
    print("2. Chiffrer un nombre")
    print("3. Dechiffrer un nombre")
    print("4. Chiffrer un mot (A=0 ... Z=25)")
    print("5. Dechiffrer un mot (suite de nombres)")
    print("6. Casser RSA (cle publique n, e)")
    choix = input("> ")
    try:
        if choix == "1":
            p = int(input("p : "))
            q = int(input("q : "))
            e = int(input("e : "))
            n, phi, d = rsa.fabriquer_cles(p, q, e)
            print(f"n = {n}, phi = {phi}, d = {d}")
            print(f"Cle publique  : (n={n}, e={e})")
            print(f"Cle privee    : (n={n}, d={d})")
        elif choix == "2":
            m = int(input("Nombre m : "))
            e = int(input("Exposant public e : "))
            n = int(input("Module n : "))
            print("Resultat :", rsa.chiffrer_nombre(m, e, n))
        elif choix == "3":
            c = int(input("Nombre chiffre c : "))
            d = int(input("Exposant prive d : "))
            n = int(input("Module n : "))
            print("Resultat :", rsa.dechiffrer_nombre(c, d, n))
        elif choix == "4":
            mot = input("Mot (A-Z) : ")
            e = int(input("Exposant public e : "))
            n = int(input("Module n : "))
            nombres = rsa.chiffrer_mot(mot, e, n)
            print("Resultat :", " ".join(str(x) for x in nombres))
        elif choix == "5":
            ligne = input("Nombres chiffres (separes par des espaces) : ")
            d = int(input("Exposant prive d : "))
            n = int(input("Module n : "))
            print("Resultat :", rsa.dechiffrer_mot(ligne, d, n))
        elif choix == "6":
            n = int(input("Module public n : "))
            e = int(input("Exposant public e : "))
            ligne = input("Nombres chiffres (separes par des espaces) : ")
            p, q, phi, d, clair = rsa.casser(n, e, ligne)
            print(f"p = {p}, q = {q}, phi = {phi}, d = {d}")
            print("Resultat :", clair)
        else:
            print("choix invalide")
    except ValueError as err:
        print("Erreur :", err)


def menu_sha256():
    print("1. Empreinte d'un texte")
    print("2. Empreinte d'un fichier")
    print("3. Comparer deux fichiers")
    print("4. Retrouver un mot de passe (4 lettres majuscules)")
    choix = input("> ")
    try:
        if choix == "1":
            texte = input("Texte : ")
            print("SHA-256 :", sha256.empreinte_texte(texte))
        elif choix == "2":
            chemin = input("Chemin du fichier : ").strip()
            print("SHA-256 :", sha256.empreinte_fichier(chemin))
        elif choix == "3":
            f1 = input("Fichier 1 : ").strip()
            f2 = input("Fichier 2 : ").strip()
            identiques, h1, h2 = sha256.comparer_fichiers(f1, f2)
            print("Fichier 1 :", h1)
            print("Fichier 2 :", h2)
            if identiques:
                print("Resultat : fichiers IDENTIQUES")
            else:
                print("Resultat : fichiers MODIFIES (empreintes differentes)")
        elif choix == "4":
            cible = input("Empreinte SHA-256 cible : ")
            mdp = sha256.retrouver_mdp_4_lettres(cible)
            if mdp is not None:
                print("Mot de passe trouve :", mdp)
            else:
                print("Aucun mot de passe de 4 lettres majuscules ne correspond")
        else:
            print("choix invalide")
    except OSError as err:
        print("Erreur fichier :", err)


def menu_empreintes_digitales():
    # TP4 : on importe ici pour que le reste du menu marche meme sans OpenCV
    try:
        from cryptobox import empreintes
    except ImportError:
        print("Erreur : OpenCV est necessaire (pip install opencv-python)")
        return
    print("1. Score trace / une empreinte")
    print("2. Comparer la trace avec un dossier de suspects")
    print("3. Dechiffrer le message avec la cle du coupable")
    choix = input("> ")
    try:
        if choix == "1":
            trace = empreintes.charger_gris(input("Image de la trace : ").strip())
            emp = empreintes.charger_gris(input("Image de l'empreinte : ").strip())
            print(f"Score : {empreintes.score(trace, emp):.4f}")
        elif choix == "2":
            chemin = input("Image de la trace : ").strip()
            dossier = input("Dossier des suspects (fichiers teamXX_CLE.png) : ").strip()
            seuil = 0.60
            resultats = empreintes.comparer(chemin, dossier)
            for r in resultats:
                marque = "  <-- coupable" if r["score"] > seuil else ""
                print(f"{r['team']:<10} {r['cle']:<10} {r['score']:.4f}{marque}")
            if resultats and resultats[0]["score"] > seuil:
                print("Cle du coupable :", resultats[0]["cle"])
            else:
                print(f"Aucun score > {seuil} : reponse INCONNU")
        elif choix == "3":
            msg = input("Message chiffre : ")
            cle = input("Cle du coupable : ").strip().upper()
            clair = vigenere.dechiffrer(msg.upper(), cle)
            print("Resultat :", clair)
            code = empreintes.extraire_code(clair)
            if code is not None:
                print("Code : BSD{" + code + "}")
            else:
                print("Pas de phrase 'LE CODE EST ...' : mauvaise cle ?")
        else:
            print("choix invalide")
    except (OSError, FileNotFoundError) as err:
        print("Erreur fichier :", err)


def main():
    while True:
        print()
        print("===== CryptoBox =====")
        print("1. Cesar")
        print("2. Substitution")
        print("3. Transposition par colonnes")
        print("4. Vigenere")
        print("5. RSA jouet")
        print("6. Empreintes SHA-256")
        print("7. Empreintes digitales (TP4)")
        print("0. Quitter")
        choix = input("> ")
        if choix == "1":
            menu_cesar()
        elif choix == "2":
            menu_substitution()
        elif choix == "3":
            menu_transposition()
        elif choix == "4":
            menu_vigenere()
        elif choix == "5":
            menu_rsa()
        elif choix == "6":
            menu_sha256()
        elif choix == "7":
            menu_empreintes_digitales()
        elif choix == "0":
            break
        else:
            print("choix invalide")


if __name__ == "__main__":
    main()
