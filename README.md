# Projet-Python_Informatique-appliquée-la-finance-1
Projet Python : Construction d'indices thématiques


# Projet Python M1 Économie-Finance : indices thématiques

> Université Paris Dauphine, 2026-2027. Projet en groupe de 3.
> Sources : consignes officielles (novembre 2026) et consignes données à l'oral par l'enseignant.

## Objectif

Construire **3 indices thématiques**, dont **au moins 2 indices de style** (Value, Growth, Momentum, Size, Dividend, Low Volatility, Reversal…). Le troisième peut être géographique, sectoriel ou d'un autre type. Chaque méthodologie doit reposer sur une justification financière cohérente. Les méthodologies les plus pertinentes et les mieux justifiées sont récompensées par un bonus.

## Données

- La base est **constituée par le groupe à partir de WRDS** (Wharton Research Data Services, accès via Dauphine).
- L'extraction depuis WRDS (avec identifiants) est **séparée** de l'exécution du projet. `main.py` lit un instantané local des données et ne demande aucun identifiant.
- Les identifiants sont stockés dans un fichier `.env` (non versionné). Le fichier `.env.example` indique les variables à renseigner.
- Le biais du survivant est traité à partir de la composition historique des indices.
- Toutes les données sont prises **point-in-time** : à chaque rebalancement, seules les informations disponibles à cette date sont utilisées.
- Les valeurs manquantes sont traitées, et chaque choix de nettoyage est justifié en commentaire.

## Calendrier des indices

| Étape | Données de prix | Données qualitatives | Suivi |
|---|---|---|---|
| Construction | 01/04/2010 au 28/12/2018 | au 28/12/2018 | 2019 |
| Rebalancement 1 | 2019 | au 30/12/2019 | 2020 |
| Rebalancement 2 | 2020 | au 30/12/2020 | 2021 |

Le même code est réutilisé pour chaque rebalancement, sans rien recoder.

## Exigences fonctionnelles

- [ ] **Code générique** : le même code fonctionne quels que soient la région (US, Europe, Asie…), le pays, le secteur ou le style.
- [ ] **Sélection par style** dans une fonction dédiée.
- [ ] **Devise paramétrable** : un argument permet d'exprimer les indices en EUR, USD, etc.
- [ ] Gestion des différences de **calendriers** de cotation entre places.
- [ ] **Visualisations** : répartition sectorielle et géographique, indice comparé au benchmark, entrées et sorties de titres à chaque rebalancement (2019, 2020, 2021).
- [ ] **Rapport risque/performance** sur la période du 31/12/2018 au 31/12/2021 : rendement total, rendement annualisé, volatilité, bêta, alpha par rapport aux indices larges, ratio de Sharpe, max drawdown.
- [ ] **E-mail de reporting** préparé en Python via Outlook, avec les métriques et des graphiques Plotly (image et HTML). L'e-mail ne doit **jamais être envoyé automatiquement** : l'utilisateur le relit et l'envoie lui-même.
- [ ] Ajout de données externes (facultatif, mais valorisé dans la notation).

## Livrable

- Un projet Python avec un **`main.py` qui s'exécute du premier coup** sur une autre machine. Les dépendances sont figées et l'installation est décrite dans ce README.
- Un notebook peut être fourni en complément.
- Un code organisé logiquement (package de modules), commenté, avec des choix justifiés.
- Le travail est mené sur **GitHub** : l'URL du dépôt est transmise à l'enseignant. Les slides de soutenance peuvent y être déposées.

## Échéances

- Composition des groupes à envoyer avant le **19 décembre 2026**.
- Rendu du projet au plus tard le **17 janvier 2027 à 23h59**.
- Soutenance en janvier 2027, à une date communiquée ultérieurement.

## Soutenance (15 à 20 minutes)

1. Présentation sur slides (à remettre avant) : méthodologie et performance des indices.
2. Explication d'une partie du code choisie au hasard par l'enseignant.
3. Question générale de Python (par exemple, la différence entre un tuple et un dictionnaire).

## Installation et exécution

_À compléter._
