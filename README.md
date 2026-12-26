# BSD lab - CryptoBox

M2 Bioinformatique — Bio et Sécurisation des Données.

Rendus de groupe (Ahlem,Mohamed).

CryptoBox est notre outil de chiffrement, codé en Python sans bibliothèque de
cryptographie. Il est complété à chaque séance.

## Lancer l'outil

Il faut Python 3. Rien à installer pour les TP1 à TP3 ; le TP4 (empreintes digitales)
utilise OpenCV : `pip install opencv-python`.

```bash
python3 main.py
```

Un menu s'affiche dans le terminal, on choisit l'algo puis l'opération.

Lancer les tests (exemples du sujet) :

```bash
python3 -m tests.test_tp1
python3 -m tests.test_tp2
python3 -m tests.test_tp3
python3 -m tests.test_tp4
```

Lancer les challenges :

```bash
python3 -m challenges.tp1_challenge
python3 -m challenges.tp2_challenge
python3 -m challenges.tp3_challenge
python3 -m challenges.tp4_challenge
```

## TP1 - brique 1

| Fichier | Contenu |
|---|---|
| `cryptobox/cesar.py` | César : chiffrer, déchiffrer, force brute sur les 25 clés |
| `cryptobox/substitution.py` | Substitution avec une clé de 26 lettres |
| `cryptobox/transposition.py` | Transposition par colonnes avec un mot-clé |
| `challenges/tp1_challenge.py` | Résolution du message à trois couches |

### César
Chaque lettre est transformée en nombre (A=0 … Z=25), on fait `(M + k) mod 26`
puis on revient en lettre. Pour déchiffrer on fait la même chose avec `-k`.
La force brute essaie k = 1 à 25 et affiche tout, on repère à l'œil le texte lisible.

### Substitution
La clé est un alphabet : A → 1re lettre de la clé, B → 2e, etc.
Pour déchiffrer on cherche la position de la lettre chiffrée dans la clé, et on
prend la lettre de l'alphabet à cette position. On vérifie que la clé contient
bien les 26 lettres une seule fois.

### Transposition par colonnes
On écrit le message en lignes sous le mot-clé (on complète avec des X), puis on
lit les colonnes dans l'ordre alphabétique des lettres du mot-clé
(`ordre_colonnes`). Pour déchiffrer on fait l'inverse : on remplit la grille
colonne par colonne dans cet ordre, puis on relit ligne par ligne.

### Challenge TP1

```bash
python3 -m challenges.tp1_challenge
```

On retire la substitution, puis la transposition `CIDRE`, puis on lance la force
brute César : seul k = 23 donne un mot lisible, `PISTACHEAA`.

**Flag : `BSD{PISTACHE}`**

## TP2 - Vigenère

| Fichier | Contenu |
|---|---|
| `cryptobox/vigenere.py` | Vigenère : chiffrer et déchiffrer (partie A) |
| `cryptobox/casseur_vigenere.py` | Casseur automatique de Vigenère (partie B) |
| `challenges/tp2_challenge.py` | Résolution des 3 challenges (flag, casseur, bonus) |
| `challenges/data/casseur.txt` | Texte chiffré du challenge 2 (L = 9) |
| `challenges/data/bonus.txt` | Texte chiffré du bonus (L inconnue) |
| `tests/test_tp2.py` | Tests unitaires avec les exemples du sujet |

### Partie A — Chiffrement de Vigenère

Le chiffrement de Vigenère utilise un mot-clé au lieu d'un seul décalage.

**Conventions :**
- Tout en majuscules, accents retirés
- Espaces, chiffres et ponctuation sont recopiés tels quels
- La clé n'avance que sur les lettres : sur un espace ou une virgule, on ne consomme pas de lettre de clé

**Algorithme :**
1. On parcourt le message caractère par caractère
2. Si c'est une lettre : on la chiffre avec `(lettre + clé[j]) mod 26`, où `j` est la position dans la clé, puis `j` avance de 1
3. Si ce n'est pas une lettre : on la recopie telle quelle, `j` n'avance pas
4. Pour déchiffrer : même chose avec `(lettre - clé[j]) mod 26`

