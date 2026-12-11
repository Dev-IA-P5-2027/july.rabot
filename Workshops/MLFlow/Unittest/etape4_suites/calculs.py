import math


def addition(a, b):
    return a + b


def soustraction(a, b):
    return a - b


def multiplication(a, b):
    return a * b


def division(a, b):
    if b == 0:
        raise ZeroDivisionError("division par zéro")
    return a / b


def moyenne(valeurs):
    return sum(valeurs) / len(valeurs)


def ecart_type(valeurs):
    m = moyenne(valeurs)
    return math.sqrt(sum((v - m) ** 2 for v in valeurs) / len(valeurs))
