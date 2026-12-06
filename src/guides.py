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
{
"slug": "prix-diagnostics-immobiliers",
"date": "2026-12-06",
"titre": "Prix des diagnostics immobiliers 2026 : pack vente et location",
"h1": "Prix des diagnostics immobiliers en 2026 : combien coûte le pack vente ou location ?",
"desc": "Prix des diagnostics immobiliers en 2026 : pack vente d'un appartement ou d'une maison, pack location, prix à l'unité et 5 façons de payer moins.",
"chapo": "Pour vendre, comptez en général 300 à 450 € pour le pack de diagnostics d'un appartement et 400 à 700 € pour une maison. Pour louer, le pack d'un appartement coûte le plus souvent 200 à 300 €. Les prix sont libres : ils dépendent de la surface, de l'âge du logement, du nombre de diagnostics et de votre région.",
"corps": """
<h2>Les prix sont libres</h2>
<p>Aucun tarif n'est fixé par la loi : chaque diagnostiqueur fixe ses prix. C'est pour cela que les écarts sont importants d'une ville à l'autre et d'un professionnel à l'autre. Les fourchettes ci-dessous sont des ordres de grandeur relevés en 2026 ; seul un devis vous donne le prix réel de votre logement.</p>
<h2>Prix d'un pack de diagnostics</h2>
<p>La plupart des propriétaires commandent tous leurs diagnostics en une seule visite : c'est le « pack ». Son contenu dépend de votre logement (année de construction, installations, commune).</p>
<ul>
<li><b>Pack vente d'un appartement :</b> environ 300 à 450 €.</li>
<li><b>Pack vente d'une maison :</b> environ 400 à 700 €, davantage pour une grande maison ancienne.</li>
<li><b>Pack location d'un appartement :</b> environ 200 à 300 €.</li>
<li><b>Pack location d'une maison :</b> environ 220 à 350 €.</li>
</ul>
<p>Pour une maison classée E, F ou G mise en vente, ajoutez l'<a href="{BASE}/guides/audit-energetique-obligatoire/">audit énergétique obligatoire</a>, qui coûte le plus souvent 250 à 700 €.</p>
<h2>Prix de chaque diagnostic à l'unité</h2>
<p>Commandé seul, un diagnostic coûte plus cher qu'au sein d'un pack. Ordres de grandeur courants :</p>
<ul>
<li><b>DPE :</b> 100 à 160 € pour un studio ou un T2, environ 190 € pour un T3, environ 250 € pour une maison. <a href="{BASE}/prix-dpe/">Estimer le prix de votre DPE</a>.</li>
<li><b>Électricité et gaz :</b> environ 100 à 150 € chacun.</li>
<li><b>Amiante :</b> environ 80 à 150 € pour un appartement, davantage pour une maison.</li>
<li><b>Plomb (CREP) :</b> environ 100 à 200 €, seulement pour un logement construit avant 1949.</li>
<li><b>Termites :</b> environ 100 à 200 €, seulement dans les zones fixées par arrêté préfectoral.</li>
<li><b>Mesurage Carrez ou Boutin :</b> environ 70 à 120 €.</li>
<li><b>État des risques et pollutions (ERP) :</b> vous pouvez le faire vous-même gratuitement sur le site Géorisques ; certains diagnostiqueurs le facturent quelques dizaines d'euros.</li>
</ul>
<h2>Ce qui fait varier le prix</h2>
<ul>
<li><b>La surface et le nombre de pièces :</b> plus le logement est grand, plus la visite est longue.</li>
<li><b>L'âge du logement :</b> un logement ancien demande plus de diagnostics (plomb avant 1949, amiante avant juillet 1997).</li>
<li><b>Les installations :</b> l'électricité et le gaz ne sont obligatoires que si l'installation a plus de 15 ans.</li>
<li><b>La région et le déplacement :</b> les prix sont plus élevés dans les grandes villes et dans les zones où les diagnostiqueurs sont peu nombreux.</li>
<li><b>Le délai :</b> une intervention en urgence peut être facturée plus cher.</li>
</ul>
<h2>Quels diagnostics devez-vous vraiment faire ?</h2>
<p>Inutile de payer un diagnostic qui n'est pas obligatoire pour votre logement. Pour une vente, la liste peut comprendre le DPE, l'amiante, le plomb, l'électricité, le gaz, les termites, l'ERP, l'assainissement non collectif, la surface Carrez en copropriété et l'audit énergétique. Pour une location, elle est plus courte. <a href="{BASE}/">Faites le test en 1 minute</a> pour connaître les diagnostics obligatoires de votre logement, puis vérifiez avec notre <a href="{BASE}/validite-diagnostics/">calculateur de validité</a> si certains de vos anciens diagnostics sont encore valables.</p>
<h2>5 façons de payer moins cher</h2>
<ul>
<li><b>Tout faire en une seule visite :</b> un pack coûte nettement moins cher que des diagnostics commandés séparément.</li>
<li><b>Comparer plusieurs devis :</b> les écarts entre professionnels d'un même secteur sont souvent importants.</li>
<li><b>Réutiliser ce qui est encore valable :</b> un DPE dure 10 ans, un diagnostic amiante sans amiante n'a pas de limite de durée ; seuls les diagnostics périmés sont à refaire.</li>
<li><b>Faire l'ERP vous-même :</b> il est gratuit sur Géorisques.</li>
<li><b>Anticiper :</b> commander quelques semaines avant la mise en vente évite les tarifs d'urgence.</li>
</ul>
<p>Méfiez-vous en revanche d'un prix anormalement bas : un diagnostic bâclé peut engager votre responsabilité face à l'acheteur. Vérifiez toujours que le professionnel est certifié et assuré. Sur Diagnostic Logement, chaque diagnostiqueur est vérifié dans l'annuaire officiel avant de pouvoir répondre à une demande.</p>
<h2>Qui paie les diagnostics ?</h2>
<p>Pour une vente, c'est le vendeur. Pour une location, c'est le propriétaire bailleur : il ne peut pas les refacturer au locataire.</p>
""",
"faq": [
    ("Combien coûte un diagnostic immobilier ?", "À l'unité, le plus souvent entre 70 et 250 € selon le diagnostic. En pack, comptez environ 300 à 450 € pour vendre un appartement, 400 à 700 € pour une maison et 200 à 300 € pour louer un appartement."),
    ("Quel est le prix d'un diagnostic immobilier pour une maison ?", "Pour une vente, le pack d'une maison coûte en général 400 à 700 €, plus l'audit énergétique (250 à 700 €) si la maison est classée E, F ou G."),
    ("Comment trouver un diagnostic immobilier pas cher ?", "Faites tous les diagnostics en une seule visite, réutilisez ceux qui sont encore valables, faites l'ERP vous-même sur Géorisques et comparez plusieurs devis."),
    ("Je vends ma maison, quels diagnostics dois-je faire et combien ça coûte ?", "Cela dépend de son année de construction, de ses installations et de sa commune. Notre test en 1 minute vous donne la liste ; comptez ensuite environ 400 à 700 € pour le pack."),
],
"sources": ["Baromètre Kiwidiag 2026 des prix des diagnostics, publié sur data.gouv.fr", "relevés de prix publiés par les sites spécialisés en 2026", "service-public.gouv.fr : diagnostics immobiliers en cas de vente et de location", "Géorisques : état des risques"],
},
{
"slug": "prix-dpe-maison-appartement",
"date": "2026-12-06",
"titre": "Prix du DPE 2026 : maison ancienne ou appartement",
"h1": "Prix du DPE en 2026 : combien pour une maison ancienne ou un appartement ?",
"desc": "Combien coûte un DPE en 2026 ? Environ 190 € pour un T3 et 250 € pour une maison. Ce qui fait varier le tarif et comment payer le juste prix.",
"chapo": "En 2026, un DPE coûte en moyenne environ 190 € pour un appartement T3 et environ 250 € pour une maison individuelle, d'après un relevé national de plus de 2 700 devis. Comptez 100 à 160 € pour un studio ou un T2. Le prix est libre et varie surtout selon la surface, la région et le type de chauffage.",
"corps": """
<h2>Les prix moyens relevés en 2026</h2>
<p>Un relevé réalisé en avril 2026 sur plus de 2 700 devis, dans 96 départements, donne ces moyennes :</p>
<ul>
<li><b>Studio ou T2 :</b> environ 100 à 160 €.</li>
<li><b>Appartement T3 (65 m²) :</b> environ 188 €.</li>
<li><b>Maison individuelle (115 m²) :</b> environ 245 €.</li>
</ul>
<p>Ce sont des moyennes nationales. Dans certaines régions, le prix d'un DPE pour une maison dépasse nettement 260 €, dans d'autres il reste sous 200 €. <a href="{BASE}/prix-dpe/">Estimez le prix du DPE de votre logement</a> en quelques clics.</p>
<h2>Pourquoi une maison ancienne coûte plus cher</h2>
<p>Pour une maison ancienne, le diagnostiqueur passe plus de temps : il doit relever plus de surfaces de murs et de fenêtres, identifier des matériaux parfois mal connus, vérifier l'isolation des combles et du plancher, et décrire chaque équipement (chaudière, poêle, ballon d'eau chaude, ventilation). Plus la maison est grande et complexe, plus la visite et la saisie sont longues, et plus le prix monte.</p>
<p>Le DPE d'une maison ancienne est aussi souvent l'occasion de commander d'autres diagnostics dans la même visite (amiante, plomb, électricité, gaz), ce qui fait baisser le prix global.</p>
<h2>Ce qui fait varier le prix d'un DPE</h2>
<ul>
<li><b>La surface :</b> c'est le premier critère.</li>
<li><b>Le type de logement :</b> une maison demande plus de relevés qu'un appartement.</li>
<li><b>Le chauffage :</b> plusieurs équipements à décrire allongent la visite.</li>
<li><b>La région et la distance :</b> le déplacement est intégré au prix.</li>
<li><b>Le délai :</b> une demande urgente peut coûter plus cher.</li>
<li><b>Le pack :</b> commandé avec d'autres diagnostics, le DPE revient moins cher qu'à l'unité.</li>
</ul>
<h2>Un DPE trop bon marché, est-ce un risque ?</h2>
<p>Un DPE réalisé trop vite peut être faux, et c'est vous qui en subissez les conséquences : depuis 2021, le DPE est opposable, c'est-à-dire qu'un acheteur ou un locataire peut se retourner contre le propriétaire en cas d'erreur. Une visite sérieuse dure en général d'une à deux heures pour une maison. Méfiez-vous des prix très bas ou des DPE réalisés sans visite complète, et vérifiez que le professionnel est certifié.</p>
<h2>Faut-il refaire votre DPE ?</h2>
<p>Un DPE est valable 10 ans, mais ceux réalisés avant le 1er juillet 2021 ne sont plus valables. Depuis le 1er janvier 2026, le calcul a aussi changé pour les logements chauffés à l'électricité, ce qui peut faire gagner une classe : lisez notre guide sur le <a href="{BASE}/guides/nouveau-dpe-2026/">nouveau DPE 2026</a>. Vous pouvez retrouver gratuitement le DPE déjà enregistré pour votre adresse avec notre outil <a href="{BASE}/dpe-adresse/">DPE d'une adresse</a>.</p>
<h2>Qui paie le DPE ?</h2>
<p>Le propriétaire : le vendeur pour une vente, le bailleur pour une location. Il ne peut pas être refacturé au locataire. Le DPE ne donne pas droit à une aide pour son prix, mais l'audit énergétique peut être pris en charge en partie dans le cadre de MaPrimeRénov' lorsqu'il précède des travaux.</p>
<h2>Comment payer le juste prix</h2>
<p>Le plus simple est de comparer : demandez plusieurs devis à des diagnostiqueurs certifiés de votre secteur, en précisant bien la surface, l'année de construction et le type de chauffage pour recevoir un prix exact. Sur Diagnostic Logement, la demande est gratuite et jusqu'à 3 diagnostiqueurs vérifiés vous envoient leur devis.</p>
""",
"faq": [
    ("Combien coûte un DPE en 2026 ?", "En moyenne environ 188 € pour un appartement T3 et 245 € pour une maison individuelle, d'après un relevé national d'avril 2026. Comptez 100 à 160 € pour un studio ou un T2."),
    ("Quel est le prix d'un DPE pour une maison ancienne ?", "Le plus souvent 200 à 300 €, davantage pour une grande maison complexe. Le prix baisse si vous commandez d'autres diagnostics dans la même visite."),
    ("Mon DPE date de 2019, est-il encore valable pour vendre ?", "Non. Les DPE réalisés avant le 1er juillet 2021 ne sont plus valables : il faut en faire un nouveau avant la mise en vente."),
    ("Le DPE est-il moins cher en pack ?", "Oui. Commandé avec les autres diagnostics dans la même visite, le DPE revient moins cher qu'à l'unité."),
],
"sources": ["Baromètre Kiwidiag 2026 (relevé d'avril 2026 sur 2 751 devis dans 96 départements)", "service-public.gouv.fr : diagnostic de performance énergétique", "economie.gouv.fr : ce qui change pour le DPE au 1er janvier 2026"],
},
{
"slug": "devenir-diagnostiqueur-immobilier",
"public": "pro",
"date": "2026-12-06",
"titre": "Devenir diagnostiqueur immobilier indépendant : étapes 2026",
"h1": "Devenir diagnostiqueur immobilier indépendant : formation, certification, assurance et premiers clients",
"desc": "Devenir diagnostiqueur immobilier : prérequis, formation, certification de 7 ans, assurance obligatoire, statut, budget et premiers clients.",
"chapo": "Pour devenir diagnostiqueur immobilier, il faut obtenir une certification pour chaque domaine (DPE, amiante, plomb, électricité, gaz, termites) auprès d'un organisme accrédité, après une formation et des examens. La certification est valable 7 ans. Il faut aussi une assurance responsabilité civile professionnelle d'au moins 300 000 € par sinistre et 500 000 € par an.",
"corps": """
<h2>Faut-il un diplôme ?</h2>
<p>Pas pour tous les domaines. Les prérequis dépendent de la certification visée :</p>
<ul>
<li><b>Termites, électricité, gaz, amiante et plomb sans mention :</b> aucun prérequis de diplôme.</li>
<li><b>Amiante et plomb avec mention :</b> 3 ans d'expérience de technicien ou d'agent de maîtrise du bâtiment, ou un diplôme bac+2 en techniques du bâtiment.</li>
<li><b>DPE :</b> 3 ans d'expérience dans le bâtiment, ou un diplôme d'au moins bac+2 en techniques du bâtiment, ou une certification professionnelle de niveau 5 ou plus en diagnostic immobilier ou performance énergétique avec de l'expérience.</li>
</ul>
<p>Dans tous les cas, il faut maîtriser la langue française. Le DPE étant le diagnostic le plus demandé, ses prérequis comptent beaucoup dans un projet de reconversion.</p>
<h2>La formation</h2>
<p>Chaque domaine a sa formation initiale. Pour le DPE sans mention, elle dure au moins 56 heures (28 heures de théorie et 28 heures de pratique), avec un module supplémentaire d'au moins 21 heures pour la mention. Pour les termites, l'électricité et le gaz, comptez environ 3 jours par domaine. Les personnes sans expérience du bâtiment suivent souvent un cursus long de plusieurs mois qui prépare à l'ensemble des domaines. Ces formations peuvent être financées en partie par le CPF ou France Travail selon votre situation.</p>
<h2>La certification</h2>
<p>La certification est délivrée par un organisme de certification accrédité par le COFRAC, après des examens théoriques et pratiques. Pour le DPE, l'examen théorique est un questionnaire à choix multiples, et depuis le 1er janvier 2026 l'examen pratique se fait sur un bâtiment réel.</p>
<ul>
<li>Elle est valable <b>7 ans</b>, et le renouvellement se demande au plus tard 6 mois avant la fin.</li>
<li>Pendant le cycle, une <b>formation continue</b> est obligatoire (pour le DPE, une journée les 2e, 3e, 4e et 6e années).</li>
<li>Votre certificat apparaît dans l'<b>annuaire officiel des diagnostiqueurs</b>, que les clients et les plateformes consultent pour vérifier votre certification.</li>
</ul>
<h2>L'assurance obligatoire</h2>
<p>Tout diagnostiqueur doit souscrire une assurance responsabilité civile professionnelle couvrant au moins <b>300 000 € par sinistre et 500 000 € par année</b>. Sans attestation d'assurance, vous ne pouvez pas exercer, et vos clients comme les plateformes vous la demanderont.</p>
<h2>Les règles d'indépendance</h2>
<p>Le diagnostiqueur doit rester impartial et indépendant vis-à-vis du propriétaire et des entreprises de travaux. Il lui est interdit d'accorder un avantage ou une rétribution aux intermédiaires immobiliers (agences, notaires) pour obtenir des missions. Ces règles sont contrôlées par la DGCCRF.</p>
<h2>Choisir son statut</h2>
<p>La plupart des diagnostiqueurs exercent seuls. Vous pouvez démarrer en micro-entreprise pour tester l'activité, ou créer une société (EURL, SASU) si vous prévoyez un chiffre d'affaires important ou des investissements. Le code d'activité habituel est le 71.20B, « analyses, essais et inspections techniques ». Une franchise est une autre option : elle apporte une marque et parfois des clients, contre un droit d'entrée et une redevance.</p>
<h2>Le budget de départ</h2>
<p>Prévoyez la formation et les examens pour chaque domaine, l'assurance, un logiciel de diagnostic, le matériel de mesure (télémètre laser, appareil de mesure du plomb si vous faites le CREP, outils de contrôle électrique et gaz) et un véhicule. C'est un investissement de plusieurs milliers d'euros, très variable selon les domaines choisis : demandez plusieurs devis aux organismes de formation.</p>
<h2>Trouver vos premiers clients</h2>
<p>C'est souvent la partie la plus difficile quand on démarre sans réseau. Les pistes les plus utilisées :</p>
<ul>
<li><b>Une fiche Google à jour</b> avec votre zone, vos diagnostics et des avis clients.</li>
<li><b>Les professionnels du secteur</b> : syndics, gestionnaires locatifs, artisans de la rénovation, en respectant l'interdiction de rétribuer les intermédiaires.</li>
<li><b>Les plateformes de mise en relation</b>, qui vous transmettent des demandes de particuliers.</li>
</ul>
<p>Diagnostic Logement fait partie de ces plateformes, sans abonnement : l'inscription est gratuite, vous choisissez votre ville et votre rayon, vous recevez une alerte à chaque demande de votre secteur et vous ne payez que les contacts que vous débloquez (3 offerts au départ, puis 12 € HT l'unité). Chaque demande n'est transmise qu'à 3 diagnostiqueurs au maximum.</p>
""",
"faq": [
    ("Quelle formation pour devenir diagnostiqueur immobilier ?", "Une formation initiale par domaine (au moins 56 heures pour le DPE sans mention, environ 3 jours pour les termites, l'électricité ou le gaz), puis les examens de certification auprès d'un organisme accrédité."),
    ("Peut-on devenir diagnostiqueur immobilier sans diplôme ?", "Oui pour les termites, l'électricité, le gaz, l'amiante et le plomb sans mention. Pour le DPE et les mentions, il faut un bac+2 en bâtiment ou 3 ans d'expérience."),
    ("Combien de temps dure la certification ?", "7 ans, avec une formation continue obligatoire pendant le cycle et une demande de renouvellement au plus tard 6 mois avant la fin."),
    ("Comment trouver des clients quand on débute ?", "Une fiche Google soignée, des contacts avec les syndics et les artisans, et les plateformes de mise en relation comme Diagnostic Logement, gratuite à l'inscription."),
],
"sources": ["justice.fr : Diagnostiqueur immobilier, conditions d'accès et d'exercice (mise à jour du 21 février 2026)", "arrêté du 24 décembre 2021 définissant les critères de certification des opérateurs de diagnostic technique", "arrêté du 20 juillet 2023 (domaine du DPE)", "code de la construction et de l'habitation, articles L271-6 et R271-2", "ecologie.gouv.fr : Diagnostiqueur immobilier, une profession réglementée"],
},
{
"slug": "salaire-diagnostiqueur-immobilier",
"public": "pro",
"date": "2026-12-06",
"titre": "Salaire d'un diagnostiqueur immobilier : salarié ou indépendant",
"h1": "Salaire d'un diagnostiqueur immobilier : combien gagne un salarié et un indépendant ?",
"desc": "Combien gagne un diagnostiqueur immobilier en 2026 ? Salaire d'un salarié, chiffre d'affaires et revenu réel d'un indépendant, et comment gagner plus.",
"chapo": "Un diagnostiqueur immobilier salarié débute autour de 1 900 € brut par mois et peut dépasser 2 700 € brut avec l'expérience et plusieurs certifications. Un indépendant installé réalise le plus souvent 60 000 à 90 000 € de chiffre d'affaires par an, dont il garde en général 30 à 50 % une fois ses charges payées.",
"corps": """
<h2>Le salaire d'un diagnostiqueur salarié</h2>
<p>Les diagnostiqueurs salariés travaillent dans des cabinets de diagnostic, des réseaux nationaux ou des bureaux de contrôle. Les ordres de grandeur couramment publiés :</p>
<ul>
<li><b>Débutant :</b> environ 1 900 € brut par mois, parfois proche du SMIC.</li>
<li><b>Confirmé (3 à 7 ans) :</b> environ 2 300 à 2 800 € brut par mois.</li>
<li><b>Expérimenté et certifié dans tous les domaines :</b> environ 3 000 € brut par mois ou plus.</li>
</ul>
<p>Le salaire dépend surtout du nombre de certifications (un diagnostiqueur certifié DPE, amiante, plomb, électricité et gaz est beaucoup plus recherché), des mentions, de la région et parfois d'une part variable liée au nombre de missions.</p>
<h2>Le chiffre d'affaires d'un indépendant</h2>
<p>La majorité des diagnostiqueurs exercent seuls. Un indépendant installé depuis quelques années réalise le plus souvent <b>60 000 à 90 000 € de chiffre d'affaires par an</b>. Les débutants sont souvent bien en dessous la première année, le temps de se constituer une clientèle, et les plus actifs vont au-delà.</p>
<p>Pour vous faire une idée : un pack de diagnostics se facture le plus souvent 200 à 700 € selon le logement. Avec deux missions par jour, 4 jours par semaine et 45 semaines par an, à 350 € la mission en moyenne, on arrive à environ 126 000 € ; avec une mission par jour, environ 63 000 €. Le volume de missions est donc le facteur décisif.</p>
<h2>Du chiffre d'affaires au revenu réel</h2>
<p>Confondre chiffre d'affaires et revenu est l'erreur la plus fréquente dans un projet de reconversion. Il faut retirer :</p>
<ul>
<li><b>Les cotisations sociales</b>, qui pèsent le plus lourd ;</li>
<li><b>l'assurance responsabilité civile professionnelle</b>, obligatoire ;</li>
<li><b>la formation continue et les renouvellements de certification</b> ;</li>
<li><b>le logiciel, le matériel et son entretien</b> ;</li>
<li><b>le véhicule et le carburant</b>, poste important en zone rurale ;</li>
<li><b>la recherche de clients</b> : fiche Google, site, plateformes.</li>
</ul>
<p>Une fois ces charges payées, il reste en général 30 à 50 % du chiffre d'affaires. Un indépendant qui facture 70 000 € par an peut ainsi dégager un revenu de l'ordre de 1 800 à 2 900 € par mois, selon son statut et ses charges. Faites chiffrer votre projet par un expert-comptable avant de vous lancer.</p>
<h2>Ce qui fait gagner plus</h2>
<ul>
<li><b>Être certifié dans tous les domaines :</b> vous pouvez vendre le pack complet en une seule visite, plus rentable que des diagnostics isolés.</li>
<li><b>Ajouter l'audit énergétique :</b> obligatoire pour vendre une maison classée E, F ou G, il se facture plusieurs centaines d'euros.</li>
<li><b>Les mentions :</b> elles ouvrent les missions plus complexes (immeubles, bâtiments publics, amiante avant travaux).</li>
<li><b>Une zone bien choisie :</b> un secteur où les diagnostiqueurs sont peu nombreux par rapport aux ventes et locations.</li>
<li><b>Un flux régulier de demandes :</b> c'est ce qui sépare un indépendant qui vit bien de son activité d'un autre qui attend le téléphone.</li>
</ul>
<h2>Remplir son agenda sans abonnement</h2>
<p>Pour un indépendant, chaque journée sans mission coûte cher. Diagnostic Logement vous transmet les demandes de devis des particuliers de votre secteur : inscription gratuite, 3 contacts offerts, puis 12 € HT le contact sans abonnement, et chaque demande n'est envoyée qu'à 3 diagnostiqueurs au maximum. Un seul pack signé rembourse largement plusieurs contacts.</p>
""",
"faq": [
    ("Combien gagne un diagnostiqueur immobilier ?", "Un salarié débute autour de 1 900 € brut par mois et peut dépasser 2 700 € brut avec l'expérience. Un indépendant installé réalise souvent 60 000 à 90 000 € de chiffre d'affaires par an."),
    ("Quel est le salaire d'un diagnostiqueur immobilier indépendant ?", "Après charges, il garde en général 30 à 50 % de son chiffre d'affaires, soit de l'ordre de 1 800 à 2 900 € par mois pour 70 000 € facturés par an. Tout dépend du nombre de missions."),
    ("Le métier de diagnostiqueur immobilier a-t-il de l'avenir ?", "Les diagnostics restent obligatoires pour vendre et louer, et le DPE et l'audit énergétique prennent de l'importance avec les interdictions de location des logements énergivores."),
],
"sources": ["Onisep : fiche métier diagnostiqueur immobilier (salaire débutant)", "études publiées sur le chiffre d'affaires des diagnostiqueurs indépendants (Propulse by CA, Le Blog du dirigeant, 2026)", "justice.fr : Diagnostiqueur immobilier, conditions d'accès et d'exercice", "code de la construction et de l'habitation, article R271-2 (assurance)"],
},
]
