import re
p=open('page.html').read()
p=p.replace('/*QUESTIONS*/',open('questions.js').read()).replace('/*SERIES*/',open('series.js').read())
open('../index.html','w').write(p); print(len(p))
