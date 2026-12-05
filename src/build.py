#!/usr/bin/env python3
# Diagnostic Logement (5 déc 2026, décision de Jeremy) : site de diagnostic immobilier.
# Outils gratuits (quels diagnostics, prix du DPE, location selon le DPE, validité), pages par ville,
# demandes de devis et inscription des diagnostiqueurs (fonction Supabase dl-demandes).
# Dépôt jeremstyke/diagnostic-logement : sources dans src/, site généré dans docs/ (GitHub Pages).
# Publié pour l'instant sur jeremstyke.github.io/diagnostic-logement/ ; quand le domaine sera pris, passer BASE à "", SITE au domaine, INDEX à True et ajouter docs/CNAME.
import html, json, os, re, shutil, unicodedata
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "docs")
BASE = "/diagnostic-logement"
SITE = "https://jeremstyke.github.io" + BASE
NOM = "Diagnostic Logement"
TODAY = date.today().isoformat()
# Tant que le site est sur jeremstyke.github.io, pas d'indexation (sinon doublon quand il passera sur son domaine).
INDEX = False
e = lambda s: html.escape(str(s), quote=True)
SCALE = '<div class="scale" aria-hidden="true"><span>A</span><span>B</span><span>C</span><span>D</span><span>E</span><span>F</span><span>G</span></div>'
LOGO = '<i aria-hidden="true">' + "".join(f'<b style="background:var(--{c});width:{40 + 10 * k}%"></b>' for k, c in enumerate("ABCDEFG")) + "</i>"

VILLES = [("Paris", "75"), ("Marseille", "13"), ("Lyon", "69"), ("Toulouse", "31"), ("Nice", "06"), ("Nantes", "44"), ("Montpellier", "34"), ("Strasbourg", "67"), ("Bordeaux", "33"), ("Lille", "59"),
          ("Rennes", "35"), ("Toulon", "83"), ("Reims", "51"), ("Saint-Étienne", "42"), ("Le Havre", "76"), ("Villeurbanne", "69"), ("Dijon", "21"), ("Grenoble", "38"), ("Angers", "49"), ("Nîmes", "30"),
          ("Clermont-Ferrand", "63"), ("Aix-en-Provence", "13"), ("Le Mans", "72"), ("Brest", "29"), ("Tours", "37"), ("Amiens", "80"), ("Limoges", "87"), ("Annecy", "74"), ("Perpignan", "66"), ("Metz", "57"),
          ("Besançon", "25"), ("Orléans", "45"), ("Rouen", "76"), ("Mulhouse", "68"), ("Caen", "14"), ("Nancy", "54"), ("Argenteuil", "95"), ("Montreuil", "93"), ("Roubaix", "59"), ("Avignon", "84"),
          ("Poitiers", "86"), ("Pau", "64"), ("La Rochelle", "17"), ("Bourges", "18"), ("Valence", "26"), ("Chambéry", "73"), ("Vienne", "38"), ("Bourgoin-Jallieu", "38"), ("Calais", "62"), ("Ajaccio", "2A")]


def slug(s):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


LABELS = {"Paris", "Lyon", "Marseille", "Toulouse", "Bordeaux", "Nantes", "Lille", "Strasbourg", "Nice", "Rennes", "Brest", "Grenoble", "Dijon", "Limoges", "Ajaccio", "Perpignan", "Rouen"}
GAUCHE = {"Bordeaux", "Nantes", "Perpignan", "Toulouse", "Ajaccio", "Rouen", "Limoges", "Rennes", "Dijon"}


def carte():
    """Carte de France cliquable (contour Natural Earth, projection simple) : un point par ville, avec un menu de secours."""
    c = json.load(open(os.path.join(ROOT, "carte.json")))
    pts = sorted(c["pts"], key=lambda x: x[0] == "Paris")
    dots = "".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(n)}/" class="pt"><title>Diagnostic immobilier à {e(n)}</title><circle cx="{x}" cy="{y}" r="9"/>' + (f'<text x="{float(x) + (-11 if n in GAUCHE else 11)}" y="{float(y) + (-16 if n == 'Lyon' else 6)}"{" text-anchor=\"end\"" if n in GAUCHE else ""}>{e(n)}</text>' if n in LABELS else "") + "</a>" for n, x, y in pts)
    sel = '<label class="f carte-sel">Ou choisissez votre ville<select onchange="if(this.value)location.href=this.value"><option value="">Votre ville</option>' + "".join(f'<option value="{BASE}/diagnostic-immobilier/{slug(v)}/">{e(v)}</option>' for v, _ in sorted(VILLES, key=lambda x: slug(x[0]))) + "</select></label>"
    return f'<div class="carte"><svg viewBox="-30 -10 {c["W"] + 110} {c["H"] + 20}" role="img" aria-label="Carte de France des villes"><path class="fr" d="{c["d"]}"/>{dots}</svg>{sel}</div>'


