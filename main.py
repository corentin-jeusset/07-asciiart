"""Programme qui renvoie combien de fois un caractère consécutif 
apparaît dans une chaîne de caractères selon deux algorithmes différents:
Itératif et Récursif"""

#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne une liste de tuples selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    l = []
    n = 1
    caractere_courant = s[0]
    for i in range(1, len(s)):
        if s[i] == s[i-1]:
            n += 1
        elif s[i] != s[i-1]:
            l.append((s[i-1], n))
            n = 1
            caractere_courant = s[i]
    l.append((caractere_courant, n))

    return l


def artcode_r(s):
    """retourne la liste de tuples selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if not s:
        return []
    i = 1
    while i < len(s) and s[i] == s[0]:
        i += 1
    return [(s[0], i)] + artcode_r(s[i:])

#### Fonction principale


def main():
    """Fonction principale qui exécute les deux algorithmes sur une chaîne de caractères"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()
