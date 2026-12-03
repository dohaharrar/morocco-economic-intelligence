# Analyse des échanges extérieurs du Maroc (2020–2024)

## 1. Objectif de l'analyse

Cette étude examine l'évolution des échanges extérieurs du Maroc entre 2020 et 2024 à partir des données publiées par le Haut-Commissariat au Plan (HCP), dans l'Annuaire statistique du Maroc 2025.

L'objectif est d'étudier la dynamique des exportations et des importations, d'évaluer l'évolution du déficit commercial et d'analyser la capacité des exportations à couvrir les importations.

L'analyse s'appuie sur quatre indicateurs :

- Les exportations de marchandises FAB.
- Les importations de marchandises CAF.
- Le déficit commercial.
- Le taux de couverture des importations par les exportations.

## 2. Source et périmètre des données

**Source :** Haut-Commissariat au Plan (HCP), Annuaire statistique du Maroc 2025.

**Tableau utilisé :** Évolution des transactions sur marchandises.

**Période étudiée :** 2020–2024.

**Fréquence :** annuelle.

**Nombre d'observations :** cinq années pour chacun des quatre indicateurs.

L'unité de mesure doit être confirmée à partir de l'intitulé et des notes du tableau original du HCP avant toute publication définitive des résultats avec une unité monétaire.

### Définitions des indicateurs

- **Exportations FAB (Free Alongside Ship / Franco à bord)** : valeur des marchandises exportées évaluée selon la convention FAB.
- **Importations CAF (Coût, Assurance et Fret)** : valeur des marchandises importées incluant le coût, l'assurance et le fret jusqu'au point de destination convenu.
- **Solde commercial** : différence entre les exportations et les importations.
- **Taux de couverture** : rapport entre les exportations et les importations, exprimé en pourcentage.

## 3. Démarche méthodologique

L'analyse suit une démarche progressive de traitement et de validation des données.

### 3.1. Extraction et sélection

Les données sont extraites du fichier Excel du HCP. Les quatre indicateurs nécessaires à l'étude sont ensuite isolés afin de constituer un jeu de données spécifique à l'analyse du commerce extérieur.

### 3.2. Préparation des données

Les valeurs annuelles sont converties en format numérique afin de permettre les opérations statistiques et économiques.

Les libellés des indicateurs sont également standardisés pour faciliter leur manipulation dans Python.

### 3.3. Contrôle de la qualité

Plusieurs vérifications sont réalisées :

- Recherche de valeurs manquantes.
- Détection des indicateurs dupliqués.
- Vérification du type des variables.
- Recherche exploratoire de valeurs potentiellement aberrantes par la méthode de l'écart interquartile (IQR).

Les contrôles réalisés ne révèlent aucune valeur manquante, aucun indicateur dupliqué et aucune valeur aberrante selon les bornes IQR calculées.

Cette absence d'anomalies détectées ne constitue toutefois pas une preuve absolue de la qualité des données.

### 3.4. Vérification de la cohérence économique

Deux indicateurs sont recalculés indépendamment à partir des exportations et des importations.

**Solde commercial :**

Solde commercial = Exportations − Importations

**Taux de couverture :**

Taux de couverture = (Exportations / Importations) × 100

Les valeurs recalculées sont comparées aux valeurs publiées par le HCP.

Les résultats sont cohérents pour les cinq années étudiées, avec des écarts nuls à la précision des données utilisées.

### 3.5. Analyse dynamique

L'évolution annuelle des exportations et des importations est étudiée à travers les taux de croissance :

Taux de croissance (%) = [(Valeur de l'année t / Valeur de l'année t−1) − 1] × 100

La variation du taux de couverture est calculée en points de pourcentage, et non en taux de croissance.

Cette distinction permet de différencier l'évolution relative des flux commerciaux de la variation de leur rapport.

## 4. Résultats de l'analyse

### 4.1. Évolution des exportations et des importations

| Année | Exportations | Importations |
|---|---:|---:|
| 2020 | 263 088,55 | 422 860,74 |
| 2021 | 329 404,87 | 528 571,08 |
| 2022 | 428 611,93 | 737 440,74 |
| 2023 | 430 208,82 | 715 752,15 |
| 2024 | 456 341,80 | 761 272,13 |

*Les unités sont celles du tableau source et restent à confirmer avant publication définitive.*

Sur l'ensemble de la période 2020–2024, les exportations enregistrent une progression cumulée de 73,46 %, tandis que les importations augmentent de 80,03 %.

Les deux flux commerciaux progressent donc sur la période, mais les importations connaissent une augmentation cumulée plus importante.

### 5. Dynamique annuelle des échanges

| Année | Croissance des exportations | Croissance des importations |
|---|---:|---:|
| 2021 | 25,21 % | 25,00 % |
| 2022 | 30,12 % | 39,52 % |
| 2023 | 0,37 % | -2,94 % |
| 2024 | 6,07 % | 6,36 % |

**2021 : progression parallèle des échanges**

Les exportations et les importations augmentent à des rythmes très proches. La croissance des exportations est légèrement supérieure à celle des importations.

**2022 : accélération plus forte des importations**

Les importations augmentent de 39,52 %, contre 30,12 % pour les exportations.

Cette différence de rythme s'accompagne d'une dégradation du solde commercial et d'un recul du taux de couverture.

**2023 : amélioration relative du solde commercial**

Les exportations progressent très faiblement, tandis que les importations diminuent de 2,94 %.

La réduction des importations contribue ainsi à l'amélioration du solde commercial et à la remontée du taux de couverture.

**2024 : reprise des deux flux commerciaux**

Les exportations et les importations augmentent de nouveau. Toutefois, les importations progressent légèrement plus rapidement, ce qui entraîne un léger recul du taux de couverture.

##6. Analyse du taux de couverture

Le taux de couverture mesure la proportion des importations financée par les exportations de marchandises.

| Année | Taux de couverture |
|---|---:|
| 2020 | 62,22 % |
| 2021 | 62,32 % |
| 2022 | 58,12 % |
| 2023 | 60,11 % |
| 2024 | 59,94 % |

Entre 2020 et 2024, le taux de couverture recule de 2,27 points de pourcentage.

En 2024, les exportations représentent environ 59,94 % de la valeur des importations.

Cette évolution traduit une progression cumulée des importations plus importante que celle des exportations sur la période étudiée.

Il convient toutefois de rappeler que le taux de couverture des marchandises ne mesure pas à lui seul l'équilibre extérieur global du pays. Il ne prend notamment pas en compte les échanges de services, les revenus et les transferts courants.

##7. Principaux conclusions économiques

1. Les échanges commerciaux du Maroc ont progressé entre 2020 et 2024, aussi bien du côté des exportations que des importations.
2. La progression cumulée des importations a été supérieure à celle des exportations, ce qui s'est accompagné d'une détérioration du taux de couverture sur l'ensemble de la période.
3. L'année 2022 constitue une année de dégradation particulièrement marquée, tandis que 2023 présente une amélioration relative du solde commercial.

Ces constats décrivent les évolutions observées, mais ne permettent pas à eux seuls d'établir leurs causes économiques.

Une analyse explicative nécessiterait de compléter ces résultats par des données sur les prix internationaux, la demande intérieure, la structure sectorielle des exportations et des importations, ainsi que les principaux partenaires commerciaux du Maroc.


**Projet :** Morocco Economic Intelligence  
**Source statistique :** HCP – Annuaire statistique du Maroc 2025  
**Périmètre :** Commerce extérieur, 2020–2024  
**Outil d'analyse :** Python, pandas
