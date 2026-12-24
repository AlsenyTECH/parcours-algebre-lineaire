# -*- coding: utf-8 -*-
"""Probabilités, étape 8 : exercice C-97 (signe du discriminant d'un polynôme à coefficients tirés au dé) et son programme Python."""
from tuto import *

T = Tuto("proba-discriminant", "C-97 : le discriminant au hasard", lent=True)
TUTO = T

PROD = [["$a \\backslash c$", "1", "2", "3", "4", "5", "6"]] + [[str(a)] + [str(a * c) for c in range(1, 7)] for a in range(1, 7)]


def cases(cond):
    return [(a, c) for a in range(1, 7) for c in range(1, 7) if cond(a * c)]


# ─── Le modèle ─────────────────────────────────────────────────────────────
T.section("Le modèle", "Ω = [[1,6]]³, 216 issues équiprobables ; tout se joue sur le signe de b² − 4ac.")
T.dit("Bonjour ! Exercice C quatre-vingt-dix-sept. On lance trois fois un dé : on obtient a, b, c. Et on regarde le polynôme a x carré plus b x plus c.",
      ecrire("t0", 40, 95, "C-97 : trois lancers de dé donnent $(a,b,c)$,  $P(x)=ax^2+bx+c$.", couleur="rouge", taille=30, d=2.4))
T.dit("Une issue, c'est le triplet a, b, c : six puissance trois, deux cent seize issues. Le dé n'est pas pipé : probabilité uniforme.",
      ecrire("t1", 40, 155, "$\\Omega=[\\![1,6]\\!]^3$,  $\\operatorname{card}(\\Omega)=6^3=216$, probabilité uniforme.", taille=30, d=2.2))
T.dit("Comme a vaut au moins un, P est vraiment de degré deux. Le nombre de racines dépend du signe du discriminant, delta égale b carré moins quatre a c.",
      ecrire("t2", 40, 215, "$a\\geq1$ : degré 2,  $\\Delta=b^2-4ac$.", taille=30, d=1.6))
T.dit("Deux racines distinctes : delta positif. Une racine double : delta nul. Pas de racine réelle : delta négatif.",
      ecrire("t3", 60, 275, "$A:\\ \\Delta>0\\qquad B:\\ \\Delta=0\\qquad C:\\ \\Delta<0$", taille=30, d=1.8))
T.note("Fixer b, puis compter les couples (a, c) : on découpe selon b.")
T.dit("Comment compter ? L'idée : on fixe b, et on compte les couples a, c qui conviennent. Pourquoi b ? Parce que la condition s'écrit avec b d'un côté, et le produit a c de l'autre.",
      ecrire("t4", 40, 345, "Idée : fixer $b$, puis compter les couples $(a,c)$.", cadre="rouge", taille=30, a=0.2),
      ecrire("t5", 40, 415, "$\\Delta>0\\iff ac<\\dfrac{b^2}4$", taille=32, d=1.4, a=0.6))

# ─── La table des produits ─────────────────────────────────────────────────
T.section("La table des produits ac", "Une table de multiplication suffit pour tout compter.")
T.fait(efface(), duree=0.6)
T.dit("Dressons la table des produits a fois c. C'est une simple table de multiplication, et elle va tout faire pour nous.",
      ecrire("p0", 40, 95, "La table des produits $ac$.", couleur="rouge", taille=34, d=1.2),
      table("g", 800, 110, PROD, taille=28, entete_ligne=True, a=0.2, d=0.9))
T.dit("Racine double d'abord : b carré égale quatre a c. Il faut b pair. Si b vaut deux, a c vaut un : une case.",
      ecrire("q0", 40, 160, "$B$ : $b^2=4ac$, donc $b$ pair.", taille=30, d=1.4),
      cellule("g", 1, 1, fond="vert", a=0.6),
      ecrire("q1", 60, 215, "$b=2$ : $ac=1$ → 1 case", taille=28, d=1.2, a=0.6))
