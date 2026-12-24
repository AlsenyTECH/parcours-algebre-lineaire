# -*- coding: utf-8 -*-
"""Probabilités, partie B : la formule de Bayes, le paradoxe du dépistage (100 000 personnes), C-100 (dé pipé)."""
from tuto import *

T = Tuto("proba-bayes", "Bayes : remonter de l'effet à la cause", lent=True)
TUTO = T

T.section("Un test positif : malade ?", "Test fiable à 99 %, 2 % de faux positifs, 1 malade sur 1 000.")
T.dit("Bonjour ! Un test détecte une maladie. Si le patient est malade, le test est positif dans quatre-vingt-dix-neuf pour cent des cas. S'il est sain, le test se trompe quand même dans deux pour cent des cas. Et une personne sur mille est malade.",
      ecrire("m0", 40, 95, "Malade : test positif à 99 %.", taille=30, d=1.4),
      ecrire("m1", 40, 145, "Sain : test positif à 2 % (faux positif).", taille=30, d=1.6, a=0.4),
      ecrire("m2", 40, 195, "1 personne sur 1 000 est malade.", taille=30, d=1.4, a=0.75))
T.dit("Ton test est positif. À ton avis, quelle est la probabilité que tu sois malade ? Beaucoup répondent : quatre-vingt-dix-neuf pour cent. La vraie réponse est moins de cinq pour cent. Voyons pourquoi.",
      ecrire("m3", 40, 265, "Test positif : $\\P(\\text{malade})=\\ ?$", couleur="rouge", taille=32, d=1.6),
      ecrire("m4", 40, 325, "Intuition : 99 % ?  Réponse : moins de 5 % !", couleur="rouge", taille=30, d=2.0, a=0.6))

T.section("Raisonner avec 100 000 personnes", "Les faux positifs sont plus nombreux que les vrais.")
T.fait(efface(), duree=0.6)
T.dit("Imaginons cent mille personnes. Une sur mille est malade : cent malades, et quatre-vingt-dix-neuf mille neuf cents personnes saines.",
      ecrire("n0", 860, 95, "100 000", couleur="noir", taille=34, a=0.0),
      fleche("f1", 900, 135, 820, 230, couleur="gris", a=0.2), fleche("f2", 980, 135, 1100, 230, couleur="gris", a=0.25),
      ecrire("n1", 770, 245, "100 malades", couleur="rouge", taille=28, a=0.35), ecrire("n2", 1030, 245, "99 900 sains", couleur="vert", taille=28, a=0.45))
T.dit("Parmi les cent malades, quatre-vingt-dix-neuf ont un test positif. Parmi les quatre-vingt-dix-neuf mille neuf cents personnes saines, deux pour cent ont aussi un test positif : cela fait mille neuf cent quatre-vingt-dix-huit personnes !",
      fleche("f3", 820, 285, 820, 370, couleur="gris", a=0.1), fleche("f4", 1100, 285, 1100, 370, couleur="gris", a=0.4),
      ecrire("n3", 770, 385, "99 positifs", couleur="rouge", taille=28, a=0.2), ecrire("n4", 1020, 385, "1 998 positifs", couleur="vert", taille=28, a=0.55))
T.dit("Au total, deux mille quatre-vingt-dix-sept tests positifs. Et parmi eux, seulement quatre-vingt-dix-neuf malades. Quatre-vingt-dix-neuf sur deux mille quatre-vingt-dix-sept : environ quatre virgule sept pour cent.",
      ecrire("n5", 40, 110, "Positifs : $99+1\\,998=2\\,097$", taille=30, d=1.8),
      ecrire("n6", 40, 175, "dont 99 malades :  $\\dfrac{99}{2\\,097}\\approx4{,}7\\,\\%$", couleur="rouge", taille=32, d=2.0, a=0.5))
T.dit("Pourquoi si peu ? Le test est bon, mais les gens sains sont mille fois plus nombreux. Deux pour cent d'une foule énorme, c'est plus que quatre-vingt-dix-neuf pour cent d'un petit groupe. Les faux positifs noient les vrais.",
      ecrire("n7", 40, 270, "Les sains sont 1 000 fois plus nombreux :", taille=28, d=1.6),
      ecrire("n8", 40, 320, "2 % d'une foule > 99 % d'un petit groupe.", couleur="vert", taille=28, d=1.8, a=0.4))

T.section("La formule de Bayes", "P(A∩B) se calcule dans les deux sens.")
T.fait(efface(), duree=0.6)
T.dit("Ce calcul, c'est la formule de Bayes. Elle ne contient aucune idée nouvelle. P de A inter B peut se calculer dans les deux sens : P de A fois P de B sachant A, ou P de B fois P de A sachant B.",
      formule("b0", 40, 110, r"\P(A\cap B)=\P(A)\,\P_A(B)=\P(B)\,\P_B(A)", taille=32, d=2.0))