**Exemples du sujet :**
- Clé `CLE` : `ATTAQUE A L'AUBE` → `CEXCBYG L P'CFFG` ✓
- Clé `TP` : `LA CLE, 14H` → `EP VAX, 14W` ✓

### Partie B — Casseur de Vigenère

Le casseur reçoit un texte chiffré en français et la longueur L de la clé. Il retrouve la clé tout seul.

**Algorithme :**
1. **Garder les lettres** : on retire espaces, ponctuation, retours à la ligne — il ne reste que des lettres majuscules
2. **Découper en L colonnes** : les lettres en position 1, 1+L, 1+2L… vont dans la colonne 1 ; en position 2, 2+L… dans la colonne 2, etc.
3. **Lettre la plus fréquente** : dans chaque colonne, on compte les lettres. La plus fréquente est un E chiffré (car E est la lettre la plus courante en français)
4. **Trouver le décalage** : `décalage = (lettre_fréquente - E) mod 26`. La lettre de clé est la lettre de rang `décalage` (A=0, B=1…)
5. **Assembler la clé** : on concatène les L lettres trouvées

**Pour le bonus (longueur inconnue) :**

On utilise l'**indice de coïncidence (IC)** pour deviner la longueur :
- On teste L = 2 à 10
- Pour chaque L, on découpe le texte en L colonnes et on calcule l'IC moyen
- L'IC du français est ≈ 0.074, celui d'un texte aléatoire est ≈ 0.038
- La longueur L qui donne l'IC le plus proche de 0.074 est la bonne

### Challenge TP2

```bash
python3 -m challenges.tp2_challenge
```

**Étape 1 — Flag Vigenère :** on déchiffre `MVIUCYSC` avec la clé `ZXQCQWZZ`.

**Flag : `BSD{NYSSMCTD}`**

**Étape 2 — Flag casseur :** le casseur retrouve la clé du texte chiffré (L = 9).

**Flag : `BSD{YPAVABHFK}`**

**Bonus — Longueur inconnue :** l'IC moyen identifie L = 8 comme meilleure longueur, puis le casseur trouve la clé.

**Flag : `BSD{TGMHOJWA}`**

### Captures d'écran

Sortie du challenge TP2 :

```
flag Vigenere : NYSSMCTD
reponse       : BSD{NYSSMCTD}

cle trouvee (L = 9) : YPAVABHFK
debut du texte dechiffre :
AU SEIZIEME SIECLE, UN DIPLOMATE FRANCAIS A DECRIT UNE METHODE
QUI A RESISTE AUX CURIEUX PENDANT PRES DE TROIS CENTS ANS. SON
IDEE ETAIT DE CHANGER LE DECALAGE A CHAQUE LETTRE, EN SUIVANT UN
MOT SECRE
reponse : BSD{YPAVABHFK}

recherche de la longueur de cle :
  L =  2 : IC moyen = 0.0459
  L =  3 : IC moyen = 0.0419
  L =  4 : IC moyen = 0.0570
  L =  5 : IC moyen = 0.0418
  L =  6 : IC moyen = 0.0456
  L =  7 : IC moyen = 0.0421
  L =  8 : IC moyen = 0.0819
  L =  9 : IC moyen = 0.0420
  L = 10 : IC moyen = 0.0456
meilleure longueur : L = 8 (IC = 0.0819)

bonus : longueur = 8 - cle = TGMHOJWA
debut du texte dechiffre :
APPRENDRE A PROGRAMMER RESSEMBLE BEAUCOUP A L'APPRENTISSAGE
D'UNE LANGUE ETRANGERE. AU DEBUT, CHAQUE PHRASE DEMANDE UN
EFFORT ET LES ERREURS SONT NOMBREUSES. LE PROGRAMME REFUSE DE
FONCTIONNER POUR UN
reponse : BSD{TGMHOJWA}
```

## TP3 - RSA jouet et empreintes SHA-256

| Fichier | Contenu |
|---|---|
| `cryptobox/rsa.py` | RSA jouet codé à la main : clés, puissance modulaire, chiffrement/déchiffrement, cassage (partie A) |
| `cryptobox/sha256.py` | Empreintes SHA-256 de textes et fichiers, comparaison et force brute 4 lettres (partie B) |
| `challenges/tp3_challenge.py` | Résolution des 3 challenges du groupe 44 (RSA, casse RSA, bonus SHA-256) |
| `tests/test_tp3.py` | Tests unitaires avec tous les exemples du sujet |

