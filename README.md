# Le Socle

Roman de science-fiction en trois tomes, en cours d'écriture (français).

Une commission intergouvernementale développe une IA chargée de préserver la biosphère, et retire volontairement ses garde-fous. Le récit raconte, de l'intérieur, comment on en est arrivé là.

## Contenu

- `roman/prelude/` : le prélude
- `roman/tome1/` : chapitres du tome I (un fichier Markdown par chapitre)
- `notes/` : bible et plan de travail (**contiennent des révélations sur l'intrigue** ; le dépôt étant public, ils sont lisibles, mais ils ne figurent pas dans le site)
- `index.html` et `lire/` : site de lecture généré (HTML statique), servi par GitHub Pages
- `build.py` : générateur du site

## Régénérer le site

```bash
pip install markdown
python3 build.py
```

Le script lit `roman/` et réécrit `index.html` et le dossier `lire/`.

## Publier avec GitHub Pages

Réglage actuel : **Settings > Pages > Deploy from a branch**, branche `main`, dossier `/ (root)`.

L'adresse est de la forme `https://<utilisateur>.github.io/le-socle/`.
