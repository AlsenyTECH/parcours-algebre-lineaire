# -*- coding: utf-8 -*-
"""Probabilités, étape 6 : l'urne sans remise, avec ou sans ordre (pourquoi on trouve la même probabilité), et le réflexe « au moins un »."""
from tuto import *

T = Tuto("proba-urne", "Compter avec ou sans ordre : la même probabilité", lent=True)
TUTO = T

# ─── Le modèle avec ordre ──────────────────────────────────────────────────
T.section("Une urne, deux tirages sans remise", "Une issue = un couple (1er numéro, 2e numéro), numéros distincts.")
T.dit("Bonjour ! Une urne contient cinq boules numérotées de un à cinq. On en tire deux, l'une après l'autre, sans remise. Quelle est la probabilité que la somme des deux numéros soit paire ?",
      ecrire("t0", 40, 95, "Urne : boules 1, 2, 3, 4, 5. Deux tirages sans remise.", couleur="rouge", taille=32, d=2.0),
      ecrire("t0b", 40, 145, "$\\P(\\text{somme paire})=\\ ?$", couleur="rouge", taille=32, a=0.7))
T.dit("Première étape, toujours : décrire une issue. On tire une boule, puis une autre : une issue, c'est le couple premier numéro, deuxième numéro. Les deux numéros sont différents, puisqu'on ne remet pas la boule.",
      ecrire("t1", 40, 215, "Une issue : $(i,j)$ avec $i\\neq j$.", taille=30, d=1.4))
G = [["", "1", "2", "3", "4", "5"]] + [[str(i)] + ["—" if i == j else "·" for j in range(1, 6)] for i in range(1, 6)]
T.dit("Dans le tableau, la ligne donne le premier numéro, la colonne le second. La diagonale est interdite. Il reste cinq fois quatre, vingt couples.",
      table("g", 830, 130, G, taille=30, entete_ligne=True, a=0.1),
      ecrire("t2", 40, 270, "$\\operatorname{card}(\\Omega)=5\\times4=20$", taille=30, d=1.4, a=0.5))
T.note("Justifier l'équiprobabilité : boules indiscernables au toucher.")
T.dit("Les boules sont indiscernables au toucher : chaque couple a la même chance. On munit oméga de la probabilité uniforme.",
      ecrire("t3", 40, 325, "Indiscernables : probabilité uniforme.", couleur="vert", taille=30, d=1.6))

# ─── Compter avec l'ordre ──────────────────────────────────────────────────
T.section("Compter les cas favorables", "Somme paire ⟺ les deux numéros ont la même parité.")
T.dit("Quand une somme de deux entiers est-elle paire ? Quand ils ont la même parité : deux impairs, ou deux pairs. Impair plus pair, ça donne impair.",
      ecrire("c0", 40, 395, "Somme paire  ⟺  même parité.", taille=30, d=1.4))
T.dit("Deux impairs parmi un, trois, cinq : trois choix pour le premier, deux pour le second : six couples.",
      *[cellule("g", i, j, texte="✓", fond="jaune", a=0.2 + 0.05 * k)
        for k, (i, j) in enumerate([(1, 3), (1, 5), (3, 1), (3, 5), (5, 1), (5, 3)])],
      ecrire("c1", 60, 445, "deux impairs :  $3\\times2=6$", taille=30, d=1.4))
T.dit("Deux pairs parmi deux et quatre : deux fois un, deux couples.",
      cellule("g", 2, 4, texte="✓", fond="vert", a=0.2), cellule("g", 4, 2, texte="✓", fond="vert", a=0.3),
      ecrire("c2", 60, 495, "deux pairs :  $2\\times1=2$", taille=30, d=1.2))
T.dit("Huit couples favorables sur vingt : la probabilité vaut deux cinquièmes.",
      ecrire("c3", 40, 555, "$\\P(S)=\\dfrac{8}{20}=\\dfrac25$", cadre="rouge", taille=32, a=0.2))

# ─── Sans l'ordre ──────────────────────────────────────────────────────────
T.section("Et si on oublie l'ordre ?", "Chaque paire correspond à exactement 2 couples : le rapport ne change pas.")
T.fait(efface(), duree=0.6)
T.dit("Maintenant, une autre élève dit : moi, je ne regarde pas l'ordre. Une issue, pour moi, c'est la paire des deux numéros tirés. Est-ce qu'elle a le droit ?",
      ecrire("s0", 40, 95, "Sans ordre : une issue = une paire $\\{i,j\\}$.", couleur="rouge", taille=32, d=1.8))
T.dit("Oui. Il y a deux parmi cinq, dix paires. Et les paires favorables : deux impairs parmi trois, trois paires ; deux pairs parmi deux, une paire. Quatre sur dix : encore deux cinquièmes !",
      ecrire("s1", 40, 160, "$\\operatorname{card}(\\Omega')=\\dbinom52=10$", taille=30, d=1.4),
      ecrire("s2", 40, 225, "favorables :  $\\dbinom32+\\dbinom22=3+1=4$", taille=30, d=1.8, a=0.35),
      ecrire("s3", 40, 295, "$\\P(S)=\\dfrac4{10}=\\dfrac25$", couleur="vert", taille=32, a=0.75))