def page(path, title, desc, body, crumbs=None, ld=None, js=""):
    url = SITE + path
    cr = ""
    if crumbs:
        cr = '<nav class="crumbs" aria-label="Fil d\'Ariane"><a href="' + BASE + '/">Accueil</a> › ' + " › ".join(f'<a href="{BASE}{u}">{e(t)}</a>' if u else f"<span>{e(t)}</span>" for t, u in crumbs) + "</nav>"
        items = [{"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE + "/"}] + [{"@type": "ListItem", "position": i + 2, "name": t, **({"item": SITE + u} if u else {"item": url})} for i, (t, u) in enumerate(crumbs)]
        ld = (ld or []) + [{"@type": "BreadcrumbList", "itemListElement": items}]
    ldj = f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False)}</script>' if ld else ""
    doc = f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{"" if INDEX else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NOM}"><meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta name="theme-color" content="#0B6E5C">
<link rel="icon" href="{BASE}/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible:wght@400;700&family=Bricolage+Grotesque:opsz,wght@12..96,700;12..96,800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{BASE}/assets/style.css?v=5">
<script>window.DL_BASE="{BASE}"</script>
<script src="{BASE}/assets/app.js?v=2" defer></script>{f'<script src="{BASE}/assets/{js}?v=2" defer></script>' if js else ""}
{ldj}
</head>
<body>
<header class="top"><div class="wrap bar">
<a class="logo" href="{BASE}/">{LOGO}<span>{NOM}</span></a>
<a class="hd-pro" href="{BASE}/diagnostiqueurs/"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>Espace pro</a>
<a class="btn hd-cta" href="{BASE}/devis/">Devis gratuits</a>
</div><nav class="main" aria-label="Menu"><div class="wrap"><a href="{BASE}/">Quels diagnostics ?</a><a href="{BASE}/prix-dpe/">Prix du DPE</a><a href="{BASE}/dpe-location/">DPE et location</a><a href="{BASE}/validite-diagnostics/">Validité</a><a href="{BASE}/diagnostic-immobilier/">Par ville</a></div></nav></header>
<main class="wrap">
{cr}
{body}
</main>
<footer><div class="wrap"><div class="cols">
<div><b>Outils gratuits</b><a href="{BASE}/">Quels diagnostics pour mon logement ?</a><a href="{BASE}/prix-dpe/">Prix d'un DPE</a><a href="{BASE}/dpe-location/">Puis-je louer mon logement ?</a><a href="{BASE}/validite-diagnostics/">Validité des diagnostics</a></div>
<div><b>Diagnostic par ville</b>{"".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(v)}/">{e(v)}</a>' for v, _ in VILLES[:8])}<a href="{BASE}/diagnostic-immobilier/">Toutes les villes</a></div>
<div><b>{NOM}</b><a href="{BASE}/devis/">Demander des devis</a><a href="{BASE}/diagnostiqueurs/">Vous êtes diagnostiqueur ?</a><a href="{BASE}/espace-pro/">Espace pro</a><a href="{BASE}/mentions-legales/">Mentions légales</a><a href="{BASE}/confidentialite/">Confidentialité</a></div>
</div><p class="note" style="color:#9FB2AE;margin-top:20px">Site indépendant, sans lien avec l'administration. Les règles citées viennent de service-public.gouv.fr et des textes officiels ; la réglementation peut évoluer.</p></div></footer>
</body>
</html>
'''
    d = os.path.join(OUT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(doc)
    return url


def chips(name, opts, req=False):
    return '<div class="chips">' + "".join(f'<label><input type="radio" name="{name}" value="{v}"{" required" if req and i == 0 else ""}><span>{t}</span></label>' for i, (v, t) in enumerate(opts)) + "</div>"


def form_devis(ville=""):
    return f'''<form class="panel" id="devis" data-api="devis" data-merci="Votre demande est envoyée." data-merci2="Des diagnostiqueurs certifiés de votre secteur vont vous contacter avec leur devis, en général sous 48 heures. Vous restez libre de choisir, sans engagement.">
