# -*- coding: utf-8 -*-
"""Probabilités, étape 3 : traduire avec des événements briques (C-92) et reconnaître un système complet."""
from tuto import *

T = Tuto("proba-pile-face", "Lancers répétés : événements briques et systèmes complets", lent=True)
TUTO = T

# ─── Les briques ───────────────────────────────────────────────────────────
T.section("Les événements briques", "On ne liste plus les issues : on assemble des événements « le i-ème lancer donne pile ».")
T.dit("Bonjour ! On lance une pièce n fois. Avec dix lancers, il y a déjà mille vingt-quatre issues : impossible de les lister. Alors on change de méthode.",
      ecrire("t0", 40, 95, "$n$ lancers d'une pièce : $2^n$ issues ($2^{10}=1\\,024$).", couleur="rouge", taille=34, d=2.0))
T.dit("On se donne des événements briques : P i, le i-ème lancer donne pile, et F i, le i-ème lancer donne face. Et on construit tout le reste avec intersection, réunion et contraire.",
      ecrire("t1", 40, 160, "$P_i$ : « le $i$-ème lancer donne pile »,   $F_i=\\overline{P_i}$.", taille=30, d=2.2))
T.dit("Une issue, c'est une suite de piles et de faces. Par exemple, avec cinq lancers : face, face, pile, face, pile.",
      table("s0", 820, 150, [["rang", "1", "2", "3", "4", "5"], ["lancer", "F", "F", "P", "F", "P"]], taille=34, d=1.0))
T.dit("Cette issue réalise P trois et P cinq, et elle réalise F un, F deux et F quatre.",
      cellule("s0", 1, 3, fond="jaune", a=0.15), cellule("s0", 1, 5, fond="jaune", a=0.3),
      cellule("s0", 1, 1, fond="bleu", a=0.6), cellule("s0", 1, 2, fond="bleu", a=0.65), cellule("s0", 1, 4, fond="bleu", a=0.7))

# ─── Pour tout / il existe ─────────────────────────────────────────────────
T.section("Pour tout, il existe", "« Pour tout i » : intersection.  « Il existe i » : réunion.")
T.fait(efface(), duree=0.6)
T.dit("Premier événement : on n'obtient que des piles. Autrement dit, pour tout i, le i-ème lancer donne pile.",
      ecrire("a0", 40, 95, "$A$ : « que des piles » = pour tout $i$, $P_i$.", couleur="rouge", taille=32, d=1.8))
T.dit("Pourquoi une intersection ? Parce qu'il faut P un, et P deux, et P trois, jusqu'à P n : tous en même temps. Et le et, c'est l'intersection.",
      ecrire("a1", 60, 160, "$P_1$ et $P_2$ et … et $P_n$", taille=30, d=1.6),
      formule("a2", 60, 215, r"\displaystyle A=\bigcap_{i=1}^nP_i", taille=32, cadre="rouge", a=0.6))
T.dit("Deuxième : on obtient au moins un pile. Il existe un rang i où l'on a pile : P un, ou P deux, ou… ou P n. Le ou, c'est la réunion.",
      ecrire("c0", 40, 310, "$C$ : « au moins un pile » = il existe $i$, $P_i$.", couleur="rouge", taille=32, d=1.8),
      formule("c1", 60, 370, r"\displaystyle C=\bigcup_{i=1}^nP_i", taille=32, cadre="rouge", a=0.6))
T.note("Pour tout ↔ ∩ (un long « et »),  il existe ↔ ∪ (un long « ou »).")
T.dit("Retiens : pour tout, c'est un long et, donc une intersection. Il existe, c'est un long ou, donc une réunion.",
      ecrire("c2", 40, 470, "pour tout → $\\bigcap$      il existe → $\\bigcup$", couleur="vert", taille=34, d=1.6))

