from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Suites', "", [
        E('s1', "Qu'est-ce qu'une suite ?", 8, "", statut="publie", acces='inscrit'),
        E('s2', 'Suites majorées, minorées, bornées', 12, "", statut="publie", acces='inscrit'),
        E('s3', "Monotonie d'une suite", 12, "", statut="publie", acces='inscrit'),
        E('s4', 'Le raisonnement par récurrence', 14, "", statut="publie", acces='inscrit'),
        E('s5', 'Suites arithmétiques et géométriques', 12, "", statut="publie", acces='inscrit'),
        E('s6', 'Suites arithmético-géométriques', 12, "", statut="publie", acces='inscrit'),
        E('s7', "Récurrences linéaires d'ordre 2", 14, "", statut="publie", acces='inscrit'),
        E('s8', 'Suites de matrices : suites couplées', 18, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Fonctions', "", [
        E('f1', 'Ensemble de définition et composition', 10, "", statut="publie", acces='inscrit'),
        E('f2', 'Bornée, monotone, paire, périodique', 12, "", statut="publie", acces='inscrit'),
        E('f3', 'Continuité et valeurs intermédiaires', 12, "", statut="publie", acces='inscrit'),
        E('f4', 'Dérivation et tangente', 14, "", statut="publie", acces='inscrit'),
        E('f5', 'Asymptotes', 10, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Fonctions usuelles', "", [
        E('u1', 'Valeur absolue, partie entière, fractions rationnelles', 10, "", statut="publie", acces='inscrit'),
        E('u2', 'La fonction exponentielle', 16, "", statut="publie", acces='inscrit'),
        E('u3', 'Le logarithme népérien', 14, "", statut="publie", acces='inscrit'),
        E('u4', 'Fonctions puissances et fonctions circulaires', 12, "", statut="publie", acces='inscrit'),
    ], cle='partie-c'),
    Partie(5, 'Démonstrations', "", [
        E('d1', 'Suites bornées : rang, somme et produit', 15, "", statut="publie", acces='inscrit'),
        E('d2', 'Une suite périodique est bornée', 20, "", statut="publie", acces='inscrit'),
        E('d3', 'Preuves des propositions II-2 et II-4', 15, "", statut="publie", acces='inscrit'),
        E('d4', 'Caractériser une suite arithmétique', 12, "", statut="publie", acces='inscrit'),
        E('d5', 'Fonction périodique, ou pas ?', 12, "", statut="publie", acces='inscrit'),
        E('d6', 'Exponentielle : positivité et limites', 14, "", statut="publie", acces='inscrit'),
        E('d7', 'Croissances comparées : lemme II-15 et prop. II-16', 16, "", statut="publie", acces='inscrit'),
        E('d8', 'Logarithme : prop. II-17 et II-18', 14, "", statut="publie", acces='inscrit'),
    ], cle='partie-d'),
    Partie(6, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
        E('eval-suites', 'Évaluation chronométrée : suites', 15, "", statut="publie", acces='inscrit'),
        E('eval-fonctions', 'Évaluation chronométrée : fonctions', 15, "", statut="publie", acces='inscrit'),
        E('eval-demos', 'Évaluation chronométrée : démonstrations du cours', 15, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
