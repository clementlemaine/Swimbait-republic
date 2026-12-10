# Swimbait Republic — nouveau site

## Le projet

Refonte de **https://www.swimbaitrepublic.com** (marque espagnole de swimbaits : leurres Glideway, accessoires, canne, casquette). Site actuel : PHP/Bootstrap, en anglais, une page d'accueil avec 4 vignettes de catégories, sans mise en avant des produits.
Clément mène ce projet **seul**.

Objectif de la refonte : donner une vraie personnalité (registre « République » militaire / carnet de terrain), un vrai parcours au scroll, une page par produit, plus visuel.

## V2 — boutique mobile (demande du client, 2026-12-07)

**Interlocutrice depuis le 2026-12-09 : Xin**, co-fondatrice / associée de Roberto (Roberto s'occupe d'autre chose). Elle écrit en anglais sur Instagram.
**Retour de Xin (2026-12-10)** sur les 3 premiers prototypes : direction « un peu différente » de ce qu'elle veut → **plus minimal, clean et premium** (pas plus de détails). D'où la **série minimal** générée par `shop_min.py` + `css/min.css` : dossiers `m1/` Blanco (blanc, une colonne), `m2/` Arena (sable + olive, photo de pêche en tête, grille 2 colonnes), `m3/` Noche (noir, liste). Pas de dessins, pas de thème, pas d'écran d'ouverture, pas de pages catégorie : l'accueil montre les 7 produits rangés par rubrique (raccourcis en haut). Logo texte foncé : `img/brand/logo-dark.png`. Jugée « moche, pas premium » par Clément → gardée sur `prototipos-minimal.html`.
**Série PREMIUM (2026-12-10, actuelle)** : `shop_premium.py` + `css/premium.css`, dossiers `p1/` **Plata** (plaques d'argent brossé, dessins « gravés » en blanc, bordures métalliques), `p2/` **Cristal / Glass** (liquid glass façon iOS sur fond GRIS ANTHRACITE avec halos gris flous — le fond pastel multicolore a été refusé par Clément le 2026-12-10 ; texte blanc, dessins en verre blanc), `p3/` **Negro** (noir précision esprit Leica/Porsche Design, dessins argent, chiffres en mono, point rouge). **AUCUNE photo de produit** (demande de Clément : la couleur des leurres/queues casse le premium) : leurs dessins `cat-*-white.webp` servent de masque CSS teinté selon la finition ; coloris = pastilles rondes. **Page la plus courte possible** : accueil = 4 rubriques sur un écran → rubrique (liste) → fiche (dessin, prix, pastilles, specs, « Detalles » replié) → panier. Retours de Clément (2026-12-10, soir) appliqués : titres dans la police de Cristal (SF / Inter gras) sur les 3 ; Negro plus contrasté (bords visibles) ; les 4 rubriques remplissent l'écran ET le pied de page (ES/EN/FR, réseaux, ©) reste visible sur l'accueil sans défiler (`.is-home .app` = hauteur de l'écran) ; plus de petites capitales espacées (« ça fait IA ») ; capsule autour du logo seulement sur Cristal ; **présentation et prototypes en ANGLAIS** (Xin parle anglais : iframes → `inicio-en.html`), l'espagnol reste disponible. Les masques CSS ne s'affichent pas en ouvrant les fichiers en local (file://), seulement en ligne. `index.html` (lien à envoyer) = ces 3 propositions. Anciens : `prototipos-anteriores.html` (V2 1-3), `prototipos-minimal.html`.
Retour du client (Instagram) : il veut une **webshop pour mobile, « mega simple », 50-100 SKU max**, « muy diferente », « mucho más simple, menos interactivo ». La version ordinateur, ils l'ont déjà. Budget pas encore donné (« aún no sé cómo de posible es que lleguemos a un acuerdo »).
- **Lien à envoyer = racine** : `index.html` = page de présentation avec **3 iPhones côte à côte** (iframes) : prototype 1 (racine, `inicio.html`…) et prototype 2 (dossier `b/`, mêmes pages + `css/shop-b.css` : arrive en clair, rubriques ROUGES avec dessins blancs `cat-*-white.webp` comme la barre rouge de la V1, fond inchangé, détails rouges). Prototype 3 (dossier `c/`, `css/shop-c.css`) = l'ancienne version du prototype 2 (rubriques blanc cassé, dessins rouges `cat-*-red.webp`, détails rouges, arrive en clair), remise à la demande de Clément le 2026-12-08. Sur téléphone : 3 boutons. Paniers / thèmes séparés par prototype.
- Boutique générée par `shop.py` (espagnol seul, sans animation) : `inicio.html` (écran d'ouverture olive + leurs 4 rubriques dessinées), `categoria-*.html` (4), `producto-*.html` (7 produits, 79 références avec les coloris), `carrito.html` (panier gardé dans le navigateur).
- 3 langues (ES par défaut, `-en`, `-fr`) et 2 thèmes (foncé olive par défaut / clair beige `#e6dfcd`) : sélecteurs en bas de chaque page. Dessins en version claire : `img/brand/cat-*-light.webp`.
- Sur ordinateur, le site s'affiche dans un cadre iPhone (Dynamic Island, barre d'état, barre du bas) ; sur téléphone, plein écran.
- Photo principale = Bone Soldier pour les 3 Glideway. TOUTES leurs photos du 126 sont prises un peu de dessus (on voit le dos) : demander au client une photo de profil. À droite du nom : pastilles rondes des coloris (2 teintes calculées sur la vraie photo, fonction `dot` de shop.py).
- **Prix** : inconnus → « — € ». À remplir dans `PRICES` de `shop.py`. **Paiement** : maquette (« Pago a conectar ») ; pistes si suite : Shopify ou Stripe.
- L'ancien prototype (V1 ci-dessous) est généré par `build.py` dans `v1/` → …/Swimbait-republic/v1/

## Charte = celle du site actuel (demande de Clément, 2026-11-19)

Relevée dans leur CSS : fond clair `#f8f8f8` / blanc, vert olive `#3e4939` (en-tête avec leur image camo `img/brand/header.webp`, pied de page, boutons, bandeaux specs), kaki `#c8c8b1` / `#cdd5c6`, rouge `#c10e2f` / `#a51632` en petite touche. Polices : Barlow Condensed, Barlow, Black Ops One (noms produits). Tableaux de specs au format de leurs fiches (en-tête olive, cellules grises). Les dessins de catégories de l'accueil sont les leurs (`img/brand/cat-*.webp`).

Retours de Clément sur la V1 (sombre, très longue) : trop long, couleurs pas les leurs, trop de grosses phrases. V2 : pages environ deux fois plus courtes, titres sobres, plus de bandeaux défilants ni de slogans géants. **À garder absolument** : les animations qui expliquent le leurre (gamme à l'échelle, nage en S au scroll, module de profondeur Lead Stickers, nuancier cliquable, leurre animé en tête de fiche).

## Structure

```
build.py            TOUT le contenu en 3 langues, sous la forme L("anglais", "français", "espagnol") + gabarits.
                    Ne pas éditer les .html à la main : modifier build.py puis  python3 build.py  (33 pages)
Langues             ESPAGNOL PAR DÉFAUT (demande de Clément, 2026-11-19) = index.html, glideway-176.html … ;
                    anglais = index-en.html … ; français = index-fr.html … (fichiers à la racine : Safari bloque les chemins ../ en local)
                    Sélecteur EN / FR / ES dans l'en-tête, qui renvoie vers la même page dans l'autre langue.
Accueil             vidéo (reste en place) + barre des 4 catégories → le panneau « gamme » glisse par-dessus avec un vrai
                    Glideway 176 (Galaxy Mirror, « GLIDEWAY 176 » imprimé) qui traverse → onglets 126/176/236 + bac de
                    profondeur Lead Stickers → carrousel des coloris par modèle → grandes cartes produits → film → revendeurs
glideway-126/176/236   fiche produit (hero, specs, profondeur, film, nuancier cliquable)
css/style.css, js/app.js, img/, media/, tools/prepare_assets.py, _scrape/ (ignoré par git)
```

Abandonné à la demande de Clément (2026-11-19) : la vue du dessus dessinée du leurre (forme pas fidèle). **Ne jamais dessiner le leurre** : uniquement les vraies photos détourées.
Le français et l'espagnol sont des traductions faites par Claude : à faire relire par le client (vocabulaire pêche : flottant lent / coulant lent, flotante lento / hundimiento lento).


## Fiches Glideway (version compacte, 2026-11-19)

Même plan pour 126, 176 et 236 : leurre + **tous ses coloris juste dessous** (cliquer change le leurre) → bande olive avec les chiffres (longueur, poids, coloris…) → caractéristiques + conseil de montage (+ matériel conseillé pour le 126) → **la vidéo du modèle** (126 → glideway-126.mp4, etc.) → petit / grand frère.
Retirés à la demande de Clément : texte de présentation, photos de présentation, module de profondeur (déjà sur l'accueil), nuancier séparé, encart accessoires.
Vues : seulement **Profil** (vraie photo) et **Face** (générée, 176 uniquement). Dessus / dessous / autre côté retirés (« pas identique », « trop large »), gardés dans `_scrape/gen/rejet/`. **Ne plus générer de vues du leurre.** Une vraie photo déposée dans `img/views/<taille>/face.webp` ajoute le bouton Face.

**Retour arrière :** bouton rouge « ← Volver » sur les fiches ; le bouton retour du navigateur ramène aussi au même endroit, avec la même taille choisie. Le rechargement repart en haut.

## Règles

- **Ne rien inventer.** Tous les textes, specs, coloris et revendeurs viennent du site actuel. Seules des fautes d'anglais évidentes ont été corrigées (« it's » → « is », « addind », etc.). Les titres d'accroche (« Pick your poison », « Big baits. Bigger bites. », « Dial in your depth ») sont du ton éditorial, pas des affirmations.
- Distinguer : fait vérifié / hypothèse / proposition.
- Clément n'a pas de background technique : expliquer simplement.
- Avant de pousser : vérifier qu'aucune page n'a d'erreur JS ni d'image manquante.

## À confirmer avec le client

- **Longueur de la Glideway 126** : non indiquée sur leur fiche (affichée « — » dans le comparatif ; le nom suggère 126 mm).
- **Formulaire de contact** : sur leur site il poste vers leur serveur PHP. Ici c'est une maquette (message « à brancher »). Il faudra soit l'envoyer vers leur backend, soit un service type Formspree, avec leur adresse email.
- **Newsletter** : présente sur l'ancien site (lien pied de page), pas reprise faute de backend.
- **Pages légales** : les liens pointent vers celles de l'ancien site.
- **Langues** : site actuel en anglais uniquement (variable `lang` prévue chez eux). FR/ES possibles plus tard.
- **Vente en ligne** : il n'y en a pas sur le site actuel (renvoi vers les revendeurs) — conservé ainsi.

## Mise en ligne

`./maj.sh "message"` met à jour le numéro de version CSS/JS, régénère les pages, commit et push.
Dépôt GitHub : `clementlemaine/Swimbait-republic` (public). Site en ligne (GitHub Pages, branche main) : **https://clementlemaine.github.io/Swimbait-republic/** — se met à jour à chaque push.
