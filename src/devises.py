"""Conversion des prix d'une devise à une autre."""
import pandas as pd


def taux_de_change(forex, devise_origine, devise_cible):
    """
    Renvoie, pour chaque date, le nombre d'unités de devise_cible
    obtenues avec 1 unité de devise_origine.

    Exemple : de "EUR" vers "USD", on obtient environ 1,1 dollar pour 1 euro.
    """
    
    paire_directe = devise_origine + devise_cible
    paire_inverse = devise_cible + devise_origine

    if paire_directe in forex.columns:
        return forex[paire_directe]
    elif paire_inverse in forex.columns:
        # Si seule la paire inverse existe, on prend l'inverse du taux
        return 1 / forex[paire_inverse]
    else:
        raise ValueError(f"Aucun taux de change trouvé entre {devise_origine} et {devise_cible}")


def convertir_prix(prix, devise_origine, devise_cible, forex):
    """
    Convertit des prix d'une devise à une autre.

    prix : un tableau (une date par ligne, une action par colonne)
    ou une série (par exemple un benchmark).
    """
    # Même devise : rien à convertir
    if devise_origine == devise_cible:
        return prix.copy()

    # Taux de change de chaque jour
    taux = taux_de_change(forex, devise_origine, devise_cible)

    # On convertit chaque action, colonne par colonne
    prix_convertis = prix.copy()
    for action in prix.columns:
        # Prix du jour multiplié par le taux de change du même jour
        prix_convertis[action] = prix[action] * taux
    return prix_convertis