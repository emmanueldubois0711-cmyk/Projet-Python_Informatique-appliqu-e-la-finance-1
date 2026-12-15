"""Conversion des prix d'une devise à une autre."""
import pandas as pd


def taux_de_change(forex, devise_origine, devise_cible):
    """
    Renvoie, pour chaque date, le nombre d'unités de devise_cible
    obtenues avec 1 unité de devise_origine.

    Paramètres :
        forex (pd.DataFrame) : taux de change, dates en index et une paire par colonne (ex. "EURUSD")
        devise_origine (str) : devise de départ (ex. "USD")
        devise_cible (str) : devise d'arrivée (ex. "EUR")

    Renvoie :
        pd.Series : taux de change de chaque jour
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

    Paramètres :
        prix (pd.DataFrame) : prix des actions, dates en index et une action par colonne
        devise_origine (str) : devise des prix (ex. "USD")
        devise_cible (str) : devise souhaitée (ex. "EUR")
        forex (pd.DataFrame) : taux de change, dates en index et une paire par colonne

    Renvoie :
        pd.DataFrame : prix convertis dans la devise souhaitée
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