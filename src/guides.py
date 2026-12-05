# Guides de Diagnostic Logement (5 déc 2026). Chaque guide : sujet choisi d'après les volumes de recherche Google (Keyword Planner),
# règles vérifiées sur service-public.gouv.fr, economie.gouv.fr, Légifrance et les réponses ministérielles, le jour de la rédaction.
# Champs : slug, titre (balise title), h1, desc (meta description), chapo, corps (HTML), faq [(q, r)], sources [texte], date.

GUIDES = [
{
"slug": "nouveau-dpe-2026",
"date": "2026-12-05",
"titre": "Nouveau DPE 2026 : ce qui change pour le chauffage électrique",
"h1": "Nouveau DPE 2026 : votre logement a peut-être gagné une classe",
"desc": "Depuis le 1er janvier 2026, le calcul du DPE favorise l'électricité (coefficient 1,9 au lieu de 2,3). Qui est concerné, comment obtenir sa nouvelle étiquette gratuitement.",
"chapo": "Depuis le 1er janvier 2026, le diagnostic de performance énergétique est calculé autrement pour les logements chauffés à l'électricité. Des centaines de milliers de logements gagnent une classe, parfois deux, sans aucun travaux. Voici comment savoir si c'est votre cas.",
"corps": """
<h2>Ce qui a changé au 1er janvier 2026</h2>
<p>Le DPE convertit l'énergie que vous consommez en « énergie primaire », celle qu'il a fallu produire pour vous la livrer. Pour l'électricité, ce coefficient de conversion était de 2,3. Il est passé à <b>1,9</b> le 1er janvier 2026, une valeur alignée sur celle retenue au niveau européen. Le gaz, lui, reste à 1.</p>
<p>Conséquence directe : à consommation égale, un logement chauffé à l'électricité affiche une consommation d'énergie primaire plus faible, donc une meilleure étiquette. Le gouvernement estimait qu'environ 850 000 logements pourraient ainsi sortir des classes F et G.</p>
<h2>Qui est concerné ?</h2>
<ul>
<li><b>Les logements chauffés à l'électricité</b> (radiateurs, pompe à chaleur, ballon d'eau chaude électrique) : ce sont eux qui profitent le plus du changement.</li>
<li><b>Les logements proches d'un seuil</b> : un appartement en haut de la classe F peut passer en E, un logement E peut passer en D.</li>
<li>Les logements chauffés au gaz ou au fioul ne changent pratiquement pas.</li>
</ul>
<h2>Faut-il refaire son DPE ?</h2>
<p><b>Non.</b> Un DPE fait depuis le 1er juillet 2021 reste valable 10 ans. Pour profiter du nouveau calcul, il suffit de télécharger gratuitement une <b>attestation de nouvelle étiquette</b> sur l'Observatoire DPE-Audit de l'ADEME, en saisissant le numéro à 13 caractères de votre DPE (il figure en haut du rapport). L'attestation remplace l'étiquette de votre DPE, sans nouvelle visite d'un diagnostiqueur. Le même service existe pour les audits énergétiques.</p>
<p>Tous les DPE et audits établis depuis le 1er janvier 2026 intègrent automatiquement le nouveau coefficient.</p>
<h2>Pourquoi c'est important pour les propriétaires bailleurs</h2>
<p>Un logement classé G ne peut plus être loué en métropole depuis le 1er janvier 2025, et les logements classés F seront concernés le 1er janvier 2028. Gagner une classe grâce au nouveau calcul peut donc vous éviter une interdiction de louer, ou vous laisser plusieurs années de plus pour planifier des travaux. <a href="{BASE}/dpe-location/">Vérifiez la situation de votre logement</a>.</p>
<p>Pour un vendeur, une meilleure étiquette rassure les acheteurs, et pour une maison, elle peut changer l'obligation d'audit énergétique (obligatoire pour les maisons classées E, F ou G).</p>
<h2>Votre DPE date d'avant juillet 2021 ?</h2>
<p>Il n'est plus valable : les DPE faits avant le 1er juillet 2021 ont expiré au plus tard le 31 décembre 2024. Pour vendre ou louer, il faut en faire réaliser un nouveau, qui sera calculé directement avec le coefficient 2026.</p>
""",
"faq": [("Le nouveau DPE 2026 est-il automatique ?", "Pour les DPE faits depuis le 1er janvier 2026, oui. Pour un DPE fait entre juillet 2021 et décembre 2025, il faut télécharger l'attestation de nouvelle étiquette sur l'Observatoire DPE-Audit de l'ADEME."),
        ("L'attestation est-elle payante ?", "Non, elle est gratuite et ne demande pas de nouvelle visite d'un diagnostiqueur."),
        ("Mon logement chauffé au gaz va-t-il changer de classe ?", "En pratique non : le changement ne concerne que le coefficient de l'électricité.")],
"sources": ["economie.gouv.fr : Un nouveau DPE au 1er janvier 2026 pour favoriser le chauffage électrique", "Arrêté du 13 août 2025 sur le facteur de conversion de l'électricité", "Réponses ministérielles à l'Assemblée nationale (2026)", "service-public.gouv.fr"],
},
{
"slug": "loi-carrez",
"date": "2026-12-05",
"titre": "Loi Carrez : calcul de la surface, obligations et recours en cas d'erreur",
"h1": "Loi Carrez : comment est calculée la surface, et que faire en cas d'erreur",
"desc": "Loi Carrez : quels biens sont concernés, ce qui compte dans la surface, qui peut mesurer, et vos recours si la surface est fausse (nullité 1 mois, baisse de prix 1 an).",
"chapo": "Quand vous vendez un lot de copropriété, la surface « loi Carrez » doit figurer dans la promesse et l'acte de vente. Une erreur de plus de 5 % peut coûter cher au vendeur. Voici les règles à connaître.",
"corps": """
<h2>Quels biens sont concernés ?</h2>
<p>La loi Carrez s'applique à la <b>vente d'un lot de copropriété</b> : appartement, local, maison située dans une copropriété. Les maisons individuelles hors copropriété n'y sont pas soumises. Les lots de moins de 8 m² (une cave, un parking, une chambre de bonne très petite) n'ont pas à mentionner de surface.</p>
<h2>Ce qui compte dans la surface Carrez</h2>
<p>La surface Carrez est la <b>surface de plancher des locaux clos et couverts</b>, après déduction des murs, cloisons, marches et cages d'escalier, gaines, embrasures de portes et fenêtres. On ne compte pas :</p>
<ul><li>les parties dont la hauteur sous plafond est inférieure à 1,80 m (sous les toits, par exemple) ;</li>
<li>les caves, garages, parkings et emplacements de stationnement ;</li>
<li>les balcons, terrasses et loggias ouvertes.</li></ul>
<p>La surface Carrez est donc souvent plus petite que la surface « au sol » annoncée dans une annonce.</p>
<h2>Carrez ou Boutin ?</h2>
<p>Pour une <b>location vide</b> en résidence principale, c'est la surface habitable dite « Boutin » qui doit figurer dans le bail. Elle exclut en plus certaines pièces comme les combles non aménagés, les vérandas ou les locaux de moins de 1,80 m. Les deux surfaces sont proches mais pas identiques.</p>
<h2>Qui peut mesurer ?</h2>
<p>La loi n'impose pas de professionnel : le vendeur peut mesurer lui-même. Mais en cas d'erreur, c'est lui qui en supporte les conséquences. Confier le mesurage à un diagnostiqueur, souvent en même temps que les autres diagnostics, coûte peu et engage sa responsabilité professionnelle. <a href="{BASE}/devis/">Demander des devis</a>.</p>
<p>Un mesurage Carrez reste valable tant que des travaux ne modifient pas la surface.</p>
<h2>Que se passe-t-il en cas d'erreur ?</h2>
<p>L'acheteur dispose de deux recours prévus par l'article 46 de la loi du 10 juillet 1965 :</p>
<ul><li><b>Aucune surface n'est mentionnée</b> dans l'acte : il peut demander l'annulation de la vente, dans un délai d'<b>un mois</b> après la signature de l'acte authentique.</li>
<li><b>La surface réelle est inférieure de plus de 5 %</b> à celle indiquée : il peut demander une baisse du prix proportionnelle à la surface manquante, dans un délai d'<b>un an</b> après l'acte authentique.</li></ul>
<p>Exemple : un appartement vendu 200 000 € pour 50 m² ne mesure en réalité que 46 m². L'écart est de 8 %, au-dessus du seuil de 5 % : l'acheteur peut obtenir 8 % du prix, soit 16 000 €. Si la surface réelle avait été de 48,5 m² (3 % d'écart), il n'aurait eu aucun recours sur ce fondement.</p>
<p>À l'inverse, une surface réelle plus grande que celle annoncée ne permet pas au vendeur de demander un supplément de prix.</p>
""",
"faq": [("La loi Carrez s'applique-t-elle à une maison ?", "Seulement si la maison fait partie d'une copropriété. Une maison individuelle hors copropriété n'est pas concernée."),
        ("Le balcon compte-t-il dans la surface Carrez ?", "Non. Les balcons, terrasses, caves, garages et parties de moins de 1,80 m de hauteur sont exclus."),
        ("Quel délai pour contester une surface Carrez ?", "Un an après la signature de l'acte authentique pour demander une baisse du prix, si l'écart dépasse 5 %. Un mois pour demander l'annulation si aucune surface n'est mentionnée.")],
"sources": ["Article 46 de la loi n° 65-557 du 10 juillet 1965 (Légifrance)", "Réponses ministérielles à l'Assemblée nationale sur la loi Carrez", "service-public.gouv.fr"],
},
{
"slug": "audit-energetique-obligatoire",
"date": "2026-12-05",
"titre": "Audit énergétique obligatoire : qui est concerné, quand, à quel prix",
"h1": "Audit énergétique obligatoire pour vendre : qui, quand, combien",
"desc": "Vente d'une maison classée E, F ou G : l'audit énergétique est obligatoire. Les dates, la différence avec le DPE, le contenu, la validité (5 ans) et le prix.",
"chapo": "Si vous vendez une maison mal classée au DPE, un simple DPE ne suffit plus : il faut aussi un audit énergétique, remis à l'acheteur dès la première visite. Voici qui est concerné et comment s'y préparer.",
"corps": """
<h2>Qui doit faire un audit énergétique ?</h2>
<p>L'audit est obligatoire pour la <b>vente d'une maison individuelle</b>, ou d'un immeuble entier appartenant à un seul propriétaire (monopropriété), lorsque le DPE le classe :</p>
<ul><li><b>F ou G</b> : depuis le 1er avril 2023 ;</li><li><b>E</b> : depuis le 1er janvier 2025 ;</li><li><b>D</b> : à partir du 1er janvier 2034.</li></ul>
<p>Les appartements en copropriété ne sont pas concernés, ni les locations. En outre-mer, le calendrier est décalé.</p>
<h2>Audit ou DPE : quelle différence ?</h2>
<p>Le DPE donne une note (de A à G). L'audit va plus loin : il propose des <b>scénarios de travaux chiffrés</b> pour améliorer cette note, par exemple un premier parcours qui fait gagner au moins une classe, puis un parcours de rénovation complète. Il indique les économies d'énergie attendues et les aides possibles. Les deux documents sont nécessaires : l'audit complète le DPE, il ne le remplace pas.</p>
<h2>Quand le remettre ?</h2>
<p>L'audit doit être remis à l'acheteur <b>dès la première visite</b>, puis annexé à la promesse de vente. Il est donc utile de le faire réaliser avant même de publier l'annonce.</p>
<h2>Combien ça coûte et combien de temps il est valable</h2>
<p>Le prix n'est pas réglementé. Comptez en général <b>250 à 700 €</b>, selon la taille de la maison et sa complexité. L'audit est valable <b>5 ans</b>. Un seul professionnel peut souvent faire le DPE et l'audit dans la même visite, ce qui réduit le coût. <a href="{BASE}/devis/?op=vente&amp;type=maison">Comparer des devis</a>.</p>
<h2>Le nouveau calcul de 2026 peut vous en dispenser</h2>
<p>Depuis le 1er janvier 2026, le DPE est plus favorable aux maisons chauffées à l'électricité. Une maison classée E avec un DPE de 2024 peut désormais être classée D, et sortir de l'obligation d'audit jusqu'en 2034. Vérifiez votre nouvelle étiquette avant de commander un audit : <a href="{BASE}/guides/nouveau-dpe-2026/">tout savoir sur le nouveau DPE</a>.</p>
<h2>Qui peut réaliser l'audit ?</h2>
<p>Un diagnostiqueur certifié avec la mention adaptée, un bureau d'études ou une entreprise qualifiée RGE pour l'audit, ou un architecte formé. Vérifiez sa qualification avant de signer.</p>
""",
"faq": [("L'audit énergétique est-il obligatoire pour vendre un appartement ?", "Non, l'obligation concerne les maisons individuelles et les immeubles en monopropriété, pas les lots de copropriété."),
        ("Combien de temps est valable un audit énergétique ?", "5 ans."),
        ("Que se passe-t-il si je ne fournis pas l'audit ?", "Le dossier de diagnostics de la vente est incomplet : le notaire peut bloquer la signature et l'acheteur peut se retourner contre vous.")],
"sources": ["service-public.gouv.fr : Audit énergétique en cas de vente d'un bien immobilier dit « passoire thermique »", "economie.gouv.fr : audit énergétique", "Ministère de la Transition écologique : Vente immobilière 2025"],
},
{
"slug": "diagnostic-amiante",
"date": "2026-12-05",
"titre": "Diagnostic amiante : quand est-il obligatoire, validité et prix",
"h1": "Diagnostic amiante : quand il est obligatoire et combien de temps il est valable",
"desc": "Diagnostic amiante obligatoire si le permis de construire date d'avant le 1er juillet 1997. Vente, location, copropriété (DAPP, DTA), validité et prix.",
"chapo": "L'amiante a été interdit en France en 1997. Tout logement dont le permis de construire est antérieur peut en contenir, d'où l'obligation de le rechercher avant de vendre. Voici ce qu'il faut savoir.",
"corps": """
<h2>Quand le diagnostic amiante est-il obligatoire ?</h2>
<p>Pour une <b>vente</b>, le diagnostic amiante est obligatoire si le <b>permis de construire a été délivré avant le 1er juillet 1997</b>, pour une maison comme pour un appartement. C'est la date du permis qui compte, pas celle de la fin des travaux.</p>
<p>En <b>copropriété</b>, deux documents existent en plus :</p>
<ul><li>le <b>dossier amiante des parties privatives</b> (DAPP), qui concerne votre logement et doit être tenu à disposition des occupants, donc aussi d'un locataire ;</li>
<li>le <b>dossier technique amiante</b> (DTA), qui concerne les parties communes et que le syndic doit tenir à jour.</li></ul>
<p>Avant des travaux ou une démolition dans un bâtiment d'avant 1997, un repérage spécifique est aussi obligatoire.</p>
<h2>Comment se passe le diagnostic ?</h2>
<p>Le diagnostiqueur inspecte visuellement les matériaux accessibles sans travaux destructifs : flocages, calorifugeages, faux plafonds, dalles de sol, conduits, toitures en fibrociment... Si un doute existe, il fait un prélèvement envoyé en laboratoire. Le rapport indique les matériaux contenant de l'amiante, leur état et les mesures recommandées.</p>
<h2>Combien de temps est-il valable ?</h2>
<ul><li><b>Aucune trace d'amiante</b> : validité illimitée, si le diagnostic a été fait depuis le 1er avril 2013. Un diagnostic plus ancien doit être refait avant la vente.</li>
<li><b>Présence d'amiante</b> : le propriétaire doit faire contrôler l'état des matériaux dans les 3 ans.</li></ul>
<p><a href="{BASE}/validite-diagnostics/">Vérifiez si vos diagnostics sont encore valables</a>.</p>
<h2>Que faire si de l'amiante est trouvé ?</h2>
<p>La présence d'amiante n'empêche pas de vendre. L'acheteur est informé, et selon l'état des matériaux, le rapport peut recommander une surveillance, des travaux de confinement ou un retrait par une entreprise certifiée. Ne percez et ne poncez jamais un matériau amianté vous-même.</p>
<h2>Combien coûte un diagnostic amiante ?</h2>
<p>Le prix est libre. Il dépend de la surface, du nombre de prélèvements éventuels et de la ville. Il revient moins cher dans un pack avec le DPE et les autres diagnostics de vente. <a href="{BASE}/devis/">Recevoir des devis gratuits</a>.</p>
""",
"faq": [("Mon logement a été construit en 1998, faut-il un diagnostic amiante ?", "Non, si le permis de construire a été délivré après le 1er juillet 1997."),
        ("Le diagnostic amiante est-il valable à vie ?", "Oui s'il ne révèle aucune trace d'amiante et a été fait depuis le 1er avril 2013. Sinon, il faut le refaire ou faire contrôler les matériaux."),
        ("Peut-on vendre une maison avec de l'amiante ?", "Oui. L'acheteur doit simplement en être informé par le diagnostic.")],
"sources": ["service-public.gouv.fr : Diagnostic immobilier : état amiante", "service-public.gouv.fr : diagnostics à fournir en cas de vente", "justice.fr : diagnostic amiante"],
},
{
"slug": "diagnostic-electrique",
"date": "2026-12-05",
"titre": "Diagnostic électrique : obligatoire si l'installation a plus de 15 ans",
"h1": "Diagnostic électrique : quand il est obligatoire, ce qu'il contrôle, combien de temps il vaut",
"desc": "Le diagnostic électricité est obligatoire pour vendre ou louer si l'installation a plus de 15 ans. Ce qui est contrôlé, validité (3 ans vente, 6 ans location), anomalies et prix.",
"chapo": "Plus de 15 ans d'installation électrique ? Pour vendre ou louer, vous devez fournir un état de l'installation intérieure d'électricité. Voici ce qu'il contrôle et ce que vous risquez si des anomalies sont trouvées.",
"corps": """
<h2>Quand est-il obligatoire ?</h2>
<p>Le diagnostic électricité est obligatoire pour la <b>vente</b> comme pour la <b>location</b> (vide ou meublée, en résidence principale) d'un logement dont l'<b>installation intérieure d'électricité a plus de 15 ans</b>. On regarde la date de l'installation ou de sa dernière rénovation complète, pas l'âge du logement.</p>
<p>Si l'installation a été entièrement refaite récemment et qu'une attestation de conformité (Consuel) de moins de 3 ans existe, elle peut remplacer le diagnostic pour une vente.</p>
<h2>Ce que contrôle le diagnostiqueur</h2>
<p>Il examine les parties visibles et accessibles de l'installation, sans démontage :</p>
<ul><li>la présence d'un appareil général de coupure accessible ;</li><li>le disjoncteur différentiel et la protection contre les surintensités ;</li><li>la prise de terre et les liaisons équipotentielles, en particulier dans la salle de bains ;</li><li>les matériels vétustes ou dangereux (fils dénudés, prises abîmées, conducteurs non protégés).</li></ul>
<p>Le rapport liste les anomalies et les risques qu'elles présentent.</p>
<h2>Combien de temps est-il valable ?</h2>
<p><b>3 ans pour une vente</b>, <b>6 ans pour une location</b>. <a href="{BASE}/validite-diagnostics/">Calculer la date de fin de votre diagnostic</a>.</p>
<h2>Des anomalies : peut-on quand même vendre ou louer ?</h2>
<p>Pour une <b>vente</b>, oui : le diagnostic sert à informer l'acheteur, la mise aux normes n'est pas obligatoire. Les anomalies peuvent toutefois peser dans la négociation du prix.</p>
<p>Pour une <b>location</b>, l'installation doit permettre un logement décent et sans danger pour le locataire : les anomalies graves doivent être corrigées avant la mise en location.</p>
<h2>Prix d'un diagnostic électrique</h2>
<p>Le prix est libre, souvent autour de 100 à 150 € seul, et moins cher dans un pack avec le DPE et les autres diagnostics. <a href="{BASE}/devis/">Comparer 3 devis gratuits</a>.</p>
""",
"faq": [("Le diagnostic électrique est-il obligatoire pour une location ?", "Oui, si l'installation électrique a plus de 15 ans. Il est alors valable 6 ans."),
        ("Faut-il faire les travaux si le diagnostic trouve des anomalies ?", "Pas pour vendre. Pour louer, les anomalies qui rendent le logement dangereux doivent être corrigées."),
        ("Comment savoir si mon installation a plus de 15 ans ?", "Regardez la date de construction ou de la dernière rénovation complète, une facture d'électricien ou une attestation Consuel. Dans le doute, le diagnostiqueur vous le dira.")],
"sources": ["service-public.gouv.fr : Diagnostic immobilier : état de l'installation intérieure d'électricité", "service-public.gouv.fr : diagnostics à fournir en cas de vente"],
},
]
