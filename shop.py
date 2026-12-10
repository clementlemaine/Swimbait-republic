#!/usr/bin/env python3
"""Boutique mobile (V2) — demande du client, 2026-12 : « webshop para mobile mega simple, 50-100 SKU max ».

Génère à la racine, en 3 langues (espagnol par défaut, comme la V1) :
    index.html            page de présentation : les 2 prototypes côte à côte (2 iPhones)
    inicio.html           accueil boutique : écran d'ouverture olive + leurs 4 rubriques dessinées
    b/…                   prototype 2 (mêmes pages, css/shop-b.css : plus de contraste)
    categoria-*.html      une page par rubrique
    producto-*.html       une fiche par produit (coloris, quantité, ajout au panier)
    carrito.html          panier (gardé dans le navigateur)
  anglais = même nom + « -en » (index-en.html…), français = « -fr ».
Thème foncé (olive, par défaut) ou clair (beige) : bouton en bas de page, mémorisé dans le navigateur.

Les données (coloris, caractéristiques, textes) viennent de build.py, donc du site actuel du client.
PRIX : inconnus (aucun prix sur leur site) → « — € ». À remplir dans PRICES quand le client les donne.
PAIEMENT : maquette (« pago a conectar »).

    python3 shop.py
"""
import html
import json
import os
import re

import build as B
from build import L

ROOT = os.path.dirname(os.path.abspath(__file__))
V = B.V
e = html.escape
LANGS = ["es", "en", "fr"]
CUR = {"lang": "es", "var": "a"}


def t(x):
    """Texte dans la langue en cours (x = L(en, fr, es) ou texte fixe)."""
    if isinstance(x, dict) and set(x) == {"en", "fr", "es"}:
        return x[CUR["lang"]]
    return x


def url(slug, lang=None):
    lang = lang or CUR["lang"]
    return f"{slug}.html" if lang == "es" else f"{slug}-{lang}.html"


# ---------------------------------------------------------------- TEXTES DE L'INTERFACE
UI = dict(
    category=L("Category", "Catégorie", "Categoría"),
    proto=L("Prototype · prices to be defined", "Prototype · prix à définir", "Prototipo · precios a definir"),
    price_tbd=L("Price to be defined", "Prix à définir", "Precio a definir"),
    colour=L("Colour", "Coloris", "Color"),
    colours=B.U["colours_n"],
    specs=B.U["specs"],
    add=L("Add to cart", "Ajouter au panier", "Añadir al carrito"),
    cart=L("Cart", "Panier", "Carrito"),
    empty=L("Your cart is empty.", "Votre panier est vide.", "Tu carrito está vacío."),
    see=L("See products", "Voir les produits", "Ver productos"),
    items=L("Items", "Articles", "Artículos"),
    shipping=L("Shipping", "Livraison", "Envío"),
    tbd=L("To be defined", "À définir", "A definir"),
    total=L("Total", "Total", "Total"),
    checkout=L("Checkout", "Commander", "Finalizar compra"),
    pay_t=L("Payment to be connected", "Paiement à connecter", "Pago a conectar"),
    pay_p=L("This is a prototype: payment will be connected in the final version.",
            "Ceci est un prototype : le paiement sera connecté dans la version finale.",
            "Esto es un prototipo: el pago se conectará en la versión final."),
    ok=L("Got it", "Compris", "Entendido"),
    proto_cart=L("Prototype · prices and shipping to be defined", "Prototype · prix et livraison à définir", "Prototipo · precios y envío a definir"),
    back=L("Back", "Retour", "Volver"),
    dark=L("Dark", "Sombre", "Oscuro"),
    light=L("Light", "Clair", "Claro"),
    theme=L("Theme", "Thème", "Tema"),
    lang=L("Language", "Langue", "Idioma"),
    desc=L("Swimbait Republic online shop: Glideway, accessories, rods and apparel.",
           "Boutique en ligne Swimbait Republic : Glideway, accessoires, cannes et textile.",
           "Tienda online de Swimbait Republic: Glideway, accesorios, cañas y ropa."),
    shop=L("Shop", "Boutique", "Tienda"),
)
# textes utilisés par le script (panier, message « ajouté »)
JS_UI = dict(
    added=L("Added", "Ajouté", "Añadido"), see_cart=L("See cart", "Voir le panier", "Ver carrito"),
    remove=L("Remove", "Supprimer", "Eliminar"), less=L("Less", "Moins", "Menos"), more=L("More", "Plus", "Más"),
)

