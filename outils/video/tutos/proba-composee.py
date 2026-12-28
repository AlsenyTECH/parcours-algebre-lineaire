# -*- coding: utf-8 -*-
"""Probabilités, partie C : la loi de u(X) ; X², on regroupe les antécédents ; aX + b, rien à regrouper ; une variable qui ne dépend pas que de X."""
from tuto import *

T = Tuto("proba-composee", "La loi de X² ou de 2X + 3 : transformer, puis regrouper", lent=True)
TUTO = T

T.section("Ce qu'est u(X)", "On applique une fonction u au nombre donné par X.")
T.dit("Bonjour ! Quand on a une variable aléatoire X, on peut fabriquer d'autres variables à partir d'elle : X plus un, X au carré, deux X plus trois. On applique une fonction u au nombre donné par X.",
      ecrire("t0", 40, 95, "$u(X)$ : on applique $u$ au résultat de $X$.", couleur="rouge", taille=30, d=1.8),
      ecrire("t1", 40, 155, "Exemples : $X+1$, $X^2$, $2X+3$.", taille=30, d=1.6, a=0.6))
T.dit("Question : si on connaît la loi de X, comment trouver la loi de u de X, sans revenir aux issues ?",
      ecrire("t2", 40, 225, "Loi de $X$ connue $\\Rightarrow$ loi de $u(X)$ ?", taille=30, d=1.6))

T.section("Exemple : la loi de X²", "On transforme les valeurs, puis on regroupe celles qui se rejoignent.")
T.fait(efface(), duree=0.6)
T.dit("Prenons X qui vaut moins deux, moins un, zéro, un ou deux, chaque valeur avec la probabilité un cinquième. Cherchons la loi de Y égale X au carré.",
      ecrire("x0", 40, 95, "$X\\in\\{-2,-1,0,1,2\\}$, chacune $\\dfrac15$.  $Y=X^2$ ?", taille=30, d=2.0),
      *[ecrire(f"v{k}", 830 + 85 * (k + 2), 170, f"${k}$", taille=32, a=0.3 + 0.05 * (k + 2)) for k in range(-2, 3)])
T.dit("Première étape : on transforme chaque valeur. Moins deux au carré, quatre. Moins un donne un. Zéro donne zéro. Un donne un. Deux donne quatre.",
      ecrire("x1", 40, 175, "On transforme : $(-2)^2=4$, $(-1)^2=1$, $0^2=0$...", taille=28, d=2.0),
      ecrire("w0", 1000, 450, "$0$", couleur="vert", taille=34, a=0.2), ecrire("w1", 1085, 450, "$1$", couleur="vert", taille=34, a=0.2), ecrire("w4", 1170, 450, "$4$", couleur="vert", taille=34, a=0.2),
      fleche("f-2", 840, 205, 1170, 435, couleur="orange", a=0.3), fleche("f-1", 925, 205, 1085, 435, couleur="bleu", a=0.4),
      fleche("f0", 1010, 205, 1005, 435, couleur="gris", a=0.5), fleche("f1", 1095, 205, 1090, 435, couleur="bleu", a=0.6),
      fleche("f2", 1180, 205, 1178, 435, couleur="orange", a=0.7))
T.dit("Les valeurs de Y sont donc zéro, un et quatre. Cinq valeurs au départ, trois à l'arrivée : certaines se sont rejointes.",
      ecrire("x2", 40, 240, "$Y(\\Omega)=\\{0,1,4\\}$", couleur="vert", taille=32, d=1.4))
T.dit("Deuxième étape : on regroupe. Un vient de moins un et de un : on additionne, deux cinquièmes. Quatre vient de moins deux et de deux : deux cinquièmes. Zéro vient de zéro seul : un cinquième.",
      ecrire("x3", 40, 310, "$\\P(Y=1)=\\P(X=-1)+\\P(X=1)=\\dfrac25$", taille=28, d=2.0),
      ecrire("x4", 40, 380, "$\\P(Y=4)=\\P(X=-2)+\\P(X=2)=\\dfrac25$", taille=28, d=2.0, a=0.4),
      ecrire("x5", 40, 450, "$\\P(Y=0)=\\P(X=0)=\\dfrac15$", taille=28, d=1.6, a=0.75))
