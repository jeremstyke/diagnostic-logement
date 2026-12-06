#!/usr/bin/env python3
# Diagnostic Logement (5 déc 2026, décision de Jeremy) : site de diagnostic immobilier.
# Outils gratuits (quels diagnostics, prix du DPE, location selon le DPE, validité), pages par ville,
# demandes de devis et inscription des diagnostiqueurs (fonction Supabase dl-demandes).
# Dépôt jeremstyke/diagnostic-logement : sources dans src/, site généré dans docs/ (GitHub Pages).
# Publié sur https://diagnostic-logement.fr (DL_DOMAINE=0 pour l ancienne adresse github.io).
import html, json, os, re, shutil, sys, unicodedata
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guides import GUIDES
import illus
from datetime import date

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "..", "docs")
# Domaine acheté par Jeremy le 5 déc 2026. DOMAINE = True dès que le DNS de diagnostic-logement.fr répond (site, sitemap, indexation, CNAME).
DOMAINE = os.environ.get("DL_DOMAINE", "1") == "1"
BASE = "" if DOMAINE else "/diagnostic-logement"
SITE = "https://diagnostic-logement.fr" if DOMAINE else "https://jeremstyke.github.io" + BASE
NOM = "Diagnostic Logement"
TODAY = date.today().isoformat()
# Tant que le site est sur jeremstyke.github.io, pas d'indexation (sinon doublon quand il passera sur son domaine).
INDEX = DOMAINE
NOINDEX = {"/espace-pro/", "/annuler-ma-demande/"}  # pages privées : jamais indexées
INDEXNOW = "ec8826ab7b4097b0737ee4a1aa98da06"  # clé IndexNow (publique par nature)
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


def partage(titre):
    """Boutons de partage : le bouton principal ouvre le partage du téléphone, sinon les liens directs restent visibles."""
    ico = {
        "wa": '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.9s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.3.5-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1.9 2 1.2 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.1 1.3z"/>',
        "fb": '<path d="M14 8V6.3c0-.8.5-1 .9-1H17V2h-3c-3.3 0-4 2.4-4 4v2H8v3.4h2V22h4V11.4h2.7L17 8h-3z"/>',
        "in": '<path d="M4.5 3a2 2 0 1 1 0 4 2 2 0 0 1 0-4zM3 8.5h3V21H3zM9 8.5h2.9v1.7c.4-.8 1.4-2 3.6-2 3.1 0 3.5 2 3.5 4.6V21h-3v-7.3c0-1.3 0-2.8-1.8-2.8s-2.1 1.3-2.1 2.7V21H9z"/>',
        "x": '<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.4l4.4 5.8zm-1.1 16.2h1.7L7.4 4.7H5.6z"/>',
        "mail": '<path d="M3 5h18v14H3z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="m3 6 9 7 9-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
        "lien": '<path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
        "part": '<path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>',
    }
    def b(k, cls, lib, extra=""):
        return f'<a class="pt-{cls}" {extra} aria-label="{lib}" title="{lib}"><svg viewBox="0 0 24 24" aria-hidden="true">{ico[k]}</svg></a>'
    return (f'<div class="partage" data-titre="{e(titre)}"><button type="button" class="pt-natif"><svg viewBox="0 0 24 24" aria-hidden="true">{ico["part"]}</svg>Partager</button>'
            + b("wa", "wa", "Partager sur WhatsApp", 'data-r="wa"') + b("fb", "fb", "Partager sur Facebook", 'data-r="fb"')
            + b("in", "in", "Partager sur LinkedIn", 'data-r="in"') + b("x", "x", "Partager sur X", 'data-r="x"')
            + b("mail", "mail", "Envoyer par e-mail", 'data-r="mail"') + b("lien", "lien", "Copier le lien", 'data-r="lien" role="button" tabindex="0"')
            + '<span class="pt-ok" role="status"></span></div>')


def llms():
    """Fichier pour les assistants IA (llms.txt) : ce que fait le site et ses pages utiles."""
    l = [f"# {NOM}", "", "> Site français gratuit sur les diagnostics immobiliers (DPE, amiante, plomb, électricité, gaz, loi Carrez...). Outils pour savoir quels diagnostics sont obligatoires, leur prix et leur durée de validité, guides vérifiés sur les sources officielles, et demande de devis gratuite auprès de diagnostiqueurs certifiés dont chaque inscription est vérifiée à la main.", "",
         "## Outils gratuits", f"- [Quels diagnostics pour mon logement ?]({SITE}/) : questionnaire en 7 questions pour une vente ou une location",
         f"- [Prix d'un DPE]({SITE}/prix-dpe/) : estimation selon la surface et le type de logement",
         f"- [Trouver le DPE d'une adresse]({SITE}/dpe-adresse/) : DPE enregistrés à une adresse (base officielle de l'ADEME), classe, date et validité",
         f"- [Puis-je louer mon logement ?]({SITE}/dpe-location/) : interdictions de louer selon la classe DPE et le calendrier",
         f"- [Validité des diagnostics]({SITE}/validite-diagnostics/) : durée de validité de chaque diagnostic",
         f"- [Devis gratuits]({SITE}/devis/) : jusqu'à 3 devis de diagnostiqueurs certifiés et vérifiés près de chez soi", "", "## Guides"]
    l += [f"- [{g['h1']}]({SITE}/guides/{g['slug']}/) : {g['desc']}" for g in GUIDES]
    l += ["", "## Par ville", f"- [Diagnostic immobilier par ville]({SITE}/diagnostic-immobilier/) : {len(VILLES)} villes de France",
          "", "## Professionnels", f"- [Espace diagnostiqueurs]({SITE}/diagnostiqueurs/) : inscription gratuite des diagnostiqueurs certifiés, vérification manuelle de la certification, charte de qualité",
          f"- [Charte des professionnels]({SITE}/charte-professionnels/)", "", "## Informations",
          f"- [Mentions légales]({SITE}/mentions-legales/)", f"- [Confidentialité]({SITE}/confidentialite/)", ""]
    return "\n".join(l)


def carte():
    """Carte de France cliquable (contour Natural Earth, projection simple) : un point par ville, avec un menu de secours."""
    c = json.load(open(os.path.join(ROOT, "carte.json")))
    pts = sorted(c["pts"], key=lambda x: x[0] == "Paris")
    dots = "".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(n)}/" class="pt"><title>Diagnostic immobilier à {e(n)}</title><circle cx="{x}" cy="{y}" r="9"/>' + (f'<text x="{float(x) + (-11 if n in GAUCHE else 11)}" y="{float(y) + (-16 if n == 'Lyon' else 6)}"{" text-anchor=\"end\"" if n in GAUCHE else ""}>{e(n)}</text>' if n in LABELS else "") + "</a>" for n, x, y in pts)
    sel = '<label class="f carte-sel">Ou choisissez votre ville<select onchange="if(this.value)location.href=this.value"><option value="">Votre ville</option>' + "".join(f'<option value="{BASE}/diagnostic-immobilier/{slug(v)}/">{e(v)}</option>' for v, _ in sorted(VILLES, key=lambda x: slug(x[0]))) + "</select></label>"
    return f'<div class="carte"><svg viewBox="-30 -10 {c["W"] + 110} {c["H"] + 20}" role="img" aria-label="Carte de France des villes"><path class="fr" d="{c["d"]}"/>{dots}</svg>{sel}</div>'


OG = {}


def og_nom(path):
    return (path.strip("/").replace("/", "-") or "accueil")


def page(path, title, desc, body, crumbs=None, ld=None, js="", og=None):
    url = SITE + path
    nom = og_nom(path)
    OG[nom] = og or (title.split(" : ")[0], "Diagnostic immobilier")
    ogimg = f"{SITE}/og/{nom}.png"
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
<meta name="google-site-verification" content="TvT_sLiFv0v2jP-pdjCZZsUcxGgAlXvDD63rj_BiB4s">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{"" if INDEX and path not in NOINDEX else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NOM}"><meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{ogimg}">
<meta name="theme-color" content="#0B6E5C">
<link rel="icon" href="{BASE}/assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{BASE}/assets/style.css?v=20">
<script>window.DL_BASE="{BASE}"</script>
<script src="{BASE}/assets/app.js?v=6" defer></script><script src="{BASE}/assets/assistant.js?v=1" defer></script>{f'<script src="{BASE}/assets/{js}?v=17" defer></script>' if js else ""}
{ldj}
</head>
<body>
<header class="top"><div class="wrap bar">
<a class="logo" href="{BASE}/">{LOGO}<span>{NOM}</span></a>
<a class="hd-pro" href="{BASE}/diagnostiqueurs/"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="2"/><path d="M4 21c0-4.4 3.6-7 8-7s8 2.6 8 7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>Espace pro</a>
<a class="btn hd-cta" href="{BASE}/devis/">Devis gratuits</a>
</div><nav class="main" aria-label="Menu"><div class="wrap"><a href="{BASE}/">Quels diagnostics ?</a><a href="{BASE}/prix-dpe/">Prix du DPE</a><a href="{BASE}/dpe-adresse/">DPE d'une adresse</a><a href="{BASE}/dpe-location/">DPE et location</a><a href="{BASE}/validite-diagnostics/">Validité</a><a href="{BASE}/guides/">Guides</a><a href="{BASE}/diagnostic-immobilier/">Par ville</a></div></nav></header>
<main class="wrap">
{cr}
{body}
</main>
<footer><div class="wrap"><div class="cols">
<div><b>Outils gratuits</b><a href="{BASE}/">Quels diagnostics pour mon logement ?</a><a href="{BASE}/prix-dpe/">Prix d'un DPE</a><a href="{BASE}/dpe-adresse/">Trouver le DPE d'une adresse</a><a href="{BASE}/dpe-location/">Puis-je louer mon logement ?</a><a href="{BASE}/validite-diagnostics/">Validité des diagnostics</a><a href="{BASE}/guides/">Tous les guides</a></div>
<div><b>Diagnostic par ville</b>{"".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(v)}/">{e(v)}</a>' for v, _ in VILLES[:8])}<a href="{BASE}/diagnostic-immobilier/">Toutes les villes</a></div>
<div><b>{NOM}</b><a href="{BASE}/devis/">Demander des devis</a><a href="{BASE}/diagnostiqueurs/">Vous êtes diagnostiqueur ?</a><a href="{BASE}/espace-pro/">Espace pro</a><a href="{BASE}/partenaires/">Devenir partenaire</a><a href="{BASE}/mentions-legales/">Mentions légales</a><a href="{BASE}/confidentialite/">Politique de confidentialité</a><a href="{BASE}/conditions-utilisation/">Conditions d'utilisation</a><a href="{BASE}/conditions-professionnels/">Conditions des professionnels</a><a href="{BASE}/charte-professionnels/">Charte des diagnostiqueurs</a></div>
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