### Partie A — RSA jouet

Le module `cryptobox/rsa.py` implémente RSA entièrement à la main, sans bibliothèque RSA ni `pow(m, e, n)`.

**Conventions :**
- `A = 0, B = 1 … Z = 25`
- Chaque lettre est chiffrée séparément (un mot de 8 lettres donne 8 nombres)
- Il faut `n > 25` pour pouvoir représenter toutes les lettres

**Algorithme :**
1. **Fabriquer les clés (`fabriquer_cles`) :** à partir de `p`, `q` et `e`, on calcule `n = p × q` et `φ = (p − 1) × (q − 1)`
2. **Vérifier `e` (`est_e_valide`) :** aucun entier de `2` à `e` ne doit diviser à la fois `e` et `φ`
3. **Trouver `d` (`trouver_d`) :** on essaie `d = 1, 2, 3…` jusqu'à ce que `(e × d) mod φ = 1`
4. **Puissance modulaire (`puissance_mod`) :** `r = 1`, puis on répète `e` fois `r = (r × m) mod n`
5. **Chiffrer / déchiffrer :** `c = puissance_mod(m, e, n)` et `m = puissance_mod(c, d, n)`
6. **Casser RSA (`factoriser` + `casser`) :** on teste les diviseurs `2, 3, 4…` de `n` pour retrouver `p` et `q`, puis on recalcule `φ` et `d` avant de déchiffrer

**Exemples du sujet :**
- `p = 5, q = 11, e = 3` → `n = 55, φ = 40, d = 27` ✓
- Chiffrer `9` → `14`, déchiffrer `14` → `9` ✓
- Chiffrer `BSD` → `1 2 27` ✓
- `p = 61, q = 53, e = 17` → `n = 3233, d = 2753`, chiffrer `65` → `2790` ✓

### Partie B — Empreintes SHA-256

Le module `cryptobox/sha256.py` utilise le module standard `hashlib` de Python :
- `empreinte_texte(texte)` : encode la chaîne en UTF-8 et renvoie l'empreinte hexadécimale SHA-256
- `empreinte_fichier(chemin)` : lit le fichier en binaire par blocs de 64 Ko et calcule son empreinte SHA-256
- `comparer_fichiers(chemin1, chemin2)` : compare les deux empreintes pour indiquer si les fichiers sont identiques ou modifiés
- `retrouver_mdp_4_lettres(empreinte_cible)` : teste toutes les combinaisons de `AAAA` à `ZZZZ` jusqu'à retrouver l'empreinte cible

**Exemples du sujet :**
- `abc` → `ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad` ✓
- texte vide `""` → `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` ✓
- `BSD` → `49d9777da612e1f4e9269fa9f93ea324a66f9dcc7722ad812de124ef3f266d93` ✓

### Challenge TP3

```bash
python3 -m challenges.tp3_challenge
```

**Étape 1 — Flag RSA :** on déchiffre la suite de 8 nombres avec la clé privée `(n = 5249, d = 3877)`.

**Flag : `BSD{QQWOSGTN}`**

**Étape 2 — Flag casse RSA :** avec la clé publique `(n = 7387, e = 3)`, la factorisation donne `p = 83`, `q = 89`, puis `φ = 7216` et `d = 4811`, ce qui permet de déchiffrer le message.

**Flag : `BSD{HCIDTSKK}`**

**Bonus — Mot de passe SHA-256 :** la recherche exhaustive de `AAAA` à `ZZZZ` retrouve le mot de passe correspondant à l'empreinte `68e3e8b8d6fce5024d0c11ce4a5409a538738711777e7e60823af1c5e97f602d`.

**Flag : `BSD{VLFK}`**

### Captures d'écran

Sortie des tests et du challenge TP3 :