# ---------------------------------------------------------------- PRODUITS
# Prix en euros, par produit (None = pas encore communiqué par le client).
PRICES = {"glideway-126": None, "glideway-176": None, "glideway-236": None,
          "spare-tail": None, "lead-stickers": None, "sneak-attack-711": None, "flat-cap": None}

# Photo principale de chaque modèle : Bone Soldier pour les trois (demande de Clément, 2026-12-08).
# Attention : TOUTES leurs photos du 126 sont prises un peu de dessus (on voit le dos) → demander au client une photo de profil.
HERO = {}


def glide(k):
    g = B.GLIDEWAYS[k]
    hero_id = HERO.get(k, g["hero"])
    hero = next(i for i, (c, _) in enumerate(g["colors"]) if c == hero_id)
    return dict(
        slug=f"glideway-{k}", cat="swimbaits", name=f"Glideway {k}", kicker=g["kicker"],
        img=B.color_img(g["pid"], hero_id), wide=True,
        colors=[(c, n, B.color_img(g["pid"], c)) for c, n in g["colors"]], start=hero,
        desc=[g["lede"]], specs=g["specs"],
    )


PRODUCTS = [glide("126"), glide("176"), glide("236"),
    dict(slug="spare-tail", cat="accesorios", name="Spare Tail", kicker=L("Spare tails", "Queues de rechange", "Colas de repuesto"),
         img=B.color_img("3", B.TAILS[1][0]), wide=False,
         colors=[(c, n, B.color_img("3", c)) for c, n in B.TAILS], start=1,
         desc=[L("One more accessory to customise the look of your Glideway with a special colour touch.",
                 "Un accessoire de plus pour personnaliser le look de votre Glideway avec une touche de couleur.",
                 "Un accesorio más para personalizar el aspecto de tu Glideway con un toque de color."),
               L("Our tails are made of tough silicone: hard to deform and highly resistant to toothy fish.",
                 "Nos queues sont en silicone résistant : difficiles à déformer et très résistantes aux poissons à dents.",
                 "Nuestras colas son de silicona resistente: difíciles de deformar y muy resistentes a los peces con dientes.")],
         specs=[(L("Material", "Matière", "Material"), L("Tough silicone", "Silicone résistant", "Silicona resistente")),
                (B.W_COLOURS, str(len(B.TAILS)))],
         note=L("Tip: remove the tail from the Glideway before storing it back in your tackle box, to avoid any possible deformation.",
                "Conseil : retirez la queue du Glideway avant de le ranger dans votre boîte, pour éviter toute déformation.",
                "Consejo: quita la cola del Glideway antes de guardarlo en la caja para evitar cualquier deformación.")),
    dict(slug="lead-stickers", cat="accesorios", name="Lead Stickers", kicker=L("Tune the buoyancy", "Réglez la flottabilité", "Ajusta la flotabilidad"),
         img="img/photos/lead-stickers-1.webp", wide=False, colors=[],
         desc=[L("Designed to adjust the buoyancy of your Glideway, so you can fish different layers of the water column — or simply compensate for the elements, like low water temperature or heavy wind.",
                 "Conçus pour ajuster la flottabilité de votre Glideway : vous pouvez pêcher différentes couches d'eau, ou compenser les éléments, comme une eau froide ou un vent fort.",
                 "Diseñados para ajustar la flotabilidad de tu Glideway: puedes pescar distintas capas de agua o compensar los elementos, como el agua fría o el viento fuerte."),
               L("Lead Stickers can also be used to fine-tune the weight of any other lure.",
                 "Les Lead Stickers peuvent aussi servir à ajuster le poids de n'importe quel autre leurre.",
                 "Los Lead Stickers también sirven para ajustar el peso de cualquier otro señuelo.")],
         specs=[("Glideway 126", "1 g"), ("Glideway 236", "3.75 g")]),
    dict(slug="sneak-attack-711", cat="canas", name="Sneak Attack 711", kicker=L("Swimbait rod", "Canne swimbait", "Caña de swimbait"),
         img="img/photos/sneak-attack-0.webp", wide=False, colors=[],
         desc=[L("Designed to adapt to multiple scenarios and techniques, with outstanding versatility across a 1 to 3 oz lure range.",
                 "Conçue pour s'adapter à de multiples situations et techniques, avec une polyvalence remarquable sur une plage de leurres de 1 à 3 oz.",
                 "Diseñada para adaptarse a múltiples escenarios y técnicas, con una versatilidad excepcional en un rango de señuelos de 1 a 3 oz."),
               L("Built with a Toray 11,000T carbon blank — extreme lightness, exceptional strength, and a weight-to-power ratio that's hard to match.",
                 "Construite sur un blank carbone Toray 11 000T : extrême légèreté, résistance exceptionnelle et un rapport poids/puissance difficile à égaler.",
                 "Construida con un blank de carbono Toray 11.000T: ligereza extrema, resistencia excepcional y una relación peso/potencia difícil de igualar.")],
         specs=list(B.ROD_SPECS) + [(L("Titanium guides", "Anneaux titane", "Anillas de titanio"), "14")],
         note=L("Designed to perform at 100% with braided line. Not recommended with fluorocarbon as the main line.",
                "Conçue pour donner 100 % de ses performances avec de la tresse. Déconseillée avec du fluorocarbone en corps de ligne.",
                "Diseñada para rendir al 100 % con trenzado. No recomendada con fluorocarbono como línea principal.")),
    dict(slug="flat-cap", cat="ropa", name="Flat Cap", kicker=L("Swimbait Republic cap", "Casquette Swimbait Republic", "Gorra Swimbait Republic"),
         img="img/photos/flat-cap.webp", wide=False, colors=[],
         desc=[L("The Swimbait Republic Flat Cap features an embroidered logo on the central panel and a printed visor. Breathable mesh keeps you cool, and the adjustable snapback includes an anti-rust closure. One size fits most.",
                 "La Flat Cap Swimbait Republic porte un logo brodé sur le panneau central et une visière imprimée. Le filet respirant vous garde au frais, et le snapback réglable a une fermeture antirouille. Taille unique.",
                 "La Flat Cap de Swimbait Republic lleva el logo bordado en el panel central y una visera estampada. La malla transpirable te mantiene fresco y el cierre snapback ajustable es antióxido. Talla única.")],
         specs=[(L("Size", "Taille", "Talla"), L("One size", "Unique", "Única")),
                (L("Closure", "Fermeture", "Cierre"), L("Adjustable snapback, anti-rust", "Snapback réglable, antirouille", "Snapback ajustable, antióxido")),
                (L("Mesh", "Filet", "Malla"), L("Breathable", "Respirant", "Transpirable"))]),
]

