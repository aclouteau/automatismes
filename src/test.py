from playwright.sync_api import sync_playwright
U='file:///home/claude/gh/automatismes/index.html'
J="""()=>{const H=innerHeight,o=[];document.querySelectorAll('.case').forEach(c=>{const b=c.querySelector('.cor'),r=c.querySelector('.rep'),s=b.querySelector('svg,table'),f=parseFloat(c.style.fontSize);
const bad=[];if(b.scrollHeight>b.clientHeight+1||b.scrollWidth>b.clientWidth+1)bad.push('deborde');if(vu&&r.firstChild.offsetHeight>r.clientHeight+1)bad.push('reponse');if(f<H*.027)bad.push('petit '+(f/H).toFixed(3));if(s&&!vu&&s.getBoundingClientRect().height<H*.14)bad.push('fig '+Math.round(s.getBoundingClientRect().height));
if(/undefined|NaN|\\$|\\*/.test(c.textContent))bad.push('texte');if(bad.length)o.push(Q[c.dataset.i].id+':'+bad)});if(document.documentElement.scrollWidth>innerWidth||document.querySelector('.bar').scrollWidth>innerWidth)o.push('BARRE');return o}"""
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,vh in((1366,640),(1920,950),(1280,720),(1024,768)):
        pg=b.new_context(viewport={'width':vw,'height':vh}).new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e))); pg.goto(U)
        bad={};n=0
        W=pg.evaluate("Object.keys(SERIES)")
        for l in W:
            for niv in('5e','4e','3e'):
                if not pg.evaluate('([l,n])=>!!SERIES[l][n]',[l,niv]): continue
                for k in([3] if niv=='3e' else range(5)):
                  for v in((0,1,2,3) if niv=='3e' else (0,1)):
                    for ch in(('0'*8,'12345678','55555555') if niv=='3e' else('00000','13579','2468a')):
                        r=pg.evaluate("""([niv,l,k,v,ch])=>{adr='#'+niv+'/'+plus(l,k)+'/'+v+'/'+ch;route();const T=%s;const a=T();vu=true;$('.gr').classList.add('vu');ajuste();const c=T();return[...a,...c.map(x=>'R '+x)]}"""%J,[niv,l,k,v,ch]);n+=1
                        for x in r: bad[x]=bad.get(x,0)+1
        print(vw,vh,n,'series',er[:2],dict(sorted(bad.items(),key=lambda t:-t[1])[:12]))
    # dates
    for d in('2026-12-24','2027-01-04','2027-01-09','2027-01-15','2027-02-20','2027-03-02','2027-04-20','2027-07-20'):
        pg=b.new_page(); pg.clock.set_fixed_time(d+'T10:00:00'); pg.goto(U); print(d,pg.inner_text('h1'),'|',pg.locator('.niv .carte button').count(),'niveaux')
    for d in('2026-12-28','2027-01-04','2027-01-06','2027-01-15','2027-01-16','2027-01-19'):
        for n in('5e','4e'):
            pg=b.new_page(); pg.clock.set_fixed_time(d+'T10:00:00'); pg.goto(U); pg.click(f'.niv [data-n="{n}"] button'); print('ouvert le',d,'->',pg.inner_text('.tit'))
    # parcours
    c=b.new_context(viewport={'width':1366,'height':700}); pg=c.new_page(); pg.clock.install(time='2027-01-12T10:00:00'); pg.goto(U)
    pg.click('.niv [data-n="4e"] button'); t=lambda q=pg:q.locator('.en').all_inner_texts(); a=t(); print(pg.url[-22:],a)
    pg.click('[data-a=autre]'); x=t(); print('autres nombres differents:',sum(i!=j for i,j in zip(a,x)),pg.inner_text('.tit'))
    pg.click('[data-j="3"]'); y=t(); pg.click('[data-j="1"]'); print('retour identique:',t()==a,'autre jour different:',sum(i!=j for i,j in zip(a,y)))
    p2=b.new_page(); p2.goto(pg.url); print('autre ordinateur identique:',t(p2)==a)
    S=set()
    for i in range(13): pg.click('[data-c="0"]'); S.add(pg.locator('.en').first.inner_text())
    print('changer: ',len(S),'versions ; les autres inchangees',t()[1:]==a[1:])
    pg.click('[data-a=tps]'); pg.clock.run_for(61000); print('depart ok');print('minuteur',pg.inner_text('.tps')); pg.click('.tps'); pg.clock.run_for(5000); print('pause',pg.inner_text('.tps')); pg.click('.tps'); pg.clock.run_for(125000); print('fin',pg.inner_text('.tps'))
    q=b.new_context(viewport={'width':1366,'height':700}).new_page(); q.goto(U)
    for l in W[:6]:
        for niv in('5e','4e'): print(l,niv,q.evaluate("([n,l])=>[0,1,2,3,4].map(k=>{adr='#'+n+'/'+plus(l,k)+'/0/00000';route();return mmss(tps)})+'  brut lundi '+Math.round(Q.reduce((t,x)=>t+TEMPS[x.id],0)*1.15)",[niv,l]))
    print('sans temps',q.evaluate("[...new Set(['5e','4e'].flatMap(n=>[...RESERVE[n],...Object.values(SERIES).flatMap(s=>s[n]||[])]))].filter(i=>!TEMPS[i])"))
    q.evaluate("adr='#4e/2027-01-25/0/00000';route()"); T=lambda:q.inner_text('.tps'); a=T(); q.click('[data-t="30"]'); c1=T(); q.click('[data-t="-30"]'); q.click('[data-c="2"]'); print('+30',a,c1,'apres changement',T()); q.click('.tps'); q.click('[data-t="30"]'); print('en marche',T())
    q.click('[data-j="4"]'); print('jour change en marche',T()); q.click('[data-a=acc]'); q.click('.sem button:last-child'); q.click('.niv [data-n="3e"] button'); print(q.inner_text('.tit')); print('3e',T()); q.click('[data-t="-30"]'); q.click('[data-p="1"]'); print('3e apres -30 et 1 a 4',T())
    pg.locator('.case').nth(1).click(position={'x':100,'y':100}); pg.keyboard.press('Enter'); print('zoom',pg.inner_text('.ga'),'|',pg.inner_text('.mm')); pg.keyboard.press('ArrowRight'); print(pg.inner_text('#zoom .tit')); pg.keyboard.press('Escape'); print('ferme',pg.locator('#zoom').is_hidden())
    pg.go_back(); print('retour navigateur accueil',pg.locator('#accueil').is_visible())
