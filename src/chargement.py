import pandas as pd

def extraire_donnees(
    chemin_fichier: str, 
    nom_feuille: str = "Prices", 
    colonne_index: str = "Dates"
) -> pd.DataFrame:
    """
    Extrait les données brutes de prix depuis un fichier Excel.
    
    Paramètres :
        chemin_fichier (str) : Chemin vers le fichier Excel (ex: 'data_CAC.xlsx').
        nom_feuille (str) : Nom de l'onglet contenant les prix.
        colonne_index (str) : Nom de la colonne servant d'index temporel.
        
    Retourne :
        pd.DataFrame : DataFrame brut des prix indexé par les dates.
    """
    # Lecture du fichier Excel en définissant directement la colonne des dates comme index
    df_brut = pd.read_excel(chemin_fichier, sheet_name=nom_feuille, index_col=colonne_index)
    
    # Sécurité : s'assurer que l'index est bien au format DatetimeIndex pour faciliter le découpage (.loc)
    df_brut.index = pd.to_datetime(df_brut.index)
    
    # Tri chronologique des dates au cas où le fichier source ne serait pas ordonné
    df_brut = df_brut.sort_index()
    
    return df_brut


def nettoyer_donnees(
    df: pd.DataFrame, 
    date_debut: str = "2010-1-4", 
    date_fin: str = "2018-12-28"
) -> pd.DataFrame:
    """
    Sélectionne la fenêtre temporelle d'étude et nettoie les anomalies évidentes.
    
    Paramètres :
        df (pd.DataFrame) : DataFrame brut des prix.
        date_debut (str) : Date de début de l'échantillon (incluse).
        date_fin (str) : Date de fin de l'échantillon (incluse).
        
    Retourne :
        pd.DataFrame : DataFrame nettoyé sur la période demandée.
    """
    # Copie pour ne pas altérer le DataFrame d'origine en mémoire
    df_clean = df.copy()
    
    # Découpage temporel sur la fenêtre souhaitée (les deux bornes sont incluses avec .loc)
    if date_debut is not None and date_fin is not None:
        df_clean = df_clean.loc[date_debut:date_fin, :]
        
    # Suppression des éventuelles lignes d'index en doublon (on conserve la première occurrence)
    df_clean = df_clean[~df_clean.index.duplicated(keep="first")]
    
    # Suppression des colonnes entièrement vides (aucune cotation sur toute la période)
    df_clean = df_clean.dropna(axis=1, how="all")
    
    return df_clean


def aligner_donnees(
    df: pd.DataFrame, 
    seuil_nan: float = 0.05
) -> pd.DataFrame:
    """
    Aligne les séries temporelles en traitant les valeurs manquantes (NaN) 
    afin d'obtenir un panel équilibré prêt pour le calcul des rendements.
    
    Paramètres :
        df (pd.DataFrame) : DataFrame nettoyé des prix.
        seuil_nan (float) : Proportion maximale de NaN tolérée pour la méthode hybride (ex: 0.05 pour 5%).
        
    Retourne :
        pd.DataFrame : DataFrame parfaitement aligné sans aucune valeur manquante.
    """
    # Copie pour ne pas altérer le DataFrame d'origine en mémoire
    df_aligne = df.copy()

    # 1. On écarte d'abord les actions avec trop de données manquantes (ex: IPO récente)
    limite_valides = int((1 - seuil_nan) * len(df_aligne))
    df_aligne = df_aligne.dropna(axis=1, thresh=limite_valides)
    
    # 2. On propage le dernier cours connu vers l'avant (forward fill) pour les jours fériés décalés
    df_aligne = df_aligne.ffill()
        
    # 3. S'il reste des NaN tout au début de la série, on supprime les colonnes concernées
    df_aligne = df_aligne.dropna(axis=1)
        
    return df_aligne
