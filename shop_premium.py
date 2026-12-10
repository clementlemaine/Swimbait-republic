#!/usr/bin/env python3
"""Boutique mobile — série « premium » (demande de Clément après le retour de Xin, 2026-12-10).

Xin veut un site « minimal, clean, premium ». La série minimal (shop_min.py) n'était pas assez premium.
Ici : produit détouré mis en scène (pas de grosses photos d'ambiance), finitions soignées, très simple.

    p1/   Plata    — argent brossé, bordures métalliques, reflet sous le leurre
    p2/   Cristal  — « liquid glass » (verre dépoli façon iOS) sur fond de couleurs douces
    p3/   Negro    — noir « instrument de précision » (esprit Leica / Porsche Design), leurres éclairés, point rouge
  index.html = page de présentation (3 iPhones). Anciennes séries : prototipos-anteriores.html (V2 1-3), m1/ m2/ m3/.
Inspirations regardées : apple.com (iPhone, boutique), leica-camera.com, bang-olufsen.com.

    python3 shop_premium.py
"""
import html
import json
import os

import build as B
import shop as S
from build import L
from shop import t, url, UI, JS_UI, PRODUCTS, CATS, price, colours_n, meta, dot

ROOT = S.ROOT
V = B.V
e = html.escape
LANGS = S.LANGS

VARIANTS = {
    "p1": dict(name="Plata", desc="Argent brossé, finitions métalliques", logo="img/brand/logo-dark.png", theme="#e9ebee",
               fonts="family=Manrope:wght@300;400;500;600;700"),
    "p2": dict(name="Cristal", desc="Liquid glass, style iOS", logo="img/brand/logo-dark.png", theme="#eef1f3",
               fonts="family=Inter:wght@400;500;600;700"),
    "p3": dict(name="Negro", desc="Noir précision, leurres en lumière", logo="img/brand/logo.png", theme="#000000",
               fonts="family=Inter+Tight:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500"),
}
CUR = {"var": "p1"}
# Coloris de la gamme en tête d'accueil, assorti à chaque finition (existe dans les 3 tailles) :
# Plata → Supernatural V2 (chromé) · Cristal → Halley (corps transparent) · Negro → EO Trout
RANGE_COLOR = {"p1": "Supernatural V2", "p2": "Halley", "p3": "EO Trout"}


def range_img(p):
    return next(src for _, n, src in p["colors"] if n == RANGE_COLOR[CUR["var"]])

BUY = L("Buy", "Acheter", "Comprar")
RANGE_SUB = L("Three sizes.", "Trois tailles.", "Tres tamaños.")
DETAILS = L("Details", "Détails", "Detalles")
ALSO = L("Accessories, rod & apparel", "Accessoires, canne & textile", "Accesorios, caña y ropa")
GEAR = L("Gear", "Équipement", "Equipo")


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
  <img class="foot-logo" src="../{cfg['logo']}" alt="" width="104" height="26">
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


def dots(p, n=5):
    """Pastilles des coloris (2 teintes calculées sur la vraie photo), réparties sur la gamme, + « +N »."""
    if not p["colors"]:
        return ""
    idx = sorted({round(i * (len(p["colors"]) - 1) / (n - 1)) for i in range(n)})
    d = "".join(f'<i style="--a:{a};--b:{b}"></i>' for i in idx for a, b in [dot(p["colors"][i][2])])
    rest = len(p["colors"]) - len(idx)
    return f'<span class="dots">{d}{f"<b>+{rest}</b>" if rest > 0 else ""}</span>'