T.dit("On résout en P de A sachant B : on divise par P de B. Et quand on ne connaît pas P de B, on le calcule par les probabilités totales.",
      formule("b1", 40, 200, r"\P_B(A)=\dfrac{\P(A)\,\P_A(B)}{\P(B)}", taille=36, cadre="rouge", a=0.3),
      formule("b2", 40, 345, r"\P(B)=\P(A)\P_A(B)+\P(\text{non }A)\P_{\text{non }A}(B)", taille=28, d=1.8, a=0.7))
T.dit("Pour le test, on note M : malade, et T : test positif. P de T vaut zéro virgule zéro zéro un fois zéro virgule quatre-vingt-dix-neuf, plus zéro virgule neuf cent quatre-vingt-dix-neuf fois zéro virgule zéro deux. Zéro virgule zéro deux zéro neuf sept.",
      formule("b3", 40, 415, r"\P(T)=0{,}001\times0{,}99+0{,}999\times0{,}02=0{,}02097", taille=28, d=2.2))
T.dit("Et Bayes donne : zéro virgule zéro zéro zéro neuf neuf, divisé par zéro virgule zéro deux zéro neuf sept. Onze sur deux cent trente-trois, environ zéro virgule zéro quarante-sept. Exactement le calcul des cent mille personnes, divisé par cent mille.",
      formule("b4", 40, 480, r"\P_T(M)=\dfrac{0{,}00099}{0{,}02097}=\dfrac{11}{233}\approx0{,}047", taille=30, cadre="rouge", a=0.4))
T.dit("Sur un arbre, la lecture est simple : le chemin qui passe par la cause et arrive à l'effet, divisé par la somme de tous les chemins qui arrivent à l'effet.",
      ecrire("b5", 40, 595, "Arbre : chemin par la cause ÷ tous les chemins vers l'effet.", couleur="vert", taille=26, d=2.0))

T.section("Exercice C-100 : le dé pipé", "Chaque 6 rend « pipé » plus probable.")
T.fait(efface(), duree=0.6)
T.dit("Un lot de dés contient un quart de dés pipés, qui donnent six avec probabilité un demi. Les autres sont équilibrés. On prend un dé au hasard, on le lance : six. Probabilité que le dé soit pipé ?",
      ecrire("d0", 40, 95, "$\\P(P)=\\dfrac14$ ;  $\\P_P(6)=\\dfrac12$ ;  $\\P_{\\text{non }P}(6)=\\dfrac16$.", taille=30, d=2.2))
T.dit("Probabilités totales : un quart fois un demi, plus trois quarts fois un sixième. Un huitième plus un huitième : un quart. Puis Bayes : un huitième sur un quart, un demi.",
      formule("d1", 40, 180, r"\P(S_1)=\dfrac14\times\dfrac12+\dfrac34\times\dfrac16=\dfrac18+\dfrac18=\dfrac14", taille=28, d=2.0),
      formule("d2", 40, 262, r"\P_{S_1}(P)=\dfrac{1/8}{1/4}=\dfrac12", taille=30, cadre="rouge", a=0.6))
T.dit("On relance le même dé : encore six. Une fois le dé choisi, les lancers sont indépendants : sachant pipé, deux six ont probabilité un quart ; sachant équilibré, un trente-sixième. Le même calcul donne trois quarts.",
      formule("d3", 40, 372, r"\P(S_1\cap S_2)=\dfrac14\times\dfrac14+\dfrac34\times\dfrac1{36}=\dfrac1{12}", taille=28, d=2.2),
      formule("d4", 40, 455, r"\P_{S_1\cap S_2}(P)=\dfrac{1/16}{1/12}=\dfrac34", taille=30, cadre="rouge", a=0.6))
T.dit("Un quart, puis un demi, puis trois quarts : chaque six est un indice qui rend la cause pipé plus probable, parce qu'un dé pipé produit plus souvent des six. C'est tout l'esprit de Bayes : mettre à jour une probabilité quand une information arrive. À bientôt !",
      ecrire("d5", 40, 565, "$\\dfrac14\\ \\to\\ \\dfrac12\\ \\to\\ \\dfrac34$ : chaque 6 est un indice.", couleur="vert", taille=32, d=2.0))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Bayes sert à remonter : on connaît la cause et on voit l'effet.", ecrire("rz1", 60, 175, "1. Bayes sert à remonter : on connaît la cause et on voit l'effet.", taille=30, d=1.6))
T.dit('En haut : le chemin qui nous intéresse. En bas : tous les chemins.', ecrire("rz2", 60, 255, '2. En haut : le chemin qui nous intéresse. En bas : tous les chemins.', taille=30, d=1.6))
T.dit('Un indice change la probabilité : on la met à jour.', ecrire("rz3", 60, 335, '3. Un indice change la probabilité : on la met à jour.', taille=30, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
