# Images des produits Gumroad (vignette carrée et couverture), 5 déc 2026. Lancer : python3 src/produits.py
import os
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "produits")
ECH = ["#00824A", "#4BA84A", "#B6CF3E", "#F2E52B", "#F5B52A", "#EC7A23", "#D7261E"]
PRODUITS = [("1-contact", "1", "contact", "12 € HT", "Un client près de chez vous"),
            ("5-contacts", "5", "contacts", "49 € HT", "9,80 € HT le contact"),
            ("10-contacts", "10", "contacts", "89 € HT", "8,90 € HT le contact")]
CSS = """@font-face{font-family:B;font-weight:800;src:url(../src/assets/fonts/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:A;font-weight:700;src:url(../src/assets/fonts/atkinson-hyperlegible-latin-700-normal.woff2)}
body{margin:0;width:WWpx;height:HHpx;overflow:hidden;background:#0B6B4F;color:#fff;font-family:A,sans-serif;position:relative}
.o{position:absolute;border-radius:50%;background:rgba(255,255,255,.07)}
.logo{position:absolute;left:LPpx;top:LPpx;display:flex;align-items:center;gap:14px;font:800 LSpx B,sans-serif}
.logo i{display:flex;flex-direction:column;gap:4px}.logo i b{display:block;height:6px;border-radius:3px}
.carte{position:absolute;background:#fff;color:#14262B;border-radius:28px;box-shadow:0 24px 60px rgba(0,0,0,.25);text-align:center}
.n{font:800 NSpx/1 B,sans-serif;color:#0B6B4F;letter-spacing:-.04em}
.u{font:800 USpx B,sans-serif;margin-top:4px}
.p{display:inline-block;margin-top:18px;background:#0B6B4F;color:#fff;font:800 PSpx B,sans-serif;padding:10px 24px;border-radius:999px}
.s{font:700 SSpx A,sans-serif;color:#56686D;margin-top:14px}
.e{position:absolute;display:flex;gap:6px}.e b{width:34px;height:10px;border-radius:5px}
.t{position:absolute;font:700 TSpx/1.3 A,sans-serif;opacity:.95}"""
def bars(): return "".join(f'<b style="width:{20 + 5 * k}px;background:{c}"></b>' for k, c in enumerate(ECH))
def ech(): return "".join(f'<b style="background:{c}"></b>' for c in ECH)
def carre(n, unite, prix, sous):
    css = CSS.replace("WW", "600").replace("HH", "600").replace("LP", "36").replace("LS", "24").replace("NS", "150").replace("US", "36").replace("PS", "30").replace("SS", "20").replace("TS", "20")
    return f'<style>{css}</style><div class="o" style="width:420px;height:420px;right:-140px;top:-140px"></div><div class="o" style="width:260px;height:260px;left:-90px;bottom:-110px"></div><div class="logo"><i>{bars()}</i>Diagnostic Logement</div><div class="carte" style="left:90px;right:90px;top:120px;padding:34px 20px 30px"><div class="n">{n}</div><div class="u">{unite}</div><div class="p">{prix}</div><div class="s">{sous}</div></div><div class="e" style="left:50%;transform:translateX(-50%);bottom:40px">{ech()}</div>'
def couverture(n, unite, prix, sous):
    css = CSS.replace("WW", "1280").replace("HH", "720").replace("LP", "60").replace("LS", "34").replace("NS", "190").replace("US", "44").replace("PS", "36").replace("SS", "24").replace("TS", "34")
    txt = "Des demandes de devis de clients<br>près de chez vous, vérifiées.<br>Crédits ajoutés tout de suite<br>dans votre espace pro."
    return f'<style>{css}</style><div class="o" style="width:640px;height:640px;right:-160px;top:-220px"></div><div class="o" style="width:340px;height:340px;left:300px;bottom:-200px"></div><div class="logo"><i>{bars()}</i>Diagnostic Logement</div><div class="t" style="left:60px;top:220px">{txt}</div><div class="carte" style="right:110px;top:110px;width:420px;padding:44px 20px 40px"><div class="n">{n}</div><div class="u">{unite}</div><div class="p">{prix}</div><div class="s">{sous}</div></div><div class="e" style="left:60px;bottom:56px">{ech()}</div>'
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page()
    for slug, n, u, prix, sous in PRODUITS:
        for nom, html, w, h in ((f"{slug}-vignette", carre(n, u, prix, sous), 600, 600), (f"{slug}-couverture", couverture(n, u, prix, sous), 1280, 720)):
            pg.set_viewport_size({"width": w, "height": h})
            tmp = os.path.join(OUT, "_t.html"); open(tmp, "w", encoding="utf-8").write("<!doctype html><meta charset=utf-8>" + html.replace("../src/assets/", "../assets/"))
            pg.goto("file://" + tmp); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            pg.screenshot(path=os.path.join(OUT, nom + ".png")); os.remove(tmp)
    b.close()
print("ok")