<h2>Recevez jusqu'à 3 devis gratuits</h2>
<p class="verif">Chaque diagnostiqueur est vérifié : son numéro de certification est contrôlé dans l'annuaire officiel avant toute mise en relation.</p>
<fieldset><legend>Pour</legend>{chips("op", [("vente", "Vendre"), ("location", "Louer"), ("autre", "Autre (travaux, achat, aides)")], True)}</fieldset>
<fieldset><legend>Logement</legend>{chips("type", [("appartement", "Appartement"), ("maison", "Maison"), ("autre", "Local ou immeuble")], True)}</fieldset>
<div class="grid2">
<label class="f">Code postal<input name="cp" inputmode="numeric" pattern="[0-9AB]{{5}}" maxlength="5" required autocomplete="postal-code"></label>
<label class="f">Ville<input name="ville" value="{e(ville)}" required autocomplete="address-level2"></label>
<label class="f">Surface (m²)<input name="surface" inputmode="numeric" maxlength="5" required></label>
<label class="f">Année de construction<select name="annee" required><option value="">Choisir</option><option value="avant1949">Avant 1949</option><option value="1949-1997">De 1949 à juin 1997</option><option value="apres1997">Après juillet 1997</option><option value="nsp">Je ne sais pas</option></select></label>
</div>
<fieldset><legend>Diagnostics souhaités</legend><div class="chips">{"".join(f'<label><input type="checkbox" name="diags" value="{v}"><span>{t}</span></label>' for v, t in [("tous", "Tous ceux qui sont obligatoires"), ("dpe", "DPE"), ("audit", "Audit énergétique"), ("amiante", "Amiante"), ("plomb", "Plomb"), ("elec", "Électricité"), ("gaz", "Gaz"), ("termites", "Termites"), ("carrez", "Carrez ou Boutin")])}</div></fieldset>
<label class="f">Délai<select name="delai"><option value="urgent">Le plus vite possible</option><option value="15j">Sous 15 jours</option><option value="1mois">Dans le mois</option><option value="info">Je me renseigne</option></select></label>
<div class="grid2">
<label class="f">Nom<input name="nom" required autocomplete="name"></label>
<label class="f">Téléphone<input name="tel" type="tel" required autocomplete="tel"></label>
</div>
<label class="f">E-mail<input name="email" type="email" required autocomplete="email"></label>
<label class="f">Précisions (facultatif)<textarea name="message" rows="3" maxlength="800"></textarea></label>
<input class="hp" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="consent"><input type="checkbox" name="accord" value="oui"> <span>J'accepte que ma demande et mes coordonnées soient transmises à 3 diagnostiqueurs certifiés au maximum, pour qu'ils me contactent avec leur devis. <a href="{BASE}/confidentialite/">En savoir plus</a></span></label>
<button class="btn full" type="submit">Recevoir mes devis gratuits</button>
<p class="status" role="status" aria-live="polite"></p>
<p class="note">Gratuit et sans engagement. Vos coordonnées sont transmises uniquement à des diagnostiqueurs vérifiés, jamais vendues à d'autres entreprises ni utilisées pour de la publicité.</p>
</form>'''


QUIZ = f'''<form class="panel" id="quiz" onsubmit="return false">
<h2>Quels diagnostics pour votre logement ?</h2>
<fieldset><legend>1. Vous voulez</legend>{chips("op", [("vente", "Vendre"), ("location", "Louer")])}</fieldset>
<fieldset><legend>2. C'est</legend>{chips("type", [("appartement", "Un appartement"), ("maison", "Une maison")])}</fieldset>
<fieldset><legend>3. Construit</legend>{chips("an", [("avant1949", "Avant 1949"), ("1949-1997", "De 1949 à juin 1997"), ("apres1997", "Après juillet 1997")])}</fieldset>
<fieldset><legend>4. Installation électrique de plus de 15 ans ?</legend>{chips("elec", [("oui", "Oui"), ("non", "Non"), ("nsp", "Je ne sais pas")])}</fieldset>
<fieldset><legend>5. Installation de gaz de plus de 15 ans ?</legend>{chips("gaz", [("oui", "Oui"), ("non", "Non ou pas de gaz"), ("nsp", "Je ne sais pas")])}</fieldset>
<fieldset><legend>6. En copropriété ?</legend>{chips("copro", [("oui", "Oui"), ("non", "Non")])}</fieldset>
<fieldset><legend>7. Maison raccordée au tout-à-l'égout ?</legend>{chips("assai", [("egout", "Oui"), ("fosse", "Non, fosse septique"), ("na", "Appartement")])}</fieldset>
</form>
<div id="quiz-res" class="res" aria-live="polite"></div>'''

PROBAND = '''<section class="pro-band"><div><b>Vous êtes diagnostiqueur immobilier ?</b><span>Recevez les demandes de devis de votre secteur. Inscription gratuite, 3 contacts offerts, sans abonnement.</span></div><a class="btn" href="{BASE}/diagnostiqueurs/">Espace pro</a></section>'''.replace("{BASE}", BASE)
SOURCES = '<p class="src">Sources : service-public.gouv.fr (diagnostics immobiliers, audit énergétique, DPE), notaires.fr, loi Climat et résilience. Vérifié en décembre 2026.</p>'


def build():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
    urls = []
    org = {"@type": "WebSite", "name": NOM, "url": SITE + "/"}

    # Accueil
    villes_html = carte()
    body = f'''<section class="hero"><div>