# Les 4 rubriques de leur page d'accueil actuelle, avec leurs dessins (img/brand/cat-*.webp).
CATS = [
    ("swimbaits", B.U["swimbaits"], "Glideway 126 · 176 · 236", "img/brand/cat-glideway.webp"),
    ("accesorios", B.U["accessories"], "Spare Tails · Lead Stickers", "img/brand/cat-sinkers.webp"),
    ("canas", B.U["rods"], "Sneak Attack 711", "img/brand/cat-rods.webp"),
    ("ropa", B.U["apparel"], "Flat Cap", "img/brand/cat-apparel.webp"),
]
CAT_OF = {k: (n, sub, img) for k, n, sub, img in CATS}


def price(slug):
    p = PRICES.get(slug)
    return "— €" if p is None else f"{p:.2f} €".replace(".", ",")


def colours_n(n):
    return t(UI["colours"]).format(n=n)


# ---------------------------------------------------------------- GABARIT
CART_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4h2.2l2.1 11.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6.1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9.5" cy="20" r="1.4" fill="currentColor"/><circle cx="17.5" cy="20" r="1.4" fill="currentColor"/></svg>'
BACK_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
MOON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="currentColor"/></svg>'
SUN = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="currentColor"/><path d="M12 2.5v2.4M12 19.1v2.4M2.5 12h2.4M19.1 12h2.4M5.3 5.3l1.7 1.7M17 17l1.7 1.7M5.3 18.7 7 17M17 7l1.7-1.7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>'
# barre d'état de l'iPhone (seulement dans le cadre « téléphone » sur ordinateur)
STATUS = ('<div class="status" aria-hidden="true"><span>9:41</span><span class="status-r">'
          '<svg viewBox="0 0 18 12"><rect x="0" y="8" width="3" height="4" rx="1"/><rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
          '<svg viewBox="0 0 16 12"><path d="M8 11.5 5.6 9a3.4 3.4 0 0 1 4.8 0zM3.3 6.8a6.6 6.6 0 0 1 9.4 0l-1.5 1.5a4.5 4.5 0 0 0-6.4 0zM1 4.5a9.9 9.9 0 0 1 14 0l-1.5 1.5a7.8 7.8 0 0 0-11 0z"/></svg>'
          '<svg viewBox="0 0 27 13"><rect x=".5" y=".5" width="23" height="12" rx="3.5" fill="none" stroke="currentColor" opacity=".45"/><rect x="2.5" y="2.5" width="19" height="8" rx="2"/><path d="M25 4.5v4a2 2 0 0 0 0-4z" opacity=".45"/></svg>'
          '</span></div>')


