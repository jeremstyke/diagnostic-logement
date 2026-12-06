// Diagnostic Logement : outils (quels diagnostics, prix, location, validité) et formulaires (devis, inscription des pros).
(function () {
  var API = 'https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-demandes';
  function $(s, r) { return (r || document).querySelector(s); }
  function val(form, name) { var x = form.querySelector('input[name="' + name + '"]:checked'); return x ? x.value : ''; }
  function esc(s) { return String(s || '').replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function track(n) { try { navigator.sendBeacon && navigator.sendBeacon(API, JSON.stringify({ a: 'hit', n: n, p: location.pathname })); } catch (e) {} }


  // 0. Choix de la commune (API Géo officielle de l'État) avec bouton « Me localiser ».
  var GEO = 'https://geo.api.gouv.fr/communes';
  window.dlCommune = function (root) {
    if (!root || root.getAttribute('data-ok')) return; root.setAttribute('data-ok', '1');
    var inp = root.querySelector('.c-saisie'), list = root.querySelector('.c-liste'), loc = root.querySelector('.c-loc');
    var hid = function (n) { return root.querySelector('input[type=hidden][name="' + n + '"]'); };
    var tm, last = '';
    function choisir(c, cp) {
      hid('insee').value = c.code; hid('cp').value = cp; hid('ville').value = c.nom;
      inp.value = c.nom + ' (' + cp + ')'; last = inp.value; list.innerHTML = ''; list.hidden = true; root.classList.add('c-choisie');
    }
    function afficher(cs, cpTape) {
      list.innerHTML = ''; if (!cs.length) { list.innerHTML = '<li class="c-vide">Aucune commune trouvée</li>'; list.hidden = false; return; }
      cs.slice(0, 8).forEach(function (c) {
        var cp = cpTape && (c.codesPostaux || []).indexOf(cpTape) >= 0 ? cpTape : (c.codesPostaux || [''])[0];
        var li = document.createElement('li'); li.tabIndex = 0; li.textContent = c.nom + ' (' + cp + ')';
        li.onmousedown = li.onclick = function (e) { e.preventDefault(); choisir(c, cp); };
        li.onkeydown = function (e) { if (e.key === 'Enter') { e.preventDefault(); choisir(c, cp); } };
        list.appendChild(li);
      });
      list.hidden = false;
    }
    function chercher() {
      var q = inp.value.trim(); if (q === last) return; last = q;
      hid('insee').value = ''; hid('cp').value = ''; hid('ville').value = ''; root.classList.remove('c-choisie');
      var url = /^\d{5}$/.test(q) ? GEO + '?codePostal=' + q + '&fields=nom,code,codesPostaux' : q.length >= 2 && !/^\d+$/.test(q) ? GEO + '?nom=' + encodeURIComponent(q) + '&fields=nom,code,codesPostaux&boost=population&limit=8' : '';
      if (!url) { list.hidden = true; return; }
      fetch(url).then(function (r) { return r.json(); }).then(function (cs) { if (inp.value.trim() === q) afficher(cs || [], /^\d{5}$/.test(q) ? q : ''); }).catch(function () {});
    }
    inp.addEventListener('input', function () { clearTimeout(tm); tm = setTimeout(chercher, 250); });
    inp.addEventListener('blur', function () { setTimeout(function () { list.hidden = true; }, 200); });
    inp.addEventListener('focus', function () { if (list.children.length && !root.classList.contains('c-choisie')) list.hidden = false; });
    if (loc) {
      if (!navigator.geolocation) loc.hidden = true;
      loc.onclick = function () {
        loc.disabled = true; loc.textContent = 'Localisation...';
        navigator.geolocation.getCurrentPosition(function (pos) {
          fetch(GEO + '?lat=' + pos.coords.latitude + '&lon=' + pos.coords.longitude + '&fields=nom,code,codesPostaux').then(function (r) { return r.json(); }).then(function (cs) {
            loc.disabled = false; loc.textContent = 'Me localiser';
            if (cs && cs[0]) choisir(cs[0], (cs[0].codesPostaux || [''])[0]); else inp.focus();
          }).catch(function () { loc.disabled = false; loc.textContent = 'Me localiser'; });
        }, function () { loc.disabled = false; loc.textContent = 'Me localiser'; inp.focus(); }, { timeout: 10000, maximumAge: 600000 });
      };
    }
    if (hid('insee').value) { last = inp.value.trim(); root.classList.add('c-choisie'); } else if (inp.value.trim()) chercher();
  };
  Array.prototype.forEach.call(document.querySelectorAll('.commune'), function (r) { window.dlCommune(r); });

  // 1. Quels diagnostics pour mon logement ?
  var q = $('#quiz');
  function quiz() {
    var op = val(q, 'op'), type = val(q, 'type'), an = val(q, 'an'), elec = val(q, 'elec'), gaz = val(q, 'gaz'), copro = val(q, 'copro'), assai = val(q, 'assai');
    var out = $('#quiz-res');
    if (!op || !type || !an) { out.innerHTML = '<p class="note">Répondez aux trois premières questions pour voir la liste.</p>'; return; }
    var L = [];
    function add(etat, nom, txt) { L.push('<div class="diag"><span class="tag ' + etat + '">' + (etat === 'oui' ? 'Obligatoire' : etat === 'peut' ? 'Selon le cas' : 'Pas besoin') + '</span><b>' + nom + '</b><small>' + txt + '</small></div>'); }
    var vente = op === 'vente', maison = type === 'maison';
    add('oui', 'DPE (performance énergétique)', vente ? 'Obligatoire pour toute vente. Valable 10 ans.' : 'Obligatoire pour toute location. Un logement classé G ne peut plus être loué en métropole.');
    if (vente && maison) add('peut', 'Audit énergétique', 'Obligatoire si votre maison est classée E, F ou G au DPE. Valable 5 ans.');
    if (an === 'avant1949') add('oui', 'Plomb (CREP)', 'Logement construit avant le 1er janvier 1949.');
    else add('non', 'Plomb (CREP)', 'Seulement pour les logements construits avant 1949.');
    if (an !== 'apres1997') add(vente ? 'oui' : 'peut', 'Amiante', vente ? 'Permis de construire délivré avant le 1er juillet 1997.' : 'En copropriété, le dossier amiante des parties privatives doit être tenu à disposition du locataire.');
    else add('non', 'Amiante', 'Seulement si le permis de construire date d’avant le 1er juillet 1997.');
    if (elec === 'oui') add('oui', 'Électricité', 'Installation de plus de 15 ans.'); else if (elec === 'nsp') add('peut', 'Électricité', 'Obligatoire si l’installation a plus de 15 ans. Dans le doute, prévoyez-le.'); else if (elec === 'non') add('non', 'Électricité', 'Installation de moins de 15 ans.');
    if (gaz === 'oui') add('oui', 'Gaz', 'Installation de plus de 15 ans.'); else if (gaz === 'nsp') add('peut', 'Gaz', 'Obligatoire si l’installation a plus de 15 ans.'); else if (gaz === 'non') add('non', 'Gaz', 'Pas de gaz ou installation de moins de 15 ans.');
    add('oui', 'État des risques (ERP)', 'Risques naturels, miniers, technologiques, sismiques, radon. Vous pouvez le faire vous-même gratuitement sur Géorisques.');
    if (vente) add('peut', 'Termites', 'Si la commune est dans une zone délimitée par arrêté préfectoral.');
    if (vente) add('peut', 'Mérules', 'Si la commune est dans une zone déclarée par arrêté préfectoral.');
    add('peut', 'Bruit (aéroports)', 'Si le logement est dans une zone d’exposition au bruit d’un aéroport.');
    if (vente && maison && assai === 'fosse') add('oui', 'Assainissement non collectif', 'Maison non raccordée au tout-à-l’égout : contrôle fait par le SPANC de la commune.');
    if (vente && copro === 'oui') add('oui', 'Surface Carrez', 'Lot de copropriété.');
    if (!vente) add('oui', 'Surface habitable (loi Boutin)', 'Location vide en résidence principale.');
    var nb = L.filter(function (x) { return x.indexOf('tag oui') > 0; }).length;
    out.innerHTML = '<div class="panel"><p><b>' + nb + ' diagnostic' + (nb > 1 ? 's' : '') + ' obligatoire' + (nb > 1 ? 's' : '') + '</b> pour votre ' + (maison ? 'maison' : 'appartement') + ', et d’autres selon la commune.</p>' + L.join('') +
      '<p style="margin-top:14px"><a class="btn full" href="' + (window.DL_BASE || '') + '/devis/?op=' + op + '&type=' + type + '">Recevoir des devis gratuits</a></p></div>';
    track('quiz');
  }
  if (q) { q.addEventListener('change', quiz); quiz(); }

  // 2. Prix d'un DPE
  var p = $('#prix');
  function prix() {
    var t = val(p, 'ptype'), s = Number(($('#psurf') || {}).value) || 0, out = $('#prix-res');
    if (!t || !s) { out.innerHTML = ''; return; }
    var lo, hi;
    if (t === 'appartement') { if (s <= 45) { lo = 100; hi = 160; } else if (s <= 80) { lo = 150; hi = 220; } else { lo = 180; hi = 260; } }
    else { if (s <= 90) { lo = 180; hi = 260; } else if (s <= 140) { lo = 210; hi = 300; } else { lo = 250; hi = 350; } }
    out.innerHTML = '<div class="panel"><p>Prix estimé d’un DPE seul</p><p class="big">' + lo + ' à ' + hi + ' €</p><p class="note">Estimation à partir des prix moyens constatés en 2026. Le tarif est libre : il dépend du diagnostiqueur, de la ville et du nombre de diagnostics faits ensemble (un pack revient moins cher que des diagnostics séparés).</p>' +
      (t === 'maison' ? '<p class="note">Vente d’une maison classée E, F ou G : ajoutez l’audit énergétique, souvent entre 250 et 700 €.</p>' : '') +
      '<a class="btn full" href="' + (window.DL_BASE || '') + '/devis/?type=' + t + '&surface=' + s + '">Comparer 3 devis gratuits</a></div>';
    track('prix');
  }
  if (p) { p.addEventListener('input', prix); p.addEventListener('change', prix); }

  // 3. Mon logement peut-il être loué ?
  var lo = $('#louer');
  function louer() {
    var c = val(lo, 'cls'), dom = val(lo, 'zone') === 'dom', out = $('#louer-res');
    if (!c) { out.innerHTML = ''; return; }
    var dates = dom ? { G: 2028, F: 2031 } : { G: 2025, F: 2028, E: 2034 };
    var an = new Date().getFullYear(), d = dates[c], msg, cls;
    if (!d) { msg = 'Oui. Un logement classé ' + c + ' peut être loué, sans date d’interdiction prévue à ce jour.'; cls = 'ok-box'; }
    else if (an >= d) { msg = 'Non. Depuis le 1er janvier ' + d + ', un logement classé ' + c + (dom ? ' en outre-mer' : '') + ' ne peut plus être proposé à la location : pas de nouveau bail, de renouvellement ni de reconduction tacite. Des travaux pour gagner au moins une classe sont nécessaires.'; cls = 'warn'; }
    else { msg = 'Oui, pour l’instant. La location d’un logement classé ' + c + ' sera interdite à partir du 1er janvier ' + d + ', soit dans ' + (d - an) + ' an' + (d - an > 1 ? 's' : '') + '.'; cls = 'ok-box'; }
    var gel = (c === 'F' || c === 'G') && !dom ? '<p>Le loyer d’un logement classé F ou G ne peut pas être augmenté (gel des loyers depuis le 24 août 2022).</p>' : '';
    out.innerHTML = '<div class="' + (cls === 'warn' ? 'panel' : 'ok-box') + '" style="' + (cls === 'warn' ? 'border-left:6px solid var(--warn)' : '') + '"><p><b>' + msg + '</b></p>' + gel +
      '<p class="note">Votre DPE date d’avant 2026 et le logement est chauffé à l’électricité ? Le nouveau mode de calcul en vigueur depuis le 1er janvier 2026 peut améliorer sa classe : vérifiez-le avant de faire des travaux.</p>' +
      '<a class="btn" href="' + (window.DL_BASE || '') + '/devis/?op=location">Faire refaire mon DPE</a></div>';
    track('louer');
  }
  if (lo) lo.addEventListener('change', louer);

  // 4. Mon diagnostic est-il encore valable ?
  var v = $('#valide');
  var VAL = { dpe: [120, 120, 'DPE : 10 ans. Les DPE faits avant le 1er juillet 2021 ne sont plus valables.'], audit: [60, 0, 'Audit énergétique : 5 ans.'], elec: [36, 72, 'Électricité : 3 ans pour une vente, 6 ans pour une location.'], gaz: [36, 72, 'Gaz : 3 ans pour une vente, 6 ans pour une location.'], termites: [6, 0, 'Termites : 6 mois.'], erp: [6, 6, 'État des risques : 6 mois.'], plombp: [12, 72, 'Plomb avec présence de plomb : 1 an pour une vente, 6 ans pour une location. Sans plomb : illimité.'], amiantep: [36, 36, 'Amiante avec présence d’amiante : 3 ans. Sans amiante (diagnostic fait depuis le 1er avril 2013) : illimité.'], assai: [36, 0, 'Assainissement non collectif : 3 ans.'] };
  function valide() {
    var k = ($('#vdiag') || {}).value, op = val(v, 'vop') || 'vente', d = ($('#vdate') || {}).value, out = $('#valide-res');
    if (!k || !d) { out.innerHTML = ''; return; }
    var r = VAL[k], mois = op === 'vente' ? r[0] : r[1];
    if (!mois) { out.innerHTML = '<div class="panel"><p><b>Ce diagnostic n’est pas demandé pour une location.</b></p><p class="note">' + r[2] + '</p></div>'; return; }
    var dt = new Date(d + 'T12:00:00'), fin = new Date(dt); fin.setMonth(fin.getMonth() + mois);
    if (k === 'dpe' && dt < new Date('2021-07-01T00:00:00')) fin = new Date(dt < new Date('2018-01-01T00:00:00') ? '2022-12-31T12:00:00' : '2024-12-31T12:00:00');
    var ok = fin > new Date(), f = fin.toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' });
    out.innerHTML = '<div class="' + (ok ? 'ok-box' : 'panel') + '" style="' + (ok ? '' : 'border-left:6px solid var(--warn)') + '"><p><b>' + (ok ? 'Valable jusqu’au ' + f + '.' : 'Plus valable depuis le ' + f + '. Il faut le refaire.') + '</b></p><p class="note">' + r[2] + ' Pour une vente, le diagnostic doit encore être valable le jour de la signature chez le notaire.</p>' + (ok ? '' : '<a class="btn" href="' + (window.DL_BASE || '') + '/devis/">Recevoir des devis</a>') + '</div>';
    track('validite');
  }
  if (v) { v.addEventListener('change', valide); v.addEventListener('input', valide); }


  // 6. Formulaire de devis en étapes
  Array.prototype.forEach.call(document.querySelectorAll('form[data-etapes]'), function (f) {
    var etapes = f.querySelectorAll('.etape'), n = 0, prog = f.querySelectorAll('.d-prog i'), num = f.querySelector('.d-num b');
    f.classList.add('js-etapes');
    var LIB = { vente: 'vendre', location: 'louer', autre: 'autre projet', appartement: 'appartement', maison: 'maison' };
    function montrer(i) {
      n = i;
      Array.prototype.forEach.call(etapes, function (e, k) { e.hidden = k !== i; });
      Array.prototype.forEach.call(prog, function (p, k) { p.className = k <= i ? 'ok' : ''; });
      if (num) num.textContent = i + 1;
      if (i === 2) {
        var op = f.querySelector('[name=op]:checked'), ty = f.querySelector('[name=type]:checked'), v = f.querySelector('input[type=hidden][name=ville]').value, su = f.querySelector('[name=surface]').value;
        f.querySelector('.d-recap').textContent = 'Votre demande : ' + (ty ? LIB[ty.value] || 'logement' : 'logement') + (su ? ' de ' + su + ' m²' : '') + (v ? ' à ' + v : '') + (op ? ', pour ' + (LIB[op.value] || op.value) : '') + '.';
      }
      var hd = document.querySelector('header.top'), h = hd ? hd.offsetHeight + 10 : 80, t = f.getBoundingClientRect().top; if (i > 0 && t < h) window.scrollBy({ top: t - h, behavior: 'smooth' });
    }
    function valide(i) {
      var e = etapes[i], st = f.querySelector('.status'), msg = '';
      if (i === 0) {
        if (!f.querySelector('[name=op]:checked')) msg = 'Choisissez votre projet.';
        else if (!f.querySelector('[name=type]:checked')) msg = 'Choisissez le type de logement.';
        else if (!f.querySelector('input[type=hidden][name=insee]').value) msg = 'Choisissez la commune dans la liste.';
      } else if (i === 1) {
        if (!/^\d{1,5}$/.test(f.querySelector('[name=surface]').value.trim())) msg = 'Indiquez la surface en m².';
        else if (!f.querySelector('[name=annee]').value) msg = 'Indiquez l’année de construction.';
      }
      var old = e.querySelector('.d-err'); if (old) old.remove();
      if (msg) { e.querySelector('.d-nav').insertAdjacentHTML('beforebegin', '<p class="d-err" role="alert">' + msg + '</p>'); return false; }
      return true;
    }
    Array.prototype.forEach.call(f.querySelectorAll('.d-suiv'), function (b) { b.onclick = function () { if (valide(n)) montrer(n + 1); }; });
    Array.prototype.forEach.call(f.querySelectorAll('.d-prec'), function (b) { b.onclick = function () { montrer(n - 1); }; });
    // passer seul à la question suivante quand on choisit une tuile
    montrer(0);
  });

  // 5. Formulaires (devis et inscription des diagnostiqueurs)
  Array.prototype.forEach.call(document.querySelectorAll('form[data-api]'), function (f) {
    var params = new URLSearchParams(location.search);
    params.forEach(function (x, k) {
      var el = f.querySelector('[name="' + k + '"]');
      if (!el || el.type === 'hidden') return;
      if (el.type === 'radio') { var r = f.querySelector('[name="' + k + '"][value="' + CSS.escape(x) + '"]'); if (r) r.checked = true; }
      else el.value = x;
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var st = f.querySelector('.status'), btn = f.querySelector('button[type=submit]');
      var data = { a: f.getAttribute('data-api'), page: location.pathname };
      Array.prototype.forEach.call(f.elements, function (el) {
        if (!el.name) return;
        if (el.type === 'checkbox') { if (el.checked) (data[el.name] = data[el.name] || []).push(el.value); }
        else if (el.type === 'radio') { if (el.checked) data[el.name] = el.value; }
        else data[el.name] = el.value.trim();
      });
      if (f.querySelector('input[type=hidden][name=insee]') && !f.querySelector('input[type=hidden][name=insee]').value) { st.textContent = 'Choisissez votre commune dans la liste.'; var ci = f.querySelector('.c-saisie'); if (ci) ci.focus(); return; }
      if (f.querySelector('[name=accord]') && !f.querySelector('[name=accord]').checked) { st.textContent = 'Cochez la case d’accord pour continuer.'; return; }
      btn.disabled = true; st.textContent = 'Envoi...';
      fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(data) })
        .then(function (r) { return r.json(); })
        .then(function (r) {
          btn.disabled = false;
          if (r.ok) { f.outerHTML = '<div class="ok-box"><p><b>' + esc(f.getAttribute('data-merci')) + '</b></p><p>' + esc(f.getAttribute('data-merci2')) + '</p></div>'; window.scrollTo({ top: 0, behavior: 'smooth' }); }
          else st.textContent = r.error === 'limite' ? 'Trop de demandes depuis cet appareil aujourd’hui. Réessayez demain.' : r.error === 'champs' ? 'Vérifiez les champs : ' + (r.champ || 'un champ est incomplet') + '.' : 'Envoi impossible. Réessayez dans un instant.';
        })
        .catch(function () { btn.disabled = false; st.textContent = 'Connexion impossible. Vérifiez votre réseau.'; });
    });
  });
})();

