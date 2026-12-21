# CLAUDE.md — blog Apport BTP

Blog Jekyll (Beautiful Jekyll) en français, publié sur GitHub Pages. Objectif :
amener des visiteurs sur https://www.apport-btp.fr et le faire monter dans Google.
Mode d'emploi complet (front matter, couvertures, liens, mise en ligne) : `README.md`.

## Règles éditoriales (impératives)

- **Rien d'inventé.** Aucun chiffre, statistique, seuil réglementaire, article de loi ou
  témoignage sans source sûre. Un seuil qui change souvent (seuils des marchés publics) :
  renvoyer vers la source officielle plutôt que l'écrire.
- **Le produit Apport BTP** : n'affirmer que ce qui figure sur ses pages publiques
  (`/appels-offres`, `/tarifs`, `/tarifs/appels-offres`, `/questions`, `/apporteur`,
  `/entreprise`) ou dans `~/sellbird/skills/product_knowledge.md`. Pas de prix chiffré.
  Toujours rappeler que le dossier produit est un projet à relire, que la décision, le
  prix, la signature et le dépôt restent à l'entreprise, et que la plateforme n'est ni un
  conseil juridique ni une signature qualifiée.
- **Ton** : vouvoiement, phrases courtes, vocabulaire du métier, pas d'emoji, pas de point
  d'exclamation. Français correct, accents compris.
- Articles juridiques : terminer par la mention « information générale, pas un conseil
  juridique ».

## Technique

- Rubriques déclarées dans `_config.yml` (`rubriques`) ; chaque article a `rubrique:`.
- Liens vers apport-btp.fr : toujours via `{% include lien.html p='/chemin' %}` (ajoute les
  paramètres utm). Liens internes : `{% post_url ... %}` (vérifiés au build).
- Données structurées : `_includes/seo-jsonld.html`. Balises meta : `_includes/head.html`.
- Couvertures : `python3 outils/couvertures/generer.py`.
- Vérifier le build avant de pousser : `make docker` ou
  `docker run --rm -v "$PWD":/site -w /site ruby:3.3 bash -c "bundle install && bundle exec jekyll build"`.
