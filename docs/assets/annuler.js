// Annulation d'une demande de devis par le client, depuis le lien de son e-mail de confirmation (6 déc 2026).
(function () {
  var API = 'https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-demandes';
  var box = document.getElementById('annul');
  var q = new URLSearchParams(location.search), id = q.get('id'), j = q.get('j');
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function call(b) { return fetch(API, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(b) }).then(function (r) { return r.json(); }).catch(function () { return { error: 'reseau' }; }); }
  var LIB = { appartement: 'Appartement', maison: 'Maison', vente: 'vente', location: 'location' };
  function fini() { box.innerHTML = '<div class="ok-box"><b>Votre demande est annulée.</b> Les diagnostiqueurs ne verront plus votre demande, et ceux qui vous ont déjà contacté sont prévenus. Merci d’avoir utilisé Diagnostic Logement.</div><p style="margin-top:18px"><a class="btn" href="/">Retour à l’accueil</a></p>'; }
  if (!id || !j) { box.innerHTML = '<p>Ce lien est incomplet. Pour annuler votre demande, répondez simplement à l’e-mail de confirmation que vous avez reçu.</p>'; return; }
  call({ a: 'etat', id: id, j: j }).then(function (r) {
    if (!r.ok) { box.innerHTML = '<p>Ce lien n’est pas valable. Pour annuler votre demande, répondez simplement à l’e-mail de confirmation que vous avez reçu.</p>'; return; }
    var d = r.demande;
    if (d.annulee) { fini(); return; }
    box.innerHTML = '<div class="panel"><p><b>' + esc(LIB[d.type] || d.type) + ' de ' + esc(d.surface) + ' m² à ' + esc(d.ville) + ' (' + esc(d.cp) + ')</b>, ' + esc(LIB[d.op] || d.op) + ', demande du ' + new Date(d.cree).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long' }) + '.</p>' +
      '<form id="fa"><fieldset class="choix"><legend>Pourquoi annulez-vous ? (facultatif)</legend>' +
      [['trouve_site', 'J’ai trouvé mon diagnostiqueur grâce à ce site'], ['trouve_ailleurs', 'J’ai trouvé un diagnostiqueur ailleurs'], ['abandon', 'Mon projet est reporté ou abandonné'], ['erreur', 'Demande faite par erreur'], ['autre', 'Autre raison']].map(function (m) { return '<label class="consent"><input type="radio" name="motif" value="' + m[0] + '"> <span>' + m[1] + '</span></label>'; }).join('') +
      '</fieldset><button class="btn full" style="margin-top:14px">Annuler ma demande</button><p class="status note"></p></form></div>';
    document.getElementById('fa').onsubmit = function (e) {
      e.preventDefault(); var f = this, st = f.querySelector('.status'), m = f.querySelector('input[name=motif]:checked');
      f.querySelector('button').disabled = true; st.textContent = 'Annulation...';
      call({ a: 'annuler', id: id, j: j, motif: m ? m.value : 'autre' }).then(function (r) { if (r.ok) fini(); else { f.querySelector('button').disabled = false; st.textContent = 'Annulation impossible pour le moment. Répondez à l’e-mail de confirmation, nous le ferons pour vous.'; } });
    };
  });
})();
