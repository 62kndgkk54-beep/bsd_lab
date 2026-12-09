# Challenge TP3 - RSA jouet et empreintes SHA-256 (binome 44)
# lancer depuis la racine du depot : python3 -m challenges.tp3_challenge
#
# 3 questions independantes :
#   1) flag RSA       : dechiffrer une suite de nombres avec la cle privee (n, d)
#   2) flag casse RSA : factoriser n pour retrouver p, q, phi, d a partir de (n, e)
#   3) bonus          : retrouver un mot de passe de 4 lettres majuscules par SHA-256

from cryptobox import rsa, sha256

# ---------- 1) flag RSA ----------
N_RSA = 5249
D_RSA = 3877
MSG_RSA = [1731, 1731, 3832, 872, 4097, 991, 1105, 1256]

clair_rsa = rsa.dechiffrer_mot(MSG_RSA, D_RSA, N_RSA)
print("flag RSA  :", clair_rsa)
print("reponse   : BSD{" + clair_rsa + "}")

# ---------- 2) flag casse RSA ----------
N_CASSE = 7387
E_CASSE = 3
MSG_CASSE = [343, 8, 512, 27, 6859, 5832, 1000, 1000]

p, q, phi, d_trouve, clair_casse = rsa.casser(N_CASSE, E_CASSE, MSG_CASSE)
print()
print(f"casse RSA : p = {p}, q = {q}, phi = {phi}, d = {d_trouve}")
print("mot       :", clair_casse)
print("reponse   : BSD{" + clair_casse + "}")

# ---------- 3) bonus : mot de passe SHA-256 ----------
EMPREINTE_BONUS = "68e3e8b8d6fce5024d0c11ce4a5409a538738711777e7e60823af1c5e97f602d"

mdp = sha256.retrouver_mdp_4_lettres(EMPREINTE_BONUS)
print()
print("bonus mdp :", mdp)
print("reponse   : BSD{" + str(mdp) + "}")
