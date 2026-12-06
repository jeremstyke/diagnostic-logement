// Assistant de Diagnostic Logement (6 déc 2026, demande de Jeremy) : le visiteur choisit propriétaire ou diagnostiqueur,
// puis l'IA répond et l'oriente vers la bonne page. Service : cvlibre-ai (Railway), route /dl-assist.
(function () {
  if (window.__dla) return; window.__dla = 1;
  var API = 'https://cvlibre-ai-production.up.railway.app/dl-assist';
  var profil = '', hist = [];
  try { profil = sessionStorage.getItem('dla_p') || ''; hist = JSON.parse(sessionStorage.getItem('dla_h') || '[]'); } catch (e) {}
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function rendu(t) {
    var h = esc(t).replace(/\[([^\]]{1,120})\]\((https?:\/\/[^)\s]{1,300})\)/g, function (m, txt, url) {
      var ok = /^https:\/\/(www\.)?(diagnostic-logement\.fr|service-public\.(gouv\.)?fr|ecologie\.gouv\.fr|observatoire-dpe-audit\.ademe\.fr|georisques\.gouv\.fr|anil\.org|france-renov\.gouv\.fr)(\/|$)/.test(url);
      if (!ok) return txt;
      var ext = !/diagnostic-logement\.fr/.test(url);
      return '<a href="' + url + '"' + (ext ? ' target="_blank" rel="noopener"' : '') + '>' + txt + '</a>';
    });
    return h.replace(/\n/g, '<br>');
  }
  function save() { try { sessionStorage.setItem('dla_p', profil); sessionStorage.setItem('dla_h', JSON.stringify(hist.slice(-12))); } catch (e) {} }
  function compte(n) { try { navigator.sendBeacon && navigator.sendBeacon('https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-demandes', JSON.stringify({ a: 'hit', n: n, p: location.pathname })); } catch (e) {} }

  var bt = document.createElement('button');
  bt.className = 'dla-bt'; bt.type = 'button'; bt.setAttribute('aria-label', 'Poser une question');
  bt.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path fill="currentColor" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/></svg><span>Une question ?</span>';
  var pn = document.createElement('div');
  pn.className = 'dla'; pn.hidden = true; pn.setAttribute('role', 'dialog'); pn.setAttribute('aria-label', 'Assistant Diagnostic Logement');
  document.body.appendChild(bt); document.body.appendChild(pn);

  var SUG = {
    proprio: ['Quels diagnostics pour vendre ma maison ?', 'Mon logement est classé F, puis-je le louer ?', 'Combien coûte un DPE ?'],
    pro: ['Comment fonctionne l’inscription ?', 'Combien coûte un contact ?', 'Quels justificatifs fournir ?'],
    partenaire: ['Je suis un centre de formation, que proposez-vous ?', 'Je suis assureur ou éditeur de logiciel', 'Comment vous contacter ?']
  };
  function dessin() {
    var tete = '<div class="dla-tete"><b>Assistant</b>' + (profil ? '<button type="button" class="dla-chg">' + (profil === 'pro' ? 'Diagnostiqueur' : profil === 'partenaire' ? 'Partenaire' : 'Particulier') + ' · changer</button>' : '') + '<button type="button" class="dla-x" aria-label="Fermer">×</button></div>';
    if (!profil) {
      pn.innerHTML = tete + '<div class="dla-corps"><p>Bonjour ! Pour bien vous répondre, vous êtes :</p><button type="button" class="dla-choix" data-p="proprio"><b>Propriétaire, locataire ou acheteur</b><span>Diagnostics, DPE, prix, devis</span></button><button type="button" class="dla-choix" data-p="pro"><b>Diagnostiqueur immobilier</b><span>Inscription, contacts, espace pro</span></button><button type="button" class="dla-choix" data-p="partenaire"><b>Partenaire</b><span>Centre de formation, assureur, logiciel, matériel</span></button></div>';
    } else {
      var msgs = hist.map(function (m) { return '<div class="dla-m ' + (m.role === 'user' ? 'moi' : 'ia') + '">' + (m.role === 'user' ? esc(m.content) : rendu(m.content)) + '</div>'; }).join('');
      if (!hist.length) msgs = '<div class="dla-m ia">' + (profil === 'pro' ? 'Posez votre question sur l’inscription, les contacts ou votre espace pro.' : profil === 'partenaire' ? 'Présentez votre organisme ou posez votre question : je vous explique ce que nous pouvons faire ensemble.' : 'Posez votre question sur les diagnostics, le DPE ou les prix : je vous oriente vers la bonne page.') + '</div><div class="dla-sug">' + SUG[profil].map(function (s) { return '<button type="button">' + esc(s) + '</button>'; }).join('') + '</div>';
      pn.innerHTML = tete + '<div class="dla-corps" id="dla-fil">' + msgs + '</div><form class="dla-f"><input name="q" maxlength="600" placeholder="Votre question" autocomplete="off" aria-label="Votre question"><button class="btn">Envoyer</button></form><p class="dla-note">Réponses générées par une IA, à vérifier. N’écrivez pas de données personnelles.</p>';
      var fil = pn.querySelector('#dla-fil'); fil.scrollTop = fil.scrollHeight;
    }
    var x = pn.querySelector('.dla-x'); x.onclick = function () { pn.hidden = true; bt.hidden = false; };
    var c = pn.querySelector('.dla-chg'); if (c) c.onclick = function () { profil = ''; hist = []; save(); dessin(); };
    pn.querySelectorAll('.dla-choix').forEach(function (b) { b.onclick = function () { profil = b.dataset.p; save(); compte('assistant-' + profil); dessin(); var i = pn.querySelector('input'); if (i) i.focus(); }; });
    pn.querySelectorAll('.dla-sug button').forEach(function (b) { b.onclick = function () { envoyer(b.textContent); }; });
    var f = pn.querySelector('.dla-f'); if (f) f.onsubmit = function (e) { e.preventDefault(); envoyer(f.q.value); };
  }
  var occupe = false;
  function envoyer(q) {
    q = String(q || '').trim(); if (!q || occupe) return; occupe = true;
    hist.push({ role: 'user', content: q }); save(); dessin();
    var fil = pn.querySelector('#dla-fil'); fil.insertAdjacentHTML('beforeend', '<div class="dla-m ia dla-att">…</div>'); fil.scrollTop = fil.scrollHeight;
    fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ profil: profil, page: location.pathname, messages: hist.slice(-8) }) })
      .then(function (r) { return r.json(); }).then(function (r) {
        var t = r && r.text ? r.text : r && r.error === 'limit' ? 'Vous avez atteint la limite de questions pour aujourd’hui. ' + (profil !== 'proprio' ? 'Écrivez-nous à contact@diagnostic-logement.fr si besoin.' : 'Pour un devis, utilisez le [formulaire de demande](https://diagnostic-logement.fr/devis/).') : 'L’assistant est indisponible pour le moment. ' + (profil === 'pro' ? 'Voir la [page des diagnostiqueurs](https://diagnostic-logement.fr/diagnostiqueurs/).' : profil === 'partenaire' ? 'Voir la [page partenaires](https://diagnostic-logement.fr/partenaires/#contact).' : 'Vous pouvez [demander vos devis gratuits](https://diagnostic-logement.fr/devis/).');
        hist.push({ role: 'assistant', content: t }); compte('assistant-question');
      }).catch(function () { hist.push({ role: 'assistant', content: 'Connexion impossible, réessayez dans un instant.' }); })
      .then(function () { occupe = false; save(); dessin(); var i = pn.querySelector('input'); if (i) i.focus(); });
  }
  bt.onclick = function () { pn.hidden = false; bt.hidden = true; dessin(); compte('assistant-ouvert'); var i = pn.querySelector('input'); if (i) i.focus(); };
})();
