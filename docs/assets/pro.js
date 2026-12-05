// Espace des diagnostiqueurs : connexion par code e-mail, profil et zone, demandes du secteur, déblocage d'un contact (1 unité du solde).
(function () {
  var API = 'https://txvrlvcxfnylnrpdrxtt.supabase.co/functions/v1/dl-pro';
  var box = document.getElementById('pro');
  if (!box) return;
  var S = ''; try { S = localStorage.getItem('dl_s') || ''; } catch (e) {}
  var email = '', charte = false;
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function call(d) { return fetch(API, { method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify(d) }).then(function (r) { return r.json(); }).catch(function () { return { error: 'reseau' }; }); }
  function setS(v) { S = v; try { v ? localStorage.setItem('dl_s', v) : localStorage.removeItem('dl_s'); } catch (e) {} }
  var LIB = { vente: 'Vente', location: 'Location', autre: 'Autre', appartement: 'Appartement', maison: 'Maison', avant1949: 'avant 1949', '1949-1997': '1949 à 1997', apres1997: 'après 1997', nsp: 'année inconnue', urgent: 'le plus vite possible', '15j': 'sous 15 jours', '1mois': 'dans le mois', info: 'se renseigne', tous: 'tous les obligatoires', dpe: 'DPE', audit: 'audit énergétique', amiante: 'amiante', plomb: 'plomb', elec: 'électricité', gaz: 'gaz', termites: 'termites', carrez: 'Carrez ou Boutin' };
  function L(x) { return LIB[x] || x || ''; }

  function connexion(msg) {
    box.innerHTML = '<div class="panel"><h2>Connexion à l’espace diagnostiqueur</h2><p>Pas de mot de passe : entrez votre e-mail, vous recevez un code à 6 chiffres. Le compte est créé à la première connexion, avec <b>3 contacts clients offerts</b>.</p><p class="note">Votre numéro de certification sera vérifié dans l\u2019annuaire officiel des diagnostiqueurs avant l\u2019activation du compte.</p>' +
      '<form id="f1"><label class="f">Votre e-mail professionnel<input type="email" name="email" required autocomplete="email" value="' + esc(email) + '"></label><label class="consent"><input type="checkbox" name="charte" required> <span>J\u2019ai lu et j\u2019accepte la <a href="' + (window.DL_BASE || '') + '/charte-professionnels/" target="_blank">charte des diagnostiqueurs</a> : certification, réponse sous 48 h, devis clairs, et usage des données des clients limité à leur demande, sans revente ni prospection.</span></label><p class="note">En créant un compte, vous acceptez aussi les <a href="' + (window.DL_BASE || '') + '/conditions-professionnels/">conditions des professionnels</a> et la <a href="' + (window.DL_BASE || '') + '/confidentialite/">politique de confidentialité</a>.</p><button class="btn full">Recevoir mon code</button><p class="status">' + esc(msg || '') + '</p></form></div>';
    document.getElementById('f1').onsubmit = function (e) {
      e.preventDefault(); var st = this.querySelector('.status'); if (!this.charte.checked) { st.textContent = 'Acceptez la charte pour continuer.'; return; } charte = true; email = this.email.value.trim(); st.textContent = 'Envoi du code...';
      call({ a: 'code', email: email }).then(function (r) { if (r.ok) code(); else st.textContent = r.error === 'limite' ? 'Trop de codes demandés. Réessayez dans 15 minutes.' : r.error === 'email' ? 'Adresse e-mail invalide.' : 'Envoi impossible. Réessayez.'; });
    };
  }
  function code() {
    box.innerHTML = '<div class="panel"><h2>Entrez votre code</h2><p>Un code à 6 chiffres a été envoyé à <b>' + esc(email) + '</b>. Pensez à regarder dans les courriers indésirables.</p>' +
      '<form id="f2"><label class="f">Code<input name="code" inputmode="numeric" autocomplete="one-time-code" maxlength="6" required style="font-size:24px;letter-spacing:6px"></label><button class="btn full">Me connecter</button><p class="status"></p></form><p><button class="lien" id="autre">Changer d’e-mail</button></p></div>';
    document.getElementById('autre').onclick = function () { connexion(); };
    document.getElementById('f2').onsubmit = function (e) {
      e.preventDefault(); var st = this.querySelector('.status'); st.textContent = 'Vérification...';
      call({ a: 'connexion', email: email, code: this.code.value.trim(), charte: charte }).then(function (r) {
        if (r.ok) { setS(r.s); if (box.getAttribute('data-redirect')) location.href = box.getAttribute('data-redirect'); else charger(); }
        else st.textContent = r.error === 'code' ? 'Code incorrect.' : r.error === 'expire' ? 'Code expiré : demandez-en un nouveau.' : r.error === 'essais' ? 'Trop d’essais : demandez un nouveau code.' : r.error === 'charte' ? 'Acceptez la charte des diagnostiqueurs pour créer votre compte.' : 'Connexion impossible.';
      });
    };
  }
  function charger() {
    box.innerHTML = '<p class="note">Chargement...</p>';
    call({ a: 'moi', s: S }).then(function (r) { if (r.ok) espace(r); else { setS(''); connexion(r.error === 'session' ? '' : 'Erreur, reconnectez-vous.'); } });
  }
  function espace(r) {
    var p = r.pro;
    var dem = r.demandes.map(function (d) {
      var dt = new Date(d.cree).toLocaleDateString('fr-FR', { day: 'numeric', month: 'short' });
      var tete = '<b>' + esc(L(d.type)) + ' ' + esc(d.surface) + ' m² à ' + esc(d.ville) + ' (' + esc(d.cp) + ')</b>' + (d.dist != null ? ' <span class="dist">à ' + d.dist + ' km</span>' : '') + '<br><span class="note">' + dt + ' · ' + esc(L(d.op)) + ' · construit ' + esc(L(d.annee)) + ' · ' + esc(L(d.delai)) + '</span><br>Diagnostics : ' + esc((d.diags || []).map(L).join(', ') || 'non précisé');
      var bas = d.debloquee ? '<div class="ok-box" style="margin-top:8px"><b>' + esc(d.nom) + '</b><br><a href="tel:' + esc(d.tel) + '">' + esc(d.tel) + '</a> · <a href="mailto:' + esc(d.email) + '">' + esc(d.email) + '</a>' + (d.message ? '<br>' + esc(d.message) : '') + '</div>'
        : d.complet ? '<p class="note">Déjà prise par 3 diagnostiqueurs.</p>'
        : '<button class="btn" data-id="' + d.id + '" style="margin-top:8px">Débloquer ce contact</button> <span class="note">' + d.pris + ' sur 3 déjà pris</span>';
      return '<div class="demande">' + tete + bas + '</div>';
    }).join('') || '<p>' + (p.deps.length || p.insee ? 'Aucune demande dans votre zone pour l’instant. Vous recevez un e-mail dès qu’une demande arrive.' : 'Indiquez votre ville et votre rayon ci-dessous pour voir les demandes de votre secteur.') + '</p>';
    window.DL_PACK = r.pack || ''; window.DL_UN = r.un || '';
    var merci = /achat=ok/.test(location.search) ? '<div class="ok-box" style="margin-bottom:14px"><b>Merci pour votre achat.</b> Vos contacts sont ajoutés à votre solde automatiquement en moins d\u2019une minute : rechargez la page s\u2019ils n\u2019apparaissent pas encore.</div>' : '';
    box.innerHTML = merci + '<div class="pro-tete"><p>Connecté : <b>' + esc(p.email) + '</b></p><p class="credits"><b>' + p.credits + '</b> contact' + (p.credits > 1 ? 's' : '') + ' disponible' + (p.credits > 1 ? 's' : '') + '</p></div>' +
      (p.statut === 'valide' ? '' : p.statut === 'attente' ? '<div class="panel" style="border-left:6px solid var(--E)"><b>Vérification en cours.</b> Nous vérifions votre numéro de certification dans l\u2019annuaire officiel des diagnostiqueurs, en général sous 24 heures. Vous recevrez un e-mail dès que votre compte sera activé : vous pourrez alors voir les contacts et recevoir les alertes.</div>'
        : p.statut === 'refuse' ? '<div class="panel" style="border-left:6px solid var(--warn)"><b>Numéro de certification non vérifié.</b> Corrigez-le dans votre profil ci-dessous : une nouvelle vérification sera lancée.</div>'
        : '<div class="panel" style="border-left:6px solid var(--E)"><b>Dernière étape : complétez votre profil</b> (nom, numéro de certification, ville et rayon d\u2019intervention). Nous vérifions ensuite votre numéro dans l\u2019annuaire officiel des diagnostiqueurs avant d\u2019activer votre compte.</div>') +
      '<h2>Demandes de votre secteur</h2><div id="dem">' + dem + '</div>' +
      (r.pack || r.un || r.dix ? '<div class="pack"><div><b>Acheter des contacts</b><span>1 contact = les coordonnées complètes d\u2019un client de votre secteur (nom, téléphone, e-mail, détails du bien). Sans abonnement, ajoutés tout de suite à votre solde, facture disponible.</span></div><div class="pack-btns">' + (r.un ? '<a class="btn btn-2" href="' + esc(r.un) + '" rel="noopener">1 contact : 12 € HT</a>' : '') + (r.pack ? '<a class="btn btn-2" href="' + esc(r.pack) + '" rel="noopener">5 contacts : 49 € HT <small>(9,80 € l\u2019unité)</small></a>' : '') + (r.dix ? '<a class="btn" href="' + esc(r.dix) + '" rel="noopener">10 contacts : 89 € HT <small>(8,90 € l\u2019unité)</small></a>' : '') + '</div></div>' : '<p class="note">Vos 3 premiers contacts sont offerts.</p>') +
      '<h2>Mon profil</h2><form class="panel" id="f3"><div class="grid2">' +
      '<label class="f">Nom et prénom<input name="nom" required value="' + esc(p.nom) + '"></label><label class="f">Entreprise<input name="entreprise" value="' + esc(p.entreprise) + '"></label>' +
      '<label class="f">Téléphone<input name="tel" type="tel" value="' + esc(p.tel) + '"></label><label class="f">Numéro de certification<input name="certif" required value="' + esc(p.certif) + '"><small class="note">Vérifié par nos soins dans l\u2019annuaire officiel.</small></label>' +
      '</div><div class="commune f"><span>Ville où vous êtes basé</span><div class="c-ligne"><input class="c-saisie" value="' + esc(p.ville ? p.ville : '') + '" placeholder="Code postal ou nom de la ville" autocomplete="off"><button type="button" class="c-loc">Me localiser</button></div><ul class="c-liste" hidden></ul><input type="hidden" name="insee" value="' + esc(p.insee) + '"><input type="hidden" name="cp"><input type="hidden" name="ville" value="' + esc(p.ville) + '"></div>' +
      '<div class="grid2"><label class="f">Rayon d\u2019intervention<select name="rayon">' + [10, 20, 30, 50, 80, 120].map(function (k) { return '<option value="' + k + '"' + (k === p.rayon ? ' selected' : '') + '>' + k + ' km</option>'; }).join('') + '</select></label>' +
      '<label class="f">Départements entiers en plus (facultatif)<input name="deps" placeholder="Exemple : 38, 69" value="' + esc(p.deps.join(', ')) + '"></label></div>' +
      (p.charte ? '' : '<label class="consent"><input type="checkbox" name="charte"> <span>J\u2019accepte la <a href="' + (window.DL_BASE || '') + '/charte-professionnels/" target="_blank">charte des diagnostiqueurs</a>.</span></label>') + '<button class="btn full">Enregistrer</button><p class="status"></p></form>' +
      '<p style="margin-top:24px"><button class="lien" id="deco">Me déconnecter</button> · <button class="lien" id="sup" style="color:var(--warn)">Supprimer mon compte</button></p>';
    if (window.dlCommune) window.dlCommune(box.querySelector('#f3 .commune'));
    document.getElementById('f3').onsubmit = function (e) {
      e.preventDefault(); var f = this, st = f.querySelector('.status'); st.textContent = 'Enregistrement...';
      if (!f.insee.value) { st.textContent = 'Choisissez votre ville dans la liste.'; return; } if (f.charte && !f.charte.checked) { st.textContent = 'Acceptez la charte pour continuer.'; return; }
      call({ a: 'profil', s: S, nom: f.nom.value, entreprise: f.entreprise.value, tel: f.tel.value, certif: f.certif.value, insee: f.insee.value, rayon: f.rayon.value, deps: f.deps.value, charte: !!(f.charte ? f.charte.checked : p.charte) }).then(function (r) { if (r.ok) charger(); else st.textContent = 'Enregistrement impossible.'; });
    };
    Array.prototype.forEach.call(box.querySelectorAll('button[data-id]'), function (b) {
      b.onclick = function () {
        b.disabled = true;
        call({ a: 'debloquer', s: S, id: b.getAttribute('data-id') }).then(function (r) {
          if (r.ok) charger();
          else { b.disabled = false; b.insertAdjacentHTML('afterend', '<p class="note" style="color:var(--warn)">' + (r.error === 'credits' ? (window.DL_PACK || window.DL_UN ? 'Vous n\u2019avez plus de contact disponible. ' + (window.DL_UN ? '<a href="' + esc(window.DL_UN) + '">Acheter ce contact (12 € HT)</a>' : '') + (window.DL_UN && window.DL_PACK ? ' ou ' : '') + (window.DL_PACK ? '<a href="' + esc(window.DL_PACK) + '">5 contacts (49 € HT)</a>' : '') : 'Vous n\u2019avez plus de contact disponible.') : r.error === 'attente' ? 'Votre compte est en cours de vérification.' : r.error === 'charte' ? 'Acceptez d\u2019abord la charte dans votre profil.' : r.error === 'profil' ? 'Complétez d’abord votre profil.' : r.error === 'complet' ? 'Déjà prise par 3 diagnostiqueurs.' : 'Impossible pour le moment.') + '</p>'); }
        });
      };
    });
    document.getElementById('deco').onclick = function () { call({ a: 'deconnexion', s: S }); setS(''); connexion(); };
    document.getElementById('sup').onclick = function () {
      var b = this; if (b.getAttribute('data-ok')) { call({ a: 'supprimer', s: S }).then(function () { setS(''); box.innerHTML = '<div class="ok-box">Votre compte et vos données ont été supprimés.</div>'; }); }
      else { b.setAttribute('data-ok', '1'); b.textContent = 'Confirmer la suppression définitive'; }
    };
  }
  if (S) charger(); else connexion();
})();