// Partage des guides
(function () {
  var url = location.href.split('#')[0].split('?')[0];
  document.querySelectorAll('.partage').forEach(function (z) {
    var titre = z.getAttribute('data-titre') || document.title;
    var ok = z.querySelector('.pt-ok');
    var u = encodeURIComponent(url), t = encodeURIComponent(titre);
    var liens = {
      wa: 'https://wa.me/?text=' + encodeURIComponent(titre + ' ' + url),
      fb: 'https://www.facebook.com/sharer/sharer.php?u=' + u,
      in: 'https://www.linkedin.com/sharing/share-offsite/?url=' + u,
      x: 'https://twitter.com/intent/tweet?text=' + t + '&url=' + u,
      mail: 'mailto:?subject=' + t + '&body=' + encodeURIComponent('Ce guide pourrait vous être utile : ' + url)
    };
    function compte(r) { try { navigator.sendBeacon && navigator.sendBeacon('https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-demandes', JSON.stringify({ a: 'hit', n: 'partage-' + r, p: location.pathname })); } catch (e) {} }
    function copier() {
      var fin = function () { ok.textContent = 'Lien copié'; setTimeout(function () { ok.textContent = ''; }, 2500); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(fin, function () { prompt('Copiez ce lien :', url); });
      else prompt('Copiez ce lien :', url);
    }
    z.querySelectorAll('[data-r]').forEach(function (a) {
      var r = a.getAttribute('data-r');
      if (liens[r]) { a.href = liens[r]; if (r !== 'mail') { a.target = '_blank'; a.rel = 'noopener'; } }
      a.addEventListener('click', function (ev) { compte(r); if (r === 'lien') { ev.preventDefault(); copier(); } });
      if (r === 'lien') a.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); copier(); } });
    });
    var nat = z.querySelector('.pt-natif');
    if (navigator.share) {
      z.classList.add('a-natif');
      nat.addEventListener('click', function () { compte('natif'); navigator.share({ title: titre, url: url }).catch(function () {}); });
    } else nat.remove();
  });
})();
// Encadré « Diagnostiqueurs inscrits » des pages de villes (6 déc 2026) : pros validés qui acceptent d'apparaître.
(function () {
  var b = document.querySelector('.pros-ville'); if (!b) return;
  var L = { dpe: 'DPE', amiante: 'amiante', plomb: 'plomb', elec: 'électricité', gaz: 'gaz', termites: 'termites', erp: 'ERP', carrez: 'Carrez', audit: 'audit énergétique', merule: 'mérule', assainissement: 'assainissement' };
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  fetch('https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-pro', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ a: 'pros_ville', ville: b.dataset.ville, dep: b.dataset.dep }) })
    .then(function (r) { return r.json(); }).then(function (r) {
      var ps = (r && r.pros) || []; var base = window.DL_BASE || '';
      b.innerHTML = '<div class="panel pv"><b>Diagnostiqueurs vérifiés sur Diagnostic Logement</b>' + (ps.length
        ? '<ul>' + ps.map(function (p) { return '<li><b>' + esc(p.nom) + '</b> <span class="note">' + esc(p.ville) + (p.km != null ? ', à ' + p.km + ' km' : '') + (p.diags && p.diags.length ? ' · ' + esc(p.diags.map(function (d) { return L[d] || d; }).join(', ')) : '') + '</span></li>'; }).join('') + '</ul><p class="note">Certification vérifiée dans l\u2019annuaire officiel. Pour les contacter, demandez vos devis ci-dessus.</p>'
        : '<p class="note">Aucun diagnostiqueur de ce secteur n\u2019a encore choisi d\u2019apparaître ici. Demandez vos devis ci-dessus : nous les transmettons aux professionnels certifiés du secteur.</p>') +
        '<p class="note">Vous êtes diagnostiqueur ? <a href="' + base + '/diagnostiqueurs/">Apparaître sur cette page</a></p></div>';
    }).catch(function () {});
})();


// Encarto : encarts sponsorisés dans les articles (https://jeremstyke.github.io/encarto/)
(function(){try{var s=document.createElement('script');s.src='https://jeremstyke.github.io/encarto/e.js';s.async=true;document.head.appendChild(s);}catch(e){}})();
