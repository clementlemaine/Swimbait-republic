#!/usr/bin/env python3
"""Boutique mobile — série « premium » (demande de Clément après le retour de Xin, 2026-12-10).

Xin veut un site « minimal, clean, premium ». Consignes de Clément :
  - AUCUNE photo de produit (ni leurre, ni queue…) : la couleur casse le premium ;
  - à la place, LEURS DESSINS de rubriques (img/brand/cat-*-white.webp, traits blancs sur transparent),
    teintés en CSS selon la finition (argent gravé / verre / argent sur noir) ;
  - page la plus courte possible : l'accueil tient sur un écran.

    p1/   Plata    — plaques d'argent brossé, dessins gravés en blanc, bordures métalliques
    p2/   Cristal  — « liquid glass » : dessins en verre sur fond de couleurs douces floutées
    p3/   Negro    — noir précision (esprit Leica / Porsche Design), dessins argent, point rouge
  Parcours : accueil (4 rubriques) → rubrique (liste) → fiche (dessin, prix, pastilles de coloris) → panier.
  index.html = page de présentation (3 iPhones). Anciennes séries : prototipos-anteriores.html, prototipos-minimal.html.

    python3 shop_premium.py
"""
import html
import json
import os

import build as B
import shop as S
from build import L
from shop import t, url, UI, JS_UI, PRODUCTS, CATS, CAT_OF, price, colours_n, meta, dot

ROOT = S.ROOT
V = B.V
e = html.escape
LANGS = S.LANGS

VARIANTS = {
    "p1": dict(name="Plata", logo="img/brand/logo-dark.png", theme="#e9ebee",
               fonts="family=Manrope:wght@300;400;500;600;700&family=Inter:wght@500;600;700"),
    "p2": dict(name="Cristal", logo="img/brand/logo-dark.png", theme="#eef1f3",
               fonts="family=Inter:wght@400;500;600;700"),
    "p3": dict(name="Negro", logo="img/brand/logo.png", theme="#000000",
               fonts="family=Inter+Tight:wght@300;400;500;600&family=Inter:wght@500;600;700&family=JetBrains+Mono:wght@400;500"),
}
SC_DESC = {"p1": "Brushed silver · engraved drawings", "p2": "Liquid glass · glass drawings", "p3": "Precision black · silver drawings"}
SC_NAME = {"p1": "Silver", "p2": "Glass", "p3": "Black"}
CUR = {"var": "p1"}

DETAILS = L("Details", "Détails", "Detalles")
SHOP_T = L("Shop", "Boutique", "Tienda")
TAG = L("The official Swimbait Republic store", "La boutique officielle Swimbait Republic", "La tienda oficial de Swimbait Republic")


def art_src(cat):
    return "img/brand/" + os.path.basename(CAT_OF[cat][2]).replace(".webp", "-white.webp")


def art(cat, cls=""):
    """Le dessin de la rubrique : un masque (traits) rempli par la matière de la finition (CSS)."""
    return f'<span class="art {cls}"><span class="art-in"><span class="art-l" style="-webkit-mask-image:url(../{art_src(cat)});mask-image:url(../{art_src(cat)})"></span></span></span>'


def page(slug, title, body, back=None, cls=""):
    var = CUR["var"]
    cfg = VARIANTS[var]
    lang = S.CUR["lang"]
    left = f'<a class="top-btn top-back" href="{back}" aria-label="{t(UI["back"])}">{S.BACK_ICON}</a>' if back else '<span class="top-btn" aria-hidden="true"></span>'
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(slug, l)}">' for l in LANGS)
    js = e(json.dumps({k: t(v) for k, v in JS_UI.items()}, ensure_ascii=False))
    langs = "".join(f'<a href="{url(slug, l)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""}>{l.upper()}</a>' for l in LANGS)
    social = "".join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u, _ in B.SOCIAL[:3])
    bg = '<div class="bg" aria-hidden="true"><i></i><i></i><i></i><i></i></div>' if var == "p2" else ""
    return f"""<!doctype html>
<html lang="{lang}" data-variant="{var}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(t(UI['desc']))}">
<meta name="theme-color" content="{cfg['theme']}">
<meta name="robots" content="noindex, nofollow">
{alt}
<link rel="icon" type="image/png" href="../img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{cfg['fonts']}&display=swap">
<link rel="stylesheet" href="../css/premium.css?v={V}">
<script>if(window.top!==window.self)document.documentElement.classList.add('in-frame')</script>
</head>
<body class="{cls}" data-store="-{var}" data-ui="{js}" data-cart-url="{url('carrito')}">
<div class="phone">
<div class="island" aria-hidden="true"></div>
{S.STATUS}
<div class="app">
{bg}
<header class="top">
  <div class="top-in">
    {left}
    <a class="top-logo" href="{url('inicio')}" aria-label="Swimbait Republic"><img src="../{cfg['logo']}" alt="Swimbait Republic" width="121" height="30"></a>
    <a class="top-btn top-cart" href="{url('carrito')}" aria-label="{t(UI['cart'])}">{S.CART_ICON}<span class="badge" data-count hidden>0</span></a>
  </div>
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


def home():
    tiles = "".join(
        f'<a class="tile" href="{url("categoria-" + k)}">{art(k)}'
        f'<span class="tile-name">{t(n)}</span><span class="tile-sub">{e(sub)}</span></a>'
        for k, n, sub, _ in CATS)
    body = f"""
