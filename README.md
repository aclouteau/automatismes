# Automatismes

Page à projeter en début de cours (5e, 4e, 3e). Tout tient dans `index.html`, sans installation ni connexion.

- `src/questions.js` : banque de questions (énoncé, réponse, méthode, figure).
- `src/series.js` : contenu de chaque semaine et questions de remplacement.
- `src/page.html` : affichage. `python3 src/build.py` assemble `index.html`.
- `src/gen.js` puis `src/verif.py` : recalcul indépendant des réponses. `src/test.py` : affichage et boutons.

Les nombres dépendent seulement du niveau, de la date et de la question. **Ne pas modifier une semaine passée, ni une question déjà utilisée** : l'historique changerait. Pour corriger une question, en créer une nouvelle version sous un autre nom.
