# Illustrations des guides (images de partage et bandeaux). Dessins simples en SVG, trait blanc sur fond de couleur.
# Le thème est choisi d'après le slug du guide : un guide ajouté plus tard reçoit automatiquement le bon dessin.

ECHELLE = ["#00824A", "#4BA84A", "#B6CF3E", "#F2E52B", "#F5B52A", "#EC7A23", "#D7261E"]

S = 'fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"'
S2 = 'fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" opacity=".75"'

def _barres():
    return "".join(f'<rect x="92" y="{132 + 22 * k}" width="{44 + 14 * k}" height="16" rx="8" fill="{c}"/>' for k, c in enumerate(ECHELLE[:6]))

DESSINS = {
    # Maison et étiquette énergie
    "dpe": f'<path {S} d="M40 130 150 42l110 88"/><path {S} d="M62 118v146h176V118"/>{_barres()}',
    # Plan d'appartement avec cotes
    "carrez": f'<path {S} d="M50 70h200v190H50z"/><path {S} d="M140 70v80M140 190v70M140 150h40M220 150h30"/>'
              f'<path {S2} d="M50 36h200M50 26v20M250 26v20M282 70v190M272 70h20M272 260h20"/>'
              f'<text x="166" y="232" fill="#fff" font-family="B" font-weight="800" font-size="44">m<tspan dy="-18" font-size="26">2</tspan></text>',
    # Maison et loupe
    "audit": f'<path {S} d="M30 140 130 60l100 80"/><path {S} d="M50 125v130h160V125"/><path {S} d="M108 255v-60h44v60"/>'
             f'<circle cx="215" cy="190" r="48" fill="#ffffff22" stroke="#fff" stroke-width="9"/><path {S} d="M250 226l36 36"/>',
    # Toiture ondulée et panneau danger
    "amiante": f'<path {S} d="M30 150 150 60l120 90"/><path {S2} d="M84 124q11-11 22 0t22 0 22 0 22 0 22 0 22 0M110 104q10-10 20 0t20 0 20 0 20 0"/>'
               f'<path {S} d="M60 145v115h180V145"/><path fill="#FFD23F" stroke="#fff" stroke-width="7" stroke-linejoin="round" d="M150 160l50 88H100z"/>'
               f'<path stroke="#14262B" stroke-width="9" stroke-linecap="round" d="M150 190v28M150 234v1"/>',
    # Tableau électrique et éclair
    "electrique": f'<rect {S} x="58" y="48" width="184" height="216" rx="16"/><path {S2} d="M58 110h184M58 190h184"/>'
                  f'<path {S2} d="M92 78v16M122 78v16M152 78v16M182 78v16M212 78v16"/>'
                  f'<path fill="#FFD23F" stroke="#fff" stroke-width="6" stroke-linejoin="round" d="M162 120l-46 64h34l-12 56 50-70h-36z"/>',
    # Flamme
    "gaz": f'<path {S} d="M150 40c40 50 80 80 80 140a80 80 0 0 1-160 0c0-34 20-58 36-74 4 30 14 44 30 50-12-40 0-80 14-116z"/>'
           f'<path fill="#ffffff33" stroke="#fff" stroke-width="7" stroke-linejoin="round" d="M150 160c18 22 34 34 34 58a34 34 0 0 1-68 0c0-22 16-36 34-58z"/>',
    # Maison et coche
    "maison": f'<path {S} d="M40 135 150 48l110 87"/><path {S} d="M62 122v140h176V122"/>'
              f'<circle cx="150" cy="190" r="44" fill="#ffffff22" stroke="#fff" stroke-width="8"/><path {S} d="M128 190l16 16 30-32"/>',
}

COULEURS = {"dpe": "#0B6B4F", "carrez": "#245D8F", "audit": "#B4531B", "amiante": "#55606E", "electrique": "#3A45A8", "gaz": "#C0392B", "maison": "#0B6B4F"}
LIBELLES = {"dpe": "Performance énergétique", "carrez": "Surface du logement", "audit": "Audit énergétique", "amiante": "Amiante",
            "electrique": "Électricité", "gaz": "Gaz", "maison": "Diagnostic immobilier"}


def theme(slug):
    s = slug.lower()
    for mots, t in ((("amiante",), "amiante"), (("carrez", "boutin", "surface", "metrage"), "carrez"), (("audit",), "audit"),
                    (("electri",), "electrique"), (("gaz",), "gaz"), (("dpe", "energ", "passoire", "classe"), "dpe")):
        if any(m in s for m in mots):
            return t
    return "maison"


def svg(t, taille=300):
    return f'<svg width="{taille}" height="{taille}" viewBox="0 0 300 300" xmlns="http://www.w3.org/2000/svg">{DESSINS[t]}</svg>'
