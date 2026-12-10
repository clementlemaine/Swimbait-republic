#!/usr/bin/env python3
"""Boutique mobile — série « minimal, clean, premium » (retour de Xin, co-fondatrice, 2026-12-10).

Les 3 premiers prototypes (shop.py) étaient jugés « un peu différents du style voulu » :
elle veut quelque chose de plus minimal, épuré et premium. Ici :
  - plus de dessins de rubriques, plus de thème à choisir, plus d'écran d'ouverture ;
  - une seule page d'accueil avec tous les produits (7), rangés par rubrique (pas de pages catégorie) ;
  - beaucoup d'espace, typographie fine, photos réelles des produits sur fond neutre.

3 directions, mêmes pages, CSS différent (css/min.css) :
    m1/   Blanco  — fond blanc, texte noir, une colonne de grands produits
    m2/   Arena   — fond sable, accent olive, photo de pêche en tête, grille 2 colonnes
    m3/   Noche   — fond noir, liste de produits, la Glideway lumineuse en tête
  index.html = page de présentation (3 iPhones). Les anciens prototypes : prototipos-anteriores.html

    python3 shop_min.py
"""
import html
import json
import os

import build as B
import shop as S
from build import L
from shop import t, url, UI, JS_UI, PRODUCTS, CATS, price, colours_n, meta

ROOT = S.ROOT
V = B.V
e = html.escape
LANGS = S.LANGS

VARIANTS = {
    "m1": dict(name="Blanco", desc="Una columna, fondo blanco", logo="img/brand/logo-dark.png", hero=None),
    "m2": dict(name="Arena", desc="Cuadrícula, acento oliva", logo="img/brand/logo-dark.png", hero="img/photos/rod-hero.webp"),
    "m3": dict(name="Noche", desc="Lista, fondo negro", logo="img/brand/logo.png", hero="img/photos/glideway-glow.webp"),
}
CUR = {"var": "m1"}

ALL = L("All", "Tout", "Todo")
TAG = L("Swimbait Republic official website", "Site officiel Swimbait Republic", "Web oficial de Swimbait Republic")


