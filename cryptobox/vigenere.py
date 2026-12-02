# Chiffrement de Vigenere
# convention du TP :
#   - tout en majuscules, accents retires ("Cle a l'ecole" -> "CLE A L'ECOLE")
#   - espaces, chiffres et ponctuation sont recopies tels quels
#   - la cle n'avance que sur les lettres (pas sur les espaces, virgules, etc.)

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

# table faite a la main : lettre accentuee (deja en majuscule) -> lettre sans accent
ACCENTS = {
    "À": "A", "Â": "A", "Ä": "A", "Á": "A", "Ã": "A",
    "Ç": "C",
    "É": "E", "È": "E", "Ê": "E", "Ë": "E",
    "Î": "I", "Ï": "I", "Í": "I", "Ì": "I",
    "Ô": "O", "Ö": "O", "Ó": "O", "Ò": "O", "Õ": "O",
    "Ù": "U", "Û": "U", "Ü": "U", "Ú": "U",
    "Ÿ": "Y", "Ý": "Y",
    "Ñ": "N",
    "Œ": "OE", "Æ": "AE",
}


def normaliser(texte):
    # met tout en majuscules et retire les accents ; le reste est recopie tel quel
    resultat = ""
    for c in texte.upper():
        resultat += ACCENTS.get(c, c)
    return resultat


def preparer_cle(cle):
    # la cle ne garde que ses lettres (majuscules, sans accent) ; elle ne doit pas etre vide
    cle_propre = ""
    for c in normaliser(cle):
        if c in ALPHABET:
            cle_propre += c
    if cle_propre == "":
        raise ValueError("la cle doit contenir au moins une lettre")
    return cle_propre


def _vigenere(message, cle, sens):
    # sens = +1 pour chiffrer, -1 pour dechiffrer
    cle = preparer_cle(cle)
    resultat = ""
    j = 0  # position dans la cle (n'avance que sur les lettres)
    for c in normaliser(message):
        if c in ALPHABET:
            # decalage = rang de la lettre de cle (A=0, B=1, ...)
            k = ord(cle[j % len(cle)]) - ord('A')
            n = (ord(c) - ord('A') + sens * k) % 26
            resultat += chr(n + ord('A'))
            j += 1
        else:
            # on recopie tel quel et on ne consomme pas de lettre de cle
            resultat += c
    return resultat


def chiffrer(message, cle):
    # C = (M + K) mod 26
    return _vigenere(message, cle, +1)


def dechiffrer(message, cle):
    # M = (C - K) mod 26
    return _vigenere(message, cle, -1)