<h1>Vos diagnostics immobiliers, au juste prix</h1>
<p class="lead">Vente ou location : sachez en 1 minute quels diagnostics sont obligatoires, puis recevez jusqu'à 3 devis de diagnostiqueurs certifiés près de chez vous.</p>
<div class="ctas"><a class="btn" href="{BASE}/devis/">Recevoir 3 devis gratuits</a><a class="btn ghost" href="#quiz">Quels diagnostics pour moi ?</a></div>
<ul class="trust"><li>Gratuit et sans engagement</li><li>Diagnostiqueurs certifiés et vérifiés</li><li>3 devis au maximum, pas de harcèlement</li></ul>
</div>{SCALE}</section>
{QUIZ}
<h2>Nos outils gratuits</h2>
<div class="cards">
<a class="card" href="{BASE}/prix-dpe/"><b>Prix d'un DPE</b><span>Estimation selon la surface et le type de logement.</span></a>
<a class="card" href="{BASE}/dpe-location/"><b>Puis-je louer mon logement ?</b><span>Classe G, F, E : les dates d'interdiction et le gel des loyers.</span></a>
<a class="card" href="{BASE}/validite-diagnostics/"><b>Mon diagnostic est-il encore valable ?</b><span>DPE, électricité, gaz, termites, plomb, amiante.</span></a>
<a class="card" href="{BASE}/devis/"><b>Devis gratuits</b><span>Jusqu'à 3 diagnostiqueurs certifiés de votre secteur.</span></a>
</div>
<h2>Comment ça marche</h2>
<ol class="steps"><li><b>Vous décrivez votre logement</b> en une minute : ville, surface, année, vente ou location.</li><li><b>Des diagnostiqueurs certifiés de votre secteur</b> reçoivent votre demande. Trois au maximum, pour ne pas être harcelé. Chaque professionnel est vérifié à la main dans l'annuaire officiel des diagnostiqueurs certifiés avant de pouvoir vous contacter.</li><li><b>Ils vous envoient leur devis</b>, en général sous 48 heures. Vous comparez et choisissez librement.</li></ol>
{PROBAND}
<h2>Diagnostic immobilier dans votre ville</h2>
{villes_html}
{SOURCES}'''
    urls.append(page("/", "Diagnostic immobilier : diagnostics obligatoires et devis gratuits", "Vente ou location : connaissez vos diagnostics obligatoires en 1 minute (DPE, amiante, plomb, électricité, gaz) et recevez jusqu'à 3 devis gratuits de diagnostiqueurs certifiés.", body, ld=[org]))

    # Prix
    body = f'''<h1>Prix d'un DPE en 2026</h1>
<p class="lead">Le prix d'un diagnostic de performance énergétique est libre. Il dépend surtout de la surface et du type de logement. Estimez le vôtre :</p>
<form class="panel" id="prix" onsubmit="return false">
<fieldset><legend>Logement</legend>{chips("ptype", [("appartement", "Appartement"), ("maison", "Maison")])}</fieldset>
<label class="f">Surface en m²<input id="psurf" inputmode="numeric" maxlength="5" placeholder="Exemple : 65"></label>
</form>
<div id="prix-res" class="res" aria-live="polite"></div>
<div class="narrow">
<h2>Les prix moyens constatés</h2>
<div class="tablewrap"><table><tr><th>Logement</th><th>Prix moyen d'un DPE</th></tr>
<tr><td>Studio ou T2</td><td>100 à 160 €</td></tr><tr><td>Appartement T3 (65 m²)</td><td>environ 188 €</td></tr><tr><td>Maison individuelle (115 m²)</td><td>environ 245 €</td></tr><tr><td>Audit énergétique (maison E, F ou G à vendre)</td><td>250 à 700 €</td></tr></table></div>
<p class="src">Sources : étude Selectra d'avril 2026 sur 2 751 devis dans 96 départements ; PAP pour l'audit énergétique.</p>
<h2>Comment payer moins cher</h2>
<ul><li><b>Faites tous les diagnostics en une seule visite</b> : un pack coûte moins cher que des diagnostics commandés séparément.</li><li><b>Comparez plusieurs devis</b> : les écarts de prix entre diagnostiqueurs d'une même ville sont fréquents.</li><li><b>Vérifiez ce qui est encore valable</b> : un diagnostic amiante sans amiante fait depuis 2013, ou un plomb sans plomb, n'est pas à refaire. <a href="{BASE}/validite-diagnostics/">Vérifier mes diagnostics</a></li><li><b>Faites l'état des risques vous-même</b> : il est gratuit sur georisques.gouv.fr.</li></ul>
<p><a class="btn" href="{BASE}/devis/">Comparer 3 devis gratuits</a></p>
</div>'''
    urls.append(page("/prix-dpe/", "Prix d'un DPE en 2026 : combien coûte un diagnostic énergétique ?", "Combien coûte un DPE en 2026 ? Estimation selon la surface, prix moyens constatés (appartement, maison, audit énergétique) et conseils pour payer moins cher.", body, [("Prix d'un DPE", "")]))

    # Location
    body = f'''<h1>Puis-je encore louer mon logement avec son DPE ?</h1>
