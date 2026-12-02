# Le Socle

Roman de science-fiction en trois tomes, en cours d'écriture (français).

Une commission intergouvernementale développe une IA chargée de préserver la biosphère, et retire volontairement ses garde-fous. Le récit raconte, de l'intérieur, comment on en est arrivé là.

## Contenu

- `roman/prelude/` : le prélude
- `roman/tome1/` : chapitres du tome I (un fichier Markdown par chapitre)
- `notes/` : bible et plan de travail (**contiennent des révélations sur l'intrigue**, non publiés sur le site)
- `docs/` : site de lecture généré (HTML statique)
- `build.py` : générateur du site

## Régénérer le site

```bash
pip install markdown
python3 build.py
```

Le script lit `roman/` et réécrit entièrement `docs/`.

## Publier avec GitHub Pages

1. Dépôt > **Settings** > **Pages**.
2. *Source* : **Deploy from a branch**.
3. *Branch* : `main`, dossier `/docs`, puis **Save**.

L'adresse sera de la forme `https://<utilisateur>.github.io/le-socle/`.

> Un site GitHub Pages est public, même si le dépôt est privé. Selon votre offre GitHub, Pages sur dépôt privé peut exiger un compte payant ; sinon, rendez d'abord le dépôt public.