def settings(slug):
    """Langue + thème : en bas de chaque page."""
    langs = "".join(f'<a href="{url(slug, l)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == CUR["lang"] else ""}>{l.upper()}</a>' for l in LANGS)
    return f"""<div class="prefs">
  <div class="seg" role="group" aria-label="{t(UI['lang'])}">{langs}</div>
  <div class="seg" role="group" aria-label="{t(UI['theme'])}">
    <button type="button" data-theme-set="dark">{MOON}{t(UI['dark'])}</button><button type="button" data-theme-set="light">{SUN}{t(UI['light'])}</button>
  </div>
</div>"""


def page(slug, title, body, back=None, cls="", splash=False):
    lang = CUR["lang"]
    left = f'<a class="top-back" href="{back}" aria-label="{t(UI["back"])}">{BACK_ICON}</a>' if back else ""
    logo = "" if cls == "is-home" else f'<a class="top-logo" href="{url("inicio")}" aria-label="Swimbait Republic"><img src="img/brand/logo.png" alt="Swimbait Republic" width="121" height="30"></a>'
    sp = '<div class="splash" data-splash><img src="img/brand/logo.png" alt="" width="190" height="47"></div>' if splash else ""
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(slug, l)}">' for l in LANGS)
    js = e(json.dumps({k: t(v) for k, v in JS_UI.items()}, ensure_ascii=False))
    sfx = "" if CUR["var"] == "a" else "-" + CUR["var"]
    default_theme = "light" if CUR["var"] in ("b", "c") else ""  # prototypes 2 et 3 : arrivent en clair
    extra_css = f'<link rel="stylesheet" href="css/shop-{CUR["var"]}.css?v={V}">\n' if CUR["var"] != "a" else ""
    return f"""<!doctype html>
<html lang="{lang}" data-variant="{CUR['var']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(t(UI['desc']))}">
<meta name="theme-color" content="#3e4939">
<meta name="robots" content="noindex, nofollow">
{alt}
<link rel="icon" type="image/png" href="img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=Barlow:wght@400;500;600&family=Black+Ops+One&display=swap">
<link rel="stylesheet" href="css/shop.css?v={V}">
{extra_css}<script>(function(d){{if(window.top!==window.self)d.classList.add('in-frame');if('{default_theme}')d.setAttribute('data-theme','{default_theme}');try{{if(sessionStorage.getItem('sr-splash{sfx}'))d.classList.add('no-splash');var m=localStorage.getItem('sr-theme{sfx}')||'{default_theme}';if(m)d.setAttribute('data-theme',m)}}catch(e){{}}}})(document.documentElement)</script>
</head>
<body class="{cls}" data-store="{sfx}" data-ui="{js}" data-cart-url="{url('carrito')}">
<div class="phone">
<div class="island" aria-hidden="true"></div>
{STATUS}
<div class="app">
{sp}
<header class="top">
  {left}
  {logo}
  <a class="top-cart" href="{url('carrito')}" aria-label="{t(UI['cart'])}">{CART_ICON}<span class="badge" data-count hidden>0</span></a>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  {settings(slug)}
  <p class="foot-social">{"".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u, _ in B.SOCIAL[:3])}</p>
  <p class="foot-c">© Swimbait Republic</p>
</footer>
<div class="toast" role="status" aria-live="polite" hidden></div>
</div>
<div class="home-ind" aria-hidden="true"></div>
</div>
<script src="js/shop.js?v={V}"></script>
</body>
</html>
"""


