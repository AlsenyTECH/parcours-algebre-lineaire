# Parcours prépa ECG1 (Cathy) — état du travail

Site statique (GitHub Pages), une page HTML par parcours, sans build. Sera converti pour la plateforme Mathnexus.

## Format d'une page
- Une `<section class="lesson" id="…" data-part="…" data-title="…">` par étape ; l'en-tête porte « Étape k sur N » (à renuméroter quand on ajoute des étapes).
- Blocs : `.retenir` (à connaître), `.prof.pas` (« Pas à pas, en mots simples », juste après `</summary>` : correction expliquée simplement, avec un petit exemple concret, avant la rédaction « Sur la copie »), `.copie` (rédaction manuscrite), `.prof` (mot du prof), `.exo` + `<details class="tex2jax_ignore">` (corrections), `.chrono` (évaluations 15 min).
- Vidéos : `videos/<nom>.mp4` + `.vtt`, dans un `<figure class="video">`.
- Ajouter une étape : mettre à jour aussi la liste `steps` du parcours dans `index.html` (progression de la page d'accueil).
- Diagramme en bâtons : SVG en ligne (variables `--pen`, `--grid`, `--muted`, `--ink`, connues de la plateforme), comme dans l'étape c2 des probabilités.
- Exercices de la fiche cités par leur numéro (C-xx). Un exercice coupé entre deux étapes commence par « Exercice coupé en deux » et dit où est l'autre moitié (texte, pas de lien : la plateforme sépare les étapes). Le cours suit les fiches de S. Pellerin, rédigé avec nos propres mots.

## Statuts (brouillon → vérifié → publié)
| Parcours | Partie | Statut | Vidéos |
|---|---|---|---|
| Algèbre linéaire (ch. III) | A, B | publié | 13 |
| Suites et fonctions (ch. II) | toutes | publié | 8 + démonstrations |
| Limites (ch. IV) | A | publié | 9 |
| Limites (ch. IV) | B (test d'entrée, b1–b8, 2 évaluations) | publié (calculs contrôlés par script, rendu contrôlé) | à faire |
| Limites (ch. IV) | C (test d'entrée, c1–c6, 2 évaluations ; C-87 à C-89) | publié (calculs contrôlés par script, rendu contrôlé) | à faire |
| Probabilités (ch. V) | A (test d'entrée at, a1–a7, 2 évaluations, copie ; C-90 à C-97) | publié (calculs contrôlés par script, rendu contrôlé) | 9 : a3, a4 (voix d'Alseny) ; at, a1, a2, a5, a6 (C-95), a7 (C-96, C-97) (voix Henri) ; encadrés « Pourquoi ? » |
| Probabilités (ch. V) | B (test d'entrée bt, b1–b7, 2 évaluations ; C-98 à C-103) | publié (calculs contrôlés par script, rendu contrôlé) | 5 (voix Henri) : b1 conditionnelle, b2 arbres, b3 totales + C-98, b4 Bayes + C-100, b5 indépendance |
| Probabilités (ch. V) | C (test d'entrée ct, c1–c5, 2 évaluations ; fiche C.1 à C.3, sans exercice numéroté) | publié (calculs contrôlés par script, rendu contrôlé) | 5 (voix Henri) : c1 variable, c2 loi, c3 somme de deux dés et maximum, c4 loi de u(X) |
| Probabilités (ch. V) | D (espérance, variance ; commence par C-104, qui demande l'espérance), E (lois usuelles, C-105 à C-112) | à écrire | — |

## Vidéos à faire pour la partie B
Limite monotone (IV-10), termes pairs et impairs (IV-12), suites adjacentes (IV-14), suite récurrente C-86.

## Vidéos à faire pour la partie C
Définition des petits o et règles IV-17 (c3), suites équivalentes et IV-19/IV-22 (c4), règles IV-20 et les deux interdits (c5), équivalents usuels et exemples du cours (c6), exercice C-88.

## Vidéos des probabilités
Partie A : toutes faites (9). Partie B : 5 faites. Partie C : 5 faites (proba-variable, proba-loi, proba-somme-des, proba-maximum, proba-composee). Alseny veut, pour chaque nouvelle partie, des vidéos partout où elles aident à comprendre et des explications « pourquoi » (encadrés `.prof` « Pourquoi … ? »), pas seulement des résultats.

## Fabrique des vidéos (`outils/video/`)
- Narration avec la voix d'Alseny (ElevenLabs, voix « ma voix 1 ») : `python3 tuto.py tutos/X.py --texte` donne le texte à lire, un paragraphe par réplique ; on le génère d'un seul tenant, puis `KOKORO_DIR=… python3 tuto.py tutos/X.py --voix narration.mp3` cale l'animation (alignement DTW sur une lecture Kokoro de référence, `pip install librosa kokoro-onnx soundfile`).
- Crédits ElevenLabs épuisés (21/12/2026) : voix gratuite par défaut, `python3 tuto.py tutos/X.py --edge` (Microsoft fr-FR-HenriNeural via edge-tts, `pip install edge-tts`, hôte speech.platform.bing.com autorisé ; répliques mises en cache dans `.cache-voix/`).
- Sans `--voix` ni `--edge` : Kokoro (ff_siwis), en dernier recours.
- Mode simple (demandé par Alseny le 24/12/2026) : `Tuto(nom, titre, lent=True)` : voix plus lente (-12 %), pauses plus longues, longues répliques coupées en phrases ; finir par une section « En résumé » (3 ou 4 points). Toutes les vidéos des probabilités l'utilisent, sauf proba-regles et proba-uniforme, gardées avec la voix d'Alseny (son choix du 24/12/2026).
- Code dans le tableau : texte entre accents graves dans `ecrire` (police à chasse fixe).
- `--brouillon DOSSIER` (en 2e argument, seul : `tuto.py tutos/X.py --brouillon DOSSIER`, sinon le rendu complet démarre) : une image par réplique pour contrôler la mise en page (texte à gauche jusqu'à x≈740, figures à droite).
- Ne pas versionner `node_modules/` (`npm install` dans `outils/video`).

## Probabilités : conventions
- Page `probabilites.html`, clé de progression `parcours-probabilites-etapes`. Macros MathJax `\Prob` (ℙ) et `\card`.
- Les nouvelles parties s'insèrent avant l'étape `copie` (qui reste la dernière et s'enrichit à chaque partie) ; renuméroter « Étape k sur N » et mettre à jour `steps` dans `index.html`.
- Dossier plateforme : `plateforme/prepa-probabilites` (macros développées via `[mathjax]` de parcours.toml).

## Plateforme MathNexus (app.mathnexus.net)
- Après toute modification d'une page, recopier les étapes : `python3 outils/plateforme/etapes.py <page>.html <slug> [clés]` (`--controle` pour comparer) ; nouvelle étape : l'ajouter aussi dans `contenu/registre.py` et `cles.lock`. Contrôle : `moteur verifier --dossier plateforme/<slug>`.
- La tâche « Plateforme » n'envoie en brouillon que si le secret `MATHNEXUS_CLE_DEPLOIEMENT` existe dans le dépôt (absent au 21/12/2026 : paquets construits, pas envoyés).
