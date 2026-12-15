import random
import math

# vérification que nb soit premier.
def est_premier(nb):
    if nb < 2:
        return False
    for i in range(2, nb // 2 + 1):
        if nb % i == 0:
            return False
    return True

# trouver un nb entre min et max qui est premier.
def creer_premier(min, max):
    choix = random.randint(min, max)
    while not est_premier(choix):
        choix = random.randint(min, max)
    return choix

# trouver l'inverse modulaire de e et phi, soit d dans ce cas.
def calculer_inverse_modulaire(e, phi):
    for d in range(3, phi):
        if (d * e) % phi == 1:
            return d
    raise Exception("Aucune inverse modulaire")

# choisir deux nb premier de q et p et calculer les valeurs nécessaires.
def generer_cle():
    q = creer_premier(5000, 10000)
    p = creer_premier(5000, 10000)

    while q == p:
        p = creer_premier(5000, 10000)

    n = q * p
    phi_n = (q - 1) * (p - 1)

    e = random.randint(3, phi_n - 1)
    while math.gcd(e, phi_n) != 1:
        e = random.randint(3, phi_n - 1)

    d = calculer_inverse_modulaire(e, phi_n)
    return (e, n), (d, n)

# convertir le message en clé publique.
def message_crypte(message, cle_publique):
    e, n = cle_publique
    return [pow(ord(c), e, n) for c in message]

# convertir le message en clé privée et transfomer les chiffres en lettres.
def message_decrypte(ciphertext, cle_prive):
    d, n = cle_prive
    decoder = [pow(c, d, n) for c in ciphertext]
    return "".join(chr(c) for c in decoder)










