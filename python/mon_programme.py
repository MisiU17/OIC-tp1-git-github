# Nom......... : convertir_nombre_romain.py
# Auteur...... : Chaimae Mechrir
# Version..... : V0.2 du 12/06/2026
# Licence..... : Informatique - réalisé dans le cadre du cours
#                d'Architecture des ordinateurs
# Compilation. : Aucune compilation nécessaire, programme écrit en Python 3
# Description. : Ce programme demande à l'utilisateur de saisir un nombre
#                entier positif, puis affiche sa représentation en chiffres
#                romains.
# *******************************************************

def convertir_en_romain(nombre):
    # Variable qui va contenir le résultat final.
    # Au départ, elle est vide car on n'a encore rien converti.
    resultat = ""

    # Liste des valeurs romaines.
    # Chaque élément est un couple : (valeur numérique, symbole romain).
    valeurs = [
        (1000, "M"),
        (900, "CM"),
        (500, "D"),
        (400, "CD"),
        (100, "C"),
        (90, "XC"),
        (50, "L"),
        (40, "XL"),
        (10, "X"),
        (9, "IX"),
        (5, "V"),
        (4, "IV"),
        (1, "I")
    ]

    # On parcourt les valeurs de la plus grande à la plus petite.
    for valeur, symbole in valeurs:
        # Tant que le nombre est supérieur ou égal à la valeur actuelle,
        # on ajoute le symbole romain correspondant au résultat.
        while nombre >= valeur:
            resultat = resultat + symbole
            nombre = nombre - valeur

    return resultat


try:
    # On récupère le nombre saisi par l'utilisateur.
    saisie = input("Entrez un nombre à convertir en chiffres romains : ")
    nombre = int(saisie)

    # On limite le programme aux nombres romains classiques.
    if nombre <= 0 or nombre > 3999:
        print("Erreur : veuillez saisir un entier compris entre 1 et 3999.")
    else:
        print(convertir_en_romain(nombre))

except ValueError:
    print("Erreur : veuillez saisir un nombre entier.")