def card(p, big):
    photo = not p["colors"] and not p["wide"]
    stage = f'<span class="stage{" is-photo" if photo else ""}"><img src="../{p["img"]}" alt="" loading="lazy"></span>'
    if big:
        return f"""<a class="card card-big" href="{url('producto-' + p['slug'])}">
  {stage}
  {dots(p)}
  <span class="card-kick">{e(t(p['kicker']))}</span>
  <span class="card-name">{e(p['name'])}</span>
  <span class="card-meta">{e(meta(p))}</span>
  <span class="card-foot"><span class="card-price">{price(p['slug'])}</span><span class="pill">{t(BUY)}</span></span>
</a>"""
    return f"""<a class="card" href="{url('producto-' + p['slug'])}">
  {stage}
  <span class="card-name">{e(p['name'])}</span>
  <span class="card-meta">{e(t(p['kicker']))}</span>
  <span class="card-price">{price(p['slug'])}</span>
</a>"""


def home():
    glides = [p for p in PRODUCTS if p["cat"] == "swimbaits"]
    others = [p for p in PRODUCTS if p["cat"] != "swimbaits"]
    rng = "".join(
        f'<a class="range-row" href="{url("producto-" + p["slug"])}" style="--s:{int(p["name"].split()[-1]) / 236:.3f}">'
        f'<img src="../{range_img(p)}" alt="{e(p["name"])} — {RANGE_COLOR[CUR["var"]]}"><span>{p["name"].split()[-1]}</span></a>'
        for p in glides)
    body = f"""
<section class="hero">
  <p class="eyebrow">Swimbait Republic</p>
  <h1 class="hero-t">Glideway</h1>
  <p class="hero-sub">{t(RANGE_SUB)}</p>
  <div class="range">{rng}</div>
</section>
<section class="sec">
  <h2 class="sec-t">{t(B.U['swimbaits'])}<span>Glideway 126 · 176 · 236</span></h2>
  <div class="cards">{"".join(card(p, True) for p in glides)}</div>
</section>
<section class="sec" id="more">
  <h2 class="sec-t">{t(GEAR)}<span>{t(ALSO)}</span></h2>
  <div class="cards cards-2">{"".join(card(p, False) for p in others)}</div>
</section>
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
  <div class="pd-stage stage{photo}"><img src="../{start_img}" alt="{e(p['name'])}" data-main></div>
  <div class="pd-head">
    <p class="eyebrow">{e(t(p['kicker']))}</p>
    <h1>{e(p['name'])}</h1>
    <p class="pd-price">{price(p['slug'])} <small>{t(UI['price_tbd'])}</small></p>
  </div>
  {colors}
  <section class="panel">
    <h2 class="panel-t">{t(DETAILS)}</h2>
    <div class="pd-desc">{desc}{note}</div>
    <dl class="specs">{specs}</dl>
  </section>
</div>
<div class="buybar">
  <div class="qty"><button type="button" data-q="-1" aria-label="{t(JS_UI['less'])}">−</button><output data-qty>1</output><button type="button" data-q="1" aria-label="{t(JS_UI['more'])}">+</button></div>
  <button type="button" class="btn" data-add>{t(UI['add'])}</button>
</div>"""
    back = url("inicio") + ("" if p["cat"] == "swimbaits" else "#more")
    return page(f"producto-{p['slug']}", f"{p['name']} — Swimbait Republic", body, back=back, cls="is-product")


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


SC_DESC = {"p1": "Plata cepillada · acabados metálicos", "p2": "Liquid glass · estilo iOS", "p3": "Negro precisión · señuelos en luz"}


def showcase():
    cols = "".join(f"""<figure class="sc-col">
  <figcaption><b>{v['name']}</b><span>{SC_DESC[k]}</span></figcaption>
  <div class="sc-phone"><iframe src="{k}/inicio.html?v={V}" title="{v['name']}" loading="eager"></iframe></div>
</figure>""" for k, v in VARIANTS.items())
    links = "".join(f'<a class="sc-btn" href="{k}/inicio.html?v={V}"><b>{v["name"]}</b><span>{SC_DESC[k]}</span></a>' for k, v in VARIANTS.items())
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Swimbait Republic — Tienda móvil</title>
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
  <p>Tienda móvil · 3 propuestas</p>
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
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(showcase())
    print(n, "pages (3 propositions premium × ES / EN / FR) + index.html")


if __name__ == "__main__":
    main()