# ─── Exactement un pile ────────────────────────────────────────────────────
T.section("Exactement un pile", "Il existe un rang de pile, et tous les autres sont des faces.")
T.fait(efface(), duree=0.6)
T.dit("Maintenant, exactement un pile. Erreur classique : écrire la réunion des P i. Mais ça, c'est au moins un pile : pile, pile, face le réalise aussi.",
      ecrire("b0", 40, 95, "$B$ : « exactement un pile ».", couleur="rouge", taille=34, d=1.2),
      ecrire("b1", 40, 155, "$\\bigcup P_i$ ?  Non : c'est « au moins un ».", couleur="rouge", taille=30, d=1.6, a=0.35),
      ecrire("s1", 830, 150, "P P F", taille=44, a=0.6))
T.dit("Il faut dire que les autres lancers sont des faces. Fixons d'abord le rang du pile, disons i. Alors on veut P i, et F j pour tous les autres rangs j.",
      efface(["s1"]),
      ecrire("b2", 60, 220, "rang $i$ fixé :   $P_i\\cap\\displaystyle\\bigcap_{j\\neq i}F_j$", taille=30, d=2.0))
T.dit("Avec trois lancers, ça donne trois issues : pile au rang un, pile au rang deux, ou pile au rang trois.",
      ecrire("s2", 830, 150, "P F F", taille=44, a=0.1), ecrire("s3", 830, 215, "F P F", taille=44, a=0.35),
      ecrire("s4", 830, 280, "F F P", taille=44, a=0.6))
T.dit("Le rang du pile peut être n'importe lequel : il existe i. Donc on fait la réunion sur i.",
      formule("b3", 40, 300, r"\displaystyle B=\bigcup_{i=1}^n\Big(P_i\cap\bigcap_{j\neq i}F_j\Big)", taille=32, cadre="rouge", d=1.4, a=0.3))
T.note("La méthode : fixer le rang, écrire l'événement, puis réunir sur les rangs.")
T.dit("La méthode à retenir : on fixe le rang, on écrit ce qui se passe à ce rang et aux autres, puis on réunit sur tous les rangs possibles.",
      ecrire("b4", 40, 420, "Fixer le rang, écrire, puis réunir sur les rangs.", couleur="vert", taille=30, d=1.8))

# ─── Premier pile au 3e lancer ─────────────────────────────────────────────
T.section("Le premier pile au 3e lancer", "Les lancers avant sont des faces ; après, peu importe.")
T.fait(efface(), duree=0.6)
T.dit("Événement E : le premier pile arrive au troisième lancer. Erreur fréquente : écrire juste P trois. Mais pile, face, pile réalise P trois, et son premier pile est au rang un !",
      ecrire("e0", 40, 95, "$E$ : « premier pile au 3e lancer ».", couleur="rouge", taille=34, d=1.4),
      ecrire("e1", 40, 155, "$P_3$ seul ?  Non.", couleur="rouge", taille=30, d=1.0, a=0.3),
      ecrire("s5", 830, 150, "P F P …", taille=44, a=0.6))
T.dit("Premier pile au rang trois, ça veut dire : face au rang un, face au rang deux, pile au rang trois. Et après, peu importe.",
      efface(["s5"]),
      ecrire("s6", 830, 150, "F F P ? ?", taille=44, a=0.2),
      formule("e2", 60, 220, r"E=F_1\cap F_2\cap P_3", taille=32, cadre="rouge", a=0.5))
T.dit("Pourquoi ne rien écrire pour les lancers suivants ? Parce que l'événement n'impose rien sur eux. Ne rien écrire, c'est accepter toutes les possibilités.",
      ecrire("e3", 40, 300, "Après le rang 3 : rien d'imposé, donc rien à écrire.", couleur="vert", taille=30, d=2.0))

