#!/usr/bin/env python3
"""Boutique mobile (V2) — demande du client, 2026-12 : « webshop para mobile mega simple, 50-100 SKU max ».

Génère à la racine : index.html (tienda), producto-*.html, carrito.html — en espagnol uniquement.
Les données (coloris, caractéristiques, textes) viennent de build.py, donc du site actuel du client.
PRIX : inconnus (aucun prix sur leur site) → affichés « — € ». À remplir dans PRICES quand le client les donne.
PAIEMENT : maquette (« pago a conectar »).

    python3 shop.py
"""
import html
import json
import os

import build as B

ROOT = os.path.dirname(os.path.abspath(__file__))
V = B.V
e = html.escape


def es(x):
    return x["es"] if isinstance(x, dict) and "es" in x else x


# ---------------------------------------------------------------- PRODUITS
# Prix en euros, par produit (None = pas encore communiqué par le client).
PRICES = {"glideway-126": None, "glideway-176": None, "glideway-236": None,
          "spare-tail": None, "lead-stickers": None, "sneak-attack-711": None, "flat-cap": None}


def glide(k):
    g = B.GLIDEWAYS[k]
    hero = next(i for i, (c, _) in enumerate(g["colors"]) if c == g["hero"])
    return dict(
        slug=f"glideway-{k}", cat="swimbaits", name=f"Glideway {k}", kicker=es(g["kicker"]),
        img=B.color_img(g["pid"], g["hero"]), wide=True,
        colors=[(c, n, B.color_img(g["pid"], c)) for c, n in g["colors"]], start=hero,
        desc=[es(g["lede"])], specs=[(es(a), es(b)) for a, b in g["specs"]],
    )


PRODUCTS = [glide("126"), glide("176"), glide("236"),
    dict(slug="spare-tail", cat="accesorios", name="Spare Tail", kicker="Colas de repuesto",
         img=B.color_img("3", B.TAILS[1][0]), wide=False,
         colors=[(c, n, B.color_img("3", c)) for c, n in B.TAILS], start=1,
         desc=["Un accesorio más para personalizar el aspecto de tu Glideway con un toque de color.",
               "Nuestras colas son de silicona resistente: difíciles de deformar y muy resistentes a los peces con dientes."],
         specs=[("Material", "Silicona resistente"), ("Colores", str(len(B.TAILS)))],
         note="Consejo: quita la cola del Glideway antes de guardarlo en la caja para evitar cualquier deformación."),
    dict(slug="lead-stickers", cat="accesorios", name="Lead Stickers", kicker="Ajusta la flotabilidad",
         img="img/photos/lead-stickers-1.webp", wide=False, colors=[],
         desc=["Diseñados para ajustar la flotabilidad de tu Glideway: puedes pescar distintas capas de agua o compensar los elementos, como el agua fría o el viento fuerte.",
               "También sirven para ajustar el peso de cualquier otro señuelo."],
         specs=[("Glideway 126", "1 g"), ("Glideway 236", "3.75 g")]),
    dict(slug="sneak-attack-711", cat="canas", name="Sneak Attack 711", kicker="Caña de swimbait",
         img="img/photos/sneak-attack-0.webp", wide=False, colors=[],
         desc=["Diseñada para adaptarse a múltiples escenarios y técnicas, con una versatilidad excepcional en un rango de señuelos de 1 a 3 oz.",
               "Construida con un blank de carbono Toray 11.000T: ligereza extrema, resistencia excepcional y una relación peso/potencia difícil de igualar."],
         specs=[(es(a), es(b)) for a, b in B.ROD_SPECS] + [("Anillas de titanio", "14")],
         note="Diseñada para rendir al 100 % con trenzado. No recomendada con fluorocarbono como línea principal."),
    dict(slug="flat-cap", cat="ropa", name="Flat Cap", kicker="Gorra Swimbait Republic",
         img="img/photos/flat-cap.webp", wide=False, colors=[],
         desc=["Logo bordado en el panel central y visera estampada. La malla transpirable te mantiene fresco y el cierre snapback ajustable es antióxido."],
         specs=[("Talla", "Única"), ("Cierre", "Snapback ajustable, antióxido"), ("Malla", "Transpirable")]),
]
CATS = [("swimbaits", "Swimbaits"), ("accesorios", "Accesorios"), ("canas", "Cañas"), ("ropa", "Ropa")]


def price(slug):
    p = PRICES.get(slug)
    return "— €" if p is None else f"{p:.2f} €".replace(".", ",")


# ---------------------------------------------------------------- GABARIT
CART_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4h2.2l2.1 11.2a1.5 1.5 0 0 0 1.5 1.2h8.6a1.5 1.5 0 0 0 1.5-1.1L21 8H6.1" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/><circle cx="9.5" cy="20" r="1.4" fill="currentColor"/><circle cx="17.5" cy="20" r="1.4" fill="currentColor"/></svg>'
BACK_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def page(title, body, back=None, cls=""):
    left = (f'<a class="top-back" href="{back}" aria-label="Volver">{BACK_ICON}</a>' if back else "")
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="Tienda online de Swimbait Republic: Glideway, accesorios, cañas y ropa.">
<meta name="theme-color" content="#3e4939">
<meta name="robots" content="noindex, nofollow">
<link rel="icon" type="image/png" href="img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600;700&family=Black+Ops+One&display=swap">
<link rel="stylesheet" href="css/shop.css?v={V}">
</head>
<body class="{cls}">
<div class="app">
<header class="top">
  {left}
  <a class="top-logo" href="index.html" aria-label="Swimbait Republic"><img src="img/brand/logo.png" alt="Swimbait Republic" width="133" height="33"></a>
  <a class="top-cart" href="carrito.html" aria-label="Carrito">{CART_ICON}<span class="badge" data-count hidden>0</span></a>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <p class="foot-social">{" · ".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u, _ in B.SOCIAL[:3])}</p>
  <p>© Swimbait Republic</p>