def champ_commune(ville="", label="Commune du logement"):  # noqa
    return f'''<div class="commune f"><span>{label}</span><div class="c-ligne"><input class="c-saisie" value="{e(ville)}" placeholder="Code postal ou nom de la ville" autocomplete="off" aria-label="{label}"><button type="button" class="c-loc">Me localiser</button></div><ul class="c-liste" hidden></ul>
<input type="hidden" name="insee"><input type="hidden" name="cp"><input type="hidden" name="ville"></div>'''


def tuiles(name, opts):
    """Grandes cases à cocher avec pictogramme (choix unique)."""
    out = ""
    for v, t, ico in opts:
        out += f'<label class="tuile"><input type="radio" name="{name}" value="{v}" required><span><svg viewBox="0 0 24 24" aria-hidden="true">{ICO[ico]}</svg>{t}</span></label>'
    return f'<div class="tuiles">{out}</div>'


ICO = {'vente': '<path d="M3 12l9-8 9 8M5 10v10h14V10" /><path d="M10 20v-6h4v6"/>', 'location': '<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M17 6l3 3M15 8l2 2"/>', 'autre': '<path d="M4 20h16M6 16l8-8 4 4-8 8H6z"/><path d="M14 8l2-2 4 4-2 2"/>', 'appartement': '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M9 7h2M13 7h2M9 11h2M13 11h2M9 15h2M13 15h2"/>', 'maison': '<path d="M3 11l9-7 9 7"/><path d="M5 10v10h14V10"/><rect x="10" y="14" width="4" height="6"/>', 'local': '<rect x="3" y="8" width="18" height="12" rx="1"/><path d="M3 8l2-4h14l2 4M9 20v-5h6v5"/>'}


def pastilles(name, opts, multi=False):
    typ = "checkbox" if multi else "radio"
    return '<div class="chips">' + "".join(f'<label><input type="{typ}" name="{name}" value="{v}"><span>{t}</span></label>' for v, t in opts) + "</div>"


