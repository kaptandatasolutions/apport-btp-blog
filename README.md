# Le blog Apport BTP

Blog statique (Jekyll, thème Beautiful Jekyll) consacré à **l'IA dans le BTP** :
appels d'offres et marchés publics, mémoire technique, chiffrage, apport d'affaires
et suivi des prospects. Son but : faire connaître [Apport BTP](https://www.apport-btp.fr)
et lui amener des visiteurs depuis Google.

Même base que le blog [Kaptan Data Solutions](https://kaptandatasolutions.github.io),
habillée aux couleurs de la charte Apport BTP.

## Ce qui est en place pour le référencement

- Une **page par rubrique** (`/marches-publics/`, `/apport-affaires/`, `/ia-btp/`) qui sert de page pilier et relie ses articles.
- Pour chaque article : titre et description dédiés (`seo-title`, `description`), URL courte en mots-clés, image de partage 1200×630, fil d'Ariane, encadré « L'essentiel », FAQ, articles liés.
- **Données structurées** schema.org : `WebSite` et `Organization` sur l'accueil, `BlogPosting`, `BreadcrumbList` et `FAQPage` sur les articles (`_includes/seo-jsonld.html`).
- Balises `canonical`, Open Graph et Twitter, `lang="fr"`, plan du site `sitemap.xml` (jekyll-sitemap), flux `feed.xml`, `robots.txt`.
- Liens vers apport-btp.fr marqués `utm_source=blog` (`_includes/lien.html`) pour mesurer le trafic envoyé par le blog.
- Polices de la charte auto-hébergées, aucun traceur ni cookie : pas de bandeau de consentement nécessaire.

## Écrire un article

1. Créer `_posts/AAAA-MM-JJ-mots-cles-de-l-url.md` (le nom du fichier donne l'URL).
2. Front matter :

   ```yaml
   ---
   title: "Titre complet de l'article"
   seo-title: "Titre court pour Google (60 caractères max)"
   date: 2027-01-15 09:00:00 +0100
   description: "Résumé de 150 caractères environ, affiché sous le lien dans Google."
   subtitle: "Chapeau affiché sous le titre."
   rubrique: marches-publics   # ou apport-affaires, ia-btp
   tags: [Appels d'offres, Marchés publics]
   thumbnail-img: /assets/img/articles/mots-cles-de-l-url.png
   resume: |
     - Point clé 1
     - Point clé 2
   faq:
     - q: "Question ?"
       r: "Réponse."
   ---
   ```

3. Générer la couverture : `python3 outils/couvertures/generer.py` (Google Chrome requis).
4. Lien vers un autre article : `[texte]({% post_url 2026-12-21-nom-du-fichier %})`.
5. Lien vers apport-btp.fr : `[texte]({% include lien.html p='/appels-offres' %})`.

Règle éditoriale : ne rien affirmer du produit Apport BTP qui ne figure pas sur ses pages publiques, et rien d'inventé (chiffres, textes de loi) — voir `CLAUDE.md`.

## Lancer le site en local

```bash
make serve     # Ruby 3.x requis — http://localhost:4000/apport-btp.github.io/
make docker    # sans Ruby, avec Docker
```

## Mise en ligne

Chaque poussée sur `main` déclenche `.github/workflows/ci.yml`, qui construit le site
et le publie sur GitHub Pages (réglage du dépôt : *Settings → Pages → Source : GitHub Actions*).

Adresse actuelle : <https://kaptandatasolutions.github.io/apport-btp.github.io/>

Pour un meilleur référencement, brancher un sous-domaine du site principal
(ex. `blog.apport-btp.fr`) :

1. chez l'hébergeur DNS, un enregistrement `CNAME blog → kaptandatasolutions.github.io` ;
2. dans GitHub, *Settings → Pages → Custom domain* : `blog.apport-btp.fr` ;
3. dans `_config.yml` : `url: "https://blog.apport-btp.fr"` et `baseurl: ""`.

Puis déclarer le blog dans Google Search Console, coller le code de vérification dans
`_config.yml` (`google-site-verification`) et soumettre `sitemap.xml`.
