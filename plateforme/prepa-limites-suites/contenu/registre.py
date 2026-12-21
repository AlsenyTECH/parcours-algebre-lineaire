from moteur.registre import Etape as E, Partie

PARTIES = [
    Partie(1, 'Bienvenue', "", [
        E('accueil', 'Comment utiliser ce parcours', None, "", statut="publie", acces='public'),
    ], cle='introduction'),
    Partie(2, "Limite d'une suite", "", [
        E('l1', 'Converger vers ℓ : la définition', 18, "", statut="publie", acces='inscrit'),
        E('l2', 'Unicité de la limite, suites divergentes', 18, "", statut="publie", acces='inscrit'),
        E('l3', 'Limite infinie', 15, "", statut="publie", acces='inscrit'),
        E('l4', 'Suites convergentes : bornées, signe constant', 16, "", statut="publie", acces='inscrit'),
        E('l5', 'Passage à la limite dans les inégalités', 14, "", statut="publie", acces='inscrit'),
        E('l6', 'Opérations : limites finies', 20, "", statut="publie", acces='inscrit'),
        E('l7', 'Opérations : les tableaux', 14, "", statut="publie", acces='inscrit'),
        E('l8', 'Formes indéterminées : les lever', 18, "", statut="publie", acces='inscrit'),
        E('l9', 'Le théorème des gendarmes', 20, "", statut="publie", acces='inscrit'),
        E('l10', 'Comparaison et limites infinies', 14, "", statut="publie", acces='inscrit'),
        E('eval-calculs', 'Évaluation de partie A : calculs de limites', 15, "", statut="publie", acces='inscrit'),
        E('eval-demos', 'Évaluation de partie A : démonstrations du cours', 15, "", statut="publie", acces='inscrit'),
    ], cle='partie-a'),
    Partie(3, 'Théorèmes de convergence', "", [
        E('bt', "Test d'entrée : ce qu'il faut savoir", 6, "", statut="publie", acces='inscrit'),
        E('b1', 'Le théorème de la limite monotone', 22, "", statut="publie", acces='inscrit'),
        E('b2', 'Suites monotones non bornées', 22, "", statut="publie", acces='inscrit'),
        E('b3', "Termes d'indices pairs et impairs", 20, "", statut="publie", acces='inscrit'),
        E('b4', 'Suites adjacentes', 22, "", statut="publie", acces='inscrit'),
        E('b5', 'Adjacentes : deux grands classiques', 30, "", statut="publie", acces='inscrit'),
        E('b6', 'Composition par une fonction', 14, "", statut="publie", acces='inscrit'),
        E('b7', 'Méthode : les suites récurrentes', 30, "", statut="publie", acces='inscrit'),
        E('b8', 'Suites définies implicitement', 30, "", statut="publie", acces='inscrit'),
        E('eval-b-demos', 'Évaluation de partie B : démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-b-exos', 'Évaluation de partie B : exercices', 15, "", statut="publie", acces='inscrit'),
    ], cle='partie-b'),
    Partie(4, 'Comparaison de suites', "", [
        E('ct', "Test d'entrée : les outils de la partie C", 6, "", statut="publie", acces='inscrit'),
        E('c1', 'Négligeabilité : la définition', 20, "", statut="publie", acces='inscrit'),
        E('c2', "Croissances comparées : l'échelle de référence", 25, "", statut="publie", acces='inscrit'),
        E('c3', 'Calculer avec les petits o', 20, "", statut="publie", acces='inscrit'),
        E('c4', 'Suites équivalentes : la définition', 25, "", statut="publie", acces='inscrit'),
        E('c5', 'Calculer avec les équivalents', 25, "", statut="publie", acces='inscrit'),
        E('c6', 'Équivalents usuels et calcul de limites', 30, "", statut="publie", acces='inscrit'),
        E('eval-c-demos', 'Évaluation de partie C : cours et démonstrations', 15, "", statut="publie", acces='inscrit'),
        E('eval-c-exos', 'Évaluation de partie C : exercices', 15, "", statut="publie", acces='inscrit'),
    ], cle='partie-c'),
    Partie(5, 'Pour finir', "", [
        E('copie', 'Ce que le correcteur attend', 6, "", statut="publie", acces='inscrit'),
    ], cle='pour-finir'),
]