# ─── Système complet ───────────────────────────────────────────────────────
T.section("Système complet d'événements", "Deux à deux incompatibles, et leur réunion est Ω : exactement un est réalisé.")
T.fait(efface(), duree=0.6)
T.dit("Pour finir, les systèmes complets. Prends les événements : premier pile au rang un, au rang deux, et ainsi de suite jusqu'au rang n, et enfin : jamais de pile.",
      ecrire("k0", 40, 95, "$E_k$ : « premier pile au rang $k$ »,   $N$ : « jamais de pile ».", couleur="rouge", taille=30, d=2.4))
T.dit("Quelle que soit l'issue, exactement un de ces événements est réalisé. Regarde : pour face, pile, pile, c'est E deux. Pour face, face, face, c'est N.",
      ecrire("s7", 830, 170, "F P P  → $E_2$", taille=36, a=0.3), ecrire("s8", 830, 235, "F F F  → $N$", taille=36, a=0.6))
T.dit("C'est la définition d'un système complet. Deux conditions. Un : ils sont deux à deux incompatibles, car le premier pile ne peut pas arriver à deux rangs différents.",
      ecrire("k1", 60, 165, "① deux à deux incompatibles", taille=30, d=1.4),
      ecrire("k1b", 90, 210, "(le premier pile n'a qu'un rang)", couleur="gris", taille=26, a=0.6))
T.dit("Deux : leur réunion est oméga. Soit il y a au moins un pile, et alors il y a un premier rang ; soit il n'y en a aucun, et c'est N.",
      ecrire("k2", 60, 265, "② leur réunion est $\\Omega$", taille=30, d=1.2),
      ecrire("k2b", 90, 310, "(un premier pile, ou aucun pile)", couleur="gris", taille=26, a=0.6))
T.dit("Pourquoi c'est utile ? Un système complet, c'est une étude de cas bien faite : on découpe tout l'univers en morceaux qui ne se chevauchent pas. On s'en servira pour calculer des probabilités en additionnant.",
      ecrire("k3", 40, 380, "Système complet = étude de cas sans oubli ni doublon.", cadre="rouge", taille=30, a=0.3))
T.pause("« Au moins un pile » et « au moins un face » forment-ils un système complet ?", secondes=8)
T.dit("Correction : non ! Pile puis face réalise les deux : ils ne sont pas incompatibles. Il faut toujours vérifier les deux conditions.",
      ecrire("k4", 40, 460, "Non : P F réalise les deux, ils ne sont pas incompatibles.", couleur="vert", taille=30, d=2.0))
T.dit("À retenir : pour tout donne une intersection, il existe donne une réunion, et un système complet, c'est exactement un événement réalisé à chaque fois. À bientôt !",
      ecrire("k5", 40, 530, "pour tout → $\\cap$ ;  il existe → $\\cup$ ;  système complet : exactement un.", couleur="rouge", taille=28, d=2.4))

# ─── En résumé (version simple) ──────────────────────────────────────────
T.section("En résumé", "Ce qu'il faut retenir de cette vidéo.")
T.fait(efface(), duree=0.6)
T.dit("Récapitulons. Voici ce qu'il faut retenir.", ecrire("rz0", 40, 95, "Ce qu'il faut retenir", couleur="rouge", taille=38, d=1.0))
T.dit("Pour tous les lancers : c'est une intersection.", ecrire("rz1", 60, 175, '1. « pour tous les lancers » : $\\cap$.', taille=32, d=1.6))
T.dit("Pour au moins un lancer : c'est une réunion.", ecrire("rz2", 60, 255, '2. « pour au moins un lancer » : $\\cup$.', taille=32, d=1.6))
T.dit('« exactement un » : dire aussi que les autres sont des faces.', ecrire("rz3", 60, 335, '3. « exactement un » : dire aussi que les autres sont des faces.', taille=32, d=1.6))
T.dit('Système complet : à chaque fois, un seul événement est réalisé.', ecrire("rz4", 60, 415, '4. Système complet : à chaque fois, un seul événement est réalisé.', taille=32, d=1.6))
T.dit("Revois la vidéo autant de fois que tu veux, puis refais l'exercice seul, sans regarder. À bientôt !")