</footer>
</div>
<div class="toast" role="status" aria-live="polite" hidden></div>
<script src="js/shop.js?v={V}"></script>
</body>
</html>
"""


def card(p):
    n = len(p["colors"])
    sub = f"{n} colores" if n else p["kicker"]
    return f"""<a class="card" href="producto-{p['slug']}.html">
  <span class="card-img{' is-wide' if p['wide'] else ''}"><img src="{p['img']}" alt="" loading="lazy"></span>
  <span class="card-name">{e(p['name'])}</span>
  <span class="card-sub">{e(sub)}</span>
  <span class="card-price">{price(p['slug'])}</span>
</a>"""


def home():
    chips = "".join(f'<a href="#{k}">{n}</a>' for k, n in CATS)
    secs = ""
    for k, n in CATS:
        items = [p for p in PRODUCTS if p["cat"] == k]
        secs += f'<section class="sec" id="{k}"><h2>{n}</h2><div class="grid">{"".join(card(p) for p in items)}</div></section>'
    body = f"""
<div class="banner"><img src="img/photos/glideway-sunset.webp" alt="Glideway"><p>Diseñado en el garaje, probado en todo el mundo</p></div>
<nav class="chips" aria-label="Categorías">{chips}</nav>
<p class="proto">Prototipo · precios a definir</p>
{secs}"""
    return page("Swimbait Republic — Tienda", body, cls="is-home")


def product(p):
    colors = ""
    if p["colors"]:
        sw = "".join(
            f'<button type="button" class="sw{" is-on" if i == p["start"] else ""}" data-color="{e(n)}" data-img="{src}" aria-pressed="{str(i == p["start"]).lower()}">'
            f'<img src="{src}" alt="" loading="lazy"><span>{e(n)}</span></button>'
            for i, (c, n, src) in enumerate(p["colors"]))
        cur = p["colors"][p["start"]][1]
        colors = f"""<div class="pick">
  <p class="pick-label">Color: <strong data-color-name>{e(cur)}</strong> <span>· {len(p['colors'])} colores</span></p>
  <div class="sws">{sw}</div>
</div>"""
    specs = "".join(f"<tr><th>{e(a)}</th><td>{e(b)}</td></tr>" for a, b in p["specs"])
    desc = "".join(f"<p>{e(t)}</p>" for t in p["desc"])
    note = f'<p class="note">{e(p["note"])}</p>' if p.get("note") else ""
    start_img = p["colors"][p["start"]][2] if p["colors"] else p["img"]
    data = json.dumps({"id": p["slug"], "name": p["name"], "price": PRICES.get(p["slug"])})
    body = f"""
<div class="pd" data-product='{e(data)}'>
  <div class="pd-img{' is-wide' if p['wide'] else ''}"><img src="{start_img}" alt="{e(p['name'])}" data-main></div>
  <div class="pd-head">
    <p class="pd-kicker">{e(p['kicker'])}</p>
    <h1>{e(p['name'])}</h1>
    <p class="pd-price">{price(p['slug'])} <small>precio a definir</small></p>
  </div>
  {colors}
  <div class="qty-row"><span>Cantidad</span>
    <div class="qty"><button type="button" data-q="-1" aria-label="Menos">−</button><output data-qty>1</output><button type="button" data-q="1" aria-label="Más">+</button></div>
  </div>
  <div class="pd-desc">{desc}{note}</div>
  <h2 class="pd-h">Especificaciones</h2>
  <table class="specs"><tbody>{specs}</tbody></table>
</div>
<div class="buybar"><button type="button" class="btn-buy" data-add>Añadir al carrito</button></div>"""
    return page(f"{p['name']} — Swimbait Republic", body, back="index.html", cls="is-product")


def cart():
    body = """
<div class="cart">
  <h1>Carrito</h1>
  <div data-cart-list></div>
  <div class="cart-empty" data-cart-empty hidden>
    <p>Tu carrito está vacío.</p>
    <a class="btn-line" href="index.html">Ver productos</a>
  </div>
  <div class="cart-sum" data-cart-sum hidden>
    <div class="sum-row"><span>Artículos</span><strong data-sum-n>0</strong></div>
    <div class="sum-row sum-total"><span>Total</span><strong data-sum-total>— €</strong></div>
    <p class="proto">Prototipo · precios y envío a definir</p>
  </div>
</div>
<div class="buybar" data-cart-bar hidden><button type="button" class="btn-buy" data-checkout>Finalizar compra</button></div>
<div class="sheet" data-sheet hidden>
  <div class="sheet-box" role="dialog" aria-modal="true" aria-labelledby="sheet-t">
    <h2 id="sheet-t">Pago a conectar</h2>
    <p>Esto es un prototipo: el pago se conectará en la versión final.</p>
    <button type="button" class="btn-buy" data-sheet-close>Entendido</button>
  </div>
</div>"""
    return page("Carrito — Swimbait Republic", body, back="index.html", cls="is-cart")


def main():
    pages = {"index.html": home(), "carrito.html": cart()}
    for p in PRODUCTS:
        pages[f"producto-{p['slug']}.html"] = product(p)
    for name, txt in pages.items():
        with open(os.path.join(ROOT, name), "w", encoding="utf-8") as f:
            f.write(txt)
    skus = sum(max(1, len(p["colors"])) for p in PRODUCTS)
    print(len(pages), "pages boutique générées ·", len(PRODUCTS), "produits ·", skus, "références (SKU)")


if __name__ == "__main__":
    main()