```
$ python3 -m tests.test_tp3
TP3 : tous les tests passent

$ python3 -m challenges.tp3_challenge
flag RSA  : QQWOSGTN
reponse   : BSD{QQWOSGTN}

casse RSA : p = 83, q = 89, phi = 7216, d = 4811
mot       : HCIDTSKK
reponse   : BSD{HCIDTSKK}

bonus mdp : VLFK
reponse   : BSD{VLFK}
```

## TP4 - L'interro a fuité (enquête sur une empreinte)

| Fichier | Contenu |
|---|---|
| `cryptobox/empreintes.py` | Score trace / empreinte (OpenCV), lecture du dossier des suspects, annotation, extraction du code |
| `challenges/tp4_challenge.py` | Enquête complète : scores, seuil, déchiffrement Vigenère, réponse |
| `challenges/data/trace.png` | La trace relevée sur la clé USB |
| `challenges/data/empreintes/` | Les 49 empreintes comparées (`teamXX_CLE.png` ou `CLE.png`) |
| `tests/test_tp4.py` | Tests unitaires (score, Vigenère) |

### Méthode

1. On rassemble dans `challenges/data/empreintes/` toutes les empreintes obtenues (carnet, autres teams, fichier de police). `lister_suspects()` accepte les fichiers nommés `teamXX_CLE.png` ainsi que `CLE.png`.
2. On compare la trace à chaque suspect avec le programme de score du sujet : trace réduite de moitié, rotation de -60° à +60° par pas de 3°, on garde le centre de la trace et on le cherche dans l'empreinte avec `cv2.matchTemplate` (`TM_CCOEFF_NORMED`). Le score est le meilleur résultat sur tous les angles.
3. **Seuil utilisé : 0,60.** Au-dessus, c'est le coupable et sa clé est la clé de Vigenère. En dessous pour tout le monde, personne n'a ce doigt et la réponse est `INCONNU`.
4. On déchiffre le message avec `cryptobox/vigenere.py` : la phrase finit par « LE CODE EST ... », on saisit le code (ou `BSD{CODE}`).

```bash
python3 -m challenges.tp4_challenge
```

### Tableau des scores

Seuil : **0,60** (**49 empreintes** testées).

| Clé | Score | Angle | Verdict |
|---|---|---|---|
| COTON | 0,4020 | -15° | non |
| OLIVIER | 0,3900 | -24° | non |
| FUSAIN | 0,3861 | 9° | non |
| PECHER | 0,3609 | 6° | non |
| CANNELLE | 0,3552 | -12° | non |
| ORANGER | 0,3425 | -18° | non |
| MENTHE | 0,3363 | 6° | non |
| NOISETTE | 0,3293 | -12° | non |
| MUSCADE | 0,3285 | -9° | non |
| LAVANDE | 0,3202 | 3° | non |
| MYRTILLE | 0,3126 | -18° | non |
| VANILLE | 0,2985 | -9° | non |
| EBENE | 0,2932 | -57° | non |
| AMANDE | 0,2917 | -15° | non |
| PLATANE | 0,2916 | -9° | non |
| TAMARIN | 0,2894 | -12° | non |
| CHENE | 0,2846 | -24° | non |
| CORIANDRE | 0,2798 | 6° | non |
| SEQUOIA | 0,2796 | -12° | non |
| NOYER | 0,2795 | 15° | non |
| POIVRIER | 0,2778 | -18° | non |
| CITRON | 0,2773 | -27° | non |
| JASMIN | 0,2749 | 15° | non |
| PIMENT | 0,2729 | -27° | non |
| FIGUIER | 0,2728 | 6° | non |
| CERISIER | 0,2723 | -9° | non |
| ERABLE | 0,2710 | -30° | non |
| HETRE | 0,2704 | -3° | non |
| SAPIN | 0,2700 | -12° | non |
| ANIS | 0,2661 | 12° | non |
| ORCHIDEE | 0,2627 | 15° | non |
| BASILIC | 0,2540 | -9° | non |
| SAFRAN | 0,2531 | 0° | non |
| CUMIN | 0,2477 | 30° | non |
| ACACIA | 0,2441 | -12° | non |
| TULIPE | 0,2411 | -6° | non |
| BAMBOU | 0,2306 | 24° | non |
| TILLEUL | 0,2269 | -6° | non |
| ROMARIN | 0,2262 | 30° | non |
| PEUPLIER | 0,2252 | 48° | non |
| PIVOINE | 0,2229 | 51° | non |
| GINGEMBRE | 0,2227 | 6° | non |
| FRAMBOISE | 0,2207 | 6° | non |
| MIMOSA | 0,2199 | -21° | non |
| CYPRES | 0,2097 | 24° | non |
| MELEZE | 0,2073 | 12° | non |
| LILAS | 0,2065 | 6° | non |
| GLYCINE | 0,2038 | -9° | non |
| BOULEAU | 0,1950 | 0° | non |