<p class="lead">Les logements les plus énergivores sont peu à peu interdits à la location. Choisissez la classe de votre DPE :</p>
<form class="panel" id="louer" onsubmit="return false">
<fieldset><legend>Classe énergie de votre DPE</legend><div class="chips">{"".join(f'<label><input type="radio" name="cls" value="{c}"><span><b class="cls" style="background:var(--{c});{"color:var(--ink)" if c in "CDE" else ""}">{c}</b></span></label>' for c in "ABCDEFG")}</div></fieldset>
<fieldset><legend>Logement situé</legend>{chips("zone", [("metro", "En métropole"), ("dom", "En outre-mer")])}</fieldset>
</form>
<div id="louer-res" class="res" aria-live="polite"></div>
<div class="narrow">
<h2>Le calendrier en métropole</h2>
<div class="tablewrap"><table><tr><th>Classe DPE</th><th>Location interdite depuis ou à partir du</th></tr>
<tr><td><b class="cls" style="background:var(--G)">G</b></td><td>1er janvier 2025</td></tr><tr><td><b class="cls" style="background:var(--F)">F</b></td><td>1er janvier 2028</td></tr><tr><td><b class="cls" style="background:var(--E);color:var(--ink)">E</b></td><td>1er janvier 2034</td></tr></table></div>
<p>En outre-mer (Guadeloupe, Martinique, Guyane, La Réunion, Mayotte), le calendrier est décalé : classe G interdite au 1er janvier 2028 et classe F au 1er janvier 2031.</p>
<p>L'interdiction vise les nouveaux baux, les renouvellements et les reconductions tacites : un bail en cours n'est pas rompu, mais il ne peut pas être reconduit. Le loyer des logements classés F et G est par ailleurs gelé depuis août 2022.</p>
<h2>Le nouveau calcul de 2026 peut changer votre classe</h2>
<p>Depuis le 1er janvier 2026, le calcul du DPE est plus favorable aux logements chauffés à l'électricité. Un logement classé F peut ainsi passer en E et échapper à l'interdiction de 2028. Si votre DPE a été fait avant 2026 et que vous vous chauffez à l'électricité, vérifiez sa nouvelle classe avant de lancer des travaux.</p>
<p><a class="btn" href="{BASE}/devis/?op=location">Faire refaire mon DPE</a></p>
<p class="src">Sources : loi Climat et résilience (article 6 de la loi du 6 juillet 1989), notaires.fr, service-public.gouv.fr.</p>
</div>'''
    urls.append(page("/dpe-location/", "DPE et location : calendrier d'interdiction G, F, E (2025, 2028, 2034)", "Votre logement classé G, F ou E peut-il encore être loué ? Les dates d'interdiction en métropole et en outre-mer, le gel des loyers et le nouveau calcul du DPE 2026.", body, [("DPE et location", "")]))

    # Validité
    opts = [("dpe", "DPE"), ("audit", "Audit énergétique"), ("elec", "Électricité"), ("gaz", "Gaz"), ("termites", "Termites"), ("erp", "État des risques (ERP)"), ("plombp", "Plomb (avec présence de plomb)"), ("amiantep", "Amiante (avec présence d'amiante)"), ("assai", "Assainissement non collectif")]
    body = f'''<h1>Durée de validité des diagnostics immobiliers</h1>