T.dit("Si b vaut quatre, a c vaut quatre : trois cases, un quatre, deux deux, quatre un. Si b vaut six, a c vaut neuf : une case, trois trois.",
      *[cellule("g", a, c, fond="vert", a=0.2 + 0.06 * k) for k, (a, c) in enumerate(cases(lambda p: p == 4))],
      cellule("g", 3, 3, fond="orange", a=0.65),
      ecrire("q2", 60, 260, "$b=4$ : $ac=4$ → 3 cases", taille=28, d=1.2, a=0.1),
      ecrire("q3", 60, 305, "$b=6$ : $ac=9$ → 1 case", taille=28, d=1.2, a=0.6))
T.dit("Cinq triplets en tout. P de B égale cinq sur deux cent seize.",
      ecrire("q4", 40, 365, "$\\P(B)=\\dfrac{5}{216}$", cadre="rouge", taille=32, a=0.2))

# ─── Deux racines distinctes ───────────────────────────────────────────────
T.section("Deux racines distinctes", "Pour chaque b : compter les cases avec ac < b²/4.")
T.fait(efface(garder=["g", "p0"]), duree=0.6)
T.fait(*[cellule("g", a, c, fond="rgba(0,0,0,0)", a=0.0) for a in range(1, 7) for c in range(1, 7)], duree=0.4)
T.dit("Deux racines distinctes : a c strictement inférieur à b carré sur quatre. Si b vaut un ou deux, il faudrait a c inférieur à un : impossible, zéro case.",
      ecrire("r0", 40, 160, "$b=1$ ou $2$ : $ac<1$ impossible → 0", taille=28, d=1.6))
T.dit("b égale trois : a c inférieur à deux virgule vingt-cinq, donc a c au plus deux : trois cases.",
      *[cellule("g", a, c, fond="jaune", a=0.3 + 0.08 * k) for k, (a, c) in enumerate(cases(lambda p: p <= 2))],
      ecrire("r1", 40, 210, "$b=3$ : $ac\\leq2$ → 3", taille=28, d=1.2))
T.dit("b égale quatre : a c inférieur à quatre, donc au plus trois : cinq cases.",
      *[cellule("g", a, c, fond="jaune", a=0.3 + 0.08 * k) for k, (a, c) in enumerate(cases(lambda p: p == 3))],
      ecrire("r2", 40, 260, "$b=4$ : $ac\\leq3$ → 5", taille=28, d=1.2))
T.dit("b égale cinq : a c inférieur à six virgule vingt-cinq, donc au plus six. On compte toutes les cases jaunes : quatorze.",
      *[cellule("g", a, c, fond="jaune", a=0.2 + 0.05 * k) for k, (a, c) in enumerate(cases(lambda p: 4 <= p <= 6))],
      ecrire("r3", 40, 310, "$b=5$ : $ac\\leq6$ → 14", taille=28, d=1.2))
T.dit("b égale six : a c inférieur à neuf, donc au plus huit. Les cases avec huit et moins : seize.",
      *[cellule("g", a, c, fond="orange", a=0.2 + 0.08 * k) for k, (a, c) in enumerate(cases(lambda p: 7 <= p <= 8))],
      ecrire("r4", 40, 360, "$b=6$ : $ac\\leq8$ → 16", taille=28, d=1.2))
T.dit("Total : zéro plus zéro plus trois plus cinq plus quatorze plus seize, trente-huit. P de A égale trente-huit sur deux cent seize, soit dix-neuf sur cent huit.",
      ecrire("r5", 40, 425, "$\\P(A)=\\dfrac{0+0+3+5+14+16}{216}=\\dfrac{38}{216}=\\dfrac{19}{108}$", cadre="rouge", taille=28, a=0.2))