T.dit("Contrôle : un cinquième plus deux cinquièmes plus deux cinquièmes, ça fait un.",
      ecrire("x6", 40, 520, "$\\dfrac15+\\dfrac25+\\dfrac25=1$", couleur="vert", taille=30, d=1.4))

T.section("Pourquoi on additionne", "(Y = y) est la réunion des (X = x) pour les x qui donnent y.")
T.fait(efface(), duree=0.6)
T.dit("Pourquoi additionner ? Y vaut un exactement quand X vaut moins un ou un. Le paquet Y égale un, c'est donc la réunion des paquets X égale moins un et X égale un. Ils ne se chevauchent pas : on additionne.",
      ecrire("w5", 40, 95, "$(Y=1)=(X=-1)\\cup(X=1)$", taille=32, d=1.8))
T.note("P(u(X) = y) = somme des P(X = x) pour les x tels que u(x) = y.")
T.dit("En général, pour chaque valeur y, on cherche tous les x qui donnent y, et on additionne leurs probabilités.",
      formule("w6", 40, 180, r"\P\big(u(X)=y\big)=\sum_{u(x)=y}\P(X=x)", taille=32, cadre="rouge", a=0.3))
T.dit("Le seul piège : oublier un antécédent. Avec un carré, pense toujours au nombre négatif : moins un au carré fait aussi un.",
      ecrire("w7", 40, 300, "Piège : oublier $-1$ quand on cherche $X^2=1$.", couleur="rouge", taille=28, d=2.0))

T.section("Le cas 2X + 3 : rien à regrouper", "aX + b avec a ≠ 0 : mêmes probabilités, valeurs transformées.")
T.fait(efface(), duree=0.6)
T.dit("Autre exemple : le gain X d'un jeu vaut moins quatre, moins un ou deux, avec les probabilités un quart, un demi, un quart. Le joueur double son gain puis reçoit trois euros : Y égale deux X plus trois.",
      table("A", 60, 110, [["$x$", "$-4$", "$-1$", "$2$"], ["$\\P(X=x)$", "$\\dfrac14$", "$\\dfrac12$", "$\\dfrac14$"]], taille=30, a=0.3))
T.dit("On transforme : moins quatre donne moins cinq, moins un donne un, deux donne sept. Trois valeurs différentes : aucune ne se rejoint, donc rien à regrouper. On garde les mêmes probabilités.",
      table("B", 60, 270, [["$2x+3$", "$-5$", "$1$", "$7$"], ["$\\P$", "$\\dfrac14$", "$\\dfrac12$", "$\\dfrac14$"]], taille=30, a=0.4))
T.dit("C'est toujours comme ça avec a X plus b, quand a n'est pas nul : deux valeurs différentes restent différentes. La loi est la même, seule la ligne des valeurs change.",
      ecrire("b0", 40, 440, "$aX+b$, $a\\neq0$ : mêmes probabilités, valeurs transformées.", couleur="vert", taille=26, d=2.4, cadre="vert"))

T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Pour la loi de u de X : on transforme chaque valeur.", ecrire("rz1", 60, 175, "1. On transforme chaque valeur de $X$ par $u$.", taille=30, d=1.6))
T.dit("Puis on regroupe celles qui se rejoignent, en additionnant.", ecrire("rz2", 60, 255, "2. On regroupe celles qui se rejoignent : on additionne.", taille=30, d=1.6))
T.dit("Ne pas oublier d'antécédent, comme moins un pour X au carré.", ecrire("rz3", 60, 335, "3. N'oublie aucun antécédent ($-1$ et $1$ pour $X^2$).", taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