<p class="lead">Vos diagnostics sont-ils encore valables pour vendre ou louer ? Indiquez la date du rapport :</p>
<form class="panel" id="valide" onsubmit="return false">
<fieldset><legend>Pour</legend>{chips("vop", [("vente", "Une vente"), ("location", "Une location")])}</fieldset>
<div class="grid2"><label class="f">Diagnostic<select id="vdiag"><option value="">Choisir</option>{"".join(f'<option value="{v}">{t}</option>' for v, t in opts)}</select></label>
<label class="f">Date du rapport<input id="vdate" type="date"></label></div>
</form>
<div id="valide-res" class="res" aria-live="polite"></div>
<div class="narrow">
<h2>Le tableau des durées</h2>
<div class="tablewrap"><table><tr><th>Diagnostic</th><th>Vente</th><th>Location</th></tr>
<tr><td>DPE</td><td colspan="2">10 ans (les DPE faits avant le 1er juillet 2021 ne sont plus valables)</td></tr>
<tr><td>Audit énergétique</td><td>5 ans</td><td>Non demandé</td></tr>
<tr><td>Amiante</td><td colspan="2">Illimité sans amiante (si fait depuis le 1er avril 2013), 3 ans s'il y en a</td></tr>
<tr><td>Plomb (CREP)</td><td>Illimité sans plomb, 1 an s'il y en a</td><td>Illimité sans plomb, 6 ans s'il y en a</td></tr>
<tr><td>Électricité, gaz</td><td>3 ans</td><td>6 ans</td></tr>
<tr><td>Termites</td><td>6 mois</td><td>Non demandé</td></tr>
<tr><td>État des risques (ERP)</td><td>6 mois</td><td>6 mois</td></tr>
<tr><td>Assainissement non collectif</td><td>3 ans</td><td>Non demandé</td></tr>
<tr><td>Surface Carrez ou Boutin</td><td colspan="2">Illimité, sauf travaux qui changent la surface</td></tr></table></div>
<p>Pour une vente, chaque diagnostic doit encore être valable le jour de la signature de l'acte chez le notaire, pas seulement au compromis.</p>
<p><a class="btn" href="{BASE}/devis/">Refaire mes diagnostics</a></p>
<p class="src">Sources : service-public.gouv.fr (fiches vente et location), economie.gouv.fr (audit énergétique).</p>
</div>'''
    urls.append(page("/validite-diagnostics/", "Durée de validité des diagnostics immobiliers : DPE, amiante, plomb, électricité", "Votre diagnostic est-il encore valable ? Calculez sa date de fin et consultez le tableau des durées de validité pour une vente ou une location.", body, [("Validité des diagnostics", "")]))

    # Devis
    body = f'<div class="narrow"><h1>Devis de diagnostic immobilier gratuits</h1><p class="lead">Décrivez votre logement : jusqu\'à 3 diagnostiqueurs certifiés de votre secteur vous envoient leur devis. Gratuit, sans engagement.</p>{form_devis()}</div>'
    urls.append(page("/devis/", "Devis diagnostic immobilier gratuit : jusqu'à 3 diagnostiqueurs certifiés", "Recevez gratuitement jusqu'à 3 devis de diagnostiqueurs certifiés près de chez vous pour votre DPE et vos diagnostics de vente ou de location.", body, [("Devis gratuits", "")]))

    # Villes
    body = f'<h1>Diagnostic immobilier par ville</h1><p class="lead">Choisissez votre ville pour connaître les diagnostics à prévoir et recevoir des devis de diagnostiqueurs certifiés du secteur.</p>{villes_html}'
    urls.append(page("/diagnostic-immobilier/", "Diagnostic immobilier par ville : devis de diagnostiqueurs certifiés", "Trouvez un diagnostiqueur immobilier certifié dans votre ville et recevez jusqu'à 3 devis gratuits.", body, [("Par ville", "")]))
    for i, (v, dep) in enumerate(VILLES):
        voisines = [x for x, d in VILLES if d == dep and x != v] or [x for x, _ in VILLES[max(0, i - 2):i + 3] if x != v][:3]
        body = f'''<h1>Diagnostic immobilier à {e(v)}</h1>