def form_devis(ville=""):
    """Formulaire de devis en 3 étapes (projet, logement, coordonnées). Sans JavaScript, tout s'affiche d'un bloc."""
    return f'''<form class="panel devis" id="devis" data-api="devis" data-etapes="3" data-merci="Votre demande est envoyée." data-merci2="Des diagnostiqueurs certifiés et vérifiés de votre secteur vont vous contacter avec leur devis, en général sous 48 heures. Un e-mail de confirmation vient de vous être envoyé. Vous restez libre de choisir, sans engagement.">
<div class="d-tete"><h2>Recevez jusqu'à 3 devis gratuits</h2><p class="verif">Diagnostiqueurs certifiés et vérifiés dans l'annuaire officiel</p>
<div class="d-prog" aria-hidden="true"><i></i><i></i><i></i></div><p class="d-num">Étape <b>1</b> sur 3</p></div>
<fieldset class="etape" data-n="1"><legend class="d-leg">Votre projet</legend>
<p class="d-q">Vous voulez</p>{tuiles("op", [("vente", "Vendre", "vente"), ("location", "Louer", "location"), ("autre", "Autre projet", "autre")])}
<p class="d-q">Le logement est</p>{tuiles("type", [("appartement", "Un appartement", "appartement"), ("maison", "Une maison", "maison"), ("autre", "Un local, un immeuble", "local")])}
{champ_commune(ville, "Où se trouve-t-il ?")}
<div class="d-nav"><button type="button" class="btn full d-suiv">Continuer</button></div>
</fieldset>
<fieldset class="etape" data-n="2"><legend class="d-leg">Le logement</legend>
<div class="grid2"><label class="f">Surface<span class="d-unite"><input name="surface" inputmode="numeric" maxlength="5" required placeholder="Exemple : 75"><b>m²</b></span></label>
<label class="f">Année de construction<select name="annee" required><option value="">Choisir</option><option value="avant1949">Avant 1949</option><option value="1949-1997">De 1949 à juin 1997</option><option value="apres1997">Après juillet 1997</option><option value="nsp">Je ne sais pas</option></select></label></div>
<p class="d-q">Diagnostics souhaités</p>{pastilles("diags", [("tous", "Tous les obligatoires"), ("dpe", "DPE"), ("audit", "Audit énergétique"), ("amiante", "Amiante"), ("plomb", "Plomb"), ("elec", "Électricité"), ("gaz", "Gaz"), ("termites", "Termites"), ("carrez", "Carrez ou Boutin")], True)}
<p class="note">Vous ne savez pas ? Choisissez « Tous les obligatoires » : le diagnostiqueur vérifiera.</p>
<p class="d-q">Pour quand ?</p>{pastilles("delai", [("urgent", "Au plus vite"), ("15j", "Sous 15 jours"), ("1mois", "Dans le mois"), ("info", "Je me renseigne")])}
<div class="d-nav"><button type="button" class="btn ghost d-prec">Retour</button><button type="button" class="btn d-suiv">Continuer</button></div>
</fieldset>
<fieldset class="etape" data-n="3"><legend class="d-leg">Vos coordonnées</legend>
<p class="d-recap" aria-live="polite"></p>
<label class="f">Nom<input name="nom" required autocomplete="name"></label>
<div class="grid2"><label class="f">Téléphone<input name="tel" type="tel" required autocomplete="tel"></label>
<label class="f">E-mail<input name="email" type="email" required autocomplete="email"></label></div>
<label class="f">Précisions (facultatif)<textarea name="message" rows="3" maxlength="800" placeholder="Accès, disponibilités, sous-sol..."></textarea></label>
<input class="hp" name="site" tabindex="-1" autocomplete="off" aria-hidden="true">
<label class="consent"><input type="checkbox" name="accord" value="oui"> <span>J'accepte que ma demande et mes coordonnées soient transmises à 3 diagnostiqueurs certifiés au maximum, pour qu'ils me contactent avec leur devis. <a href="{BASE}/confidentialite/">En savoir plus</a></span></label>
<div class="d-nav"><button type="button" class="btn ghost d-prec">Retour</button><button class="btn" type="submit">Recevoir mes devis</button></div>
<p class="status" role="status" aria-live="polite"></p>
<p class="note">Gratuit et sans engagement. Vos coordonnées ne sont jamais vendues à d'autres entreprises ni utilisées pour de la publicité.</p>
</fieldset>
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
<h2>Nos guides</h2>
<div class="cards">{"".join(f'<a class="card" href="{BASE}/guides/{g["slug"]}/"><b>{e(g["h1"])}</b></a>' for g in GUIDES[:4])}</div>
<p><a href="{BASE}/guides/">Tous les guides</a></p>
<h2>Comment ça marche</h2>
<ol class="steps"><li><b>Vous décrivez votre logement</b> en une minute : ville, surface, année, vente ou location.</li><li><b>Des diagnostiqueurs certifiés de votre secteur</b> reçoivent votre demande. Trois au maximum, pour ne pas être harcelé. Chaque professionnel est vérifié à la main dans l'annuaire officiel des diagnostiqueurs certifiés et a signé notre <a href="{BASE}/charte-professionnels/">charte</a> avant de pouvoir vous contacter.</li><li><b>Ils vous envoient leur devis</b>, en général sous 48 heures. Vous comparez et choisissez librement.</li></ol>
{PROBAND}
<h2>Diagnostic immobilier dans votre ville</h2>
{villes_html}
{SOURCES}'''
    urls.append(page("/", "Diagnostic immobilier : diagnostics obligatoires et devis gratuits", "Vente ou location : connaissez vos diagnostics obligatoires en 1 minute (DPE, amiante, plomb, électricité, gaz) et recevez jusqu'à 3 devis gratuits de diagnostiqueurs certifiés.", body, ld=[org], og=('Vos diagnostics immobiliers, au juste prix', 'Devis gratuits')))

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
    urls.append(page("/prix-dpe/", "Prix d'un DPE en 2026 : combien coûte un diagnostic énergétique ?", "Combien coûte un DPE en 2026 ? Estimation selon la surface, prix moyens constatés (appartement, maison, audit énergétique) et conseils pour payer moins cher.", body, [("Prix d'un DPE", "")], og=('Combien coûte un DPE en 2026 ?', 'Outil gratuit')))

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
    urls.append(page("/dpe-location/", "DPE et location : calendrier d'interdiction G, F, E (2025, 2028, 2034)", "Votre logement classé G, F ou E peut-il encore être loué ? Les dates d'interdiction en métropole et en outre-mer, le gel des loyers et le nouveau calcul du DPE 2026.", body, [("DPE et location", "")], og=('Puis-je encore louer mon logement avec son DPE ?', 'Outil gratuit')))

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
    # Outil DPE par adresse (6 déc 2026) : base Adresse nationale (api-adresse.data.gouv.fr) + base DPE de l'ADEME (open data, licence Etalab),
    # interrogées directement depuis le navigateur (CORS ouvert), aucune donnée stockée chez nous.
    faq_adr = [("Où trouver le DPE d'un logement ?", "Tous les DPE réalisés depuis juillet 2021 sont enregistrés par l'ADEME et publiés en données ouvertes. Cet outil les recherche à partir de l'adresse. Le propriétaire doit aussi remettre le DPE complet lors d'une vente ou d'une location."),
               ("Pourquoi je ne trouve pas de DPE à mon adresse ?", "Soit aucun DPE n'a été fait depuis juillet 2021, soit l'adresse a été mal saisie par le diagnostiqueur. Les DPE plus anciens ne sont plus valables depuis le 1er janvier 2025 : il faut en refaire un pour vendre ou louer."),
               ("Un DPE trouvé ici est-il encore valable ?", "Un DPE réalisé depuis juillet 2021 est valable 10 ans. La date de fin de validité est indiquée pour chaque DPE trouvé."),
               ("Dans un immeuble, comment savoir quel DPE est le mien ?", "Un immeuble peut avoir un DPE par appartement. Repérez le vôtre grâce à la surface, à l'étage et au complément d'adresse indiqués pour chaque DPE.")]
    body = f'''<div class="narrow"><h1>Trouver le DPE d'un logement par son adresse</h1>
<p class="lead">Tapez une adresse : vous voyez gratuitement les DPE enregistrés à cette adresse, leur classe énergie, leur date et s'ils sont encore valables.</p>
<div class="panel" id="dpeadr"><label class="f" for="adr-q">Adresse du logement</label><div class="c-ligne"><input id="adr-q" class="c-saisie" placeholder="Exemple : 12 rue de la République, Lyon" autocomplete="off" role="combobox" aria-expanded="false" aria-controls="adr-l" aria-autocomplete="list"><button type="button" class="c-loc" id="adr-loc">Me localiser</button></div>
<ul class="c-liste" id="adr-l" role="listbox" hidden></ul><p class="note">Source : base des DPE de l'ADEME (données publiques, DPE réalisés depuis juillet 2021) et Base Adresse Nationale.</p></div>
<div id="adr-res" aria-live="polite"></div>
<h2>Questions fréquentes</h2>{"".join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(r)}</p></details>' for q, r in faq_adr)}
<p class="src">Sources : <a href="https://observatoire-dpe-audit.ademe.fr/" rel="noopener">observatoire DPE de l'ADEME</a>, <a href="https://www.data.gouv.fr/dataservices/api-dpe-logements" rel="noopener">API DPE logements (data.gouv.fr)</a>, <a href="https://adresse.data.gouv.fr/" rel="noopener">Base Adresse Nationale</a>.</p></div>'''
    ld = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in faq_adr]}]
    urls.append(page("/dpe-adresse/", "DPE par adresse : retrouver gratuitement le DPE d'un logement", "Retrouvez gratuitement le DPE d'un logement à partir de son adresse : classe énergie, date, validité et consommation, d'après la base officielle de l'ADEME.", body, [("DPE d'une adresse", "")], ld=ld, js="dpe-adresse.js", og=("Retrouvez le DPE d'un logement par son adresse", "Outil gratuit")))

    urls.append(page("/validite-diagnostics/", "Durée de validité des diagnostics immobiliers : DPE, amiante, plomb, électricité", "Votre diagnostic est-il encore valable ? Calculez sa date de fin et consultez le tableau des durées de validité pour une vente ou une location.", body, [("Validité des diagnostics", "")], og=('Mon diagnostic est-il encore valable ?', 'Outil gratuit')))

    # Guides
    MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    df = lambda d: f"{int(d[8:10])} {MOIS[int(d[5:7]) - 1]} {d[:4]}"
    cartes = "".join(f'<a class="card card-img" href="{BASE}/guides/{g["slug"]}/"><img src="{BASE}/og/guides-{g["slug"]}-bandeau.webp" width="1200" height="480" alt="" loading="lazy"><b>{e(g["h1"])}</b><span>{e(g["desc"][:120])}...</span></a>' for g in reversed(GUIDES))
    urls.append(page("/guides/", "Guides du diagnostic immobilier : DPE, amiante, Carrez, audit", "Tous nos guides pour comprendre les diagnostics immobiliers : nouveau DPE 2026, loi Carrez, audit énergétique, amiante, électricité.", f'<h1>Guides du diagnostic immobilier</h1><p class="lead">Des explications claires, vérifiées sur les sources officielles, pour comprendre vos diagnostics avant de vendre ou de louer.</p><div class="cards">{cartes}</div>', [("Guides", "")], og=('Les guides du diagnostic immobilier', 'Guides')))
    BANDE_CLIENT = '''<section class="pro-band" style="margin:30px 0"><div><b>Besoin de ce diagnostic ?</b><span>Recevez jusqu'à 3 devis de diagnostiqueurs certifiés et vérifiés près de chez vous. Gratuit, sans engagement.</span></div><a class="btn" href="{B}/devis/">Devis gratuits</a></section>'''.replace("{B}", BASE)
    PART = f'''<p class="note" style="margin-top:-14px">Vous êtes un centre de formation, un assureur ou un éditeur de logiciel pour diagnostiqueurs ? <a href="{BASE}/partenaires/">Devenez partenaire</a> et faites-vous connaître des diagnostiqueurs qui se lancent.</p>'''
    BANDE_PRO = f'''<section class="pro-band" style="margin:30px 0"><div><b>Vous êtes diagnostiqueur certifié ?</b><span>Recevez les demandes de devis des particuliers de votre secteur. Inscription gratuite, 3 contacts offerts, sans abonnement.</span></div><a class="btn" href="{BASE}/diagnostiqueurs/">Créer mon compte gratuit</a></section>'''
    for g in GUIDES:
        url = f"{SITE}/guides/{g['slug']}/"
        faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(r)}</p></details>" for q, r in g["faq"])
        autres = [x for x in GUIDES if x is not g and x.get("public", "") == g.get("public", "")][:3] or [x for x in GUIDES if x is not g][:3]
        corps = g["corps"].replace("{BASE}", BASE)
        t = illus.theme(g["slug"])
        OG[f"guides-{g['slug']}-bandeau"] = (g["h1"], "bandeau", t)
        body = f'''<article class="narrow guide"><h1>{e(g["h1"])}</h1>
<p class="maj">Mis à jour le {df(g["date"])} · Vérifié sur les sources officielles</p>
<figure class="g-img"><img src="{BASE}/og/guides-{g['slug']}-bandeau.webp" width="1200" height="480" alt="Illustration : {e(illus.LIBELLES[t].lower())}" fetchpriority="high"></figure>
{partage(g["h1"])}
<p class="lead">{e(g["chapo"])}</p>
{corps}
{BANDE_PRO + PART if g.get("public") == "pro" else BANDE_CLIENT}
<h2>Questions fréquentes</h2>{faq}
<div class="partage-fin"><b>Ce guide vous a aidé ? Partagez-le</b>{partage(g["h1"])}</div>
<p class="src">Sources : {" ; ".join(e(x) for x in g["sources"])}.</p>
<h2>À lire aussi</h2><div class="cards">{"".join(f'<a class="card" href="{BASE}/guides/{x["slug"]}/"><b>{e(x["h1"])}</b></a>' for x in autres)}</div>
</article>'''
        ld = [{"@type": "Article", "headline": g["h1"], "description": g["desc"], "datePublished": g["date"], "dateModified": g["date"], "author": {"@type": "Organization", "name": NOM}, "publisher": {"@type": "Organization", "name": NOM}, "mainEntityOfPage": url},
              {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": r}} for q, r in g["faq"]]}]
        urls.append(page(f"/guides/{g['slug']}/", g["titre"], g["desc"], body, [("Guides", "/guides/"), (g["h1"][:40] + ("..." if len(g["h1"]) > 40 else ""), "")], ld=ld, og=(g["h1"], "Guide", t)))

    # Devis
    body = f'<div class="narrow"><h1>Devis de diagnostic immobilier gratuits</h1><p class="lead">Décrivez votre logement : jusqu\'à 3 diagnostiqueurs certifiés de votre secteur vous envoient leur devis. Gratuit, sans engagement.</p>{form_devis()}</div>'
    urls.append(page("/devis/", "Devis diagnostic immobilier et DPE gratuit : 3 diagnostiqueurs certifiés", "Recevez gratuitement jusqu'à 3 devis de diagnostiqueurs certifiés près de chez vous pour votre DPE et vos diagnostics de vente ou de location.", body, [("Devis gratuits", "")], og=("Jusqu'à 3 devis de diagnostiqueurs vérifiés", 'Devis gratuits')))

    # Villes
    body = f'<h1>Diagnostic immobilier par ville</h1><p class="lead">Choisissez votre ville pour connaître les diagnostics à prévoir et recevoir des devis de diagnostiqueurs certifiés du secteur.</p>{villes_html}'
    urls.append(page("/diagnostic-immobilier/", "Diagnostic immobilier par ville : devis de diagnostiqueurs certifiés", "Trouvez un diagnostiqueur immobilier certifié dans votre ville et recevez jusqu'à 3 devis gratuits.", body, [("Par ville", "")], og=('Diagnostic immobilier dans votre ville', 'Devis gratuits')))
    ANN = json.load(open(os.path.join(os.path.dirname(__file__), "annuaire.json"), encoding="utf-8"))
    ANNV = {x[0]: x[1:] for x in ANN["villes"]}
    ANND = date.fromisoformat(ANN["date"])
    MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
    def nb(n): return f"{n:,}".replace(",", "\u202f")
    def bloc_annuaire(v, dep):
        t = ANNV.get(v)
        if not t: return ""
        tot, dpe, ami, plo, ele, gaz, ter, aud = t
        lignes = [("DPE", dpe), ("Amiante", ami), ("Plomb", plo), ("Électricité", ele), ("Gaz", gaz), ("Termites", ter), ("Audit énergétique", aud)]
        mx = max(x for _, x in lignes) or 1
        barres = "".join(f'<li><span>{l}</span><i style="--p:{round(100 * x / mx)}%"></i><b>{nb(x)}</b></li>' for l, x in lignes)
        rare = [l for l, x in lignes if x < 15 and l != "Audit énergétique"]
        conseil = f" Attention, peu de diagnostiqueurs sont certifiés pour {' et '.join(x.lower() for x in rare)} dans le secteur : demandez vos devis tôt." if rare else ""
        return f'''<h2>Combien de diagnostiqueurs certifiés autour de {e(v)} ?</h2>
<p>D'après l'annuaire officiel du ministère du Logement, <b>{nb(tot)} diagnostiqueurs</b> ont au moins une certification valable et sont installés à moins de {ANN["rayon"]} km de {e(v)} ({ANND.day} {MOIS[ANND.month - 1]} {ANND.year}). Nombre de diagnostiqueurs certifiés par domaine :</p>
<ul class="annu">{barres}</ul>
<p class="note">Un même diagnostiqueur a souvent plusieurs certifications. Source : <a href="https://www.data.gouv.fr/fr/datasets/5bc5df57634f417a900a5ed0/" rel="noopener" target="_blank">annuaire des diagnostiqueurs immobiliers certifiés</a>, data.gouv.fr. Comptage par adresse professionnelle déclarée.{conseil}</p>
<div class="pros-ville" data-ville="{e(v)}" data-dep="{dep}"></div>'''
    for i, (v, dep) in enumerate(VILLES):
        voisines = [x for x, d in VILLES if d == dep and x != v] or [x for x, _ in VILLES[max(0, i - 2):i + 3] if x != v][:3]
        body = f'''<h1>Diagnostic immobilier et DPE à {e(v)}</h1>
<p class="lead">Vous vendez ou louez un logement à {e(v)} ({dep}) ? Voyez les diagnostics obligatoires pour votre bien, puis recevez jusqu'à 3 devis de diagnostiqueurs certifiés qui interviennent à {e(v)}.</p>
{form_devis(v)}
<div class="narrow">
<h2>Combien coûte un diagnostic à {e(v)} ?</h2>
<p>Les prix sont libres. En moyenne en France, un DPE coûte 100 à 160 € pour un studio ou un T2, environ 188 € pour un T3 et environ 245 € pour une maison. Les tarifs à {e(v)} peuvent être plus élevés ou plus bas selon les frais de déplacement et la demande : comparer plusieurs devis est le meilleur moyen de payer le juste prix. <a href="{BASE}/prix-dpe/">Estimer le prix de mon DPE</a></p>
{bloc_annuaire(v, dep)}
<h2>Les diagnostics à prévoir à {e(v)}</h2>
<p>Ils dépendent de l'année de construction, des installations et de la commune : le plomb pour un logement d'avant 1949, l'amiante pour un permis d'avant juillet 1997, l'électricité et le gaz pour une installation de plus de 15 ans. Les termites et les mérules ne sont obligatoires que si la commune est dans une zone fixée par arrêté préfectoral : votre diagnostiqueur ou la mairie de {e(v)} vous le dira. <a href="{BASE}/">Faire le test en 1 minute</a></p>
{PROBAND}
{('<h2>Autres villes proches</h2><p>' + " · ".join(f'<a href="{BASE}/diagnostic-immobilier/{slug(x)}/">{e(x)}</a>' for x in voisines) + '</p>') if voisines else ''}
</div>'''
        OGV = (f"Diagnostic immobilier à {v}", "Devis gratuits")
        urls.append(page(f"/diagnostic-immobilier/{slug(v)}/", f"Diagnostic immobilier et DPE à {v} : prix et devis gratuits", f"DPE, amiante, plomb, électricité à {v} ({dep}) : diagnostics obligatoires, prix moyens et jusqu'à 3 devis gratuits de diagnostiqueurs certifiés.", body, [("Par ville", "/diagnostic-immobilier/"), (v, "")], og=OGV))

    # Diagnostiqueurs : page de recrutement
    exemple = '<div class="demande ex"><span class="ex-tag">Exemple de demande</span><b>Maison de 110 m² à Vienne (38200)</b><br><span class="note">Vente · construite entre 1949 et 1997 · sous 15 jours</span><br>Diagnostics : DPE, amiante, électricité, gaz, termites<br><span class="btn" style="margin-top:10px;pointer-events:none">Débloquer ce contact</span></div>'
    body = f'''<section class="hero pro-hero"><div>
<h1>Des clients près de chez vous, sans démarcher</h1>
<p class="lead">Diagnostiqueur immobilier certifié ? Recevez les demandes de devis des particuliers autour de chez vous, dans le rayon que vous choisissez : vente, location, DPE, audit, packs complets.</p>
<ul class="trust"><li>Inscription gratuite</li><li>3 contacts offerts</li><li>Sans abonnement, sans engagement</li></ul>
<div class="panel inscr"><h2>Créer mon compte gratuit</h2><div id="pro" data-redirect="{BASE}/espace-pro/"><p class="note">Chargement...</p></div></div>
</div>{exemple}</section>
<h2>Comment ça marche</h2>
<ol class="steps"><li><b>Acceptez la <a href="{BASE}/charte-professionnels/">charte des diagnostiqueurs</a> et créez votre compte avec votre e-mail.</b> Pas de mot de passe : un code vous est envoyé.</li><li><b>Indiquez votre ville, votre rayon d'intervention et votre numéro de certification.</b> Nous le vérifions dans l'annuaire officiel des diagnostiqueurs, en général sous 24 heures. Votre compte reste en attente tant que nous ne l'avons pas validé. Déposez dans votre espace votre attestation de certification et votre attestation d'assurance responsabilité civile professionnelle (le Kbis ou l'avis de situation SIRET est facultatif) : nous pouvons vous demander d'autres pièces si besoin.</li><li><b>Recevez une alerte à chaque demande</b> de votre secteur, avec le détail du logement : type, surface, année, diagnostics, délai.</li><li><b>Débloquez les contacts qui vous intéressent.</b> Vous appelez le client et lui envoyez votre devis.</li></ol>
<h2>Pourquoi s'inscrire</h2>
<div class="cards">
<div class="card"><b>Des demandes qualifiées</b><span>Chaque demande précise le logement et les diagnostics voulus : vous savez avant d'appeler si elle vous intéresse.</span></div>
<div class="card"><b>3 diagnostiqueurs au maximum</b><span>Une demande n'est jamais vendue à tout le monde. Moins de concurrence, plus de chances de signer.</span></div>
<div class="card"><b>Vous payez seulement ce que vous prenez</b><span>Pas d'abonnement : vous ne payez que les contacts que vous débloquez. Vos 3 premiers contacts sont offerts.</span></div>
<div class="card"><b>Une charte de qualité</b><span>Chaque diagnostiqueur signe la charte : réponse sous 48 heures, devis clairs, respect du client et de ses données.</span></div>
<div class="card"><b>Seuls les certifiés</b><span>Chaque inscription est vérifiée à la main dans l'annuaire officiel. Les clients savent qu'ils parlent à un professionnel certifié.</span></div>
</div>
<h2>Questions fréquentes</h2>
<details><summary>Combien ça coûte ?</summary><p>L'inscription est gratuite et vos 3 premiers contacts sont offerts. Ensuite, un contact coûte 12 € HT à l'unité, 49 € HT les 5 (9,80 € le contact) ou 89 € HT les 10 (8,90 € le contact), sans abonnement ni engagement.</p></details>
<details><summary>Pourquoi vérifier mon numéro de certification ?</summary><p>Seul un diagnostiqueur certifié peut réaliser des diagnostics immobiliers. Nous vérifions chaque numéro dans l'annuaire officiel du ministère du Logement avant d'activer le compte : c'est ce qui garantit la qualité du service pour les clients et pour vous.</p></details>
<details><summary>Mon compte est en attente, que se passe-t-il ?</summary><p>Votre compte reste en attente tant que nous ne l'avons pas validé : vous ne voyez pas encore les contacts et ne recevez pas d'alerte. En général, la vérification prend moins de 24 heures. Pour aller plus vite, déposez vos justificatifs dans votre espace (attestation de certification et attestation d'assurance responsabilité civile professionnelle). Nous pouvons vous demander d'autres pièces si besoin. Vous recevez un e-mail dès que votre compte est activé.</p></details>
<details><summary>Comment sont traitées mes données ?</summary><p>Vos informations et vos justificatifs servent uniquement à vérifier votre certification, à gérer votre compte et à vous envoyer les demandes de votre secteur. Les justificatifs sont stockés dans un espace privé, hébergé dans l'Union européenne : seul l'éditeur du site peut les consulter. Ils ne sont jamais montrés aux clients, ni revendus, ni transmis à des tiers. Votre nom n'apparaît sur une page publique que si vous cochez « Apparaître sur la page de ma ville ». Vous pouvez supprimer votre compte à tout moment depuis votre espace : vos données et vos justificatifs sont alors effacés. <a href="{BASE}/confidentialite/#pros">Politique de confidentialité</a></p></details>
<details><summary>Où viennent les demandes ?</summary><p>De particuliers qui vendent ou louent un logement et qui demandent des devis sur notre site, après avoir utilisé nos outils gratuits (diagnostics obligatoires, prix du DPE, location selon le DPE).</p></details>
<details><summary>Puis-je supprimer mon compte ?</summary><p>Oui, à tout moment, en un clic depuis votre espace. Vos données sont alors effacées.</p></details>
<p style="margin-top:28px"><a class="btn" href="#pro">Créer mon compte gratuit</a></p>''' + ('<h2>Guides pour les diagnostiqueurs</h2><div class="cards">' + "".join(f'<a class="card" href="{BASE}/guides/{x["slug"]}/"><b>{e(x["h1"])}</b></a>' for x in GUIDES if x.get("public") == "pro") + '</div>' if any(x.get("public") == "pro" for x in GUIDES) else "")
    page("/diagnostiqueurs/", "Diagnostiqueur immobilier : trouvez des clients près de chez vous", "Diagnostiqueur immobilier certifié ? Recevez gratuitement les demandes de devis des particuliers de vos départements. Inscription gratuite, 3 contacts offerts, sans abonnement.", body, [("Diagnostiqueurs", "")], js="pro.js", og=('Des clients près de chez vous, sans démarcher', 'Diagnostiqueurs'))

    # Partenaires (6 déc 2026, Jeremy : « une page devenir partenaire pour tout ce qui tourne autour, centres de formation, etc. »)
    body = f'''<div class="narrow"><h1>Devenir partenaire de Diagnostic Logement</h1>
<p class="lead">Centre de formation, organisme de certification, assureur, éditeur de logiciel ou fabricant de matériel : vous travaillez avec les diagnostiqueurs immobiliers ? Faisons-nous connaître ensemble auprès des diagnostiqueurs en activité et de ceux qui se lancent.</p>
<h2>Pour les centres de formation</h2>
<p>Vos stagiaires sortent certifiés, mais sans clients. Diagnostic Logement leur transmet les demandes de devis des particuliers de leur secteur, sans abonnement : c'est exactement ce dont un diagnostiqueur qui démarre a besoin.</p>
<ul><li><b>Un avantage pour vos stagiaires :</b> des contacts offerts en plus des 3 contacts de bienvenue, avec un code propre à votre centre.</li>
<li><b>Votre centre présenté</b> dans nos guides pour les futurs diagnostiqueurs (formation, certification, devenir diagnostiqueur), avec un lien vers votre site.</li>
<li><b>Un argument de plus</b> dans vos présentations : « après la formation, une source de premiers clients ».</li></ul>
<h2>Pour les assureurs, éditeurs de logiciels et fabricants de matériel</h2>
<p>Les diagnostiqueurs qui s'installent cherchent une assurance responsabilité civile professionnelle, un logiciel et du matériel. Nos guides pour les professionnels répondent à ces questions : votre offre peut y être présentée, clairement signalée comme partenaire, avec un avantage réservé aux diagnostiqueurs inscrits.</p>
<h2>Pour les organismes de certification et les fédérations</h2>
<p>Nous vérifions chaque diagnostiqueur inscrit dans l'annuaire officiel et nous publions des guides fiables, sourcés sur les textes officiels. Nous sommes ouverts à toute collaboration qui aide les particuliers à choisir un professionnel certifié.</p>
<h2>Nos engagements</h2>
<ul><li>Chaque partenariat est indiqué clairement aux lecteurs.</li>
<li>Nous ne recommandons que des organismes réels et en règle (centres certifiés, assureurs agréés).</li>
<li>Aucune donnée de nos utilisateurs n'est transmise à un partenaire.</li></ul>
<h2 id="contact">Proposer un partenariat</h2>
<form class="panel" id="partenaire">
<label class="f">Vous êtes<select name="type"><option value="formation">Un centre de formation</option><option value="certification">Un organisme de certification</option><option value="assurance">Un assureur ou un courtier</option><option value="logiciel">Un éditeur de logiciel</option><option value="materiel">Un fabricant ou vendeur de matériel</option><option value="federation">Une fédération ou un syndicat</option><option value="autre">Autre</option></select></label>
<div class="grid2"><label class="f">Organisme<input name="organisme" required maxlength="120"></label><label class="f">Votre nom<input name="nom" maxlength="80"></label>
<label class="f">E-mail<input name="email" type="email" required maxlength="190"></label><label class="f">Téléphone (facultatif)<input name="tel" type="tel" maxlength="25"></label></div>
<label class="f">Site internet (facultatif)<input name="site" maxlength="200" placeholder="https://"></label>
<label class="f">Votre proposition<textarea name="message" required rows="4" maxlength="2000" placeholder="Présentez votre organisme et ce que vous aimeriez proposer aux diagnostiqueurs."></textarea></label>
<input name="piege" tabindex="-1" autocomplete="off" aria-hidden="true" style="position:absolute;left:-9999px">
<button class="btn full">Envoyer ma proposition</button><p class="status"></p>
<p class="note">Vos coordonnées servent uniquement à vous répondre. Vous pouvez aussi écrire à <a href="mailto:contact@diagnostic-logement.fr?subject=Partenariat">contact@diagnostic-logement.fr</a>.</p>
</form>
<h2>Guides pour les diagnostiqueurs</h2><div class="cards">{"".join(f'<a class="card" href="{BASE}/guides/{x["slug"]}/"><b>{e(x["h1"])}</b></a>' for x in GUIDES if x.get("public") == "pro")}</div>
</div>'''
    urls.append(page("/partenaires/", "Devenir partenaire : centres de formation, assureurs, logiciels", "Centre de formation, assureur, éditeur de logiciel ou fabricant de matériel pour diagnostiqueurs immobiliers ? Devenez partenaire de Diagnostic Logement.", body, [("Devenir partenaire", "")], js="partenaires.js", og=("Devenir partenaire de Diagnostic Logement", "Partenaires")))
    page("/annuler-ma-demande/", "Annuler ma demande de devis", "Annuler une demande de devis de diagnostic immobilier.", f'<div class="narrow"><h1>Annuler ma demande de devis</h1><div id="annul"><p class="note">Chargement...</p></div><noscript>Activez JavaScript, ou répondez simplement à l\'e-mail de confirmation pour annuler.</noscript></div>', [("Annuler ma demande", "")], js="annuler.js")
    page("/espace-pro/", "Espace diagnostiqueur", "Connectez-vous à votre espace diagnostiqueur pour voir les demandes de devis de votre secteur.", f'<div class="narrow"><h1>Espace diagnostiqueur</h1><div id="pro"><p class="note">Chargement...</p></div><noscript>Activez JavaScript pour vous connecter.</noscript></div>', [("Espace pro", "")], js="pro.js")

    # Légal (5 déc 2026, Jeremy : « il faut absolument politique de confidentialité, mentions légales et tout ça »)
    MAJ = "Dernière mise à jour : 6 décembre 2026."
    CONTACT = "contact@diagnostic-logement.fr"
    page("/mentions-legales/", "Mentions légales", "Mentions légales du site " + NOM + " : éditeur, hébergement, responsabilité.", f"""<div class="narrow legal"><h1>Mentions légales</h1><p class="note">{MAJ}</p>
<h2>Éditeur du site</h2><p>{NOM} est édité par Jérémy Dacier-Jury, personne physique, 9 passage des Tisserands, 38790 Charantonnay, France.<br>Contact : <a href="mailto:{CONTACT}">{CONTACT}</a>.<br>Directeur de la publication : Jérémy Dacier-Jury.</p>
<h2>Hébergement</h2><p><b>Site :</b> GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.<br><b>Base de données (demandes de devis et comptes professionnels) :</b> Supabase, données hébergées dans l'Union européenne.<br><b>Envoi des e-mails :</b> Resend, Inc., États-Unis.</p>
<h2>Objet du site</h2><p>{NOM} aide les particuliers à connaître les diagnostics immobiliers obligatoires et les met en relation, à leur demande, avec des diagnostiqueurs immobiliers certifiés. {NOM} ne réalise pas de diagnostics et n'est pas partie au contrat conclu entre le particulier et le diagnostiqueur.</p>
<h2>Vérification des professionnels</h2><p>Le numéro de certification de chaque diagnostiqueur inscrit est vérifié à la main dans l'annuaire officiel des diagnostiqueurs certifiés du ministère chargé du Logement avant l'activation de son compte. Cette vérification porte sur la certification au jour du contrôle ; elle ne garantit pas la qualité, le prix ni le délai des prestations, qui relèvent de la seule responsabilité du diagnostiqueur.</p>
<h2>Indépendance</h2><p>{NOM} est un site indépendant. Il n'est ni affilié ni approuvé par l'administration, le ministère chargé du Logement ou l'ADEME.</p>
<h2>Responsabilité</h2><p>Les règles, dates et prix indiqués (diagnostics obligatoires, durées de validité, calendrier de location selon le DPE, prix moyens) sont donnés à titre informatif d'après les sources officielles citées sur chaque page. La réglementation évolue : seuls les textes officiels font foi. Les outils du site donnent une première orientation et ne remplacent pas l'avis d'un diagnostiqueur certifié ou d'un notaire.</p>
<h2>Propriété intellectuelle</h2><p>Les textes, outils et éléments graphiques du site sont la propriété de l'éditeur, sauf mention contraire. Le contour de la carte de France provient de Natural Earth (domaine public). Toute reproduction sans autorisation est interdite.</p>
<h2>Autres documents</h2><p><a href="{BASE}/confidentialite/">Politique de confidentialité</a> · <a href="{BASE}/conditions-utilisation/">Conditions d'utilisation</a> · <a href="{BASE}/conditions-professionnels/">Conditions des professionnels</a></p></div>""", [("Mentions légales", "")])

    page("/confidentialite/", "Politique de confidentialité", "Comment " + NOM + " collecte, utilise et protège vos données personnelles, et comment exercer vos droits.", f"""<div class="narrow legal"><h1>Politique de confidentialité</h1><p class="note">{MAJ}</p>
<p>Cette politique explique quelles données personnelles {NOM} collecte, pourquoi, avec qui elles sont partagées, combien de temps elles sont gardées et comment exercer vos droits, conformément au Règlement général sur la protection des données (RGPD) et à la loi Informatique et Libertés.</p>
<h2>Responsable du traitement</h2><p>Jérémy Dacier-Jury, 9 passage des Tisserands, 38790 Charantonnay, France. Contact pour toute question sur vos données : <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>1. Les outils gratuits</h2><p>Les outils « Quels diagnostics ? », « Prix du DPE », « DPE et location » et « Validité » fonctionnent entièrement dans votre navigateur. Vos réponses ne sont ni envoyées ni enregistrées. Nous comptons seulement, de façon anonyme, le nombre d'utilisations de chaque outil (nom de l'outil et page, sans adresse IP ni identifiant).</p>
<h2>2. Les demandes de devis (particuliers)</h2>
<p><b>Données collectées :</b> la description du logement (vente ou location, type, surface, année de construction, code postal, ville, diagnostics souhaités, délai), votre nom, votre téléphone, votre e-mail et vos éventuelles précisions.</p>
<p><b>Finalité :</b> transmettre votre demande à des diagnostiqueurs certifiés de votre secteur pour qu'ils vous contactent avec un devis.</p>
<p><b>Base légale :</b> votre consentement, donné en cochant la case du formulaire. Vous pouvez le retirer à tout moment en nous écrivant ; cela n'affecte pas les transmissions déjà faites.</p>
<p><b>Destinataires :</b> la description de votre logement et votre commune (sans vos coordonnées) sont visibles par les diagnostiqueurs vérifiés qui interviennent dans votre secteur. Vos coordonnées ne sont communiquées qu'à <b>3 diagnostiqueurs vérifiés au maximum</b>, qui choisissent de répondre à votre demande. Elles ne sont jamais vendues ni louées à d'autres entreprises, ni utilisées pour de la publicité.</p>
<p><b>Durée de conservation :</b> 12 mois après votre demande, puis suppression.</p>
<p>Une fois vos coordonnées transmises, chaque diagnostiqueur est responsable de l'usage qu'il en fait pour vous établir un devis.</p>
<h2 id="pros">3. Les comptes des professionnels</h2>
<p><b>Données collectées :</b> e-mail, nom, entreprise, téléphone, numéro de certification, numéro SIRET, ville de base, rayon d'intervention, départements couverts, historique des contacts débloqués et des crédits, notes de suivi des clients, et les justificatifs déposés (attestation de certification, attestation d'assurance responsabilité civile professionnelle, extrait Kbis ou avis de situation SIRET).</p>
<p><b>Finalités :</b> créer et gérer le compte, vérifier la certification et l'activité professionnelle, envoyer les alertes de nouvelles demandes, gérer les crédits.</p>
<p><b>Justificatifs :</b> ils sont stockés dans un espace de stockage privé (Supabase, Union européenne), accessible uniquement par l'éditeur du site, par des liens temporaires. Ils ne sont jamais montrés aux clients, ni revendus, ni transmis à des tiers. Un justificatif remplacé par le professionnel est effacé aussitôt.</p>
<p><b>Ce qui est public :</b> rien, sauf si le professionnel coche « Apparaître sur la page de ma ville » : son entreprise (ou son nom), sa ville et les diagnostics qu'il réalise s'affichent alors sur la page de sa ville, jamais son e-mail, son téléphone ni ses justificatifs. Il peut décocher à tout moment.</p>
<p><b>Annuaire officiel :</b> pour les statistiques des pages de villes, nous utilisons l'annuaire public des diagnostiqueurs certifiés (data.gouv.fr) uniquement sous forme de nombres par secteur ; aucun nom, e-mail ni téléphone n'en est publié.</p>
<p><b>Base légale :</b> l'exécution des <a href="{BASE}/conditions-professionnels/">conditions des professionnels</a> acceptées à l'inscription, et notre intérêt légitime à ne mettre en relation les particuliers qu'avec des professionnels certifiés.</p>
<p><b>Durée de conservation :</b> tant que le compte est actif ; le compte peut être supprimé à tout moment depuis l'espace pro, ce qui efface ses données et ses justificatifs. Les comptes inactifs depuis 3 ans sont supprimés. Les justificatifs d'une inscription refusée sont effacés au plus tard 3 mois après le refus.</p>
<p>Les codes de connexion envoyés par e-mail sont effacés dès leur utilisation et ne sont valables que 15 minutes.</p>
<h2>4. Sous-traitants et transferts hors de l'Union européenne</h2>
<div class="tablewrap"><table><tr><th>Service</th><th>Rôle</th><th>Localisation</th></tr>
<tr><td>Supabase</td><td>Base de données (demandes, comptes)</td><td>Union européenne</td></tr>
<tr><td>Resend</td><td>Envoi des e-mails (codes, alertes)</td><td>États-Unis</td></tr>
<tr><td>GitHub Pages</td><td>Hébergement des pages du site</td><td>États-Unis</td></tr></table></div>
<p>Les transferts vers les États-Unis sont encadrés par le cadre de protection des données UE et États-Unis (Data Privacy Framework) ou par les clauses contractuelles types de la Commission européenne.</p>
<h2>5. Localisation</h2><p>Le bouton « Me localiser » est facultatif. Il utilise la position de votre appareil, avec votre autorisation, uniquement pour trouver votre commune. Votre position n'est pas enregistrée : seule la commune choisie l'est. La recherche des communes passe par l'API Géo de l'État (geo.api.gouv.fr).</p>
<h2>6. Cookies et stockage local</h2>
<p>{NOM} n'utilise <b>aucun cookie publicitaire ni de mesure d'audience</b>, et aucun outil de suivi d'un site tiers. Les polices de caractères sont hébergées sur le site lui-même. Seul l'espace pro garde, dans le stockage local de votre navigateur, un jeton de connexion pour que vous restiez connecté. Il est effacé quand vous vous déconnectez. Ce stockage est strictement nécessaire au service demandé : il ne nécessite pas de consentement.</p>
<h2>7. Sécurité</h2><p>Les échanges sont chiffrés (HTTPS). Les codes de connexion et les jetons de session sont enregistrés sous forme d'empreinte, jamais en clair. L'accès aux données est limité à l'éditeur.</p>
<h2>8. Vos droits</h2><p>Vous disposez d'un droit d'accès, de rectification, d'effacement, de limitation, d'opposition et de portabilité sur vos données, ainsi que du droit de retirer votre consentement et de définir des directives sur le sort de vos données après votre décès. Écrivez à <a href="mailto:{CONTACT}">{CONTACT}</a> : nous répondons sous un mois. Si vous estimez que vos droits ne sont pas respectés, vous pouvez saisir la CNIL (cnil.fr).</p>
<h2>9. Modifications</h2><p>Cette politique peut évoluer, par exemple à l'ouverture de la vente de crédits aux professionnels. La date de mise à jour est indiquée en haut de la page.</p></div>""", [("Confidentialité", "")])

    page("/conditions-utilisation/", "Conditions d'utilisation", "Conditions d'utilisation du site " + NOM + " pour les particuliers.", f"""<div class="narrow legal"><h1>Conditions d'utilisation</h1><p class="note">{MAJ}</p>
<h2>1. Le service</h2><p>{NOM} propose gratuitement des outils d'information sur les diagnostics immobiliers et un service de mise en relation avec des diagnostiqueurs immobiliers certifiés. L'utilisation du site vaut acceptation des présentes conditions.</p>
<h2>2. Gratuité et absence d'engagement</h2><p>Le service est gratuit pour les particuliers. Une demande de devis n'engage à rien : vous restez libre d'accepter ou de refuser les devis reçus, et de choisir un autre professionnel.</p>
<h2>3. Votre demande</h2><p>Vous vous engagez à fournir des informations exactes et à ne faire une demande que pour un logement dont vous êtes propriétaire, mandataire ou pour lequel vous êtes autorisé à faire réaliser des diagnostics. Les demandes fausses, abusives ou faites pour le compte d'un tiers sans son accord peuvent être supprimées.</p>
<h2>4. Les diagnostiqueurs</h2><p>Les diagnostiqueurs sont des professionnels indépendants. Leur numéro de certification est vérifié dans l'annuaire officiel avant l'activation de leur compte. Le devis, la prestation, son prix et son délai sont convenus directement entre vous et le diagnostiqueur, qui en est seul responsable. {NOM} n'intervient pas dans ce contrat et ne perçoit aucune somme de votre part.</p>
<h2>5. Informations du site</h2><p>Les outils et contenus donnent une information générale d'après les textes officiels, mise à jour régulièrement. Ils ne remplacent pas l'avis d'un diagnostiqueur certifié ou d'un notaire, et ne peuvent engager la responsabilité de l'éditeur en cas d'évolution de la réglementation ou de situation particulière.</p>
<h2>6. Disponibilité</h2><p>Nous faisons notre possible pour que le site soit accessible en permanence, sans pouvoir le garantir. Le service peut être modifié, suspendu ou arrêté.</p>
<h2>7. Signaler un problème</h2><p>Un diagnostiqueur vous a contacté de manière abusive, ou une information vous semble fausse ? Écrivez à <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<h2>8. Droit applicable</h2><p>Les présentes conditions sont soumises au droit français. En cas de litige, vous pouvez recourir gratuitement à un médiateur de la consommation ou saisir le tribunal compétent.</p></div>""", [("Conditions d'utilisation", "")])

    page("/charte-professionnels/", "Charte des diagnostiqueurs", "La charte que chaque diagnostiqueur accepte avant de s'inscrire sur " + NOM + " : certification, devis clairs, respect des clients et de leurs données.", f"""<div class="narrow legal"><h1>Charte des diagnostiqueurs</h1><p class="note">Version 1 du 5 décembre 2026. Chaque diagnostiqueur l'accepte avant de créer son compte.</p>
<p class="lead">{NOM} met des particuliers en relation avec des diagnostiqueurs qui s'engagent à les servir sérieusement. En m'inscrivant, je m'engage à :</p>
<ol class="charte">
<li><b>Être certifié.</b> Détenir une certification en cours de validité pour chaque diagnostic que je propose, et prévenir {NOM} sans délai si elle expire, est suspendue ou retirée.</li>
<li><b>Être assuré.</b> Avoir une assurance de responsabilité civile professionnelle à jour, comme la loi l'exige.</li>
<li><b>Répondre vite.</b> Contacter le client dans les 48 heures après avoir débloqué sa demande.</li>
<li><b>Faire des devis clairs.</b> Proposer un devis écrit, avec un prix toutes taxes comprises, les diagnostics inclus et les frais de déplacement éventuels. Pas de frais cachés, pas de supplément imposé sur place sans accord.</li>
<li><b>Respecter le client.</b> Rester courtois, ne pas insister s'il choisit un autre professionnel, ne pas le relancer de façon répétée.</li>
<li><b>Protéger ses données.</b> Respecter les engagements sur les données des clients détaillés ci-dessous.</li>
<li><b>Rester indépendant et impartial.</b> Respecter les règles d'indépendance des diagnostiqueurs : aucun lien ni avantage contraire à la loi avec le vendeur, le bailleur ou leurs intermédiaires.</li>
<li><b>Travailler selon les règles.</b> Réaliser les diagnostics selon la réglementation en vigueur, remettre les rapports dans les délais convenus et enregistrer les DPE et audits auprès de l'ADEME.</li>
<li><b>Être honnête.</b> Ne signaler comme faux que les contacts réellement injoignables, et ne pas créer plusieurs comptes.</li>
</ol>
<h2>Les données des clients</h2>
<p>Quand je débloque une demande, je reçois le nom, le téléphone, l'e-mail et la commune d'un particulier. À partir de ce moment, je deviens responsable de l'usage que j'en fais, au sens du RGPD. Je m'engage à :</p>
<ul class="charte">
<li><b>Une seule finalité :</b> utiliser ces données uniquement pour répondre à sa demande de devis et, s'il me choisit, pour réaliser et facturer la prestation.</li>
<li><b>Aucune revente ni transmission :</b> ne jamais vendre, louer, échanger ou communiquer ces données à quelqu'un d'autre, y compris à une agence, un artisan ou un autre diagnostiqueur, sauf accord exprès du client.</li>
<li><b>Pas de prospection :</b> ne pas inscrire le client à une newsletter, une liste de diffusion ou une campagne commerciale sans son accord exprès, et ne pas le recontacter pour un autre sujet que sa demande.</li>
<li><b>Une durée limitée :</b> effacer ses coordonnées s'il ne donne pas suite à mon devis, au plus tard 3 mois après le premier contact. S'il devient client, je les garde seulement le temps exigé par mes obligations légales et comptables.</li>
<li><b>Des données en sécurité :</b> les garder sur des outils protégés (mot de passe, appareil verrouillé), et ne pas les laisser accessibles à des personnes non autorisées.</li>
<li><b>Les droits du client :</b> répondre sans délai, et au plus tard dans un mois, s'il me demande d'accéder à ses données, de les corriger ou de les effacer ; l'effacer immédiatement s'il me demande de ne plus le contacter.</li>
<li><b>Prévenir en cas de problème :</b> informer {NOM} sans délai en cas de perte, de vol ou de fuite de données de clients venues du site.</li>
</ul>
<p>Le non-respect de ces engagements entraîne la suppression immédiate du compte.</p>
<h2>En cas de manquement</h2><p>Si un client se plaint sérieusement ou si un engagement n'est pas respecté, {NOM} peut suspendre ou supprimer le compte du diagnostiqueur, sans remboursement des crédits offerts. Les clients peuvent signaler un problème à <a href="mailto:contact@diagnostic-logement.fr">contact@diagnostic-logement.fr</a>.</p>
<p>Voir aussi les <a href="{BASE}/conditions-professionnels/">conditions des professionnels</a>.</p></div>""", [("Charte des diagnostiqueurs", "")])

    page("/conditions-professionnels/", "Conditions des professionnels", "Conditions d'inscription et d'utilisation de l'espace diagnostiqueur de " + NOM + ".", f"""<div class="narrow legal"><h1>Conditions des professionnels</h1><p class="note">{MAJ}</p>
<p>Ces conditions s'appliquent aux diagnostiqueurs immobiliers qui créent un compte sur {NOM}. Créer un compte vaut acceptation de ces conditions.</p>
<h2>1. Inscription et vérification</h2><p>L'inscription est gratuite et réservée aux diagnostiqueurs immobiliers titulaires d'une certification en cours de validité. Le professionnel indique son nom, son numéro de certification et sa zone d'intervention (sa ville et un rayon en kilomètres, et éventuellement des départements entiers). Chaque inscription est vérifiée à la main dans l'annuaire officiel des diagnostiqueurs certifiés avant l'activation du compte. Le compte reste en attente tant que l'éditeur ne l'a pas validé. Le professionnel dépose dans son espace les justificatifs demandés (attestation de certification et attestation d'assurance responsabilité civile professionnelle, et le cas échéant extrait Kbis ou avis de situation SIRET). L'éditeur peut demander d'autres pièces pour vérifier l'identité et l'activité du professionnel ; sans réponse, le compte peut rester en attente ou être refusé. L'éditeur peut refuser, suspendre ou supprimer un compte si la certification ne peut pas être vérifiée, si elle expire ou en cas de plainte sérieuse d'un client.</p>
<p>Avant de créer son compte, le professionnel accepte la <a href="{BASE}/charte-professionnels/">charte des diagnostiqueurs</a> ; la date et la version acceptées sont enregistrées. Un manquement à la charte peut entraîner la suspension ou la suppression du compte.</p>
<h2>2. Les demandes de devis</h2><p>Le professionnel voit les demandes de sa zone d'intervention, sans les coordonnées du client, et reçoit une alerte par e-mail à chaque nouvelle demande. Les coordonnées d'une demande ne sont communiquées qu'à 3 professionnels au maximum.</p>
<h2>3. Crédits</h2><p>Un crédit correspond à un contact : débloquer les coordonnées d'un client utilise 1 crédit du solde affiché en « contacts disponibles » dans l'espace pro. 3 crédits sont offerts à l'inscription. Il n'y a pas d'abonnement. Les crédits offerts n'ont pas de valeur monétaire et ne sont ni remboursables ni transférables.</p>
<h2>3 bis. Packs de crédits payants</h2><p>Les professionnels dont le compte est validé peuvent acheter des crédits depuis leur espace pro. <b>1 contact : 12 € HT</b> (1 crédit). <b>Pack 5 contacts : 49 € HT</b> (5 crédits). <b>Pack 10 contacts : 89 € HT</b> (10 crédits). La TVA applicable est ajoutée au moment du paiement selon le pays de l'acheteur ; un professionnel qui indique un numéro de TVA intracommunautaire valide peut la récupérer depuis sa facture.</p>
<p>Le paiement est traité par Gumroad, qui agit comme revendeur (merchant of record) : il encaisse le paiement, émet le reçu et la facture téléchargeable depuis le reçu. Les crédits sont ajoutés automatiquement au compte en moins d'une minute après le paiement ; en cas de retard, écrivez à <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
<p>Les crédits achetés n'expirent pas tant que le compte existe. Un achat dont aucun crédit n'a été utilisé est remboursé sur simple demande dans les 14 jours suivant l'achat. Un crédit utilisé n'est pas remboursable, sauf contact non valable (article 4). Si le compte est supprimé, les crédits restants sont perdus : demandez d'abord le remboursement d'un pack non entamé.</p>
<h2>4. Contact non valable</h2><p>Si le numéro et l'e-mail d'un client débloqué sont tous deux faux, le professionnel peut le signaler à <a href="mailto:{CONTACT}">{CONTACT}</a> dans les 7 jours : le crédit est recrédité après vérification.</p>
<h2>5. Engagements du professionnel</h2><p>Le professionnel s'engage à n'utiliser les coordonnées des clients que pour répondre à leur demande de devis, à ne pas les revendre ni les utiliser pour de la prospection sans rapport, à respecter le RGPD pour ces données, et à contacter le client de façon courtoise. Il reste seul responsable de ses devis, de ses prestations, de son assurance et du respect de la réglementation des diagnostics immobiliers.</p>
<h2>6. Données du compte</h2><p>Le traitement des données du professionnel est décrit dans la <a href="{BASE}/confidentialite/">politique de confidentialité</a>. Le compte peut être supprimé à tout moment depuis l'espace pro.</p>
<h2>7. Évolution</h2><p>Ces conditions peuvent évoluer. Les professionnels inscrits sont prévenus par e-mail de tout changement important, en particulier avant l'ouverture de la vente de crédits.</p>
<h2>8. Droit applicable</h2><p>Les présentes conditions sont soumises au droit français.</p></div>""", [("Conditions des professionnels", "")])

    # Images de partage (1200 x 630), dessinées une fois puis gardées en cache dans src/og/
    images_partage()

    # Favicon, robots, sitemap
    open(os.path.join(OUT, "assets", "favicon.svg"), "w").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">' + "".join(f'<rect x="3" y="{3 + 4 * k}" width="{12 + 3 * k}" height="3" rx="1.5" fill="{c}"/>' for k, c in enumerate(["#00824A", "#4BA84A", "#B6CF3E", "#F2E52B", "#F5B52A", "#EC7A23", "#D7261E"])) + "</svg>")
    if DOMAINE:
        open(os.path.join(OUT, "CNAME"), "w").write("diagnostic-logement.fr\n")
        open(os.path.join(OUT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
        open(os.path.join(OUT, INDEXNOW + ".txt"), "w").write(INDEXNOW)
        open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write(llms())
    # Images des produits Gumroad (src/produits.py) : publiées pour servir de couvertures.
    if os.path.isdir(os.path.join(ROOT, "produits")):
        shutil.copytree(os.path.join(ROOT, "produits"), os.path.join(OUT, "produits"), dirs_exist_ok=True)
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls) + "</urlset>\n")
    print(len(urls), "pages indexables")


OGHTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:B;font-weight:800;src:url(FONTS/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:A;font-weight:700;src:url(FONTS/atkinson-hyperlegible-latin-700-normal.woff2)}
body{margin:0;width:1200px;height:630px;background:#F4F7F6;font-family:A,sans-serif;color:#14262B;overflow:hidden}
.c{position:absolute;inset:36px;background:#fff;border-radius:34px;box-shadow:0 20px 60px rgba(20,38,43,.10);padding:58px 64px}
.logo{display:flex;align-items:center;gap:16px;font:800 32px B,sans-serif}
.logo i{display:flex;flex-direction:column;gap:4px}.logo i b{display:block;height:6px;border-radius:3px}
.k{display:inline-block;margin-top:54px;background:#E4F2EE;color:#085446;font:700 26px A,sans-serif;padding:8px 18px;border-radius:999px}
h1{font:800 KSIZEpx/1.08 B,sans-serif;margin:22px 0 0;max-width:640px;letter-spacing:-.01em}
.s{position:absolute;right:64px;top:110px;display:grid;gap:10px;width:300px}
.s span{display:flex;align-items:center;height:46px;padding-left:16px;color:#fff;font:800 26px B,sans-serif;border-radius:4px 24px 24px 4px}
.f{position:absolute;left:64px;bottom:50px;font:700 24px A,sans-serif;color:#56686D}
</style></head><body><div class="c"><div class="logo"><i>BARS</i>Diagnostic Logement</div><div class="k">KICKER</div><h1>TITLE</h1>
<div class="s">SCALE</div><div class="f">Gratuit · Diagnostiqueurs certifiés et vérifiés</div></div></body></html>"""


OGGUIDE = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:B;font-weight:800;src:url(FONTS/bricolage-grotesque-latin-800-normal.woff2)}
@font-face{font-family:A;font-weight:700;src:url(FONTS/atkinson-hyperlegible-latin-700-normal.woff2)}
body{margin:0;width:1200px;height:630px;background:COUL;font-family:A,sans-serif;color:#14262B;overflow:hidden;position:relative}
.o{position:absolute;border-radius:50%;background:rgba(255,255,255,.08)}
.c{position:absolute;left:36px;top:36px;bottom:36px;width:720px;box-sizing:border-box;background:#fff;border-radius:34px;padding:54px 60px;box-shadow:0 24px 60px rgba(0,0,0,.18)}
.logo{display:flex;align-items:center;gap:16px;font:800 30px B,sans-serif}
.logo i{display:flex;flex-direction:column;gap:4px}.logo i b{display:block;height:6px;border-radius:3px}
.k{display:inline-block;margin-top:44px;background:COUL;color:#fff;font:700 24px A,sans-serif;padding:8px 18px;border-radius:999px}
h1{font:800 KSIZEpx/1.08 B,sans-serif;margin:20px 0 0;letter-spacing:-.01em}
.f{position:absolute;left:60px;bottom:48px;font:700 23px A,sans-serif;color:#56686D}
.i{position:absolute;right:58px;top:150px}
</style></head><body><div class="o" style="width:520px;height:520px;right:-120px;top:-160px"></div><div class="o" style="width:300px;height:300px;right:220px;bottom:-190px"></div>
<div class="i">ILLUS</div><div class="c"><div class="logo"><i>BARS</i>Diagnostic Logement</div><div class="k">KICKER</div><h1>TITLE</h1>
<div class="f">Guide gratuit · Vérifié sur les sources officielles</div></div></body></html>"""

HEROHTML = """<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:B;font-weight:800;src:url(FONTS/bricolage-grotesque-latin-800-normal.woff2)}
body{margin:0;width:1200px;height:480px;background:COUL;overflow:hidden;position:relative;font-family:B,sans-serif}
.o{position:absolute;border-radius:50%;background:rgba(255,255,255,.08)}
.g{position:absolute;inset:0;background-image:radial-gradient(rgba(255,255,255,.16) 2px,transparent 2.5px);background-size:28px 28px;-webkit-mask-image:linear-gradient(90deg,#000,transparent 60%)}
.i{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%)}
.l{position:absolute;left:48px;bottom:40px;color:#fff;font:800 34px B,sans-serif;opacity:.95}
.e{position:absolute;right:48px;bottom:46px;display:flex;gap:6px}.e b{width:34px;height:10px;border-radius:5px}
</style></head><body><div class="g"></div><div class="o" style="width:560px;height:560px;left:320px;top:-40px"></div><div class="o" style="width:240px;height:240px;right:-60px;top:-80px"></div>
<div class="i">ILLUS</div><div class="l">LIB</div><div class="e">""" + "".join(f'<b style="background:{c}"></b>' for c in illus.ECHELLE) + """</div></body></html>"""


def images_partage():
    import hashlib
    cache = os.path.join(ROOT, "og")
    os.makedirs(cache, exist_ok=True)
    idx_p = os.path.join(cache, "index.json")
    idx = json.load(open(idx_p)) if os.path.exists(idx_p) else {}
    cle = lambda v: hashlib.md5((json.dumps(v) + (illus.DESSINS[v[2]] + illus.COULEURS[v[2]] if len(v) > 2 else "")).encode()).hexdigest()
    a_faire = {n: v for n, v in OG.items() if idx.get(n) != cle(v) or not os.path.exists(os.path.join(cache, n + ".png"))}
    if a_faire:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            print("playwright absent : images de partage non regénérées")
            a_faire = {}
    if a_faire:
        cols = ["#00824A", "#4BA84A", "#B6CF3E", "#F2E52B", "#F5B52A", "#EC7A23", "#D7261E"]
        bars = "".join(f'<b style="width:{26 + 6 * k}px;background:{c}"></b>' for k, c in enumerate(cols))
        scale = "".join(f'<span style="width:{40 + 10 * k}%;background:{c};{"color:#14262B" if k in (2, 3, 4) else ""}">{l}</span>' for k, (c, l) in enumerate(zip(cols, "ABCDEFG")))
        fonts = os.path.join(ROOT, "assets", "fonts")
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page(viewport={"width": 1200, "height": 630})
            for n, v in a_faire.items():
                titre, kicker = v[0], v[1]
                if n.endswith("-bandeau"):
                    t = v[2]
                    h = HEROHTML.replace("COUL", illus.COULEURS[t]).replace("ILLUS", illus.svg(t, 330)).replace("LIB", e(illus.LIBELLES[t]))
                    pg.set_viewport_size({"width": 1200, "height": 480})
                elif len(v) > 2:
                    t = v[2]
                    size = 60 if len(titre) <= 40 else 50 if len(titre) <= 62 else 43
                    h = OGGUIDE.replace("COUL", illus.COULEURS[t]).replace("ILLUS", illus.svg(t, 330)).replace("BARS", bars).replace("KICKER", e(kicker)).replace("TITLE", e(titre)).replace("KSIZE", str(size))
                    pg.set_viewport_size({"width": 1200, "height": 630})
                else:
                    size = 62 if len(titre) <= 40 else 50 if len(titre) <= 62 else 42
                    h = OGHTML.replace("BARS", bars).replace("SCALE", scale).replace("KICKER", e(kicker)).replace("TITLE", e(titre)).replace("KSIZE", str(size))
                    pg.set_viewport_size({"width": 1200, "height": 630})
                h = h.replace("FONTS", "../assets/fonts")
                tmp = os.path.join(cache, "_tmp.html")
                open(tmp, "w", encoding="utf-8").write(h)
                pg.goto("file://" + tmp)
                pg.evaluate("document.fonts.ready")
                pg.wait_for_timeout(150)
                pg.screenshot(path=os.path.join(cache, n + ".png"))
                idx[n] = cle(v)
            b.close()
            os.remove(os.path.join(cache, "_tmp.html"))
        json.dump(idx, open(idx_p, "w"), indent=0)
        print(len(a_faire), "images de partage dessinées")
    os.makedirs(os.path.join(OUT, "og"), exist_ok=True)
    from PIL import Image
    for n in OG:
        f = os.path.join(cache, n + ".png")
        if not os.path.exists(f):
            continue
        if n.endswith("-bandeau"):
            Image.open(f).convert("RGB").save(os.path.join(OUT, "og", n + ".webp"), "WEBP", quality=82, method=6)
        else:
            shutil.copy(f, os.path.join(OUT, "og", n + ".png"))


if __name__ == "__main__":
    build()
