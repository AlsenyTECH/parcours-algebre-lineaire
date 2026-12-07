from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Matrices', "", [
        E('a1', 'Le vocabulaire des matrices', 8, "", statut="publie", acces='inscrit'),
        E('a2', 'Additionner et multiplier des matrices', 12, "", statut="publie", acces='inscrit'),
        E('a3', 'Les matrices E(i,j)', 10, "", statut="publie", acces='inscrit'),
        E('a4', 'Matrice inversible', 8, "", statut="publie", acces='inscrit'),
        E('a5', "Trouver l'inverse en résolvant un système", 12, "", statut="publie", acces='inscrit'),
        E('a6', "Trouver l'inverse avec une relation", 8, "", statut="publie", acces='inscrit'),
        E('a7', 'Puissances : matrice diagonale et binôme de Newton', 12, "", statut="publie", acces='inscrit'),
        E('a8', 'Puissances : le polynôme annulateur', 14, "", statut="publie", acces='inscrit'),
        E('a9', 'Système homogène', 8, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Espaces vectoriels', "", [
        E('b1', "Qu'est-ce qu'un espace vectoriel ?", 10, "", statut="publie", acces='inscrit'),
        E('b2', 'Sous-espace vectoriel', 14, "", statut="publie", acces='inscrit'),
        E('b3', 'Le sous-espace engendré : Vect', 12, "", statut="publie", acces='inscrit'),
        E('b4', "Passer d'une équation à un Vect, et l'inverse", 10, "", statut="publie", acces='inscrit'),
        E('b5', 'Intersection et réunion', 12, "", statut="publie", acces='inscrit'),
        E('b6', 'Famille génératrice', 12, "", statut="publie", acces='inscrit'),
        E('b7', 'Sous-famille, sur-famille et vecteur redondant', 10, "", statut="publie", acces='inscrit'),
        E('b8', 'Famille libre', 12, "", statut="publie", acces='inscrit'),
        E('b9', 'Base et coordonnées', 12, "", statut="publie", acces='inscrit'),
        E('b10', 'Dimension', 12, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
        E('eval-matrices', 'Évaluation chronométrée : matrices', 15, "", statut="publie", acces='inscrit'),
        E('eval-espaces', 'Évaluation chronométrée : espaces vectoriels', 15, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
