// Outil « DPE par adresse » (6 déc 2026). Adresse : Base Adresse Nationale. DPE : base de l'ADEME (DPE depuis juillet 2021, open data).
// Tout est interrogé depuis le navigateur ; rien n'est enregistré chez nous, sauf un compteur d'usage anonyme.
(function () {
  var BAN = 'https://api-adresse.data.gouv.fr';
  var ADEME = 'https://data.ademe.fr/data-fair/api/v1/datasets/dpe03existant/lines';
  var CHAMPS = 'numero_dpe,date_etablissement_dpe,date_fin_validite_dpe,etiquette_dpe,etiquette_ges,adresse_ban,identifiant_ban,complement_adresse_logement,numero_etage_appartement,surface_habitable_logement,type_batiment,annee_construction,periode_construction,conso_5_usages_par_m2_ep,emission_ges_5_usages_par_m2,cout_total_5_usages,type_energie_principale_chauffage';
  var BASE = window.DL_BASE || '';
  var q = document.getElementById('adr-q'), liste = document.getElementById('adr-l'), res = document.getElementById('adr-res'), loc = document.getElementById('adr-loc');
  if (!q) return;
  var items = [], actif = -1, minuteur, dernier = '';
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function compte(n) { try { navigator.sendBeacon && navigator.sendBeacon('https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-demandes', JSON.stringify({ a: 'hit', n: n, p: location.pathname })); } catch (e) {} }
  function json(u) { return fetch(u).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }); }
  function fermer() { liste.hidden = true; q.setAttribute('aria-expanded', 'false'); actif = -1; }
  function afficher() {
    liste.innerHTML = items.map(function (f, i) { return '<li role="option" id="adr-o' + i + '" data-i="' + i + '"' + (i === actif ? ' aria-selected="true" class="on"' : '') + '>' + esc(f.properties.label) + '</li>'; }).join('');
    liste.hidden = !items.length; q.setAttribute('aria-expanded', items.length ? 'true' : 'false');
    if (actif >= 0) q.setAttribute('aria-activedescendant', 'adr-o' + actif); else q.removeAttribute('aria-activedescendant');
  }
  q.addEventListener('input', function () {
    clearTimeout(minuteur);
    var v = q.value.trim();
    if (v.length < 4) { items = []; fermer(); return; }
    minuteur = setTimeout(function () {
      dernier = v;
      json(BAN + '/search/?autocomplete=1&limit=6&q=' + encodeURIComponent(v)).then(function (d) {
        if (dernier !== v) return;
        items = (d.features || []).filter(function (f) { return f.properties.type !== 'municipality'; }); actif = -1; afficher();
      }).catch(function () { items = []; fermer(); });
    }, 250);
  });
  q.addEventListener('keydown', function (e) {
    if (liste.hidden) return;
    if (e.key === 'ArrowDown') { e.preventDefault(); actif = Math.min(items.length - 1, actif + 1); afficher(); }
    else if (e.key === 'ArrowUp') { e.preventDefault(); actif = Math.max(0, actif - 1); afficher(); }
    else if (e.key === 'Enter') { e.preventDefault(); if (items[actif >= 0 ? actif : 0]) choisir(items[actif >= 0 ? actif : 0]); }
    else if (e.key === 'Escape') fermer();
  });
  liste.addEventListener('mousedown', function (e) { var li = e.target.closest('li'); if (li) { e.preventDefault(); choisir(items[+li.getAttribute('data-i')]); } });
  q.addEventListener('blur', function () { setTimeout(fermer, 150); });
  loc.addEventListener('click', function () {
    if (!navigator.geolocation) { res.innerHTML = '<p class="note">La localisation n’est pas disponible sur cet appareil.</p>'; return; }
    loc.disabled = true; loc.textContent = 'Localisation...';
    navigator.geolocation.getCurrentPosition(function (p) {
      json(BAN + '/reverse/?lon=' + p.coords.longitude + '&lat=' + p.coords.latitude).then(function (d) {
        loc.disabled = false; loc.textContent = 'Me localiser';
        if (d.features && d.features[0]) choisir(d.features[0]); else res.innerHTML = '<p class="note">Adresse introuvable : tapez-la ci-dessus.</p>';
      }).catch(function () { loc.disabled = false; loc.textContent = 'Me localiser'; });
    }, function () { loc.disabled = false; loc.textContent = 'Me localiser'; res.innerHTML = '<p class="note">Localisation refusée : tapez l’adresse ci-dessus.</p>'; }, { timeout: 10000 });
  });

  function choisir(f) {
    fermer(); q.value = f.properties.label;
    var id = f.properties.id, xy = f.geometry.coordinates;
    res.innerHTML = '<p class="note">Recherche des DPE...</p>';
    compte('dpe-adresse');
    var base = ADEME + '?size=40&sort=-date_etablissement_dpe&select=' + CHAMPS;
    var exact = f.properties.type === 'housenumber' ? json(base + '&qs=' + encodeURIComponent('identifiant_ban:"' + id + '"')) : Promise.resolve({ results: [] });
    exact.then(function (d) {
      if (d.results && d.results.length) return { liste: d.results, proches: false };
      return json(base + '&geo_distance=' + xy[0] + ',' + xy[1] + ',' + (f.properties.type === 'housenumber' ? '40m' : '150m')).then(function (g) { return { liste: g.results || [], proches: true }; });
    }).then(function (r) { rendu(r.liste, r.proches, f.properties.label); })
      .catch(function () { res.innerHTML = '<div class="panel"><b>La base de l’ADEME ne répond pas pour le moment.</b> Réessayez dans quelques minutes, ou consultez <a href="https://observatoire-dpe-audit.ademe.fr/" rel="noopener">l’observatoire DPE de l’ADEME</a>.</div>'; });
  }

  function date(s) { return s ? new Date(s).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }) : ''; }
  function etiquette(c, titre) { c = (c || '?').toUpperCase(); return '<span class="etq etq-' + esc(c) + '" title="' + esc(titre) + '">' + esc(c) + '</span>'; }
  var LOC = { G: 'Location interdite pour les nouveaux baux depuis le 1er janvier 2025.', F: 'Location interdite pour les nouveaux baux à partir du 1er janvier 2028, loyer gelé.', E: 'Location interdite pour les nouveaux baux à partir du 1er janvier 2034.' };

  function rendu(l, proches, adr) {
    if (!l.length) {
      res.innerHTML = '<div class="panel"><h2 style="margin-top:0">Aucun DPE trouvé à cette adresse</h2><p>Aucun DPE n’a été enregistré ici depuis juillet 2021, ou l’adresse a été saisie autrement par le diagnostiqueur. Les DPE plus anciens ne sont plus valables depuis le 1er janvier 2025 : pour vendre ou louer, il faut en faire un nouveau.</p><p><a class="btn" href="' + BASE + '/devis/">Recevoir 3 devis de DPE gratuits</a> <a class="btn ghost" href="' + BASE + '/prix-dpe/">Estimer le prix d’un DPE</a></p></div>';
      compte('dpe-adresse-vide'); return;
    }
    var now = Date.now();
    var h = '<h2>' + (proches ? 'Aucun DPE à cette adresse exacte. DPE trouvés tout près' : l.length + ' DPE trouvé' + (l.length > 1 ? 's' : '') + ' à cette adresse') + '</h2>' +
      (proches ? '<p class="note">Ces DPE concernent des logements voisins (quelques dizaines de mètres) : vérifiez bien l’adresse avant d’en tenir compte.</p>' : '') +
      (l.length > 1 && !proches ? '<p class="note">Dans un immeuble, chaque appartement peut avoir son DPE : repérez le vôtre grâce à la surface et au complément d’adresse. Si un même logement a plusieurs DPE, c’est le plus récent qui compte.</p>' : '');
    var pire = '';
    h += l.map(function (d) {
      var fin = d.date_fin_validite_dpe ? new Date(d.date_fin_validite_dpe).getTime() : 0;
      var valide = fin > now, bientot = valide && fin - now < 365 * 864e5;
      var c = (d.etiquette_dpe || '').toUpperCase(); if ('GFE'.indexOf(c) >= 0 && (!pire || 'GFE'.indexOf(c) < 'GFE'.indexOf(pire))) pire = c;
      var precis = [d.type_batiment ? d.type_batiment.charAt(0).toUpperCase() + d.type_batiment.slice(1) : '', d.surface_habitable_logement ? Math.round(d.surface_habitable_logement) + ' m²' : '', d.type_batiment === 'appartement' && d.numero_etage_appartement > 0 ? 'étage ' + d.numero_etage_appartement : '', d.annee_construction ? 'construit en ' + d.annee_construction : (d.periode_construction ? 'construit ' + d.periode_construction : '')].filter(Boolean).join(' · ');
      return '<div class="dpe-carte"><div class="dpe-etq">' + etiquette(d.etiquette_dpe, 'Classe énergie') + '<span class="note">Énergie</span>' + etiquette(d.etiquette_ges, 'Classe climat (GES)') + '<span class="note">Climat</span></div><div class="dpe-info">' +
        (proches ? '<b>' + esc(d.adresse_ban) + '</b><br>' : '') + '<b>' + esc(precis) + '</b>' +
        (d.complement_adresse_logement && !/copropri/i.test(d.complement_adresse_logement) ? '<br><span class="note">' + esc(String(d.complement_adresse_logement).slice(0, 120)) + '</span>' : '') +
        '<br>DPE du ' + date(d.date_etablissement_dpe) + ' : <b class="' + (valide ? (bientot ? 'v-bientot' : 'v-ok') : 'v-ko') + '">' + (valide ? (bientot ? 'expire bientôt, ' : 'valable ') + 'jusqu’au ' + date(d.date_fin_validite_dpe) : 'expiré depuis le ' + date(d.date_fin_validite_dpe)) + '</b>' +
        (d.conso_5_usages_par_m2_ep ? '<br><span class="note">' + Math.round(d.conso_5_usages_par_m2_ep) + ' kWh/m²/an' + (d.emission_ges_5_usages_par_m2 ? ' · ' + Math.round(d.emission_ges_5_usages_par_m2) + ' kg CO₂/m²/an' : '') + (d.cout_total_5_usages ? ' · factures estimées ' + Math.round(d.cout_total_5_usages / 10) * 10 + ' € par an' : '') + (d.type_energie_principale_chauffage ? ' · chauffage : ' + esc(d.type_energie_principale_chauffage) : '') + '</span>' : '') +
        (LOC[c] ? '<br><span class="dpe-alerte">' + LOC[c] + '</span>' : '') +
        '<br><a href="https://observatoire-dpe-audit.ademe.fr/afficher-dpe/' + encodeURIComponent(d.numero_dpe) + '" rel="noopener" target="_blank">Voir le DPE complet (ADEME)</a> <span class="note">n° ' + esc(d.numero_dpe) + '</span></div></div>';
    }).join('');
    h += '<div class="panel cta-dpe"><b>' + (pire ? 'Logement classé ' + pire + ' ? ' : 'Vous vendez ou louez ? ') + '</b>' + (pire ? 'Un nouveau DPE réalisé après travaux peut changer la classe. ' : 'Le DPE ne suffit pas : d’autres diagnostics peuvent être obligatoires. ') +
      '<p style="margin:12px 0 0"><a class="btn" href="' + BASE + '/devis/">Recevoir 3 devis gratuits</a> <a class="btn ghost" href="' + BASE + (pire ? '/dpe-location/' : '/') + '">' + (pire ? 'Puis-je encore louer ?' : 'Quels diagnostics pour moi ?') + '</a></p></div>';
    res.innerHTML = h;
    res.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
})();
