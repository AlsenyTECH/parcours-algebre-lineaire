from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, 'Univers, événements, probabilités', "", [
        E('at', "Test d'entrée : dénombrer", 6, "", statut="publie", acces='inscrit'),
        E('a1', 'Univers et événements', 20, "", statut="publie", acces='inscrit'),
        E('a2', 'Traduire des événements, systèmes complets', 22, "", statut="publie", acces='inscrit'),
        E('a3', 'Probabilité : définition et règles de calcul', 25, "", statut="publie", acces='inscrit'),
        E('a4', 'Construire une probabilité, la probabilité uniforme', 20, "", statut="publie", acces='inscrit'),
        E('a5', 'Équiprobabilité : compter les cas favorables', 22, "", statut="publie", acces='inscrit'),
        E('a6', 'Tirages simultanés : les mains de cartes', 30, "", statut="publie", acces='inscrit'),
        E('a7', 'Tirages successifs avec remise, lancers de dés', 30, "", statut="publie", acces='inscrit'),
        E('eval-a-cours', 'Évaluation de partie A : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-a-exos', 'Évaluation de partie A : exercices', 15, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Conditionnement et indépendance', "", [
        E('bt', 'Test d\'entrée : les outils de la partie A', 8, "", statut="publie", acces='inscrit'),
        E('b1', 'Probabilité conditionnelle', 25, "", statut="publie", acces='inscrit'),
        E('b2', 'Probabilités composées et arbres', 25, "", statut="publie", acces='inscrit'),
        E('b3', 'La formule des probabilités totales', 30, "", statut="publie", acces='inscrit'),
        E('b4', 'La formule de Bayes', 30, "", statut="publie", acces='inscrit'),
        E('b5', 'Indépendance de deux événements', 25, "", statut="publie", acces='inscrit'),
        E('b6', 'Indépendance mutuelle, expériences indépendantes', 25, "", statut="publie", acces='inscrit'),
        E('b7', 'Deux problèmes de concours', 45, "", statut="publie", acces='inscrit'),
        E('eval-b-cours', 'Évaluation de partie B : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-b-exos', 'Évaluation de partie B : exercices', 15, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
