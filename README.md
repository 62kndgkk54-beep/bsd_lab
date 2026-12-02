# BSD lab - CryptoBox

M2 Bioinformatique — Bio et Sécurisation des Données.

Rendus de groupe (Ahlem,Mohamed).

CryptoBox est notre outil de chiffrement, codé en Python sans bibliothèque de
cryptographie. Il est complété à chaque séance.

## Lancer l'outil

Il faut juste Python 3 (rien à installer).

```bash
python3 main.py
```

Un menu s'affiche dans le terminal, on choisit l'algo puis l'opération.

Lancer les tests (exemples du sujet) :

```bash
python3 -m tests.test_tp1
python3 -m tests.test_tp2
```

Lancer les challenges :

```bash
python3 -m challenges.tp1_challenge
python3 -m challenges.tp2_challenge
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
| `cryptobox/casseur_vigenere.py` | Casseur automatique de Vigenère, longueur connue ou inconnue (partie B) |
| `challenges/tp2_challenge.py` | Résolution des 3 challenges (flag, casseur, bonus) |
| `challenges/data/casseur.txt` | Texte chiffré du challenge 2 (L = 9) |
| `challenges/data/bonus.txt` | Texte chiffré du bonus (L inconnue) |
| `tests/test_tp2.py` | Tests : exemples du sujet, conventions, casseur sur un autre texte |
| `tests/data/texte_francais.txt` | Notre propre texte français, pour tester le casseur hors sujet |

### Utiliser Vigenère dans le menu

`python3 main.py`, puis `4. Vigenere` :

- `1` / `2` : chiffrer ou déchiffrer un message avec une clé
- `3` : casser un texte quand on connaît la longueur L de la clé
- `4` : casser un texte sans connaître L (on essaie L = 2 à 10)

Pour `3` et `4`, le texte chiffré fait plusieurs lignes : on donne le chemin d'un
fichier (par exemple `challenges/data/casseur.txt`), ou on appuie sur Entrée, on
colle le texte, puis une ligne vide pour finir.

![Menu Vigenère](docs/captures/1_menu_vigenere.png)

### Partie A — Chiffrement de Vigenère

Vigenère est un César dont le décalage change à chaque lettre : la lettre de clé
donne le décalage (A = 0, B = 1, … Z = 25), et on reprend la clé au début quand
on arrive au bout.

**Conventions du sujet, et où elles sont codées :**

| Convention | Dans le code |
|---|---|
| Tout en majuscules, accents retirés (`Clé à l'école` → `CLE A L'ECOLE`) | `normaliser()` : `upper()`, puis une table `ACCENTS` faite à la main (É → E, À → A, Ç → C, Œ → OE…) |
| Espaces, chiffres et ponctuation recopiés tels quels | dans `_vigenere()`, un caractère qui n'est pas dans `ALPHABET` est recopié |
| La clé n'avance que sur les lettres | l'indice `j` de la clé n'est incrémenté que quand on chiffre une lettre |

La clé passe aussi par `preparer_cle()` : on garde ses lettres (majuscules, sans
accent) et une clé sans aucune lettre est refusée avec une erreur claire.

**Algorithme (`_vigenere(message, cle, sens)`) :**
1. On normalise le message, puis on le parcourt caractère par caractère
2. Si c'est une lettre : `k = rang(cle[j % len(cle)])`, puis
   `(lettre + sens × k) mod 26` et `j` avance de 1
3. Sinon : on recopie le caractère, `j` n'avance pas
4. `chiffrer()` appelle `_vigenere` avec `sens = +1`, `dechiffrer()` avec `sens = -1`

**Exemples du sujet (vérifiés dans `tests/test_tp2.py`) :**
- Clé `CLE` : `ATTAQUE A L'AUBE` → `CEXCBYG L P'CFFG` ✓
- Clé `TP` : `LA CLE, 14H` → `EP VAX, 14W` ✓

### Partie B — Casseur de Vigenère

`casser(texte, L)` reçoit un texte chiffré en français et la longueur L de la
clé, et retrouve la clé tout seul :

1. **Garder les lettres** (`garder_lettres`) : on retire espaces, ponctuation et
   retours à la ligne
2. **Découper en L colonnes** (`decouper_colonnes`) : les lettres 1, 1+L, 1+2L…
   vont dans la colonne 1, les lettres 2, 2+L… dans la colonne 2, etc. Toutes les
   lettres d'une colonne ont été chiffrées avec la même lettre de clé : chaque
   colonne est donc un simple César
3. **Lettre la plus fréquente** (`lettre_plus_frequente`) : on compte les lettres
   de la colonne. La plus fréquente est un E chiffré, car E est de loin la lettre
   la plus courante en français (environ 15 % des lettres)
4. **Décalage** : `décalage = (lettre_fréquente − E) mod 26` ; la lettre de clé est
   la lettre de rang `décalage` (A = 0, B = 1…)
5. **Assembler** les L lettres : c'est la clé. On vérifie en déchiffrant avec la
   partie A

Le casseur n'est pas spécifique à notre sujet : `tests/test_tp2.py` chiffre un
autre texte français (`tests/data/texte_francais.txt`, environ 375 mots) avec
plusieurs clés (`BSD`, `CLEF`, `GENOME`, `BIOINFO`, `SECURITE`) et vérifie qu'il
les retrouve toutes.

### Bonus — longueur de clé inconnue

`casser_longueur_inconnue(texte)` suit la consigne du sujet : on essaie L = 2 à 10,
et la bonne longueur est **la plus petite qui donne un texte lisible**.

Pour chaque L :
1. on casse la clé avec `casser(texte, L)` et on déchiffre ;
2. on mesure si le résultat est lisible avec `score_lisible()` : la part des mots
   du texte qui sont des mots français très courants (`LE`, `DE`, `DES`, `ET`,
   `QUI`, `POUR`…). Un texte bien déchiffré en a environ 35 à 40 %, un mauvais
   déchiffrement moins de 20 %. On considère le texte lisible au-dessus de 25 % ;
3. on affiche aussi l'**indice de coïncidence (IC)** moyen des colonnes :
   ≈ 0,074 pour du français, ≈ 0,038 pour des lettres au hasard. Il n'est haut que
   pour la bonne longueur (et ses multiples).

On prend la plus petite L lisible. Prendre la plus petite compte : un multiple de
la vraie longueur donne aussi un texte lisible, mais avec une clé répétée
(`CLEFCLEF` au lieu de `CLEF`). Si aucun texte n'est lisible (par exemple un texte
sans espaces), on se rabat sur l'IC : la plus petite L dont l'IC atteint 90 % du
meilleur.

Nous avons vérifié la méthode en rechiffrant les deux textes clairs du sujet avec
500 clés tirées au hasard (L = 2 à 10) : la bonne longueur et la bonne clé sont
retrouvées à chaque fois.

### Challenge TP2

```bash
python3 -m challenges.tp2_challenge
```

**Étape 1 — Flag Vigenère :** on déchiffre `MVIUCYSC` avec la clé `ZXQCQWZZ`
(partie A).

**Flag : `BSD{NYSSMCTD}`**

**Étape 2 — Flag casseur :** le casseur retrouve la clé du texte chiffré
(L = 9). Le texte déchiffré commence par « AU SEIZIEME SIECLE, UN DIPLOMATE
FRANCAIS A DECRIT UNE METHODE… ».

**Flag : `BSD{YPAVABHFK}`**

![Challenge TP2, étapes 1 et 2](docs/captures/2_challenge_flags.png)

**Bonus — longueur inconnue :** seule L = 8 donne un texte lisible (c'est aussi la
seule avec un IC proche du français). Le texte commence par « APPRENDRE A
PROGRAMMER RESSEMBLE BEAUCOUP A L'APPRENTISSAGE D'UNE LANGUE ETRANGERE… ».

**Flag : `BSD{TGMHOJWA}`** (longueur 8)

![Challenge TP2, bonus](docs/captures/3_challenge_bonus.png)

### Tests

```bash
python3 -m tests.test_tp1
python3 -m tests.test_tp2
```

![Tests](docs/captures/4_tests.png)