def page(slug, title, body, back=None, cls=""):
    var = CUR["var"]
    cfg = VARIANTS[var]
    lang = S.CUR["lang"]
    left = f'<a class="top-back" href="{back}" aria-label="{t(UI["back"])}">{S.BACK_ICON}</a>' if back else ""
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(slug, l)}">' for l in LANGS)
    js = e(json.dumps({k: t(v) for k, v in JS_UI.items()}, ensure_ascii=False))
    langs = "".join(f'<a href="{url(slug, l)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u, _ in B.SOCIAL[:3])
    return f"""<!doctype html>
<html lang="{lang}" data-variant="{var}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(t(UI['desc']))}">
<meta name="theme-color" content="{'#0f100e' if var == 'm3' else '#ffffff'}">
<meta name="robots" content="noindex, nofollow">
{alt}
<link rel="icon" type="image/png" href="../img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@400;500;600&family=Barlow:wght@300;400;500&display=swap">
<link rel="stylesheet" href="../css/min.css?v={V}">
<script>if(window.top!==window.self)document.documentElement.classList.add('in-frame')</script>
</head>
<body class="{cls}" data-store="-{var}" data-ui="{js}" data-cart-url="{url('carrito')}">
<div class="phone">
<div class="island" aria-hidden="true"></div>
{S.STATUS}
<div class="app">
<header class="top">
  {left}
  <a class="top-logo" href="{url('inicio')}" aria-label="Swimbait Republic"><img src="../{cfg['logo']}" alt="Swimbait Republic" width="121" height="30"></a>
  <a class="top-cart" href="{url('carrito')}" aria-label="{t(UI['cart'])}">{S.CART_ICON}<span class="badge" data-count hidden>0</span></a>
</header>
<main id="main">
{body}
</main>
<footer class="foot">
  <nav class="foot-lang" aria-label="{t(UI['lang'])}">{langs}</nav>
  <p class="foot-social">{social}</p>
  <p class="foot-c">© Swimbait Republic</p>
</footer>
<div class="toast" role="status" aria-live="polite" hidden></div>
</div>
<div class="home-ind" aria-hidden="true"></div>
</div>
<script src="../js/shop.js?v={V}"></script>
</body>
</html>
"""


def item(p):
    photo = " is-photo" if not p["colors"] and not p["wide"] else ""
    return f"""<a class="item" href="{url('producto-' + p['slug'])}">
  <span class="item-img{photo}"><img src="../{p['img']}" alt="" loading="lazy"></span>
  <span class="item-txt"><span class="item-name">{e(p['name'])}</span><span class="item-meta">{e(meta(p))}</span></span>
  <span class="item-price">{price(p['slug'])}</span>
</a>"""


def home():
    cfg = VARIANTS[CUR["var"]]
    hero = ""
    if cfg["hero"]:
        hero = f'<div class="hero"><img src="../{cfg["hero"]}" alt=""><p>{t(TAG)}</p></div>'
    else:
        hero = f'<p class="intro">{t(TAG)}</p>'
    chips = "".join(f'<a href="#{k}">{t(n)}</a>' for k, n, _, _ in CATS)
    groups = "".join(
        f'<section class="group" id="{k}"><h2 class="group-t">{t(n)}<span>{sum(p["cat"] == k for p in PRODUCTS)}</span></h2>'
        f'<div class="items">{"".join(item(p) for p in PRODUCTS if p["cat"] == k)}</div></section>'
        for k, n, _, _ in CATS)
    body = f"""{hero}
<nav class="chips" aria-label="{t(UI['category'])}">{chips}</nav>
{groups}
<p class="proto">{t(UI['proto'])}</p>"""
    return page("inicio", f"Swimbait Republic — {t(UI['shop'])}", body, cls="is-home")


def product(p):
    colors = ""
    if p["colors"]:
        sw = "".join(
            f'<button type="button" class="sw{" is-on" if i == p["start"] else ""}" data-color="{e(n)}" data-img="../{src}" aria-pressed="{str(i == p["start"]).lower()}" aria-label="{e(n)}">'
            f'<img src="../{src}" alt="" loading="lazy"></button>'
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
    data = json.dumps({"id": p["slug"], "name": p["name"], "price": S.PRICES.get(p["slug"])})
    photo = " is-photo" if not p["colors"] and not p["wide"] else ""
    body = f"""
<div class="pd" data-product='{e(data)}'>
  <div class="pd-img{photo}"><img src="../{start_img}" alt="{e(p['name'])}" data-main></div>
  <div class="pd-head">
    <p class="eyebrow">{e(t(p['kicker']))}</p>
    <h1>{e(p['name'])}</h1>
    <p class="pd-price">{price(p['slug'])} <small>{t(UI['price_tbd'])}</small></p>
  </div>
  {colors}
  <div class="pd-desc">{desc}{note}</div>
  <dl class="specs">{specs}</dl>
</div>
<div class="buybar">
  <div class="qty"><button type="button" data-q="-1" aria-label="{t(JS_UI['less'])}">−</button><output data-qty>1</output><button type="button" data-q="1" aria-label="{t(JS_UI['more'])}">+</button></div>
  <button type="button" class="btn" data-add>{t(UI['add'])}</button>
</div>"""
    return page(f"producto-{p['slug']}", f"{p['name']} — Swimbait Republic", body, back=url("inicio") + "#" + p["cat"], cls="is-product")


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


def showcase():
    protos = [(i + 1, f"{k}/inicio.html", v["desc"]) for i, (k, v) in enumerate(VARIANTS.items())]
    phones = "".join(f"""<figure class="sc-col">
  <figcaption><b>{VARIANTS[src.split('/')[0]]['name']}</b><span>{d}</span></figcaption>
  <div class="sc-phone"><iframe src="{src}?v={V}" title="Prototipo {n}" loading="eager"></iframe></div>
</figure>""" for n, src, d in protos)
    links = "".join(f'<a class="sc-btn" href="{src}?v={V}"><b>{VARIANTS[src.split("/")[0]]["name"]}</b><span>{d}</span></a>' for n, src, d in protos)
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swimbait Republic — Tienda móvil</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#ececea">
<link rel="icon" type="image/png" href="img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@400;500&display=swap">
<link rel="stylesheet" href="css/showcase-min.css?v={V}">
</head>
<body>
<header class="sc-head">
  <img src="img/brand/logo-dark.png" alt="Swimbait Republic" width="140" height="35">
  <p>Tienda móvil · 3 propuestas</p>
</header>
<main class="sc-phones">{phones}</main>
<nav class="sc-links">{links}</nav>
</body>
</html>
"""


def main():
    n = 0
    for var in VARIANTS:
        CUR["var"] = var
        out = os.path.join(ROOT, var)
        os.makedirs(out, exist_ok=True)
        for lang in LANGS:
            S.CUR["lang"] = lang
            pages = {"inicio": home(), "carrito": cart()}
            for p in PRODUCTS:
                pages[f"producto-{p['slug']}"] = product(p)
            for slug, txt in pages.items():
                with open(os.path.join(out, url(slug)), "w", encoding="utf-8") as f:
                    f.write(txt)
                n += 1
    S.CUR["lang"] = "es"
    with open(os.path.join(ROOT, "prototipos-minimal.html"), "w", encoding="utf-8") as f:  # index.html = série premium (shop_premium.py)
        f.write(showcase())
    print(n, "pages (3 propositions minimal × ES / EN / FR) + prototipos-minimal.html")


if __name__ == "__main__":
    main()
