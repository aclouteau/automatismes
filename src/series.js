/* Contenu semaine par semaine. NE JAMAIS modifier une semaine passée : l'historique est recalculé à partir d'ici. */
const LUNDIS=['2027-01-04','2027-01-11','2027-01-18','2027-01-25','2027-02-01','2027-02-08',
 '2027-03-01','2027-03-08','2027-03-15','2027-03-22','2027-03-29','2027-04-05',
 '2027-04-26','2027-05-03','2027-05-10','2027-05-17','2027-05-24','2027-05-31','2027-06-07','2027-06-14','2027-06-21','2027-06-28'];
const PERIODES=[['Janvier et février',0,6],['Mars et avril',6,12],['Avril à juillet',12,22]];
const SERIES={
'2027-01-04':{'5e':['tabletrou','fdec','angle3','prio','reduire'],'4e':['relsum','relprod','fsimpl','carre','moyenne']},
'2027-01-11':{'5e':['proddec','fdec','angle3','subst','reduire'],'4e':['relsum','relprod','fadd','carre','freq'],'3e':['frac3','pctreste','equ','proba','duree','airetri','divis','reldec']},
'2027-01-18':{'5e':['proddec','fde','unites','subst','reduire'],'4e':['relsum','relprio','fadd','carrediff','freq'],'3e':['sci','mediane','dev','transfo','evol','volpave','cote','prop4']},
'2027-01-25':{'5e':['pdix','fde','unites','subst','airetri'],'4e':['prop4','relprio','fadd','carrediff','pct'],'3e':['ranger','fde','factid','angle3','vitesse','moyenne','coord','prog']},
'2027-02-01':{'5e':['pdix','fegale','euclid','subst','airetri'],'4e':['prop4','relquot','fadd','carrediff','pct'],'3e':['p10','redpar','pctreste','circ','percercle','formes','pyth','equ']},
'2027-02-08':{'5e':['recette','fegale','euclid','paren','airetri'],'4e':['prop4','relquot','fde','exprx','pct'],'3e':['priorel','fact','scratch','freq','graph','airek','abs3','frac3']},
/* les 3e commencent le 14 janvier : leur 6e série tombe à la rentrée de mars */
'2027-03-01':{'3e':['fmul','exprx','probac','trans','convaire','phrase','cyl','evol']}};
/* Questions de remplacement (bouton « Changer cette question ») */
const RESERVE={'5e':['decadd','trou','fcomp','fabs','dix','supp','fent','codage','motifs','formes','relcomp','div2510','fadd5','fquot'],
'4e':['mediane','reduire','angle3','duree','pdix','formes','pyth','carre','subst','fsimpl','decadd'],
'3e':['fsimpl','relprod','airedisque','carrediff','mediane','fde','pct','dev','p10','duree','supp']};
/* Temps de recherche estimé, en secondes, par type de question (5e et 4e). À ajuster après essai en classe. */
const TEMPS={tabletrou:10,fdec:15,angle3:30,prio:20,reduire:25,proddec:20,subst:35,fde:25,unites:20,pdix:15,airetri:30,fegale:20,euclid:40,recette:40,paren:25,
decadd:20,trou:25,fcomp:15,fabs:30,dix:15,supp:25,fent:35,codage:15,motifs:50,formes:20,relcomp:15,div2510:15,fadd5:20,fquot:15,
relsum:20,relprod:15,fsimpl:35,carre:15,moyenne:50,fadd:55,freq:40,relprio:35,carrediff:35,prop4:45,pct:35,relquot:15,exprx:45,mediane:35,duree:35,pyth:60};
/* du lundi au vendredi : on va plus vite quand on connaît la série */
const RYTHME=[1.15,1.15,1,.9,.9];