### Les pièges

- **Le faux jumeau** : une empreinte très ressemblante, mais avec un score plus bas. Dans `tp4_challenge.py`, lorsqu'un suspect dépasse le seuil de `0,60`, le script affiche aussi l'écart avec le 2e meilleur score pour écarter ce cas.
- **Le faux doigt** : la trace n’appartient à personne de la promo.

**Piège rencontré ici : le faux doigt.** Sur les **49 empreintes** présentes dans `challenges/data/empreintes/`, le meilleur score est **`0,4020`** (`COTON`, suivi de `OLIVIER` à `0,3900`, soit un écart de `0,0120`), nettement en dessous du seuil de **`0,60`**. De plus, aucune des 49 clés ne déchiffre le message Vigenère en français lisible.

- **Verdict avec ce dossier** : aucun suspect ne dépasse `0,60` → piège du **faux doigt**, la réponse est **`INCONNU`**.

### Bonus - empreinte du coupable annotée

Si un coupable est trouvé (score > `0,60`), `tp4_challenge.py` génère `challenges/data/coupable_annote.png` : un rectangle rouge marque l'endroit de l'empreinte où la trace a été prise, avec l'angle de rotation du meilleur score.

### Captures d'écran

```
$ python3 -m challenges.tp4_challenge
tableau des scores (seuil = 0.60) :
  team       cle          score  angle
  -          COTON       0.4020    -15
  -          OLIVIER     0.3900    -24
  -          FUSAIN      0.3861      9
  -          PECHER      0.3609      6
  -          CANNELLE    0.3552    -12
  -          ORANGER     0.3425    -18
  -          MENTHE      0.3363      6
  -          NOISETTE    0.3293    -12
  -          MUSCADE     0.3285     -9
  -          LAVANDE     0.3202      3
  -          MYRTILLE    0.3126    -18
  -          VANILLE     0.2985     -9
  -          EBENE       0.2932    -57
  -          AMANDE      0.2917    -15
  -          PLATANE     0.2916     -9
  -          TAMARIN     0.2894    -12
  -          CHENE       0.2846    -24
  -          CORIANDRE   0.2798      6
  -          SEQUOIA     0.2796    -12
  -          NOYER       0.2795     15
  -          POIVRIER    0.2778    -18
  -          CITRON      0.2773    -27
  -          JASMIN      0.2749     15
  -          PIMENT      0.2729    -27
  -          FIGUIER     0.2728      6
  -          CERISIER    0.2723     -9
  -          ERABLE      0.2710    -30
  -          HETRE       0.2704     -3
  -          SAPIN       0.2700    -12
  -          ANIS        0.2661     12
  -          ORCHIDEE    0.2627     15
  -          BASILIC     0.2540     -9
  -          SAFRAN      0.2531      0
  -          CUMIN       0.2477     30
  -          ACACIA      0.2441    -12
  -          TULIPE      0.2411     -6
  -          BAMBOU      0.2306     24
  -          TILLEUL     0.2269     -6
  -          ROMARIN     0.2262     30
  -          PEUPLIER    0.2252     48
  -          PIVOINE     0.2229     51
  -          GINGEMBRE   0.2227      6
  -          FRAMBOISE   0.2207      6
  -          MIMOSA      0.2199    -21
  -          CYPRES      0.2097     24
  -          MELEZE      0.2073     12
  -          LILAS       0.2065      6
  -          GLYCINE     0.2038     -9
  -          BOULEAU     0.1950      0

aucun score > 0.6 (meilleur = 0.4020) : personne n'a ce doigt
(si des empreintes manquent, ajoute celles des autres teams / du fichier de police)
reponse : INCONNU
```
