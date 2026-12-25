import json,re,math
from fractions import Fraction as F
from collections import defaultdict
import sympy as sp
D=json.load(open('/tmp/tir.json'))
def pl(s):
    s=s.replace('\u202f','').replace('$','').replace('−','-').replace('×','*').replace('÷','/').replace('*x*','x').replace('*a*','a').replace('*y*','y').replace('*n*','n').replace('*b*','b').replace('*d*','d')
    s=re.sub(r'\^\{([^}]*)\}',r'**(\1)',s); s=re.sub(r'(\d),(\d)',r'\1.\2',s)
    s=re.sub(r'\{([^{}/]*)/([^{}/]*)\}',r'((\1)/(\2))',s); return s
def ev(e):
    e=re.sub(r'(\d+\.?\d*)',lambda m:"F('%s')"%m[1],e.strip()); e=e.replace('π','')
    return eval(re.sub(r'\*\*\((-?)F\(\'(\d+)\'\)\)',r'**(\1\2)',e),{'F':F})
def sy(e):
    e=re.sub(r'(\d)([a-z(])',r'\1*\2',e.strip()); e=re.sub(r'([a-z])\(',r'\1*(',e); e=re.sub(r'\)\(',')*(',e); return sp.nsimplify(sp.sympify(e,rational=True))
num=lambda s:[F(x) for x in re.findall(r'-?\d+\.?\d*',s)]
pos=lambda s:[F(x) for x in re.findall(r'\d+\.?\d*',s)]
aff=lambda q:q.split(' : ',1)[1]
def txt(f): return [(float(x),float(y),t) for x,y,t in re.findall(r'<text x="([\d.-]+)" y="([\d.-]+)"[^>]*>([^<]*)</text>',f)]
def irr(a):
    m=re.fullmatch(r'-?\(\((\d+)\)/\((\d+)\)\)',a); return (not m) or math.gcd(int(m[1]),int(m[2]))==1 and m[2]!='1'
def alleq(a,v):  # toutes les ecritures de la reponse valent v
    return all(ev(p)==v for p in a.split('=') )
def lines(f,c): return [tuple(map(float,m)) for m in re.findall(r'<line x1="([\d.-]+)" y1="([\d.-]+)" x2="([\d.-]+)" y2="([\d.-]+)" class="%s"/>'%c,f)]
def crosses(f):
    L=lines(f,'k'); return [((L[i][0]+L[i][2])/2,(L[i][1]+L[i][3])/2) for i in range(0,len(L),2)]