def meta(p):
    """Petite ligne sous le nom : longueur · poids · coloris (Glideway), sinon l'accroche."""
    if p["cat"] == "swimbaits":
        d = {id(a): b for a, b in p["specs"]}
        bits = [d.get(id(B.W_LENGTH)), d.get(id(B.W_WEIGHT)), colours_n(len(p["colors"]))]
        return " · ".join(t(b) for b in bits if b)
    return colours_n(len(p["colors"])) if p["colors"] else t(p["kicker"])


_DOTS = {}


def dot(src):
    """Les 2 teintes principales du leurre (photo réelle) → pastille ronde coupée en deux."""
    if src not in _DOTS:
        from PIL import Image
        im = Image.open(os.path.join(ROOT, src)).convert("RGBA")
        im.thumbnail((160, 160))
        px = [p[:3] for p in im.getdata() if p[3] > 200]
        q = Image.new("RGB", (len(px), 1)); q.putdata(px)
        pal = q.quantize(colors=4, method=Image.Quantize.MEDIANCUT)
        counts = sorted(pal.getcolors(), reverse=True)
        palette = pal.getpalette()
        cols = ["#%02x%02x%02x" % tuple(palette[k * 3:k * 3 + 3]) for _, k in counts[:2]]
        _DOTS[src] = cols if len(cols) == 2 else cols * 2
    return _DOTS[src]


def dots(p, big):
    """À droite du nom : quelques pastilles des coloris disponibles + « +N »."""
    if not p["colors"]:
        return ""
    n = 6 if big else 4
    idx = sorted({round(i * (len(p["colors"]) - 1) / (n - 1)) for i in range(n)})  # répartis sur toute la gamme
    show = [p["colors"][i] for i in idx]
    rest = len(p["colors"]) - len(show)
    d = "".join(f'<i style="--a:{a};--b:{b}" title="{e(n)}"></i>' for (_, n, src) in show for a, b in [dot(src)])
    more = f"<b>+{rest}</b>" if rest > 0 else ""
    return f'<span class="dots" aria-label="{e(colours_n(len(p["colors"])))}">{d}{more}</span>'


def item(p, big=False):
    return f"""<a class="item{' item-big' if big else ''}" href="{url('producto-' + p['slug'])}">
  <span class="item-img{' is-photo' if not p['colors'] and not p['wide'] else ''}"><img src="{p['img']}" alt="" loading="lazy"></span>
  <span class="item-row"><span class="item-name">{e(p['name'])}</span>{dots(p, big) if big else ""}<span class="item-price">{price(p['slug'])}</span></span>
  <span class="item-meta">{e(meta(p))}{"" if big else dots(p, big)}</span>
</a>"""


def art(img):
    """Leur dessin : version d'origine (thème foncé) + version traits olive sur transparent (thème clair)."""
    light = img.replace(".webp", "-light.webp")
    return (f'<img class="art art-d" src="{img}" alt="" width="500" height="335">'
            f'<img class="art art-l" src="{light}" alt="" width="500" height="335">'
            f'<img class="art art-k" src="{img.replace(".webp", "-khaki.webp")}" alt="" width="500" height="335">'
            f'<img class="art art-w" src="{img.replace(".webp", "-white.webp")}" alt="" width="500" height="335">'
            f'<img class="art art-r" src="{img.replace(".webp", "-red.webp")}" alt="" width="500" height="335">')


