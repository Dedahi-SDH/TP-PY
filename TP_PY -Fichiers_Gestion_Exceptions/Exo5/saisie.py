



def lire_entier(message, minimum, maximum):

    if minimum > maximum:
        raise ValueError("Le minimum ne peut pas être supérieur au maximum !")

    while True:
        try:
            a = int(input(message))

        except ValueError:
            print("Ce n'est pas un entier")
            continue

        if a < minimum or a > maximum:
            print("Le nombre doit être entre minimum et maximum !")
        else:
            return a


# Utilisation
mois = lire_entier("Donnez le nombre de mois : ", 1, 360)

print("Nombre de mois :", mois)


nombre = lire_entier("Saisir un nombre : ", -100, 100)