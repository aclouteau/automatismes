import base64
F=[('Figtree','figtree-latin-400-normal',400,'normal'),('Figtree','figtree-latin-600-normal',600,'normal'),('Figtree','figtree-latin-700-normal',700,'normal'),
 ('Stix','stix-two-text-latin-400-normal',400,'normal'),('Stix','stix-two-text-latin-400-italic',400,'italic'),('Stix','stix-two-text-latin-600-normal',600,'normal')]
P=''.join("@font-face{font-family:%s;font-weight:%d;font-style:%s;src:url(data:font/woff2;base64,%s) format('woff2')}\n"%(n,w,st,base64.b64encode(open('polices/'+f+'.woff2','rb').read()).decode()) for n,f,w,st in F)
p=open('page.html').read()
p=p.replace('/*POLICES*/',P).replace('/*QUESTIONS*/',open('questions.js').read()).replace('/*SERIES*/',open('series.js').read())
open('../index.html','w').write(p); print(len(p))
