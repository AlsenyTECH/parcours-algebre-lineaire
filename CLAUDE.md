# Parcours prépa ECG1 (Cathy) — état du travail

Site statique (GitHub Pages), une page HTML par parcours, sans build. Sera converti pour la plateforme Mathnexus.

## Format d'une page
- Une `<section class="lesson" id="…" data-part="…" data-title="…">` par étape ; l'en-tête porte « Étape k sur N » (à renuméroter quand on ajoute des étapes).
- Blocs : `.retenir` (à connaître), `.copie` (rédaction manuscrite), `.prof` (mot du prof), `.exo` + `<details class="tex2jax_ignore">` (corrections), `.chrono` (évaluations 15 min).
- Vidéos : `videos/<nom>.mp4` + `.vtt`, dans un `<figure class="video">`.
- Ajouter une étape : mettre à jour aussi la liste `steps` du parcours dans `index.html` (progression de la page d'accueil).
- Exercices de la fiche cités par leur numéro (C-xx). Le cours suit les fiches de S. Pellerin, rédigé avec nos propres mots.

## Statuts (brouillon → vérifié → publié)
| Parcours | Partie | Statut | Vidéos |
|---|---|---|---|
| Algèbre linéaire (ch. III) | A, B | publié | 13 |
| Suites et fonctions (ch. II) | toutes | publié | 8 + démonstrations |
| Limites (ch. IV) | A | publié | 9 |
| Limites (ch. IV) | B (test d'entrée, b1–b8, 2 évaluations) | publié (calculs contrôlés par script, rendu contrôlé) | à faire |
| Limites (ch. IV) | C (test d'entrée, c1–c6, 2 évaluations ; C-87 à C-89) | publié (calculs contrôlés par script, rendu contrôlé) | à faire |
| Probabilités (ch. V) | A (test d'entrée at, a1–a7, 2 évaluations, copie ; C-90 à C-97) | publié (calculs contrôlés par script, rendu contrôlé) | à faire |
| Probabilités (ch. V) | B (conditionnement, C-98 à C-103), C (variables aléatoires, C-104), D (espérance, variance), E (lois usuelles, C-105 à C-112) | à écrire | — |

## Vidéos à faire pour la partie B
Limite monotone (IV-10), termes pairs et impairs (IV-12), suites adjacentes (IV-14), suite récurrente C-86.

## Vidéos à faire pour la partie C
Définition des petits o et règles IV-17 (c3), suites équivalentes et IV-19/IV-22 (c4), règles IV-20 et les deux interdits (c5), équivalents usuels et exemples du cours (c6), exercice C-88.

## Vidéos à faire pour la partie A des probabilités
Démonstrations de V-2 (a3), probabilité uniforme V-5 (a4), C-95 (mains de cartes, a6), C-96 « 3 cœurs et 2 rois » (le piège du roi de cœur, a7).

## Probabilités : conventions
- Page `probabilites.html`, clé de progression `parcours-probabilites-etapes`. Macros MathJax `\Prob` (ℙ) et `\card`.
- Les nouvelles parties s'insèrent avant l'étape `copie` (qui reste la dernière et s'enrichit à chaque partie) ; renuméroter « Étape k sur N » et mettre à jour `steps` dans `index.html`.
- Pas encore de dossier `plateforme/` pour ce parcours (comme la partie C des limites) : à créer avec `moteur` quand le chapitre sera plus avancé.