T.note("A, B, C : un système complet. P(C) = 1 − P(A) − P(B).")
T.dit("Et pour C, pas besoin de recompter cent soixante-treize cas ! Delta est soit positif, soit nul, soit négatif : A, B, C forment un système complet. Leurs probabilités ont pour somme un.",
      formule("r6", 40, 520, r"\P(C)=1-\dfrac{38}{216}-\dfrac{5}{216}=\dfrac{173}{216}\approx0{,}80", taille=30, d=2.0, a=0.3))

# ─── Python ────────────────────────────────────────────────────────────────
T.section("Le programme Python", "Trois boucles imbriquées : on parcourt les 216 triplets et on compte.")
T.fait(efface(), duree=0.6)
T.dit("Deuxième question : un programme Python. L'ordinateur, lui, n'a pas besoin d'astuce : il parcourt les deux cent seize triplets, un par un, et compte.",
      ecrire("y0", 40, 95, "Python : parcourir les 216 triplets et compter.", couleur="rouge", taille=32, d=1.8))
CODE = ["nA, nB, nC = 0, 0, 0", "for a in range(1, 7):", "    for b in range(1, 7):", "        for c in range(1, 7):",
        "            delta = b**2 - 4*a*c", "            if delta > 0: nA += 1", "            elif delta == 0: nB += 1",
        "            else: nC += 1", "print(nA/216, nB/216, nC/216)"]
T.dit("On met trois compteurs à zéro. Puis trois boucles imbriquées, une par lancer. Attention : range de un à sept donne un, deux, jusqu'à six. La borne de droite est exclue.",
      *[ecrire("y%d" % (i + 1), 60, 160 + 42 * i, "`" + ligne.replace(" ", "\u00a0") + "`", couleur="noir", taille=26, d=0.8, a=0.05 + 0.08 * i)
        for i, ligne in enumerate(CODE[:4])],
      rect("yr", 175, 197, 170, 42, couleur="orange", a=0.8))
T.dit("Au cœur des boucles, on calcule delta, et on ajoute un au bon compteur selon son signe.",
      *[ecrire("y%d" % (i + 1), 60, 160 + 42 * i, "`" + ligne.replace(" ", "\u00a0") + "`", couleur="noir", taille=26, d=0.8, a=0.1 * (i - 4))
        for i, ligne in enumerate(CODE) if 4 <= i <= 7])
T.dit("À la fin, on divise chaque compteur par deux cent seize. Le programme affiche environ zéro virgule cent soixante-seize, zéro virgule zéro vingt-trois, et zéro virgule huit : exactement nos fractions.",
      ecrire("y9", 60, 160 + 42 * 8, "`" + CODE[8] + "`", couleur="noir", taille=26, d=0.8),
      ecrire("y10", 60, 560, "→ $0{,}176\\qquad0{,}023\\qquad0{,}801$", couleur="vert", taille=30, d=1.4, a=0.5))
T.dit("À retenir : à la main, on découpe selon une variable bien choisie ; et on utilise le système complet pour éviter un calcul. À bientôt !",
      ecrire("y11", 700, 560, "Fixer $b$ ;  système complet pour $C$.", cadre="rouge", taille=28, a=0.2))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("D'abord, traduire la question en calcul : delta positif, nul ou négatif.", ecrire("rz1", 60, 175, '1. Traduire la question en calcul ($\\Delta>0$, $=0$, $<0$).', taille=32, d=1.6))
T.dit('Ensuite, fixer b, puis compter les couples a, c qui conviennent.', ecrire("rz2", 60, 255, '2. Fixer $b$, puis compter les couples $(a,c)$.', taille=32, d=1.6))
T.dit('Le dernier cas : tout le reste (système complet).', ecrire("rz3", 60, 335, '3. Le dernier cas : tout le reste (système complet).', taille=32, d=1.6))
T.dit('Le programme fait le même comptage, case par case.', ecrire("rz4", 60, 415, '4. Le programme fait le même comptage, case par case.', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