<p class="lead">Vous vendez ou louez un logement à {e(v)} ({dep}) ? Voyez les diagnostics obligatoires pour votre bien, puis recevez jusqu'à 3 devis de diagnostiqueurs certifiés qui interviennent à {e(v)}.</p>
{form_devis(v)}
<div class="narrow">
<h2>Combien coûte un diagnostic à {e(v)} ?</h2>
<p>Les prix sont libres. En moyenne en France, un DPE coûte 100 à 160 € pour un studio ou un T2, environ 188 € pour un T3 et environ 245 € pour une maison. Les tarifs à {e(v)} peuvent être plus élevés ou plus bas selon les frais de déplacement et la demande : comparer plusieurs devis est le meilleur moyen de payer le juste prix. <a href="{BASE}/prix-dpe/">Estimer le prix de mon DPE</a></p>
<h2>Les diagnostics à prévoir à {e(v)}</h2>
<p>Ils dépendent de l'année de construction, des installations et de la commune : le plomb pour un logement d'avant 1949, l'amiante pour un permis d'avant juillet 1997, l'électricité et le gaz pour une installation de plus de 15 ans. Les termites et les mérules ne sont obligatoires que si la commune est dans une zone fixée par arrêté préfectoral : votre diagnostiqueur ou la mairie de {e(v)} vous le dira. <a href="{BASE}/">Faire le test en 1 minute</a></p>
{PROBAND}
{('<h2>Autres villes proches</h2><p>' + " · ".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(x)}/">{e(x)}</a>' for x in voisines) + '</p>') if voisines else ''}
</div>'''
        urls.append(page(f"/diagnostic-immobilier/{slug(v)}/", f"Diagnostic immobilier à {v} : devis gratuits de diagnostiqueurs certifiés", f"DPE, amiante, plomb, électricité à {v} ({dep}) : diagnostics obligatoires, prix moyens et jusqu'à 3 devis gratuits de diagnostiqueurs certifiés.", body, [("Par ville", "/diagnostic-immobilier/"), (v, "")]))

    # Diagnostiqueurs : page de recrutement
    exemple = '<div class="demande ex"><span class="ex-tag">Exemple de demande</span><b>Maison de 110 m² à Vienne (38200)</b><br><span class="note">Vente · construite entre 1949 et 1997 · sous 15 jours</span><br>Diagnostics : DPE, amiante, électricité, gaz, termites<br><span class="btn" style="margin-top:10px;pointer-events:none">Voir le contact (1 crédit)</span></div>'
    body = f'''<section class="hero pro-hero"><div>
<h1>Des clients près de chez vous, sans démarcher</h1>
<p class="lead">Diagnostiqueur immobilier certifié ? Recevez les demandes de devis des particuliers de vos départements : vente, location, DPE, audit, packs complets.</p>
<ul class="trust"><li>Inscription gratuite</li><li>3 contacts offerts</li><li>Sans abonnement, sans engagement</li></ul>
<div class="panel inscr"><h2>Créer mon compte gratuit</h2><div id="pro" data-redirect="{BASE}/espace-pro/"><p class="note">Chargement...</p></div></div>
</div>{exemple}</section>
<h2>Comment ça marche</h2>
<ol class="steps"><li><b>Créez votre compte avec votre e-mail.</b> Pas de mot de passe : un code vous est envoyé.</li><li><b>Indiquez vos départements et votre numéro de certification.</b> Nous le vérifions dans l'annuaire officiel des diagnostiqueurs, en général sous 24 heures.</li><li><b>Recevez une alerte à chaque demande</b> de votre secteur, avec le détail du logement : type, surface, année, diagnostics, délai.</li><li><b>Débloquez les contacts qui vous intéressent.</b> Vous appelez le client et lui envoyez votre devis.</li></ol>
<h2>Pourquoi s'inscrire</h2>
<div class="cards">
<div class="card"><b>Des demandes qualifiées</b><span>Chaque demande précise le logement et les diagnostics voulus : vous savez avant d'appeler si elle vous intéresse.</span></div>
<div class="card"><b>3 diagnostiqueurs au maximum</b><span>Une demande n'est jamais vendue à tout le monde. Moins de concurrence, plus de chances de signer.</span></div>
<div class="card"><b>Vous payez seulement ce que vous prenez</b><span>Pas d'abonnement : 1 crédit par contact débloqué. Vos 3 premiers contacts sont offerts.</span></div>
<div class="card"><b>Seuls les certifiés</b><span>Chaque inscription est vérifiée à la main dans l'annuaire officiel. Les clients savent qu'ils parlent à un professionnel certifié.</span></div>
</div>
<h2>Questions fréquentes</h2>
<details><summary>Combien ça coûte ?</summary><p>L'inscription est gratuite et vous recevez 3 crédits offerts, soit 3 contacts. Ensuite, chaque contact débloqué coûte 1 crédit, sans abonnement. Les packs de crédits seront proposés prochainement.</p></details>
<details><summary>Pourquoi vérifier mon numéro de certification ?</summary><p>Seul un diagnostiqueur certifié peut réaliser des diagnostics immobiliers. Nous vérifions chaque numéro dans l'annuaire officiel du ministère du Logement avant d'activer le compte : c'est ce qui garantit la qualité du service pour les clients et pour vous.</p></details>
<details><summary>Où viennent les demandes ?</summary><p>De particuliers qui vendent ou louent un logement et qui demandent des devis sur notre site, après avoir utilisé nos outils gratuits (diagnostics obligatoires, prix du DPE, location selon le DPE).</p></details>
<details><summary>Puis-je supprimer mon compte ?</summary><p>Oui, à tout moment, en un clic depuis votre espace. Vos données sont alors effacées.</p></details>
<p style="margin-top:28px"><a class="btn" href="#pro">Créer mon compte gratuit</a></p>'''
    page("/diagnostiqueurs/", "Diagnostiqueurs immobiliers : recevez des demandes de clients", "Diagnostiqueur immobilier certifié ? Recevez gratuitement les demandes de devis des particuliers de vos départements. Inscription gratuite, 3 contacts offerts, sans abonnement.", body, [("Diagnostiqueurs", "")], js="pro.js")

    page("/espace-pro/", "Espace diagnostiqueur", "Connectez-vous à votre espace diagnostiqueur pour voir les demandes de devis de votre secteur.", f'<div class="narrow"><h1>Espace diagnostiqueur</h1><div id="pro"><p class="note">Chargement...</p></div><noscript>Activez JavaScript pour vous connecter.</noscript></div>', [("Espace pro", "")], js="pro.js")

    # Légal
    page("/mentions-legales/", "Mentions légales", "Mentions légales du site " + NOM + ".", f'''<div class="narrow"><h1>Mentions légales</h1>
<h2>Éditeur</h2><p>Jérémy Dacier-Jury, 9 passage des Tisserands, 38790 Charantonnay, France. Contact : contact@pdfdemarches.fr. Directeur de la publication : Jérémy Dacier-Jury.</p>
<h2>Hébergement</h2><p>Site : GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Demandes de devis : Supabase, données hébergées dans l'Union européenne.</p>
<h2>Indépendance et responsabilité</h2><p>{NOM} est un site indépendant, sans lien avec l'administration. Les règles et les prix sont donnés à titre indicatif d'après les sources officielles citées ; la réglementation peut évoluer. Les diagnostics sont réalisés par des diagnostiqueurs certifiés indépendants, seuls responsables de leurs prestations et de leurs devis. Le numéro de certification de chaque diagnostiqueur inscrit est vérifié dans l'annuaire officiel du ministère du Logement avant l'activation de son compte.</p></div>''', [("Mentions légales", "")])
    page("/confidentialite/", "Confidentialité et données personnelles", "Comment " + NOM + " utilise les données de vos demandes de devis.", f'''<div class="narrow"><h1>Confidentialité</h1>
<h2>Ce que nous collectons</h2><p>Quand vous demandez des devis : la description de votre logement, votre nom, votre téléphone, votre e-mail et votre ville. Les outils (quels diagnostics, prix, validité) fonctionnent dans votre navigateur : vos réponses ne sont pas enregistrées.</p>
<h2>Pourquoi</h2><p>Uniquement pour transmettre votre demande à 3 diagnostiqueurs certifiés au maximum, avec votre accord, afin qu'ils vous envoient un devis. Vos coordonnées ne sont jamais vendues à d'autres entreprises ni utilisées pour de la publicité.</p>
<h2>Combien de temps</h2><p>Les demandes sont effacées au bout de 12 mois. Les diagnostiqueurs qui vous ont contacté sont responsables des données que vous leur confiez ensuite.</p>
<h2>Vos droits</h2><p>Vous pouvez demander l'accès, la correction ou la suppression de vos données à contact@pdfdemarches.fr. Vous pouvez aussi saisir la CNIL.</p>
<h2>Diagnostiqueurs</h2><p>Les informations des diagnostiqueurs inscrits (e-mail, nom, entreprise, certification, départements) servent à leur envoyer les demandes de leur secteur. Ils peuvent supprimer leur compte eux-mêmes à tout moment depuis leur espace.</p></div>''', [("Confidentialité", "")])

    # Favicon, robots, sitemap
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">' + "".join(f'<rect x="3" y="{3 + 4 * k}" width="{12 + 3 * k}" height="3" rx="1.5" fill="{c}"/>' for k, c in enumerate(["#00824A", "#4BA84A", "#B6CF3E", "#F2E52B", "#F5B52A", "#EC7A23", "#D7261E"])) + "</svg>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls) + "</urlset>\n")
    print(len(urls), "pages indexables")


if __name__ == "__main__":
    build()