def home():
    tiles = "".join(
        f'<a class="tile" href="{url("categoria-" + k)}"><span class="tile-img">{art(img)}</span>'
        f'<span class="tile-name">{t(n)}{ARROW}</span><span class="tile-sub">{e(sub)}</span></a>'
        for k, n, sub, img in CATS)
    body = f"""
<section class="hub">
  <img class="hub-logo" src="img/brand/logo.png" alt="Swimbait Republic" width="230" height="57">
  <p class="hub-tag">{t(L('Swimbait Republic official website', 'Site officiel Swimbait Republic', 'Web oficial de Swimbait Republic'))}</p>
  <nav class="tiles" aria-label="{t(UI['category'])}">{tiles}</nav>
</section>"""
    return page("inicio", f"Swimbait Republic — {t(UI['shop'])}", body, cls="is-home", splash=True)


def category(k):
    n, sub, img = CAT_OF[k]
    items = [p for p in PRODUCTS if p["cat"] == k]
    big = k == "swimbaits"
    body = f"""
<section class="cat-head">
  <div><p class="eyebrow">{t(UI['category'])}</p><h1>{t(n)}</h1><p class="cat-sub">{e(sub)}</p></div>
  <span class="cat-art">{art(img)}</span>
</section>
<section class="sec"><div class="{"list" if big else "grid"}">{"".join(item(p, big) for p in items)}</div></section>
<p class="proto">{t(UI['proto'])}</p>"""
    return page(f"categoria-{k}", f"{t(n)} — Swimbait Republic", body, back=url("inicio"), cls="is-cat")


def product(p):
    colors = ""
    if p["colors"]:
        sw = "".join(
            f'<button type="button" class="sw{" is-on" if i == p["start"] else ""}" data-color="{e(n)}" data-img="{src}" aria-pressed="{str(i == p["start"]).lower()}" aria-label="{e(n)}">'
            f'<img src="{src}" alt="" loading="lazy"></button>'
            for i, (c, n, src) in enumerate(p["colors"]))
        cur = p["colors"][p["start"]][1]
        colors = f"""<div class="pick">
  <p class="pick-label"><span>{t(UI['colour'])}</span> <strong data-color-name>{e(cur)}</strong> <em>{colours_n(len(p['colors']))}</em></p>
  <div class="sws">{sw}</div>
</div>"""
    specs = "".join(f"<div><dt>{e(t(a))}</dt><dd>{e(t(b))}</dd></div>" for a, b in p["specs"])
    desc = "".join(f"<p>{e(t(x))}</p>" for x in p["desc"])
    note = f'<p class="note">{e(t(p["note"]))}</p>' if p.get("note") else ""
    start_img = p["colors"][p["start"]][2] if p["colors"] else p["img"]
    data = json.dumps({"id": p["slug"], "name": p["name"], "price": PRICES.get(p["slug"])})
    photo = " is-photo" if not p["colors"] and not p["wide"] else ""
    body = f"""
<div class="pd" data-product='{e(data)}'>
  <div class="pd-img{photo}"><img src="{start_img}" alt="{e(p['name'])}" data-main></div>
  <div class="pd-head">
    <p class="eyebrow">{e(t(p['kicker']))}</p>
    <h1>{e(p['name'])}</h1>
    <p class="pd-price">{price(p['slug'])} <small>{t(UI['price_tbd'])}</small></p>
  </div>
  {colors}
  <div class="pd-desc">{desc}{note}</div>
  <h2 class="sec-t">{t(UI['specs'])}</h2>
  <dl class="specs">{specs}</dl>
</div>
<div class="buybar">
  <div class="qty"><button type="button" data-q="-1" aria-label="{t(JS_UI['less'])}">−</button><output data-qty>1</output><button type="button" data-q="1" aria-label="{t(JS_UI['more'])}">+</button></div>
  <button type="button" class="btn" data-add>{t(UI['add'])}</button>
</div>"""
    return page(f"producto-{p['slug']}", f"{p['name']} — Swimbait Republic", body, back=url(f"categoria-{p['cat']}"), cls="is-product")


