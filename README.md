
# Partie 1 :Chiffrement de Caesar

Vous devez implémenter le chiffrement de **Caesar** (ou **Code de Caesar**). Chaque lettre du texte clair est décalée d'un certain nombre de positions dans l'alphabet.

## Fonction 1 : `encrypt`
Complétez le fichier `caesar.py` et écrivez une fonction **`encrypt`** qui prend comme entrée un **texte clair** composé d’une suite de caractères ASCII, ainsi qu’une **clé**. Cette fonction doit retourner le **texte chiffré** par le code de **Caesar**.

L’évaluation de la fonction `encrypt` portera sur :
- le chiffrement des lettres individuelles (`a-z`),
- le chiffrement d’un mot,
- le chiffrement d’un paragraphe avec une clé choisie aléatoirement.

**Remarque :** Le code de **Caesar** ne chiffre que les lettres **minuscules** `a-z`. Les lettres **majuscules** `A-Z` doivent être converties en minuscules **avant le chiffrement**.

**(3 points)**

---

## Fonction 2 : `decrypt`
Complétez le fichier `caesar.py` et écrivez la fonction **`decrypt`**, qui prend comme entrée un **texte chiffré** composé d’une suite de caractères ASCII et une **clé**, et qui retourne le **texte déchiffré** par le code de **Caesar**.

L’évaluation de la fonction `decrypt` portera sur :
- le déchiffrement des lettres individuelles (`a-z`),
- le déchiffrement d’un mot,
- le déchiffrement d’un paragraphe avec une clé choisie aléatoirement.

L’évaluation vérifiera également que l’appel suivant :
```python
decrypt(encrypt(clear_text, key))
```

**(3 points)**

---

## Fonction 3 : `brute_force`
Complétez le fichier `caesar.py` et écrivez une fonction **`brute_force`** qui implémente une attaque par force brute pour le message chiffré **`intercepte_message`**.

La fonction **`brute_force`** devra retourner un dictionnaire où chaque clé **k** possible (c'est-à-dire toutes les valeurs de clé du chiffrement de **Caesar**) sera associée à un message **clear_text** dont le chiffré correspond à **intercepte_message**. Le dictionnaire sera de la forme suivante :

```python
{ k_0 : clear_text_0, k_1 : clear_text_1, ..., k_n : clear_text_n }
```

**(4 points)**

# Partie 2 : Chiffrement par substitution

Dans cette section, vous explorerez une autre méthode classique : le **chiffrement par substitution**, basé sur le remplacement d’un caractère par un autre selon une table (ou clé) définie.  
L’objectif est d’analyser la fréquence des caractères pour tenter une **attaque par analyse fréquentielle**, puis de **déduire une clé de déchiffrement partielle**.

---

## Fonction 4 : `freq_text`

Complétez le fichier `substitution.py` et implémentez la fonction **`freq_text`**, qui prend en paramètre un **texte clair** (par exemple `text_hugo`) et retourne une **liste de tuples** contenant chaque caractère et son nombre d’occurrences.

La liste doit être **triée par ordre décroissant** de fréquence, de manière à ce que les caractères les plus fréquents apparaissent en premier.

**(2.5 points)**

---

## Fonction 5 : `freq_cipher`

Complétez le fichier `substitution.py` et implémentez la fonction **`freq_cipher`**, qui prend en paramètre une **séquence de 2 octets** (`cipher_text_1`) et retourne une **liste de caractères**, ordonnée par fréquence décroissante d’apparition.

**(2.5 points)**

---

## Fonction 6: `build_decryption_key`

Implémentez la fonction **`build_decryption_key`**, qui construit une **clé de substitution** à partir :
- des caractères les plus fréquents du texte clair (`clear_text_hugo`),
- des caractères les plus fréquents du texte chiffré (`cipher_text_1`),
- et d’un paramètre `key_size` (par exemple : `key_size = 15`).

### Exemple :

```python
build_decryption_key(freq_text_hugo, freq_cipher_text, key_size=15)
```

**(2.5 points)**

---

## Fonction 7 : `guess_clear_text`

Implémentez la fonction **`guess_clear_text`** qui tente de déchiffrer `cipher_text_1` à l’aide d’une **clé de déchiffrement partielle**, construite à partir de l’analyse fréquentielle.

Instructions :
- Associez les **15 caractères les plus fréquents** de `cipher_text_1` avec les 15 plus fréquents de `clear_text_hugo`.
- Utilisez cette correspondance pour produire un texte clair partiellement déchiffré.
- Lorsqu’un caractère **ne peut pas être déchiffré**, il doit être retourné sous la forme :

```python
"%s" % encrypted_char
```

**(2.5 points)**

