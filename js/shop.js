/* Boutique mobile Swimbait Republic — panier gardé dans le navigateur (prototype, sans paiement). */
(function () {
  "use strict";
  // chaque prototype garde son panier / thème / écran d'ouverture (suffixe vide = prototype 1, "-b" = prototype 2)
  var SFX = document.body.getAttribute("data-store") || "";
  var KEY = "sr-cart-v1" + SFX;
  function $(s, r) { return (r || document).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (ch) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[ch]; }); }

  // textes dans la langue de la page (fournis par shop.py)
  var UI = { added: "Añadido", see_cart: "Ver carrito", remove: "Eliminar", less: "Menos", more: "Más" };
  try { var u = JSON.parse(document.body.getAttribute("data-ui")); if (u) UI = u; } catch (e) {}
  var CART_URL = document.body.getAttribute("data-cart-url") || "carrito.html";

  function load() { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return null; } }
  var memory = load() || [];
  function save(c) { memory = c; try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} }
  function cart() { return memory; }
  function count() { return cart().reduce(function (n, l) { return n + l.qty; }, 0); }
  function money(v) { return v == null ? "— €" : v.toFixed(2).replace(".", ",") + " €"; }

  function badge() {
    var n = count();
    $$("[data-count]").forEach(function (b) { b.textContent = n; b.hidden = n === 0; });
  }

  var toastT;
  function toast(html) {
    var t = $(".toast"); if (!t) return;
    t.innerHTML = html; t.hidden = false;
    clearTimeout(toastT); toastT = setTimeout(function () { t.hidden = true; }, 2600);
  }

  // ---------------------------------------------------------------- fiche produit
  var pd = $("[data-product]");
  if (pd) {
    var info = JSON.parse(pd.getAttribute("data-product"));
    var main = $("[data-main]"), nameEl = $("[data-color-name]"), qtyEl = $("[data-qty]");
    var color = nameEl ? nameEl.textContent : "", img = main.getAttribute("src"), qty = 1;
    $$(".sw").forEach(function (b) {
      b.addEventListener("click", function () {
        $$(".sw").forEach(function (x) { x.classList.toggle("is-on", x === b); x.setAttribute("aria-pressed", String(x === b)); });
        color = b.getAttribute("data-color"); img = b.getAttribute("data-img");
        main.src = img; main.alt = info.name + " — " + color; nameEl.textContent = color;
      });
    });
    $$("[data-q]").forEach(function (b) {
      b.addEventListener("click", function () { qty = Math.max(1, Math.min(99, qty + Number(b.getAttribute("data-q")))); qtyEl.textContent = qty; });
    });
    $("[data-add]").addEventListener("click", function () {
      var c = cart().slice(), sku = info.id + (color ? "|" + color : "");
      var line = c.filter(function (l) { return l.sku === sku; })[0];
      if (line) line.qty = Math.min(99, line.qty + qty);
      else c.push({ sku: sku, id: info.id, name: info.name, color: color, img: img, price: info.price, qty: qty });
      save(c); badge();
      toast("<span>" + esc(UI.added) + ": " + qty + " × " + esc(info.name + (color ? " " + color : "")) + "</span><a href=\"" + CART_URL + "\">" + esc(UI.see_cart) + "</a>");
    });
  }

  // ---------------------------------------------------------------- panier
  var list = $("[data-cart-list]");
  function renderCart() {
    var c = cart();
    list.innerHTML = c.map(function (l, i) {
      return '<div class="line"><img src="' + esc(l.img) + '" alt="">' +
        '<div><div class="line-name">' + esc(l.name) + '</div>' + (l.color ? '<div class="line-color">' + esc(l.color) + "</div>" : "") +
        '<div class="line-price">' + money(l.price == null ? null : l.price * l.qty) + "</div></div>" +
        '<div class="line-side"><div class="qty"><button type="button" data-i="' + i + '" data-d="-1" aria-label="' + esc(UI.less) + '">−</button><output>' + l.qty +
        '</output><button type="button" data-i="' + i + '" data-d="1" aria-label="' + esc(UI.more) + '">+</button></div>' +
        '<button type="button" class="line-del" data-del="' + i + '">' + esc(UI.remove) + '</button></div></div>';
    }).join("");
    var empty = c.length === 0, known = c.every(function (l) { return l.price != null; });
    $("[data-cart-empty]").hidden = !empty;
    $("[data-cart-sum]").hidden = empty;
    $("[data-cart-bar]").hidden = empty;
    $("[data-sum-n]").textContent = count();
    $("[data-sum-total]").textContent = known ? money(c.reduce(function (s, l) { return s + l.price * l.qty; }, 0)) : "— €";
    badge();
  }
  if (list) {
    list.addEventListener("click", function (ev) {
      var b = ev.target.closest("button"); if (!b) return;
      var c = cart().slice();
      if (b.hasAttribute("data-del")) c.splice(Number(b.getAttribute("data-del")), 1);
      else { var l = c[Number(b.getAttribute("data-i"))]; l.qty += Number(b.getAttribute("data-d")); if (l.qty < 1) c.splice(c.indexOf(l), 1); }
      save(c); renderCart();
    });
    var sheet = $("[data-sheet]");
    $("[data-checkout]").addEventListener("click", function () { sheet.hidden = false; });
    $("[data-sheet-close]").addEventListener("click", function () { sheet.hidden = true; });
    sheet.addEventListener("click", function (ev) { if (ev.target === sheet) sheet.hidden = true; });
    renderCart();
  }

  // écran d'ouverture : glisse vers le haut, une seule fois par visite
  var splash = $("[data-splash]");
  if (splash && !document.documentElement.classList.contains("no-splash")) {
    setTimeout(function () { splash.classList.add("out"); }, 900);
    try { sessionStorage.setItem("sr-splash" + SFX, "1"); } catch (e) {}
  }

  // thème foncé (olive, par défaut) / clair (beige), mémorisé dans ce navigateur
  var root = document.documentElement;
  function markTheme() {
    var cur = root.getAttribute("data-theme") || "dark";
    $$("[data-theme-set]").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-theme-set") === cur)); });
  }
  $$("[data-theme-set]").forEach(function (b) {
    b.addEventListener("click", function () {
      var m = b.getAttribute("data-theme-set");
      root.setAttribute("data-theme", m);
      try { localStorage.setItem("sr-theme" + SFX, m); } catch (e) {}
      markTheme();
    });
  });
  markTheme();

  badge();
  // le panier se met à jour si on revient sur la page avec le bouton retour
  window.addEventListener("pageshow", function () { memory = load() || memory; badge(); if (list) renderCart(); });
})();