def cart():
    body = f"""
<div class="cart">
  <h1>{t(UI['cart'])}</h1>
  <div data-cart-list></div>
  <div class="cart-empty" data-cart-empty hidden>
    <p>{t(UI['empty'])}</p>
    <a class="btn btn-ghost" href="{url('inicio')}">{t(UI['see'])}</a>
  </div>
  <div class="cart-sum" data-cart-sum hidden>
    <div class="sum-row"><span>{t(UI['items'])}</span><span data-sum-n>0</span></div>
    <div class="sum-row"><span>{t(UI['shipping'])}</span><span>{t(UI['tbd'])}</span></div>
    <div class="sum-row sum-total"><span>{t(UI['total'])}</span><strong data-sum-total>— €</strong></div>
  </div>
  <p class="proto">{t(UI['proto_cart'])}</p>
</div>
<div class="buybar" data-cart-bar hidden><button type="button" class="btn" data-checkout>{t(UI['checkout'])}</button></div>
<div class="sheet" data-sheet hidden>
  <div class="sheet-box" role="dialog" aria-modal="true" aria-labelledby="sheet-t">
    <h2 id="sheet-t">{t(UI['pay_t'])}</h2>
    <p>{t(UI['pay_p'])}</p>
    <button type="button" class="btn" data-sheet-close>{t(UI['ok'])}</button>
  </div>
</div>"""
    return page("carrito", f"{t(UI['cart'])} — Swimbait Republic", body, back=url("inicio"), cls="is-cart")


def to_sub(page):
    """Pages du prototype 2 (dossier b/) : les chemins img/ css/ js/ remontent d'un dossier."""
    return re.sub(r"""(["'(,\s])((?:img|css|js)/)""", r"\1../\2", page)


PROTOS = [(1, "inicio.html", "Sobrio · tonos verdes"), (2, "b/inicio.html", "Categorías en rojo"),
          (3, "c/inicio.html", "Detalles en rojo")]


def showcase():
    """Page d'accueil du lien : les 2 prototypes côte à côte dans 2 iPhones (boutons sur téléphone)."""
    phones = "".join(f"""<figure class="sc-col">
  <figcaption><b>Prototipo {n}</b><span>{d}</span></figcaption>
  <div class="sc-phone"><iframe src="{src}?v={V}" title="Prototipo {n}" loading="eager"></iframe></div>
</figure>""" for n, src, d in PROTOS)
    links = "".join(f'<a class="sc-btn" href="{src}?v={V}"><b>Prototipo {n}</b><span>{d}</span></a>' for n, src, d in
                    PROTOS)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swimbait Republic — Prototipos tienda móvil</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#1a1f19">
<link rel="icon" type="image/png" href="img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500;600&display=swap">
<link rel="stylesheet" href="css/showcase.css?v={V}">
</head>
<body>
<header class="sc-head">
  <img src="img/brand/logo.png" alt="Swimbait Republic" width="150" height="37">
  <p>Tienda móvil · 3 prototipos · navega dentro de cada teléfono</p>
</header>
<main class="sc-phones">{phones}</main>
<nav class="sc-links">{links}</nav>
</body>
</html>
"""


def main():
    n = 0
    for var in ["a", "b", "c"]:
        CUR["var"] = var
        out = ROOT if var == "a" else os.path.join(ROOT, var)
        os.makedirs(out, exist_ok=True)
        for lang in LANGS:
            CUR["lang"] = lang
            pages = {"inicio": home(), "carrito": cart()}
            for k, *_ in CATS:
                pages[f"categoria-{k}"] = category(k)
            for p in PRODUCTS:
                pages[f"producto-{p['slug']}"] = product(p)
            for slug, txt in pages.items():
                with open(os.path.join(out, url(slug)), "w", encoding="utf-8") as f:
                    f.write(txt if var == "a" else to_sub(txt))
                n += 1
    CUR["var"], CUR["lang"] = "a", "es"
    with open(os.path.join(ROOT, "prototipos-anteriores.html"), "w", encoding="utf-8") as f:  # remplacé par shop_min.py (2026-12-10)
        f.write(showcase())
    skus = sum(max(1, len(p["colors"])) for p in PRODUCTS)
    print(n, "pages boutique générées (3 prototypes × ES / EN / FR) + prototipos-anteriores.html (présentation) ·", len(PRODUCTS), "produits ·", skus, "références (SKU)")


if __name__ == "__main__":
    main()
