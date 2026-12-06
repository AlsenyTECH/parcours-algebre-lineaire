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
| Limites (ch. IV) | C (test d'entrée, c1–c6, 2 évaluations ; C-87 à C-89) | vérifié (calculs contrôlés par script, rendu contrôlé) | à faire |

## Vidéos à faire pour la partie B
Limite monotone (IV-10), termes pairs et impairs (IV-12), suites adjacentes (IV-14), suite récurrente C-86.

## Vidéos à faire pour la partie C
Définition des petits o et règles IV-17 (c3), suites équivalentes et IV-19/IV-22 (c4), règles IV-20 et les deux interdits (c5), équivalents usuels et exemples du cours (c6), exercice C-88.