<section class="home">
  <h1 class="home-t">{t(SHOP_T)}</h1>
  <p class="home-sub">{t(TAG)}</p>
  <nav class="tiles" aria-label="{t(UI['category'])}">{tiles}</nav>
</section>"""
    return page("inicio", f"Swimbait Republic — {t(UI['shop'])}", body, cls="is-home")


def category(k):
    n, sub, _ = CAT_OF[k]
    rows = "".join(
        f'<a class="row" href="{url("producto-" + p["slug"])}"><span class="row-txt"><b>{e(p["name"])}</b><small>{e(meta(p))}</small></span>'
        f'<span class="row-price">{price(p["slug"])}</span>{S.ARROW}</a>'
        for p in PRODUCTS if p["cat"] == k)
    body = f"""
<section class="cat">
  {art(k, "art-hero")}
  <p class="eyebrow">{t(UI['category'])}</p>
  <h1 class="cat-t">{t(n)}</h1>
  <div class="rows">{rows}</div>
</section>"""
    return page(f"categoria-{k}", f"{t(n)} — Swimbait Republic", body, back=url("inicio"), cls="is-cat")


def product(p):
    img = "../" + art_src(p["cat"])  # image gardée pour le panier (le dessin, jamais la photo)
    colors = ""
    if p["colors"]:
        sw = "".join(
            f'<button type="button" class="sw{" is-on" if i == p["start"] else ""}" data-color="{e(n)}" data-img="{img}" aria-pressed="{str(i == p["start"]).lower()}" aria-label="{e(n)}" title="{e(n)}">'
            f'<i style="--a:{a};--b:{b}"></i></button>'
            for i, (c, n, src) in enumerate(p["colors"]) for a, b in [dot(src)])
        cur = p["colors"][p["start"]][1]
        colors = f"""<div class="pick">
  <p class="pick-label"><span>{t(UI['colour'])}</span> <strong data-color-name>{e(cur)}</strong> <em>{colours_n(len(p['colors']))}</em></p>
  <div class="sws">{sw}</div>
</div>"""
    specs = "".join(f"<div><dt>{e(t(a))}</dt><dd>{e(t(b))}</dd></div>" for a, b in p["specs"])
    desc = "".join(f"<p>{e(t(x))}</p>" for x in p["desc"])
    note = f'<p class="note">{e(t(p["note"]))}</p>' if p.get("note") else ""
    data = json.dumps({"id": p["slug"], "name": p["name"], "price": S.PRICES.get(p["slug"])})
    body = f"""
<div class="pd" data-product='{e(data)}'>
  <img src="{img}" alt="" data-main hidden>
  {art(p["cat"], "art-hero")}
  <div class="pd-head">
    <p class="eyebrow">{e(t(p['kicker']))}</p>
    <h1>{e(p['name'])}</h1>
    <p class="pd-price">{price(p['slug'])} <small>{t(UI['price_tbd'])}</small></p>
  </div>
  {colors}
  <dl class="specs">{specs}</dl>
  <details class="more"><summary>{t(DETAILS)}</summary><div class="pd-desc">{desc}{note}</div></details>
</div>
<div class="buybar">
  <div class="qty"><button type="button" data-q="-1" aria-label="{t(JS_UI['less'])}">−</button><output data-qty>1</output><button type="button" data-q="1" aria-label="{t(JS_UI['more'])}">+</button></div>
  <button type="button" class="btn" data-add>{t(UI['add'])}</button>
</div>"""
    return page(f"producto-{p['slug']}", f"{p['name']} — Swimbait Republic", body, back=url("categoria-" + p["cat"]), cls="is-product")


def cart():
    body = f"""
<div class="cart">
  <h1>{t(UI['cart'])}</h1>
  <div class="cart-box">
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
    cols = "".join(f"""<figure class="sc-col">
  <figcaption><b>{SC_NAME[k]}</b><span>{SC_DESC[k]}</span></figcaption>
  <div class="sc-phone"><iframe src="{k}/inicio-en.html?v={V}" title="{SC_NAME[k]}" loading="eager"></iframe></div>
</figure>""" for k, v in VARIANTS.items())
    links = "".join(f'<a class="sc-btn" href="{k}/inicio-en.html?v={V}"><b>{SC_NAME[k]}</b><span>{SC_DESC[k]}</span></a>' for k, v in VARIANTS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swimbait Republic — Mobile shop</title>
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#f2f2f4">
<link rel="icon" type="image/png" href="img/brand/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="css/showcase-premium.css?v={V}">
</head>
<body>
<header class="sc-head">
  <img src="img/brand/logo-dark.png" alt="Swimbait Republic" width="140" height="35">
  <p>Mobile shop · 3 proposals</p>
</header>
<main class="sc-phones">{cols}</main>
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
        for f in os.listdir(out):  # repart de zéro (anciennes pages)
            if f.endswith(".html"):
                os.remove(os.path.join(out, f))
        for lang in LANGS:
            S.CUR["lang"] = lang
            pages = {"inicio": home(), "carrito": cart()}
            for k, *_ in CATS:
                pages[f"categoria-{k}"] = category(k)
            for p in PRODUCTS:
                pages[f"producto-{p['slug']}"] = product(p)
            for slug, txt in pages.items():
                with open(os.path.join(out, url(slug)), "w", encoding="utf-8") as f:
                    f.write(txt)
                n += 1
    S.CUR["lang"] = "es"
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(showcase())
    print(n, "pages (3 propositions premium × ES / EN / FR) + index.html")


if __name__ == "__main__":
    main()
