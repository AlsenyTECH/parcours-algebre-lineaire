# Insère les figures vidéo dans probabilites.html : python3 outils/video/integrer.py proba-cartes ...
import subprocess, sys
import os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..') + '/'
def dur(n):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',R+'videos/'+n+'.mp4'],capture_output=True,text=True).stdout)
    return '%d min %02d'%(int(d)//60,int(d)%60)
def fig(n,titre):
    return ('<figure class="video"><video controls preload="metadata" playsinline src="videos/%s.mp4"><track kind="subtitles" srclang="fr" label="Français" src="videos/%s.vtt"></video>'
            '<figcaption><span class="tag">Vidéo</span> %s <span class="dur">%s</span></figcaption><p class="hint">Sur téléphone : passe la vidéo en plein écran et tourne l\'écran.</p></figure>')%(n,n,titre,dur(n))
V={
 'proba-regles':('<h3>Les démonstrations, une par une</h3>','after','Démonstrations : les règles de calcul des probabilités (V-2) et le crible C-93'),
 'proba-uniforme':('<div class="copie"><p class="lab">Sur la copie : démonstration de V-5','before','Construire une probabilité, la probabilité uniforme (V-5) et l\'exercice C-94'),
 'proba-cartes':(None,None,'Correction de C-95 : full, brelan, deux paires, as et figures'),
 'proba-roi-de-coeur':(None,None,'Correction de C-96 : quatre as et le piège du roi de cœur'),
 'proba-discriminant':(None,None,'Correction de C-97 : compter selon le signe du discriminant, puis le programme Python'),
 'proba-denombrer':('<div class="prof"><p class="lab">Pourquoi ces formules ?</p>','before','D\'où viennent les formules de dénombrement : listes, arrangements, combinaisons'),
 'proba-traduire':('<div class="prof"><p class="lab">Pourquoi « et » donne une intersection</p>','before','Traduire une phrase en ensembles : l\'exercice C-90 et les lois de De Morgan'),
 'proba-pile-face':('Teste toujours les deux conditions.</p></div>','after','Lancers répétés : événements briques (C-92) et systèmes complets'),
 'proba-urne':('<div class="copie"><p class="lab">Sur la copie : l\'exemple du cours (cheveux et yeux)','before','Compter avec ou sans ordre (l\'urne sans remise) et le réflexe « au moins un »'),
 'proba-conditionnelle':('<div class="prof"><p class="lab">Pourquoi ce quotient ?</p>','before','Probabilité de A sachant B : d\'où vient le quotient, et pourquoi P_B est une probabilité (V-6)'),
 'proba-arbres':('<div class="prof"><p class="lab">Pourquoi enchaîner les conditionnements ?</p>','before','Probabilités composées et arbres : l\'urne sans remise, la démonstration de V-7 et l\'urne qui se remplit'),
 'proba-totales':('<div class="prof"><p class="lab">Pourquoi ça marche</p>','before','Probabilités totales : le concours, la démonstration de V-8 et l\'exercice C-98'),
 'proba-bayes':('<div class="prof"><p class="lab">Pourquoi cette formule et pas une nouvelle idée</p>','before','Bayes : le paradoxe du dépistage avec 100 000 personnes, puis le dé pipé de C-100'),
 'proba-independance':('<div class="prof"><p class="lab">Pourquoi un produit ?</p>','before','Indépendance : pas incompatibilité, les familles d\'enfants, deux à deux contre mutuellement'),
}
p=R+'probabilites.html'; s=open(p).read()
for n in sys.argv[1:]:
    ancre,ou,titre=V[n]
    if 'videos/%s.mp4'%n in s: continue
    if ancre is None:
        # au début de la correction de l'exercice (C-95 ou C-96)
        ex={'proba-cartes':'Exercice C-95','proba-roi-de-coeur':'Exercice C-96','proba-discriminant':'Exercice C-97'}[n]
        i=s.index(ex); j=s.index('<summary>Voir la correction</summary>',i)+len('<summary>Voir la correction</summary>')
        s=s[:j]+fig(n,titre)+s[j:]
    else:
        assert s.count(ancre)==1,ancre
        s=s.replace(ancre, ancre+fig(n,titre) if ou=='after' else fig(n,titre)+ancre)
open(p,'w').write(s)
print(s.count('<figure class="video">'))
