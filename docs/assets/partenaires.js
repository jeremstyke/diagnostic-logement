// Formulaire « Devenir partenaire » (6 déc 2026).
(function () {
  var f = document.getElementById('partenaire'); if (!f) return;
  f.onsubmit = function (e) {
    e.preventDefault(); var st = f.querySelector('.status'), bt = f.querySelector('button');
    var d = { a: 'partenaire' }; ['type', 'organisme', 'nom', 'email', 'tel', 'site', 'message', 'piege'].forEach(function (k) { d[k] = f[k].value; });
    if ((d.message || '').trim().length < 10) { st.textContent = 'Décrivez votre proposition en quelques mots.'; return; }
    bt.disabled = true; st.textContent = 'Envoi en cours...';
    fetch('https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-pro', { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d) })
      .then(function (r) { return r.json(); }).then(function (r) {
        if (r.ok) { f.innerHTML = '<div class="ok-box"><b>Merci, votre proposition est envoyée.</b> Nous vous répondons par e-mail sous quelques jours.</div>'; return; }
        bt.disabled = false; st.textContent = r.error === 'champs' ? 'Indiquez votre organisme, un e-mail valide et votre proposition.' : r.error === 'limite' ? 'Vous avez déjà envoyé plusieurs messages aujourd’hui. Écrivez-nous à contact@diagnostic-logement.fr.' : 'Envoi impossible pour le moment. Écrivez-nous à contact@diagnostic-logement.fr.';
      }).catch(function () { bt.disabled = false; st.textContent = 'Envoi impossible pour le moment. Écrivez-nous à contact@diagnostic-logement.fr.'; });
  };
})();