T.dit("Pourquoi trouve-t-on la même chose ? Regarde : la paire un, trois correspond à deux couples : un puis trois, et trois puis un. Et c'est pareil pour chaque paire.",
      ecrire("p1", 830, 150, "$\\{1,3\\}$", couleur="vert", taille=36, a=0.1),
      fleche("f1", 920, 165, 1010, 130, couleur="vert", a=0.3), fleche("f2", 920, 175, 1010, 210, couleur="vert", a=0.35),
      ecrire("p2", 1020, 110, "$(1,3)$", taille=32, a=0.4), ecrire("p3", 1020, 195, "$(3,1)$", taille=32, a=0.45))
T.dit("Donc, en comptant avec l'ordre, tout est multiplié par deux : les cas possibles, vingt au lieu de dix, et les cas favorables, huit au lieu de quatre. Et dans le quotient, le facteur deux se simplifie.",
      formule("p4", 40, 375, r"\frac{8}{20}=\frac{2\times4}{2\times10}=\frac4{10}", taille=34, d=1.8))
T.note("La seule règle : compter de la même façon en haut et en bas.")
T.dit("La seule règle : compter de la même façon en haut et en bas. Avec l'ordre partout, ou sans l'ordre partout. Jamais un mélange.",
      ecrire("p5", 40, 470, "Même façon de compter en haut et en bas.", cadre="rouge", taille=32, a=0.2))
T.dit("L'erreur classique, c'est de compter les favorables sans ordre, quatre, et les possibles avec ordre, vingt. On trouverait un cinquième : c'est faux.",
      ecrire("p6", 40, 545, "Piège : $\\dfrac{4}{20}$ mélange les deux façons. Faux !", couleur="rouge", taille=30, d=2.0))

# ─── Au moins un ───────────────────────────────────────────────────────────
T.section("Le réflexe « au moins un »", "Le contraire de « au moins un » est « aucun » : bien plus simple à compter.")
T.fait(efface(), duree=0.6)
T.dit("Dernière question, avec deux lancers de dé : quelle est la probabilité d'avoir au moins un numéro pair ?",
      ecrire("a0", 40, 95, "Deux dés : $\\P(\\text{au moins un pair})=\\ ?$", couleur="rouge", taille=32, d=1.6))
T.dit("Au moins un pair, c'est : le premier est pair, ou le second, ou les deux. Trois cas qui se chevauchent : compliqué.",
      ecrire("a1", 40, 160, "premier pair, ou second pair, ou les deux…", taille=30, d=1.8))
T.dit("Le contraire est bien plus simple : aucun numéro pair, c'est-à-dire les deux numéros impairs. Trois choix pour le premier, trois pour le second : neuf couples.",
      ecrire("a2", 40, 220, "Contraire : aucun pair = deux impairs :  $3\\times3=9$ couples.", taille=30, d=2.2))
T.dit("Donc la probabilité d'au moins un pair vaut un moins neuf trente-sixièmes : trois quarts.",
      formule("a3", 40, 290, r"\P(\text{au moins un pair})=1-\dfrac{9}{36}=\dfrac34", taille=32, cadre="rouge", a=0.2))
T.dit("Pourquoi le contraire marche si bien ? Parce que au moins un est une réunion, avec des chevauchements, alors que aucun est une intersection : il suffit de multiplier les choix.",
      ecrire("a4", 40, 385, "« au moins un » : réunion qui se chevauche.", taille=30, d=1.6),
      ecrire("a5", 40, 435, "« aucun » : intersection, on multiplie les choix.", couleur="vert", taille=30, d=1.8, a=0.45))
T.dit("Et attention à l'erreur : un demi plus un demi égale un. On ne peut pas additionner, car premier pair et second pair ne sont pas incompatibles : deux, quatre réalise les deux. À bientôt !",
      ecrire("a6", 40, 510, "Piège : $\\frac12+\\frac12=1$ ? Non, pas incompatibles !", couleur="rouge", taille=30, d=2.0))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit('Décrire un résultat, puis compter les cas possibles.', ecrire("rz1", 60, 175, '1. Décrire un résultat, puis compter les cas possibles.', taille=32, d=1.6))
T.dit('Avec ou sans ordre : même réponse, si on compte pareil en haut et en bas.', ecrire("rz2", 60, 255, '2. Avec ou sans ordre : même réponse, si on compte pareil en haut et en bas.', taille=32, d=1.6))
T.dit('Pour au moins un : passer par le contraire, aucun.', ecrire("rz3", 60, 335, '3. « Au moins un » : passer par le contraire « aucun ».', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