def V(d):
    i,q,a,f=d['id'],pl(d['q']),pl(d['a']),d['f']; A=num(a); N=pos(q)
    if i in('tabletrou','trou','fquot'):
        g,r=aff(q).replace('Complete ','').split('='); v=ev(a); return ev(g.replace('…','(%s)'%('F(%d,%d)'%(v.numerator,v.denominator)) if False else '§').replace('§','(%d/%d)'%(v.numerator,v.denominator)))==ev(r)
    if i in('proddec','dix','decadd','prio','paren','relsum','reldec','relprod','relquot','relprio','priorel','carrediff','fadd5','fadd'): 
        return alleq(a,ev(aff(q))) and (i not in('fadd5','fadd') or irr(a.split('=')[-1].strip()))
    if i in('frac3','fmul'): return ev(a)==ev(aff(q)) and irr(a.strip())
    if i=='euclid': return N[0]==N[1]*A[0]+A[1] and A[1]<N[1]
    if i=='div2510': return A==[n for n in N[1:] if n%N[0]==0] and len(A)>0
    if i=='fdec': return ev(re.search(r'\(\(.*\)\)',q)[0])==ev(a)
    if i=='fegale': g=re.findall(r'\(\((.*?)\)/\((.*?)\)\)',q); return F(int(g[0][0]),int(g[0][1]))==F(int(A[0]),int(g[1][1]))
    if i=='fent':
        v=ev(re.search(r'\(\(.*?\)\)',q)[0]); e,r=a.split(' + '); return ev(a)==v and 0<ev(r)<1
    if i=='fcomp': x=re.search(r'(\(\(.*?\)\)) et (\(\(.*?\)\))',q); s=re.search('[<>]',a)[0]; l,r=a.split(s); return ev(l)==ev(x[1]) and ev(r)==ev(x[2]) and (ev(l)<ev(r))==(s=='<') and ev(l)!=ev(r)
    if i=='relcomp': x=re.search(r'Compare (\S+) et (\S+)\.',q); s=re.search('[<>]',a)[0]; l,r=a.split(s); return F(l.strip())==F(x[1]) and F(r.strip())==F(x[2]) and (F(l.strip())<F(r.strip()))==(s=='<') and F(x[1])!=F(x[2])
    if i=='fde': m=re.search(r'(\(\(.*?\)\)) de (\d+)',q); return ev(m[1])*int(m[2])==A[0]
    if i in('pdix','pct'): return N[0]*N[1]/100==A[0]
    if i=='formes': return A[0]/100==N[0] and A[2]==A[0]
    if i in('unites','convaire'):
        U={'m²':1,'dm²':F(1,100),'cm²':F(1,10**4),'mm²':F(1,10**6),'m³':1000,'dm³':1,'L':1,'cL':F(1,100),'cm³':F(1,1000),'km':1000,'m':1,'t':1000,'kg':1}
        m=re.search(r'([\d.]+) (\S+) = … (\S+)',q) or re.search(r'([\d.]+) (\S+) en (\S+?)\.$',q); r=re.fullmatch(r'([\d.]+) (\S+)',a); return F(m[1])*U[m[2]]==F(r[1])*U[r[2]] and r[2]==m[3]
    if i=='recette': return (N[1]/N[0]*N[2] if 'personnes' in q else N[1]/N[0]*N[2])==A[0]
    if i=='reduire': return sp.expand(sy(aff(q))-sy(a))==0
    if i in('dev','redpar'): return sp.expand(sy(aff(q))-sy(a))==0 and '(' not in a and len(sp.Add.make_args(sy(a)))==len(re.findall(r'[+-]',a.strip()[1:]))+1
    if i in('fact','factid'):
        if sp.expand(sy(aff(q))-sy(a))!=0: return False
        return sp.factor_list(sy(aff(q)))[1]!=[] and all(math.gcd(*[int(abs(c)) for c in sp.Poly(sy(p)).all_coeffs()])==1 for p in re.findall(r'\(([^()]*)\)',a))
    if i in('subst','exprx'): m=re.search(r'Calcule[r]? (.*) pour x = (-?\d+)\.',q); return sy(m[1]).subs(sp.Symbol('x'),int(m[2]))==int(A[0])
    if i=='equ': l,r=aff(q).split('='); return sp.solve(sy(l)-sy(r))==[int(A[0])]
    if i=='phrase':
        n=sp.Symbol('n'); T={'le double de n':2*n,'le triple de n':3*n,'la moitié de n':n/2,'le carré de n':n**2,'l’entier qui suit n':n+1,'l’entier qui précède n':n-1,'le double de l’entier qui suit n':2*(n+1)}; return sp.expand(T[aff(q)[:-1]]-sy(a))==0
    if i=='motifs':
        r=re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"',f); n=N[0]; c=len(set(r)); 
        k=(c-3)/6; return c==len(r) and k in(2,3,4) and A[0]==k*n+1
    if i=='angle3': v=[int(t[:-1]) for _,_,t in txt(f) if t.endswith('°')]; return len(v)==2 and 180-sum(v)==A[0]>0
    if i=='supp': v=[int(t[:-1]) for _,_,t in txt(f) if t.endswith('°')]; return 180-v[0]==A[0]>0
    if i=='codage':
        p=[tuple(map(float,x.split(','))) for x in re.search(r'points="([^"]*)" class="t"',f)[1].split()]; t=[z[2] for z in txt(f)]; L=[math.dist(p[1],p[2]),math.dist(p[0],p[2]),math.dist(p[0],p[1])]; r=set()
        for k in range(3):
            o=[L[j] for j in range(3) if j!=k]
            if abs(o[0]-o[1])<.7: r.add('isocèle en '+t[k])
            if abs(L[k]**2-o[0]**2-o[1]**2)<1: r.add('rectangle en '+t[k])
        if len([x for x in r if 'iso' in x])==3: return a=='équilatéral'
        return a==(r.copy().pop() if len(r)==1 else 'rectangle et isocèle en '+list(r)[0][-1])
    if i=='airetri': v=[int(t.split()[0]) for _,_,t in txt(f)]; return v[0]*v[1]==2*A[0]
    if i=='pyth':
        T=txt(f); v=[int(t.split()[0]) for _,_,t in T if 'cm' in t]; n=re.search(r'(\w{3}) est rectangle en (\w)',q); s=re.search(r'Calcule[r]? (\w\w)\.',q)[1]; x=int(A[0]); return n[1][0]==n[2] and ((v[0]**2+v[1]**2==x*x and n[2] not in s) if n[2] not in s else sorted(v)[1]**2-sorted(v)[0]**2==x*x)
    if i in('fabs','abs3'):
        (x,_),=crosses(f); T=[(X,float(t.replace(',','.').replace('−','-'))) for X,_,t in txt(f) if t!='M']; (x0,v0),(x1,v1)=T[0],T[-1]; return abs(v0+(x-x0)/(x1-x0)*(v1-v0)-float(ev(a)))<.002
    if i=='coord':
        (x,y),=crosses(f); m=re.fullmatch(r'\w\((-?\d+) ; (-?\d+)\)',a); return round((x-10)/24-5)==int(m[1]) and round(4-(y-10)/24)==int(m[2])
    if i=='graph':
        p=[tuple(map(float,x.split(','))) for x in re.search(r'polyline points="([^"]*)" class="b"',f)[1].split()]; P=[((x-40)/52,(140-y)/2) for x,y in p]
        return dict(P)[float(N[0])]==A[0] if 'Quelle distance' in q else [h for h,v in P if v==N[0]]==[A[0]]
    if i=='trans':
        P={t:(x-13,y+10) for x,y,t in txt(f)}; m=re.search(r'point (\w) par .* transforme (\w) en (\w)',q); r=a[-1]; return all(abs(P[r][k]-P[m[1]][k]-P[m[3]][k]+P[m[2]][k])<.1 for k in(0,1))
    if i=='transfo':
        O=(90,90); po=[(c,[tuple(map(float,x.split(','))) for x in p.split()]) for p,c in re.findall(r'<polygon points="([^"]*)" class="(\w+)"/>',f)]; S=[p for c,p in po if c=='gg'][0]
        T=(lambda x,y:(180-x,y)) if 'axe' in q else (lambda x,y:(180-x,180-y)) if 'symétrie de centre' in q else (lambda x,y:(90-(y-90),90+(x-90))); I=[T(*p) for p in S]
        ok=[p for c,p in po if c=='g' and all(math.dist(u,v)<.2 for u,v in zip(p,I))]; 
        if len(ok)!=1: return False
        g=[sum(z[k] for z in ok[0])/len(ok[0]) for k in(0,1)]; lab=[(x,y,t) for x,y,t in txt(f) if t in'123']; return min(lab,key=lambda z:math.dist(z[:2],g))[2]==a[-1]
    if i=='fsimpl': return ev(a)==ev(re.search(r'\(\(.*?\)\)',q)[0]) and irr(a.strip())
    if i=='carre': return A[0]==N[0]**2 if 'Calcule' in q else A[0]**2==N[0]
    if i=='cote': return A[0]**2==N[0]
    if i in('sci',): v=ev(re.search(r'de ([\d.]+)\.$',q)[1]); m=a.split('*')[0]; return ev(a)==v and 1<=F(m.strip())<10
    if i=='p10': return ev(aff(q) if ' : ' in q else re.search(r'décimale de (.*)\.$',q)[1])==ev(a)
    if i=='divis':
        if '■' in q: m=re.search(r'que (\d)■(\d) soit divisible par (\d)',q); return A==[x for x in range(10) if int(m[1]+str(x)+m[2])%int(m[3])==0]
        return N[0]%A[0]==0 and A[0] not in(1,N[0])
    if i=='ranger': g=sorted(ev(x) for x in aff(q).split(' ; ')); return [ev(x) for x in a.split('<')]==g and len(set(g))==4
    if i=='prog':
        x=num(q)[0]; r=[int(z) for z in re.findall(r'(?:ajoute|par) (\d+)',q)]; return A[0]==((x+r[0])*r[1] if 'On ajoute' in q else x*r[0]+r[1])
    if i=='moyenne': n=pos(aff(q)); return sum(n)/len(n)==A[0] and all(0<=z<=20 for z in n)
    if i=='mediane': n=sorted(pos(aff(q))); return n[len(n)//2]==A[0] and len(n)%2==1
    if i=='freq': return N[1]/N[0]*100==A[0]
    if i=='pctreste': return N[0]*(100-N[1])/100==A[0] and A[0].denominator==1
    if i=='evol': return A[0]==N[0]*(1+(1 if 'augmente' in q else -1)*N[1]/100)
    if i=='prop4':
        c=re.findall(r'<td>(.*?)</td>',f); z=[A[0] if t=='?' else F(t.replace(',','.').replace('\u202f','')) for t in c]; return z[0]*z[3]==z[1]*z[2] and c.count('?')==1
    if i=='proba': k=N[0] if 'soit rouge' in q else N[1]; return alleq(a,k/sum(N[:3]))
    if i=='probac': return ev(a)==1-ev(re.search(r'jeu est (.*?)\. Q',q)[1])
    if i=='circ': al=[int(t[:-1]) for _,_,t in txt(f) if t.endswith('°')][0]; return N[0]*al/360==A[0]
    if i=='vitesse':
        t=q.split(' en ')[1].split('. ')[0]; h=re.search(r'(\d+) h',t); m=re.search(r'(\d+) min',t); return N[0]/(F(int(h[1]) if h else 0)+F(int(m[1]) if m else 0,60))==A[0]
    if i=='duree': return (A[0]*60+A[1]==N[0] and A[1]<60) if len(A)==2 else N[0]*60==A[0]
    if i=='volpave': return N[0]*N[1]*N[2]/1000==A[0]
    if i=='cyl': return (N[0]**2*N[1] if 'cylindre' in q else N[0]*N[1])==A[0] and ('π' in a)==('cylindre' in q)
    if i=='percercle': return (2 if 'rayon' in q else 1)*N[0]==A[0] and 'π cm' in a
    if i=='airedisque': return N[0]**2==A[0] and 'π cm²' in a
    if i=='airek': return N[0]*N[1]**(3 if 'volume' in q else 2)==A[0] and a[-1]==('³' if 'volume' in q else '²')
    if i=='scratch':
        n={'tri':3,'car':4,'pen':5,'hex':6,'oct':8}[re.search(r'tracer une? (\w{3})',q)[1]]; w=[t for _,_,t in re.findall(r'<text x="([\d.]+)" y="([\d.]+)"[^>]*class="nr">([^<]*)</text>',f)]
        z=[A[0] if t=='?' else F(t) for t in w]; return z[0]==n and z[2]*z[0]==360 and w.count('?')==1
    raise KeyError(i)
bad=defaultdict(list);ok=defaultdict(int);dist=defaultdict(set)
def checkm(d):  # toutes les egalites numeriques de la methode
    for s in re.findall(r'\$([^$]*)\$',d['m']):
        if '=' in s and not re.search(r'[A-Zxanyb]|°',s.replace('*',' ')) :
            try:
                e=[ev(x) for x in pl(s).split('=')]
                if len(set(e))>1: return False
            except Exception: pass
    return True
for d in D:
    k=d['id']+'/'+d['n'];dist[k].add(d['q']+d['f'])
    try: r=V(d) and checkm(d) and 'NaN' not in d['q']+d['a']+d['f']+d['m'] and 'undefined' not in str(d)
    except Exception as e: r=False;d['e']=repr(e)
    if r: ok[k]+=1
    else: bad[k].append(d)
print('ok',sum(ok.values()),'ecarts',sum(map(len,bad.values())))
for k,v in bad.items(): print(k,len(v),{x:v[0].get(x) for x in('q','a','m','e')})
print('peu varies',{k:len(v) for k,v in dist.items() if len(v)<25})
